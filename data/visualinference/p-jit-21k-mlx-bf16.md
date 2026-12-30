# VisualInference/P-JiT-21K-MLX-bf16

## Resumen

P-JiT 21K MLX (bf16) es una conversion a MLX del modelo de difusion P-JiT 21K de Linum, un DiT (Diffusion Transformer) de generacion de imagen a partir de texto que opera en el espacio de pixeles en lugar de en un espacio latente comprimido. El modelo base, Linum-AI/pjit-21k, tiene 2.180 millones de parametros y se distribuye junto con un codificador de texto Qwen3.5-4B recortado a los 28 bloques que el DiT lee realmente. La conversion la firma VisualInference y anade el runner pjit-mlx, orientado a Apple Silicon.

La relevancia practica de esta version es que permite ejecutar un modelo de difusion de 2,18B en hardware de consumo con memoria unificada de Apple, manteniendo paridad de semilla con las imagenes publicadas por Linum sobre H100. Segun la model card, una imagen de 1152x864 a 50 pasos tarda 72 s en un M4 Pro con un pico de 6,7 GB de memoria del proceso (5,6 GB con `--low-memory`), frente a 139 s y 14,9 GB con PyTorch sobre MPS.

El repo ocupa 11,9 GB e incluye el DiT en bf16, el codificador de texto en bf16 con su tokenizador y un manifiesto `config.json` de pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) en espacio de pixeles, con codificador de texto Qwen3.5-4B recortado a 28 bloques |
| Parametros totales | 2,18B en el DiT; el codificador de texto Qwen3.5-4B se distribuye aparte, recortado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (capsiones densas de 50-80 palabras segun la model card) |
| Tipos de cuantizacion | bf16 (esta version); la documentacion del runner menciona tambien un tier de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos P-JiT, Qwen3.5-4B, conversion y runner) |
| Formato de pesos | safetensors (MLX), con `embed_tokens.safetensors` separado para el embedding en bf16 |
| Libreria / runtime | mlx (Apple Silicon); runner pjit-mlx |
| Pipeline | text-to-image (difusion, espacio de pixeles) |
| Tamano del repo | 11,9 GB |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer puro que predice en espacio de pixeles, sin VAE ni codificador latente. Se acompaña de un Qwen3.5-4B utilizado como codificador de capsiones, del que solo se conservan los bloques 0-27 porque el DiT no lee el resto; el embedding de tokens se guarda en un safetensors aparte que se lee fila a fila mediante memory map. Segun la model card, el entrenamiento se hizo con capsiones densas de 50 a 80 palabras. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion de esta version es la fidelidad de la conversion. En fp32, el DiT y el codificador de texto en MLX coinciden con la referencia de PyTorch con un error relativo de aproximadamente 3e-6; una pasada completa de 50 pasos en fp32 iguala al sampler de referencia en el 99,5 % de los pixeles, con el 0,5 % restante dentro de 1/255. En bf16 el error esta dentro del propio ruido de redondeo bf16 de la referencia. La capa bf16 reproduce las imagenes de la galeria de Linum a partir de prompt y semilla publicados (15 probados, todos la misma imagen, PSNR mediana de 35 dB frente a los originales AVIF), lo que implica reproducir exactamente el sorteo de ruido del H100 SXM. El tier de 8 bits desvia algo mas la primera prediccion: la mayoria de semillas siguen dando la imagen de galeria, pero prompts sensibles pueden divergir.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en espacio de pixeles, con resoluciones y relaciones de aspecto configurables desde el runner (por ejemplo `--aspect 4:3`).
- Generacion determinista por semilla, con paridad frente a las imagenes de referencia de Linum en el tier bf16.
- Ejecucion nativa en Apple Silicon mediante MLX, con modo `--low-memory` que evalua el DiT bloque a bloque y limita la cache de buffers de MLX sin cambiar los pixeles resultantes.
- Control de pasos de difusion (50 pasos en las cifras publicadas).
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni thinking mode: el modelo es exclusivamente generativo de imagen.
- Capacidades multilingues de prompt: no disponibles (la model card no documenta idiomas; el codificador de texto es Qwen3.5, pero no se especifica cobertura).

## Casos de uso

- Prototipado de arte conceptual en local: un desarrollador que trabaje en un Mac puede generar imagenes a 1152x864 en aproximadamente 72 s por imagen con memoria unificada, sin depender de API externas ni de GPUs en la nube.
- Reproduccion de resultados de investigacion: como el tier bf16 reproduce la galeria de Linum con su prompt y semilla, sirve para replicar figuras comparativas y experimentos publicados con un hardware asequible.
- Evaluacion de fallos del modelo en pipelines de benchmarking: la ausencia de renderizado de texto y los problemas con figuras de cuerpo entero y multitudes permiten diseñar pruebas de estres concretas para evaluar tecnicas de postprocesado o de nuevo modelo.
- Generacion de imagenes para pipelines de datos sinteticos: con generacion por semilla y salida determinista, se pueden producir conjuntos de imagenes reproducibles para entrenar o validar clasificadores, siempre que las limitaciones sobre texto y multitudes no afecten a la tarea.
- Estudio de la difusion en espacio de pixeles: al no haber VAE, la salida es directamente la imagen final, lo que simplifica el analisis de la dinamica de difusion y de la prediccion paso a paso.
- Demos integradas en aplicaciones de escritorio para macOS: el runner pjit-mlx se instala con `pip` y expone flags de tier, semillas y aspecto, lo que permite integrarlo en herramientas de escritorio local y en scripts de generacion por lotes.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (FID, CLIP score, MMLU o similares). Los unicos datos cuantitativos disponibles son de exactitud frente a la referencia y de rendimiento en Apple Silicon:

