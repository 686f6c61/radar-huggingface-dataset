# netprojects/Cosmos3-Edge-Omni-mlx-bf16

## Resumen

Cosmos3-Edge-Omni-mlx-bf16 es una conversión a MLX del generador de vídeo de NVIDIA Cosmos3-Edge, publicada por NetProjects (Internet Projects Ltd), que no tiene relación con NVIDIA. El modelo transforma un prompt de texto, opcionalmente acompañado de un primer fotograma, en un vídeo o en una imagen única. Es, por tanto, un modelo de generación de vídeo texto-a-vídeo e imagen-a-vídeo, no un modelo de lenguaje: la model card lo describe como un generador con un transformer de 28 capas y un flujo de texto interno heredado del "reasoner" de Cosmos3.

La relevancia de esta ficha está en que es una de las pocas formas prácticas de ejecutar Cosmos3-Edge en Apple Silicon: el repositorio usa la librería mlx, conserva los pesos bf16 originales de NVIDIA (con el embedder de timesteps en fp32) y ocupa 7,6 GB. Frente a la versión de 8 bits del mismo autor (5,0 GB), esta build bf16 ofrece mayor fidelidad numérica respecto al pipeline de referencia en diffusers: 0,9975 de similitud de coseno latente tanto en i2v como en t2v, y PSNR de vídeo de 30,7 dB (i2v) y 27,1 dB (t2v).

No se dispone de información sobre el número de parámetros, la longitud de contexto en tokens de texto ni los idiomas soportados; la model card se centra en el pipeline de generación y en la paridad numérica con diffusers 0.42.1. La licencia es OpenMDW-1.1, la misma que el modelo base de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Cosmos3 Omni de 28 capas (hidden 2048, 16 cabezas de query / 8 de key-value, M-RoPE 3D intercalado) con VAE de vídeo Wan 2.2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos), fp32 en el embedder de timesteps; existe build de 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors en layout MLX; repo de 7,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusión para generación de vídeo. Cada una de las 28 capas contiene un flujo de texto (con los pesos del reasoner) y un flujo de generación con su propia atención y MLP; los tokens de vídeo atienden a todos los tokens de texto y entre sí. Las claves y valores del texto se calculan una sola vez por prompt y se reutilizan en cada paso de muestreo, lo que reduce el coste del condicionamiento textual. El VAE es el Wan 2.2 incluido en el repositorio de NVIDIA (16× espacial, 4× temporal, 48 canales latentes), en bf16, y decodifica un fotograma latente cada vez. El muestreador es UniPC (predicción de flujo, orden 2) con el schedule nativo de NVIDIA y classifier-free guidance.

Esta build no entrena nada: es una conversión de pesos. Conserva los pesos bf16 de NVIDIA en el layout de ficheros de MLX y omite el `lm_head` del reasoner. En imagen-a-vídeo, el primer fotograma se codifica con el VAE y se mantiene fijo como primer fotograma latente. La model card no aporta datos sobre el corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información correspondería al modelo base de NVIDIA y no se incluye aquí.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), con recuentos de fotogramas de la forma 4n+1 y resoluciones múltiplo de 16.
- Generación de vídeo a partir de una imagen inicial (image-to-video): el primer fotograma se codifica con el VAE y se mantiene fijo.
- Generación de imagen única (text-to-image) solicitando un solo fotograma, que se escribe como PNG.
- Control de muestreo mediante `--steps`, `--guidance`, `--shift`, `--seed` y `--fps`.
- Aceptación de prompts en JSON (formato de NVIDIA, como `example_i2v_prompt.json`) o en texto plano, con prompt negativo opcional.
- Uso desde línea de comandos y desde Python mediante `Cosmos3EdgeGenerator.from_pretrained` y `save_video`.
- Ejecución en Apple Silicon con MLX, con límites de memoria configurables (`COSMOS_CACHE_LIMIT_GB`, `COSMOS_MEMORY_LIMIT_GB`).
- No se documentan tool calling, capacidades de agente, visión de entrada más allá del primer fotograma ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de vídeo generativo en un Mac: un desarrollador puede generar clips de 121 fotogramas a 832×480 y 24 fps sin GPU NVIDIA, usando la build de 8 bits (113 s de extremo a extremo, pico de 18,8 GB) o la bf16 para máxima fidelidad.
- Animación de un fotograma existente: a partir de una imagen fija (por ejemplo, un render o una fotografía), el modelo produce una secuencia coherente con ese primer fotograma, útil para previsualizar animaciones o transiciones.
- Generación de storyboards y previsualizaciones: con prompts en JSON y control de semilla, se pueden producir variantes reproducibles de una misma escena para revisión creativa.
- Creación de material para vídeo corto: clips de 61 fotogramas en texto-a-vídeo sirven como B-roll o fondos animados en flujos de edición.
- Investigación en difusión de vídeo: la paridad numérica con diffusers (coseno latente 0,9975) permite usar esta build para comparar implementaciones y estudiar la deriva de precisión en bf16 frente a fp32.
- Validación de pipelines en CI: los tests incluidos (`tests/test_gen_*.py`) comparan modelos pequeños aleatorios contra diffusers, lo que permite verificar la conversión sin pesos reales.
- Generación de imágenes fijas: con `--frames 1` se obtiene una imagen PNG a partir de texto, útil para pruebas rápidas del condicionamiento textual.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad tipo MMLU o HumanEval, sino métricas de paridad numérica frente al pipeline de referencia de NVIDIA en diffusers 0.42.1 (fp32), medidas en un MacBook Pro M5 Max de 128 GB el 7 de noviembre de 2026, con imagen y prompts de ejemplo de NVIDIA, 448×256, 17 fotogramas, 20 pasos, guidance 6 y flow shift 12.

