# Xylolabs/ETA0-preview-27B-1204-MLX-8bit

## Resumen

ETA0-preview-27B-1204-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs el 9 de diciembre de 2026. El modelo original es un derivado entrenado sobre Qwen3.8-27B que continua el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B con 1.575 pasos adicionales de datos de tool calling en XML. La cuantizacion preserva las 333 tensores de la torre de vision `qwen3_5_vision` en BF16 sin perdida.

El paquete resulta relevante porque permite ejecutar un modelo de 27.000 millones de parametros con vision y 262.144 tokens de contexto sobre Apple Silicon mediante `mlx-lm`, con una degradacion medida frente a la referencia BF16 de apenas 0,000521 de KL en WikiText-2 y un 98,47 % de coincidencia top-1. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en flujos locales de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision `qwen3_5_vision` (configuracion `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits MLX con GPTQ/OBS; la familia Xylolabs ofrece tambien 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 29,7 GB de repositorio |
| Torre de vision | 333 tensores de 27 capas en BF16 sin cuantizar |
| Libreria | mlx-lm 0.32.2 o superior |
| Version de Transformers de referencia | 5.12.1 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal capaz de procesar imagen y texto (pipeline `image-text-to-text`). Incluye una torre de vision `qwen3_5_vision` de 27 capas y 333 tensores que en esta cuantizacion se mantiene en BF16 para evitar perdida de precision en la parte visual. El checkpoint original se distribuye en 18 shards safetensors con tokenizador, procesador y plantilla de chat.

El entrenamiento parte de Qwen3.8-27B, pasa por ETA0-preview-27B en su checkpoint step6000 y se prolonga 1.575 pasos adicionales con datos de tool calling en XML, dando lugar al checkpoint `hf-step-0001575`. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs emplea un metodo OBS/GPTQ sobre pesos MLX en 8 bits.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen combinada con texto (entrada imagen-texto).
- Tool calling y function calling con formato XML, reforzado en los 1.575 pasos de entrenamiento adicionales.
- Razonamiento multi-paso dentro de la ventana de contexto de 262.144 tokens.
- Uso de plantilla de chat y procesador propios para formatear peticiones.
- Capacidades multilingues: no disponible.
- Modo de pensamiento o audio: no disponible.

## Casos de uso

- Agentes locales con tool calling: el ajuste especifico en formato XML permite integrar el modelo en agentes que invocan funciones de forma estructurada, desplegables en Mac con `mlx-lm`.
- Analisis de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, graficos o PDFs renderizados y responder preguntas sobre ellos.
- Asistentes conversacionales de contexto largo: los 262.144 tokens de ventana permiten mantener historiales extensos o procesar repositorios y libros completos sin truncar.
- Revision de codigo y soporte tecnico en local: la combinacion de contexto amplio y tool calling sirve para consultar herramientas de build y devolver correcciones en un bucle de agente.
- Prototipado en estaciones Apple Silicon: con 29,7 GB de pesos en 8 bits es viable en equipos con memoria unificada alta, sin GPU dedicada.
- Pipelines de investigacion sobre multimodalidad: la distribucion 3/4/6/8 bits de Xylolabs permite hacer estudios de degradacion de precision con metricas KL y top-1 ya publicadas.

## Benchmarks y rendimiento

Datos de la model card medidos frente a la referencia BF16:

| Metrica | Xylolabs MLX 8-bit | MLX 6-bit | MLX 4-bit | MLX 3-bit |
|---|---:|---:|---:|---:|
| Tamano | 29,704 GB | 23,419 GB | 17,382 GB | 14,573 GB |
| WikiText-2 KL | 0,000521 | 0,001779 | 0,016096 | 0,060999 |
| WikiText-2 top-1 | 98,47 % | 97,98 % | 94,54 % | 89,34 % |
| Chat KL | 0,033274 | 0,057379 | 0,216285 | 0,409673 |
| Chat top-1 | 97,48 % | 96,24 % | 91,34 % | 85,56 % |
| Held-out KL | 0,000532 | 0,002524 | 0,027406 | 0,093208 |
| Held-out top-1 | 98,68 % | 98,19 % | 93,90 % | 88,63 % |
| Answer check | 33/33, 6/7 | 33/33, 6/7 | 32/33, 7/7 | 32/33, 7/7 |

La model card indica que el formato de tool call XML funciona correctamente en la version de 8 bits. No se publican resultados de benchmarks academicos como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 29,7 GB de pesos en 8 bits; hay que sumar la cache KV para ventanas largas, que crece con el contexto hasta 262.144 tokens.
- Hardware objetivo: Apple Silicon; la libreria `mlx-lm` no esta pensada para GPUs NVIDIA.
- Equipos compatibles: Mac con memoria unificada de 64 GB o superior para uso comodo; 36-48 GB es insuficiente con contextos largos.
- Alternativas de menor huella: las cuantizaciones de 4 bits (17,382 GB) y 3 bits (14,573 GB) de Xylolabs reducen los requisitos de memoria.
- Despliegue: `mlx-lm` 0.32.2 o superior; vLLM, llama.cpp, Ollama y TGI no estan documentados para este formato MLX.
- Latencia y throughput: no disponibles; solo se publican metricas de fidelidad frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs ETA0-preview-27B-1204-MLX-8bit | 27B | 262.144 | MLX 8-bit | Apache 2.0 | KL 0,000521 frente a BF16 |
| Xylolabs ETA0-preview-27B-1204-MLX-4bit | 27B | 262.144 | MLX 4-bit | Apache 2.0 | 17,382 GB; KL 0,016096 |
| Xylolabs ETA0-preview-27B-1204-MLX-3bit | 27B | 262.144 | MLX 3-bit | Apache 2.0 | 14,573 GB; KL 0,060999 |
| OpenMOSS-Team/ETA0-preview-27B-1204 | 27B | 262.144 | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Qwen3.8-27B | 27B | no disponible | safetensors | Apache 2.0 | Ancestro del que deriva ETA0 |

No se dispone de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de entrenamiento continuado: los resultados del step6000 original no deben atribuirse a esta version sin una evaluacion propia.
- El limite configurado de 262.144 tokens no equivale a un comportamiento validado en todas las longitudes; la capacidad real depende de la memoria y de los ajustes de despliegue.
- El recuento de 27B parametros no esta verificado; no debe inferirse ni el tamano de los pesos ni la VRAM a partir del identificador.
- La cuantizacion en 8 bits introduce una divergencia pequena pero medible frente a BF16 (KL 0,033274 en tareas de chat).
- Solo funciona en Apple Silicon con `mlx-lm` 0.32.2 o superior; no hay soporte documentado en otros entornos.
- Riesgo de alucinacion y sesgos: no se documenta en la informacion disponible.
- Idiomas soportados: no se documenta; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- Uso comercial permitido bajo Apache 2.0, conservando los avisos de licencia y atribucion al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B (step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica de KL media: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/accuracy-top1-dark.png