| Metrica | bf16 MLX (M4 Pro) | PyTorch MPS (M4 Pro) |
|---|---|---|
| Tiempo total, 1152x864, 50 pasos | 72 s | 139 s |
| Memoria pico del proceso | 6,7 GB (5,6 GB con `--low-memory`) | 14,9 GB |
| Descarga | 11,9 GB | 18,0 GB |

| Metrica de exactitud | Valor |
|---|---|
| Error relativo MLX fp32 frente a PyTorch | ~3e-6 |
| Coincidencia de pixeles, 50 pasos fp32 | 99,5 % exactos, resto a 1/255 |
| Paridad con galeria de Linum (15 prompts/semillas, bf16) | 15/15 misma imagen; PSNR mediana 35 dB |

## Requisitos de hardware

- VRAM/memoria: pico de 6,7 GB de memoria fisica del proceso en un M4 Pro para 1152x864 a 50 pasos; 5,6 GB con `--low-memory`.
- Hardware objetivo: Apple Silicon con memoria unificada, segun la model card, probado en M4 Pro y ejecutado tambien en un Mac mini.
- GPU compatibles: solo Apple Silicon mediante MLX; no es ejecutable directamente en CUDA con este repo.
- Cabe en hardware de consumo: si, en Macs con al menos 8 GB de memoria unificada segun las cifras de 5,6-6,7 GB por proceso (margen adicional necesario para el sistema operativo).
- Opciones de despliegue: runner `pjit-mlx` (`pip install git+https://github.com/felix-ab/pjit-mlx`), descarga automatica del tier con `--tier bf16` o uso de copia local con `--dit` y `--text-encoder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato MLX.
- Latencia y throughput: 72 s por imagen 1152x864 a 50 pasos en M4 Pro; no se publica throughput para lote ni para otras resoluciones.

## Comparativa con modelos similares

No se han incluido en la informacion proporcionada resultados comparativos con otros modelos de difusion. Los unicos puntos de comparacion disponibles son la propia referencia de Linum y la ejecucion con PyTorch sobre MPS del mismo modelo:

| Aspecto | P-JiT-21K-MLX-bf16 | P-JiT 21K PyTorch (MPS) | Linum P-JiT 21K en H100 |
|---|---|---|---|
| Parametros del DiT | 2,18B | 2,18B | 2,18B |
| Extension | MLX safetensors | PyTorch | referencia original |
| Tiempo, 1152x864, 50 pasos | 72 s (M4 Pro) | 139 s (M4 Pro) | no disponible |
| Memoria pico | 6,7 GB (5,6 GB low-memory) | 14,9 GB | no disponible |
| Paridad de salida | Reproduce la galeria | referencia equivalente | original |

## Limitaciones y advertencias

- Sesgos: no disponibles en la informacion publicada; las sesgos de los datos de entrenamiento no estan documentados.
- Riesgo de alucinacion y errores estructurales: la model card indica que el modelo no puede renderizar texto, tiene dificultades con figuras de cuerpo entero y con multitudes.
- Dependencia del prompt: se entreno con capsiones densas de 50-80 palabras; prompts muy cortos o atipicos pueden degradar la calidad.
- Idiomas: no se documenta cobertura; el codificador Qwen3.5-4B esta recortado a 28 bloques, lo que puede afectar a representaciones linguisticas si se usan idiomas poco representados.
- Licencia: Apache-2.0 para los pesos P-JiT (c) Linum Inc., para Qwen3.5-4B (c) Alibaba Cloud y para la conversion y el runner. Es permisiva, pero conviene conservar avisos de copyright por componente.
- Divisibilidad de semillas: en el tier de 8 bits prompts sensibles pueden divergir respecto a la imagen de referencia; para paridad exacta conviene usar bf16.
- Carga de memoria: el pico depende de la resolucion y del numero de pasos; `--low-memory` reduce la memoria a coste de evaluar el DiT bloque a bloque.
- Portabilidad: este repo no sirve para CUDA; para GPUs NVIDIA habria que acudir al modelo base en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/P-JiT-21K-MLX-bf16
- Modelo base: https://huggingface.co/Linum-AI/pjit-21k
- Runner pjit-mlx: https://github.com/felix-ab/pjit-mlx
- Notas de campo de Linum: https://www.linum.ai/field-notes/pjit-21k
- Documentacion de exactitud del runner: https://github.com/felix-ab/pjit-mlx#exactness
