# shlomo77018/ai-clip-h3-image

## Resumen

ai-clip-h3-image es un repositorio espejo (mirror) publicado por el usuario shlomo77018 que reúne en una sola ubicación varios ficheros de ComfyUI asociados a MiniMax H3-Image, el modelo de generación de imágenes de MiniMaxAI. No se trata de un modelo entrenado por el autor del repositorio, sino de una recopilación de pesos ya existentes, pensada para que un endpoint de RunPod Serverless pueda cachearlos como una única unidad de modelo. El repositorio no modifica el contenido de ningún fichero: solo reorganiza las rutas de carpeta.

El paquete incluye tres componentes: un modelo de difusión en formato safetensors bf16 (variante pruned con estilo wavecut, derivada a su vez de un repositorio de terceros), un text encoder basado en Qwen3-VL de 32B en bf16 y un VAE en fp16. La relevancia de este repositorio es logística más que técnica: simplifica el despliegue de MiniMax H3-Image en entornos serverless de ComfyUI al agrupar dependencias dispersas.

No se dispone de información sobre arquitectura interna, número de parámetros del modelo de difusión, longitud de contexto ni idiomas soportados en la información proporcionada. La licencia es la MiniMax H3 Image Community License Agreement, que restringe los territorios de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de imagenes; text encoder Qwen3-VL) |
| Parametros totales | no disponible (el text encoder Qwen3-VL es de 32B; el modelo de difusion no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (modelo de difusion y text encoder), fp16 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (restricciones territoriales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo de difusión en la documentación proporcionada. El repositorio es un espejo que agrupa tres ficheros: `minimax_h3_image_wavecut_style_pruned_reference_bf16.safetensors` (modelo de difusión, derivado modificado de Jianqiao1/MiniMax-H3-Image-Lossless-Pruned-ComfyUI), `qwen3vl_32b_minimax_h3_bf16.safetensors` (text encoder basado en Qwen3-VL de 32B) y `minimax_h3_image_vae_fp16.safetensors` (VAE). El autor del espejo no ha entrenado ni ajustado ningún componente.

El modelo base es MiniMaxAI/MiniMax-H3-Image, desarrollado por MiniMaxAI. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de imágenes a partir de texto (inferido del nombre del modelo base y del pipeline de ComfyUI).
- Integración con ComfyUI mediante ficheros organizados por tipo (diffusion_models, text_encoders, vae).
- Codificación de texto e imagen mediante el text encoder Qwen3-VL de 32B, que aporta capacidades multimodales al pipeline.
- Decodificación de latentes a imagen mediante el VAE en fp16.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso, modo thinking ni capacidades de audio.

## Casos de uso

- Despliegue en RunPod Serverless: el repositorio está diseñado explícitamente para que un endpoint serverless de ComfyUI pueda cachear todos los ficheros como un único modelo, reduciendo la complejidad de gestionar dependencias dispersas.
- Generación de imágenes en pipelines de ComfyUI: los tres ficheros (difusión, text encoder y VAE) se cargan directamente en los nodos correspondientes de ComfyUI para producir imágenes a partir de prompts de texto.
- Pruebas de estilos visuales: la variante wavecut del modelo de difusión permite experimentar con un estilo concreto sin modificar los pesos originales.
- Entornos de investigación con recursos limitados: al usar una versión pruned del modelo de difusión, se reduce el espacio en disco y la VRAM necesaria en comparación con la versión completa.
- Reproducibilidad de experimentos: al ser un espejo sin modificaciones de contenido, garantiza que los ficheros coinciden con los originales de sus repositorios de origen.
- Automatización de flujos de generación de imágenes por lotes: la estructura de carpetas facilita scripts de descarga y carga automática en entornos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El text encoder Qwen3-VL de 32B en bf16 requiere aproximadamente 64 GB solo para los pesos, lo que implica el uso de GPU de clase profesional o cuantización adicional.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del text encoder, se necesitan GPU con al menos 80 GB de VRAM (A100, H100) para cargar todos los componentes en bf16 sin cuantizar.
- ¿Cabe en GPU de consumo? No es probable con el text encoder de 32B en bf16; requeriría cuantización o descarga parcial a CPU.
- Opciones de despliegue: ComfyUI (nativo), RunPod Serverless (caso de uso explícito del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un pipeline de difusión de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones suficientes para comparar con otros modelos de generación de imágenes.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones; no aporta mejoras técnicas sobre los modelos originales.
- La licencia MiniMax H3 Image Community License Agreement restringe los territorios donde se pueden usar los modelos; es imprescindible leer LICENSE, LICENSE-H3 y NOTICE antes de cualquier uso.
- El modelo de difusión incluido es una versión pruned y modificada por un tercero (Jianqiao1), no la versión oficial de MiniMaxAI; puede presentar diferencias de calidad respecto al original.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, limitaciones de idioma ni caveats de producción.
- El uso comercial está sujeto a los términos de la licencia comunitaria, que puede no permitir uso comercial en todos los territorios.
- El text encoder de 32B en bf16 impone requisitos de hardware elevados para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shlomo77018/ai-clip-h3-image
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repositorio del modelo de difusión derivado: https://huggingface.co/Jianqiao1/MiniMax-H3-Image-Lossless-Pruned-ComfyUI
- Repositorio del text encoder: https://huggingface.co/Comfy-Org/MiniMax-H3
- Repositorio del VAE: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
