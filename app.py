import gradio as gr

def generate_video(prompt):
    if not prompt.strip():
        return None, "Please enter a prompt."

    return None, "Video engine is not connected yet."

with gr.Blocks(title="ABDO AI VIDEO STUDIO") as demo:
    gr.Markdown("# MADE BY ABDO SALHI 🇹🇳")
    gr.Markdown("## ABDO AI VIDEO STUDIO")

    prompt = gr.Textbox(
        label="Describe your video",
        placeholder="A cinematic scene..."
    )

    generate = gr.Button("Generate Video")
    output = gr.Video(label="Your Video")
    status = gr.Textbox(label="Status")

    generate.click(
        generate_video,
        inputs=prompt,
        outputs=[output, status]
    )

demo.launch()