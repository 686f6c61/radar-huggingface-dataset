# Xylolabs/mobius-1-MLX-4bit

## Resumen
mobius-1-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal MOBIUS-1, publicada por Xylolabs a partir del checkpoint vllm-sr/mobius-1. No es un modelo generativo al uso: esta disenado para responder preguntas de opcion multiple, si/no y de puntuacion sobre texto, imagenes, PDFs y video, es decir, tareas de clasificacion zero-shot y evaluacion de respuestas.

El repositorio pesa 25,7 GB y combina pesos cuantizados a 4 bits para el nucleo del modelo con la torre de vision en BF16 y el readout junto con las seis extensiones en sus pesos FP32 originales. La cuantizacion emplea GPTQ y se distribuye en safetensors, con soporte propio de ejecucion mediante el paquete `mobius_mlx`, ya que ni mlx-lm ni mlx-vlm reconocen esta arquitectura (`muse_glimmer`).

Su relevancia es practica: demuestra que la cuantizacion a 4 bits mantiene una fidelidad muy alta respecto al modelo BF16 (99,59 % de acuerdo en 5.602 preguntas), lo que permite ejecutar un modelo multimodal de evaluacion en GPUs de 24 GB o menos con latencia media inferior a 2 segundos para peticiones de 4.080 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag de HF indica `muse_glimmer`; transformer multimodal con extensiones, no confirmado) |
| Parametros totales | no disponible (HF advierte de que el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con GPTQ via MLX; vision en BF16; readout y seis extensiones en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 25,7 GB |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna, el numero de parametros, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la estructura del proceso de cuantizacion: el modelo original se redondea a 4 bits mediante GPTQ y se distribuye para el framework MLX. La torre de vision permanece en BF16, y el modulo de readout y las seis extensiones conservan sus pesos FP32 originales, una decision que protege las partes mas sensibles a la precision numerica.

El modelo base es vllm-sr/mobius-1 y esta build corresponde al mismo redondeo que la variante Xylolabs/mobius-1-INT4 para Transformers. La cuantizacion no requiere librerias genericas de MLX: el repositorio incluye su propio runner (`mobius_mlx`) con soporte de PDFs (pypdfium2) y video (opencv-python-headless).

## Capacidades
- Clasificacion zero-shot y preguntas de opcion multiple sobre entradas multimodales.
- Preguntas de si/no y de puntuacion (score) sobre texto, imagenes, PDFs y video.
- Entrada multimodal: imagenes, documentos PDF y archivos de video.
- Readout con probabilidades de respuesta comparables frente al modelo BF16 (KL media documentada).
- Evaluacion y comparacion de respuestas, util para tareas de assessment automatizado.
- Ejecucion local en Mac (MLX) y via MLX CUDA en NVIDIA.
- Soporte de tool calling, agentes, razonamiento multi-paso y modo thinking: no disponible / no documentado.

## Casos de uso
- Evaluacion automatica de respuestas de examenes o formularios: el modelo responde preguntas de opcion multiple o de puntuacion sobre un PDF o imagen, y su readout probabilistico permite calibrar la confianza de cada respuesta.
- Revision de documentos escaneados: dado un PDF, se formula una pregunta de si/no o de eleccion sobre una clausula concreta y el modelo devuelve la respuesta junto con una puntuacion, util para triaje documental.
- Moderacion y clasificacion de imagenes: etiquetado zero-shot de imagenes en categorias personalizadas sin necesitar fine-tuning, gracias a que la torre de vision se conserva en BF16.
- Analisis de video para QA: responder preguntas de si/no o multiple choice sobre clips de video, adecuado para verificacion de contenido o control de calidad en medios.
- Verificacion de consistencia en pipelines RAG: comprobar si una respuesta generada es coherente con las fuentes recuperadas, usando el modelo como juez binario por pregunta.
- Ejecucion local en estaciones de trabajo Mac: con 25,7 GB de pesos y el runner MLX, se pueden correr tareas de evaluacion sobre entradas multimodales sin salir del equipo.
- Prototipado rapido como juez en benchmarks: reemplazar un modelo grande de judg que quema VRAM por esta build cuantizada manteniendo 99,59 % de acuerdo con BF16.

## Benchmarks y rendimiento
Datos publicados por el autor sobre 5.602 preguntas de 1.897 peticiones. "Acuerdo" es la proporcion de preguntas con la misma respuesta que BF16; "KL" compara las probabilidades de respuesta con BF16; "correctas" se mide sobre las 1.104 preguntas con respuesta conocida.

| Build | Peso | Acuerdo con BF16 | KL media | Correctas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 25,7 GB | 99,59 % | 0,00078 | 94,84 % |
| Xylolabs INT4 (Transformers) | 24,1 GB | 99,61 % | 0,00083 | 94,66 % |

Latencia y consumo medidos por el autor en NVIDIA H200 con MLX CUDA 0.33.0: una peticion de 4.080 tokens tarda 1,79 s en la mediana de cinco ejecuciones en caliente, con un pico de 24,5 GB de MLX. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- VRAM pico documentada: 24,5 GB en NVIDIA H200 con MLX CUDA 0.33.0 para una peticion de 4.080 tokens. El tamaño de pesos es de 25,7 GB, pero parte queda en memoria unificada/host; la cifra real dependera del backend.
- GPU recomendadas: por el pico medido, encaja justo en RTX 4090 (24 GB) como caso limite, y con holgura en A100 40 GB, H100 y H200. En Apple Silicon requiere al menos 32 GB de memoria unificada, preferiblemente 48-64 GB para evitar swap.
- Consumer GPU: posible en RTX 4090 24 GB solo si el pico de 24,5 GB se mantiene y no se cargan mas tokens de los medidos; en GPUs de 16 GB o menos no cabe.
- Opciones de despliegue: `mobius_mlx` (runner propio, requisito obligatorio porque mlx-lm y mlx-vlm no soportan el modelo). Requiere Python >= 3.13, mlx >= 0.33, safetensors >= 0.8, tokenizers, numpy, Pillow, Jinja2 >= 3.1 y huggingface_hub. Para PDFs, pypdfium2 == 5.16.0; para video, opencv-python-headless. vLLM, llama.cpp, Ollama o TGI no soportan directamente estos pesos MLX; para esos backends existe la build INT4 publicada.
- Latencia y throughput: 1,79 s por peticion de 4.080 tokens (mediana, H200). No se documentan throughput agregado ni latencias en otros equipos.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Libreria | Acuerdo con BF16 | Licencia |
|---|---|---:|---|---:|---|
| Xylolabs/mobius-1-MLX-4bit | MLX 4-bit | 25,7 GB | mlx (runner propio) | 99,59 % | Apache-2.0 |
| Xylolabs/mobius-1-INT4 | GPTQ INT4 | 24,1 GB | Transformers | 99,61 % | Apache-2.0 |
| vllm-sr/mobius-1 | BF16 | no disponible | no disponible | referencia | Apache-2.0 |

No se han identificado en la informacion disponible otros modelos comparables de clasificacion zero-shot multimodal con cuantizacion MLX publicada.

## Limitaciones y advertencias
- El recuento de parametros no esta verificado en Hugging Face; no se debe inferir el tamano del modelo a partir de los metadatos ni de la etiqueta de parametros.
- La arquitectura, el contexto maximo y el entrenamiento (datos, RLHF/DPO) no estan documentados, lo que impide evaluar riesgos de sesgo o alucinacion con datos concretos.
- El modelo esta orientado a preguntas cerradas (opcion multiple, si/no, puntuacion); no se documenta como generador de texto abierto y probablemente no sea adecuado para tareas generativas largas.
- No se documentan idiomas soportados; el soporte multilingue no puede asumirse.
- Requiere un runner propio (`mobius_mlx`), lo que limita su integracion en stacks estandar y anade mantenimiento a cargo del usuario.
- El pico de memoria de 24,5 GB esta cerca del limite de una GPU consumer de 24 GB; sin margen para contextos mas largos que el medido.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar NOTICE y los avisos de licencia del modelo original; el readout y las extensiones en FP32 pueden implicar pesos heredados del modelo base con sus propios terminos.
- El repositorio no tiene descargas ni likes registrados; el soporte de la libreria MLX para esta arquitectura es reciente y puede tener incompatibilidades futuras.
- La cuantizacion a 4 bits no debe asumirse como exacta: el acuerdo con BF16 es del 99,59 %, lo que implica un 0,41 % de respuestas distintas, relevante en aplicaciones criticas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit
- Modelo base vllm-sr/mobius-1: https://huggingface.co/vllm-sr/mobius-1
- Variante INT4 para Transformers: https://huggingface.co/Xylolabs/mobius-1-INT4
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/BENCHMARKS.md
- Precision por tamano (CSV): https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/accuracy-by-size.csv
- Grafica de KL por tamano: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo con BF16: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/LICENSE
- Avisos: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/NOTICE
