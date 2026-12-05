# Ouinche/Jeveration-MLX

## Resumen

Jeveration-MLX es un port no oficial a MLX del modelo Jeveration, un sistema de generación de imágenes texto-a-imagen que emplea un backbone congelado Qwen3.5-4B de tipo vision-language como motor de una sola pasada. Lo desarrolla el usuario Ouinche como trabajo derivado del Jeveration original (linlinlinlinsdada/Jeveration, arXiv 2611.24738, Apache-2.0), reimplementando la misma arquitectura para Apple Silicon mediante `mlx` y `mlx-vlm`, sin depender de PyTorch.

El modelo resuelve la generación de imágenes 512×512 sin bucle de denoising: una única pasada forward del backbone, combinada con un LoRA de rango 256, 128 tokens de decisión conjuntos, una cabeza de imagen adaLN y el decodificador TA-TiTok BL128, produce la imagen completa. Emplea además una torre de texto CLIP ViT-L/14-336 para la codificación del prompt.

Su relevancia es práctica: permite generar imágenes de forma local en Macs de 16 GB de memoria unificada, con el backbone cuantizado a q4 en proceso tras fusionar el LoRA, a un coste de aproximadamente 7-10 segundos por imagen en M1. El repositorio ocupa 3,8 GB y no duplica el backbone, que se descarga aparte desde Qwen/Qwen3.5-4B en una revisión fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-language Qwen3.5-4B congelado + LoRA rango 256 + 128 tokens de decision conjuntos + cabeza de imagen adaLN + decodificador TA-TiTok BL128 + torre de texto CLIP ViT-L/14-336 |
| Parametros totales | no disponible (backbone Qwen3.5-4B + adaptadores; el repo pesa 3,8 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 y q8 en proceso (argumento `quantize`), ademas de FP16 completo; pesos auxiliares en fp32 (LoRA) y bf16 (heads, decoder, CLIP) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (lora, heads, decoder512, codebook, clip_text) + JSON de estadisticas + ficheros BPE de CLIP |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5-4B congelado (vision-language) sobre el que se aplica un LoRA de rango 256 con 200 adaptadores, almacenados en fp32 y fusionados en fp32 al cargar. Sobre esa representación se añaden 128 tokens de decisión conjuntos, una cabeza de imagen adaLN y cabezas de código, más un decodificador TA-TiTok BL128 de 512 píxeles (sin las ramas `cond_*` del decodificador fuente) y una torre de texto CLIP ViT-L/14-336. La generación se realiza en una sola pasada forward del backbone, sin bucle de denoising, sin CFG y sin prompt negativo.

El port MLX (`jev_mlx.py`, licencia MIT) reimplementa el pipeline completo usando solo `mlx` y `mlx-vlm`, sin PyTorch. El backbone no se incluye en el repo: se descarga desde Qwen/Qwen3.5-4B en la revisión fijada `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y, en el flujo por defecto en 16 GB, se cuantiza a q4 en proceso tras la fusión del LoRA. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen a 512×512 en una sola pasada, sin pasos de denoising, CFG ni prompt negativo.
- Codificación de prompts en inglés mediante torre de texto CLIP ViT-L/14-336 y tokenizador BPE de CLIP.
- Ejecución local en Apple Silicon con MLX, sin dependencia de PyTorch.
- Cuantización configurable del backbone (q4, q8 o FP16) para ajustar memoria y velocidad.
- Integración con DiffusionBear como modelo `jeveration` (motor `jev`, subproceso de un solo disparo).
- Soporte de prompts descriptivos detallados (producto, paisaje, retrato, comida, póster, fauna, interior, mascota).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Generación de imágenes de producto para comercio electrónico: el modelo produce fotos de estudio 512×512 (por ejemplo, auriculares sobre pedestal) en una sola pasada, adecuado para prototipado rápido de catálogos en un Mac de 16 GB.
- Ilustración de paisajes y escenas naturales: con prompts descriptivos de lagos alpinos, bosques nevados o amaneceres, genera imágenes en 7-10 segundos en M1 con backbone q4, útil para maquetas de webs o presentaciones.
- Retratos con iluminación controlada: admite descripciones de luz de ventana, profundidad de campo y focal (85 mm), lo que permite iterar variaciones de retrato sin infraestructura GPU dedicada.
- Pósters e ilustraciones de estilo: prompts de póster retro o ilustración plana permiten generar material gráfico para campañas o pruebas de concepto.
- Generación local en entornos sin GPU: al ejecutarse solo con `mlx` y `mlx-vlm`, encaja en flujos de trabajo de desarrolladores con Mac que quieren evitar servicios en la nube.
- Integración en pipelines de escritorio: DiffusionBear lo invoca como subproceso de un solo disparo, lo que facilita su uso en herramientas de escritorio o scripts de automatización de imágenes.
- Prototipado de investigación en generación one-pass: sirve para experimentar con decodificadores TA-TiTok y cabezas adaLN sobre un backbone congelado sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta tiempos de generación medidos:

| Entorno | Configuracion | Tiempo por imagen 512×512 | Carga |
|---|---|---|---|
| Apple M1, 16 GB | FP16 completo | 60-81 s | 76 s |
| Apple M1, 16 GB | backbone q4 | ~7-10 s | no disponible |
| Apple M4 Pro VM, 16 GB | backbone q4 | 7,0-14,5 s | 26,9-42,5 s |

Pico de memoria del proceso motor en M4 Pro VM: 15,9 GB, alcanzado durante la carga.

## Requisitos de hardware

- Memoria unificada estimada: 16 GB es suficiente con backbone q4 (pico medido de 15,9 GB en M4 Pro VM); el modo FP16 completo requiere más margen y se midió en M1 de 16 GB con tiempos de 60-81 s por imagen.
- GPU recomendadas: Apple Silicon (M1, M4 Pro) con MLX; no se documenta soporte para A100, H100 ni RTX 4090, ya que el port está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con 16 GB de memoria unificada usando q4.
- Opciones de despliegue: `mlx` + `mlx-vlm` mediante `jev_mlx.py`, o DiffusionBear (motor `jev`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~7-10 s por imagen en M1 con q4; 7,0-14,5 s en M4 Pro VM con q4; 60-81 s en FP16 en M1. Tiempos de carga de 26,9-42,5 s en M4 Pro VM y 76 s en M1 FP16. Mediciones de una sola ejecución, no medianas de benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration-MLX | backbone Qwen3.5-4B + adaptadores | no disponible | texto-a-imagen one-pass en MLX | Apache-2.0 | Hugging Face (Ouinche/Jeveration-MLX) |
| Jeveration (original) | backbone Qwen3.5-4B + adaptadores | no disponible | texto-a-imagen one-pass (referencia) | Apache-2.0 | Hugging Face (linlinlinlinsdada/Jeveration) |
| Qwen3.5-4B | 4B | no disponible | backbone vision-language | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un trabajo derivado no oficial: no lo mantiene el autor original de Jeveration y puede divergir de la implementación de referencia.
- Solo soporta inglés (`language: en`); los prompts en otros idiomas no están garantizados.
- Resolución fija de 512×512 y una sola pasada, sin CFG ni prompt negativo, lo que limita el control fino sobre el resultado.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser generación de imágenes, el riesgo principal es la fidelidad al prompt y posibles sesgos del backbone y del dataset de entrenamiento.
- El backbone se descarga por separado desde Qwen/Qwen3.5-4B en una revisión fijada; requiere conexión en el primer uso y espacio adicional en disco.
- Los tiempos publicados son ejecuciones únicas, no medianas de benchmark, y dependen del hardware y de la cuantización elegida.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base y del Jeveration original para uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Ouinche/Jeveration-MLX
- Modelo original Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Repositorio GitHub de Jeveration: https://github.com/Carol-lyh/Jeveration
- Paper: https://arxiv.org/abs/2611.24738
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- DiffusionBear: https://github.com/OuincheWinch/DiffusionBear
