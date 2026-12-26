# SUSSYEATING/Janus-1.3B-ConvRot

## Resumen

Janus-1.3B-ConvRot es una versión cuantizada en formatos INT8, INT6 e INT4 del modelo multimodal Janus-1.3B desarrollado originalmente por DeepSeek (deepseek-ai). La cuantización, realizada por el usuario SUSSYEATING mediante una técnica propia denominada ConvRot, reduce el peso de los checkpoints de 4,18 GB en BF16 a entre 2,65 GB (INT8) y 1,97 GB (INT4), manteniendo las tres capacidades del modelo base: generación de imagen a partir de texto (resolución 384×384), comprensión de imágenes con texto y generación de texto en inglés y chino.

El modelo base Janus-1.3B combina dos componentes: un transformer tipo Llama de 1,3B parámetros (168 capas lineales) que actúa como decodificador de texto e imagen, y un codificador de visión SigLIP-Large-384 (96 capas lineales). Su rasgo más distintivo es que unifica las modalidades de texto e imagen en un mismo espacio de tokens discretos: la imagen se genera de forma autorregresiva mediante 576 tokens VQ-16, no mediante un modelo de difusión. Esto permite que un único checkpoint sirva tanto para texto-a-imagen como para VQA y generación de texto.

La publicación es relevante para usuarios de ComfyUI que necesiten ejecutar Janus-1.3B con menor huella de VRAM: los tres tiers cuantizados reducen el pico de memoria entre 1,0 y 1,3 GB frente al baseline BF16 y están distribuidos como single-file safetensors para usar con el nodo de terceros ComfyUI-Janus-ConvRot o con `janus_convrot.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: Llama-1.3B (transformer causal) + SigLIP-Large-384 (codificador de visión); decodificación autorregresiva de tokens VQ-16 para imagen |
| Parametros totales | 1,3B (modelo base Janus-1.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), todos sobre 264 capas lineales |
| Idiomas soportados | en, zh |
| Licencia | deepseek-license (licencia de DeepSeek) |
| Formato de pesos | safetensors single-file (diffusion-single-file) |

Detalle de los tres checkpoints:

| Tier | Archivo | Tamaño | Formato |
|---|---|---|---|
| INT8 ConvRot | `janus-1.3b-int8-convrot.safetensors` | 2,65 GB (-36,7% vs 4,18 GB BF16) | `int8_tensorwise` (264/264) |
| INT6 ConvRot | `janus-1.3b-int6-convrot.safetensors` | 2,36 GB (-43,5%) | `w6a8_int8` (264/264) |
| INT4 ConvRot | `janus-1.3b-int4-convrot.safetensors` | 1,97 GB (-52,8%) | `asym_w4a8_int8` (264/264) |

## Arquitectura y entrenamiento

Janus-1.3B, el modelo base, emplea un transformer llama-1.3B como decodificador y un SigLIP-Large-384 como encoder de imagen. Las imágenes de 384×384 se codifican y tuestan en tokens discretos VQ-16 (576 tokens por imagen), de modo que el modelo puede procesarlas y generarlas con el mismo mecanismo autorregresivo que el texto. Las embeddings, capas de normalización, alineadores multimodales, decodificador visual VQ-16 y `lm_head`/`gen_head` quedan en BF16 sin cuantizar.

La cuantización ConvRot del autor reduce las 264 capas lineales del transformer (168 del Llama-1.3B y 96 del SigLIP-Large-384) a un único ancho de bit por tier, sin capas de respaldo de precisión mixta. El truncamiento se aplica por tier completo: `int8_tensorwise`, `w6a8_int8` (pesos de 6 bits, activaciones de 8) y `asym_w4a8_int8` (pesos de 4 bits asimétricos, activaciones de 8). La inferencia usa los kernels CUDA nativos de `comfy-kitchen>=0.2.41`. No se documenta proceso de entrenamiento adicional sobre la cuantización.

## Capacidades

- Generación de imagen a partir de texto en resolución 384×384 (384×384 Autoregressive Text-to-Image).
- Comprensión de imagen y VQA (Image-Text-to-Text) mediante el encoder SigLIP-Large-384.
- Generación de texto en inglés y chino.
- Pipeline multimodal any-to-any: entrada de texto o imagen y salida de texto o imagen.
- Inferencia integrada en ComfyUI mediante el nodo Janus Model Loader (ConvRot) y los nodos Janus Text to Image, Janus Image Understanding y Janus Text Chat.
- Uso desde Python con `load_janus_pipeline` y `janus_convrot.py`, con semilla y temperatura configurables.
- Generación de imagen controlada con CFG (por ejemplo CFG=5,0) y temperatura (por ejemplo 1,0), con variabilidad de poses y composición.
- No se documentan tool calling, function calling, modo agente ni razonamiento explícito por etapas.

## Casos de uso

- Generación de ilustraciones en ComfyUI: el modelo produce imágenes de 384×384 en un único checkpoint safetensors, seleccionable entre los tres tiers según el presupuesto de VRAM; adecuado para prototipado rápido de conceptos visuales.
- Acortar el costo de inferencia en GPU de gama media: con el checkpoint INT4 (1,97 GB) el pico de VRAM en T2I se reduce a 2,64 GB, por debajo del baseline BF16 (4,75 GB), lo que permite ejecutar el pipeline en tarjetas de 8-12 GB.
- VQA y descripción de imagen: el nodo Janus Image Understanding procesa una imagen con una pregunta en inglés o chino (`pipe.understand_image(img, pregunta)`) y devuelve una respuesta textual; útil para anotación automática o filtrado de contenido.
- Chat de texto bilingüe inglés/chino: el nodo Janus Text Chat cubre generación de texto de uso general; el tier INT8 mantiene un 96,43% de top-1 en el test LE/LM frente al 100% del BF16.
- Pipelines de generación de imagen reutilizable en Python: `load_janus_pipeline` permite integrar el modelo en scripts con semilla fija para reproducir composiciones y comparar tiers en pruebas de regresión.
- Evaluación de cuantización por tiers: los checkpoints permiten medir el equilibrio entre tamaño (2,65 / 2,36 / 1,97 GB) y degradación (coseno de logits T2I de 0,99989, 0,99987 y 0,99976) en un escenario realista de RTX 5070 12 GB.

## Benchmarks y rendimiento

Métricas publicadas por el autor en RTX 5070 12 GB sobre 8 prompts T2I no vistos (384×384, CFG=5,0, temperature=1,0), 8 tareas VQA (SigLIP-Large-384 + Llama) y 4 prompts de texto EN/ZH no vistos:

| Tier | Tamaño | Pico VRAM (T2I / MMU) | Tiempo medio (T2I / MMU) | T2I Logit Cos | T2I Img Cos | ViT Cos | MMU KL / Top-1 | EN/ZH LM KL / Top-1 |
|---|---|---|---|---|---|---|---|---|
| BF16 Baseline | 4,18 GB | 4,75 / 4,56 GB | 7,08 s / 0,94 s | 1,00000 | 1,000 | 1,00000 | 0,00000 / 100,0% | 0,00000 / 100,0% |
| INT8 ConvRot | 2,65 GB | 3,37 / 3,36 GB | 11,37 s / 1,24 s | 0,99989 | 0,816 | 0,99285 | 0,00174 / 98,97% | 0,00241 / 96,43% |
| INT6 ConvRot (w6a8) | 2,36 GB | 3,01 / 3,00 GB | 10,66 s / 1,37 s | 0,99987 | 0,798 | 0,99090 | 0,00268 / 97,73% | 0,00471 / 95,42% |
| INT4 ConvRot (w4a8) | 1,97 GB | 2,64 / 2,62 GB | 9,42 s / 1,27 s | 0,99976 | 0,795 | 0,96257 | 0,01636 / 95,60% | 0,04201 / 85,44% |

Observaciones de los datos: la comparación se realizó sobre el checkpoint distinctness. No se informan benchmarks estándar tipo MMLU, HumanEval o GSM8K. El autor indica que las imágenes generadas por el BF16 y los tiers cuantizados presentan variaciones de poses y composición debidas al muestreo estocástico de 576 tokens VQ-16 (`temperature=1,0, CFG=5,0`).

## Requisitos de hardware

- VRAM estimada para inferencia (pico medido por el autor en RTX 5070 12 GB): INT8 3,37 GB en T2I y 3,36 GB en MMU; INT6 3,01/3,00 GB; INT4 2,64/2,62 GB; BF16 de referencia 4,75/4,56 GB.
- GPU recomendadas: RTX 5070 (12 GB) para todos los tiers; cualquier GPU CUDA con al menos 4 GB efectivos para los tiers cuantizados.
- Cabe en GPU de consumo: sí, en tarjetas de 8, 12 GB o superiores (los tres tiers quedan por debajo de 3,5 GB de pico). No se recomienda para GPUs de 4 GB sin margen.
- Opciones de despliegue: ComfyUI con ComfyUI-Janus-ConvRot (instalable vía `comfy node install comfyui-janus-convrot`), y Python con `janus_convrot.py` más `comfy-kitchen>=0.2.41`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: T2I entre 9,42 s (INT4) y 11,37 s (INT8) por imagen; MMU entre 1,24 y 1,37 s por consulta; BF16 de referencia 7,08 s / 0,94 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SUSSYEATING/Janus-1.3B-ConvRot (INT8/INT6/INT4) | 1,3B | no disponible | texto e imagen (any-to-any) | INT8, INT6, INT4, BF16 base | deepseek-license | Hugging Face, ComfyUI Registry |
| deepseek-ai/Janus-1.3B (base BF16) | 1,3B | no disponible | texto e imagen (any-to-any) | BF16 | deepseek-license | Hugging Face |
| Alternativas comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Dato de comparación directa entre el modelo y su base: el INT8 ConvRot reduce el peso un 36,7% y el pico de VRAM un 29,1% en T2I, mientras que el INT4 reduce el peso un 52,8% y la VRAM un 44,4%, con pérdida de 0,12 puntos en logit coseno.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al basarse en DeepSeek/Janus los sesgos del modelo base heredan en los eligs cuantizados.
- Riesgo de alucinación: el modelo genera imágenes mediante muestreo autorregresivo de tokens VQ-16, lo que introduce variabilidad composicional entre ejecuciones (mismas condiciones y semilla reutilizable) y riesgo de omisiones elementales en prompts complejos.
- Degradación por cuantización: en INT4 la viabilidad es menor esta: ViT Cosine 0,96257 y top-1 EN/ZH LM de 85,44%, con un incremento notable de KL (0,04201) frente al 0,00241 del INT8. Para tareas de comprensión y texto se recomienda INT8 o INT6.
- Contexto e idioma: solo se soportan inglés y chino y no se documenta la longitud de contexto; prompts en otros idiomas pueden dar respuestas degradadas.
- Licencia: hereda la deepseek-license con cláusula "other"; las condiciones de uso comercial deben comprobarse en el archivo LICENSE del repositorio antes de producción.
- Despliegue: requiere CUDA y `comfy-kitchen>=0.2.41` (kernels propios); no hay rutas de CPU documentadas ni compatibilidad con motores de inferencia estándar (vLLM, TGI).
- Dependencia del nodo de terceros: ComfyUI-Janus-ConvRot es un desarrollo individual del mismo autor, sin auditoría externa documentada; los archivos de configuración y tokenizador (~5 MB) se descargan automáticamente de `deepseek-ai/Janus-1.3B` en la primera carga.
- Riesgo de reproducibilidad: el modelo no se ha publicado hace poco y tiene 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Janus-1.3B-ConvRot
- Modelo base: https://huggingface.co/deepseek-ai/Janus-1.3B
- Repositorio del nodo ComfyUI: https://github.com/SUSSYEATING/ComfyUI-Janus-ConvRot
- ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-janus-convrot
- Archivo de licencia: ./LICENSE (en el repositorio de Hugging Face)
- Evaluación detallada: ./metrics/final_eval_report.json
- Comparativas visuales: ./comparisons/grid_t2i_384_part1.png y ./comparisons/grid_t2i_384_part2.png