| Build | Tamaño | Coseno latente i2v / t2v | PSNR de vídeo i2v / t2v |
|---|---|---|---|
| Omni-MLX-8bit | 5,0 GB | 0,9960 / 0,9959 | 29,8 / 26,0 dB |
| Omni-MLX-bf16 (esta) | 7,6 GB | 0,9975 / 0,9975 | 30,7 / 27,1 dB |
| fp32 (referencia) | — | 0,9998 / 0,9995 | 41,9 / 35,2 dB |

En modelos pequeños con pesos aleatorios, la conversión coincide con diffusers en torno a 1e-5 para texto-a-vídeo, imagen-a-vídeo y texto-a-imagen. Con la build de 8 bits, el ejemplo completo de imagen-a-vídeo de NVIDIA (832×480, 121 fotogramas, 24 fps, 20 pasos) tarda 113 s con un pico de 18,8 GB. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la build bf16 ocupa 7,6 GB en disco; el pico medido con la build de 8 bits en el ejemplo completo es de 18,8 GB, por lo que la bf16 requerirá más memoria unificada.
- Hardware objetivo: Apple Silicon con MLX; las mediciones se hicieron en un MacBook Pro M5 Max de 128 GB.
- GPU NVIDIA: no aplica a esta build, que usa MLX; para GPUs NVIDIA habría que usar el modelo base o el pipeline de diffusers.
- Límites de memoria: `COSMOS_MEMORY_LIMIT_GB` (por defecto 32) y `COSMOS_CACHE_LIMIT_GB` (por defecto 2, con vaciado de caché en cada paso).
- Despliegue: línea de comandos `python -m cosmos3_edge_mlx.gen.cli`, API de Python `Cosmos3EdgeGenerator`, y descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia: 113 s de extremo a extremo para 832×480, 121 fotogramas, 24 fps y 20 pasos con la build de 8 bits; no se da cifra para la bf16.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-Omni-mlx-bf16 (esta) | Generación de vídeo/imagen, MLX | 7,6 GB | no disponible | OpenMDW-1.1 | Hugging Face, Apple Silicon |
| netprojects/Cosmos3-Edge-Omni-MLX-8bit | Generación de vídeo/imagen, MLX | 5,0 GB | no disponible | OpenMDW-1.1 | Hugging Face, Apple Silicon |
| nvidia/Cosmos3-Edge | Generación de vídeo/imagen, diffusers | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, GPUs NVIDIA |
| netprojects/Cosmos3-Edge-MLX-8bit / 6bit (reasoner) | Respuestas de texto sobre imagen y vídeo | no disponible | no disponible | no disponible | Hugging Face |

La comparación relevante es entre builds del mismo modelo: la bf16 prioriza fidelidad (coseno 0,9975, PSNR 30,7/27,1 dB) y la 8 bits prioriza memoria (5,0 GB, coseno 0,9960, PSNR 29,8/26,0 dB). No se dispone de datos para comparar con otros generadores de vídeo de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no responde preguntas ni ejecuta tool calling; para consultas de texto sobre imagen y vídeo el autor remite a las builds del reasoner.
- Deriva de precisión: la bf16 acumula error a lo largo de 20 pasos de muestreo (PSNR 30,7/27,1 dB frente a 41,9/35,2 dB en fp32), lo que puede producir diferencias visibles respecto al pipeline de NVIDIA.
- Restricciones de forma: los fotogramas deben ser 4n+1 y las dimensiones múltiplos de 16; los prompts JSON deben seguir el formato de NVIDIA.
- Licencia OpenMDW-1.1: es una licencia "other"; hay que revisar sus términos antes de uso comercial, y se mantiene la licencia del modelo base de NVIDIA.
- Seguridad: la model card de NVIDIA pide a los usuarios añadir sus propias salvaguardas para su caso de uso; esta conversión no incorpora filtros.
- Sesgos y alucinación visual: no se documentan sesgos concretos ni tasas de alucinación; al ser un generador, puede producir contenido incoherente con el prompt o no fiel a la imagen inicial.
- Idiomas: no se especifican idiomas soportados para los prompts.
- Afiliación: NetProjects no está afiliado a NVIDIA; los documentos de sesgo, explicabilidad y privacidad de NVIDIA no se incluyen en este repositorio.
- Memoria: el pico de 18,8 GB medido con la build de 8 bits implica que equipos con menos memoria unificada pueden no completar el ejemplo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-mlx-bf16
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Build de 8 bits: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Build de 6 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-6bit
- Build de 8 bits del reasoner: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-8bit
- Repositorio de código: https://github.com/internet-projects/cosmos3-edge-mlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
