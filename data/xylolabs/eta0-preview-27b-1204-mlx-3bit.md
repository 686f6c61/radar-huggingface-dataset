# Xylolabs/ETA0-preview-27B-1204-MLX-3bit

## Resumen

ETA0-preview-27B-1204-MLX-3bit es una cuantizacion de 3 bits en formato MLX de los pesos del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado afinado de Qwen3.8-27B que, tras el checkpoint step6000 de ETA0-preview-27B, fue entrenado durante 1.575 pasos adicionales con datos de llamadas a herramientas en XML. El repositorio de cuantizacion ocupa 14,6 GB y conserva todas las 333 decenas de 27 capas de `qwen3_5_vision` en BF16 sin perdida.

El objetivo de esta variante es reducir el peso en memoria del modelo de 27B a algo por debajo de 4,5 bits por peso, manteniendo una fidelidad razonable respecto al BF16 de referencia. Segun la model card, la cuantizacion 3-bit obtiene una KL de 0,061 en WikiText-2, un top-1 del 89,34 % y una KL de 0,4097 en el conjunto de chat, con un 85,56 % de top-1. La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, con una ventana de contexto declarada de 262.144 tokens, y el pipeline es image-text-to-text.

La relevancia practica de esta publicacion es que permite ejecutar un modelo multimodal de 27B en entornos con memoria limitada, mediante MLX o la compilacion CUDA de MLX, sin renunciar por completo a las capacidades de vision ni al modo de pensamiento (`think`). No obstante, se trata de un checkpoint de vista previa derivado de un modelo base en continua evolucion, por lo que los resultados de evaluacion deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27B en el modelo base (el recuento no esta verificado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado; el comportamiento real depende del runtime y la memoria) |
| Tipos de cuantizacion | MLX 3-bit (OBS/GPTQ); pesos de vision en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 14,6 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base utiliza la configuracion `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un decodificador de lenguaje con una torre de vision. La model card cifra en 333 tensores de 27 capas `qwen3_5_vision` los que se mantienen en BF16 durante la cuantizacion, una decision que preserva la fidelidad de la parte visual a costa de un mayor tamano relativo de esa porcion. El checkpoint exportado incluye 18 shards safetensors junto con configuracion, tokenizer, processor y plantilla de chat, y declara Transformers 5.12.1.

El entrenamiento parte del checkpoint step6000 de ETA0-preview-27B y anade 1.575 pasos con datos de llamadas a herramientas en XML; el checkpoint publicado es `hf-step-0001575`. No se detallan en la informacion disponible el numero de tokens empleados, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La cuantizacion 3-bit se realizo con OBS/GPTQ sobre los pesos MLX y se comparo contra la referencia BF16 mediante KL y agreement top-1. Ademas, el modelo "piensa" antes de responder, lo que obliga a usar `--max-tokens` en `mlx-lm` para evitar que la generacion se corte a los 100 tokens.

## Capacidades

- Generacion de texto conversacional y multilingue (idiomas concretos no disponibles).
- Razonamiento de multiples pasos con modo de pensamiento (etiquetas think).
- Llamadas a herramientas y funciones, entrenado especificamente con datos XML; la model card indica "XML tool-call OK".
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Integracion como agente en flujos de codificacion y automatizacion.
- Soporte de contexto largo declarado de hasta 262.144 tokens.
- Capacidad de seguir una plantilla de chat y un processor concretos para formatear peticiones.

## Casos de uso

- Atencion al cliente automatizada: las conversaciones multi-turno se benefician de la ventana declarada de 262.144 tokens, lo que permite mantener historial extenso sin resumir, aunque el rendimiento real dependera del runtime y de la memoria disponible.
- Automatizacion con herramientas: el entrenamiento especifico con llamadas XML facilita integrar el modelo en agentes que invocan APIs o ejecutan funciones, con encadenamiento de pasos.
- Asistentes de correo y documentacion: la combinacion de vision y texto permite procesar capturas, PDFs escaneados o imagenes con instrucciones textuales.
- Analisis de imagenes en entornos con memoria limitada: al mantener los tensores de vision en BF16, es una opcion razonable para tareas visuales de calidad media en equipos de consumo o una sola GPU.
- Automatizacion de codigo y agentes de desarrollo: el modelo piensa antes de responder, lo que ayuda en tareas de depuracion o generacion de scripts, aunque conviene limitar la longitud de la salida con `--max-tokens`.
- Experimentacion en local con MLX: el formato 3-bit y la integracion con `mlx-lm` permiten prototipar en equipos Apple y en la compilacion CUDA de MLX sin mover 30 GB de pesos.
- Evaluacion de cuantizaciones: es un caso de estudio para investigadores que comparan KL y top-1 frente a BF16 en modelos multimodales.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion respecto a BF16, no benchmarks academicos tipo MMLU o HumanEval:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit (este modelo) | 14,573 GB | 0,0610 | 89,34 % | 0,4097 | 85,56 % | 0,0932 | 88,63 % | 32/33, 7/7 |
| MLX 4-bit | 17,382 GB | 0,0161 | 94,54 % | 0,2163 | 91,34 % | 0,0274 | 93,90 % | 32/33, 7/7 |
| MLX 6-bit | 23,419 GB | 0,0018 | 97,98 % | 0,0574 | 96,24 % | 0,0025 | 98,19 % | 33/33, 6/7 |
| MLX 8-bit | 29,704 GB | 0,0005 | 98,47 % | 0,0333 | 97,48 % | 0,0005 | 98,68 % | 33/33, 6/7 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 14,6 GB; en MLX 3-bit se requiere aproximadamente esa cifra mas overhead del runtime, la cache KV y los estados intermedios del modo de pensamiento.
- GPU recomendadas: la model card indica que el comando de ejemplo se ejecuto en una NVIDIA H200 con la compilacion CUDA 0.33.0 de MLX; no se han probado ejecuciones en Mac.
- Cabe en GPU de consumo: con 14,6 GB de pesos, requiere al menos 16 GB de VRAM y margen para KV cache; placas de 24 GB o mas son mas holgadas.
- Opciones de despliegue: `mlx-lm==0.32.2` (MLX nativo y compilacion CUDA), con la guia de Model Zoo de Xylolabs. No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento y latencia: no disponibles en la informacion proporcionada.
- Nota: el modelo piensa antes de responder, por lo que sin `--max-tokens` en `mlx-lm` la salida se corta a los 100 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-3bit | 27B (base) | 262.144 tokens | MLX 3-bit, 14,6 GB | Apache-2.0 | Hugging Face, 227 descargas, 0 likes |
| OpenMOSS-Team/ETA0-preview-27B-1204 | 27B (base) | 262.144 tokens | BF16, 18 shards | Apache-2.0 | Hugging Face |
| Xylolabs MLX 4-bit / 6-bit / 8-bit | 27B (base) | 262.144 tokens | 17,4 / 23,4 / 29,7 GB | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de modelos alternativos de la misma categoria con los que comparar rendimiento, salvo las variantes de cuantizacion del propio autor.

## Limitaciones y advertencias

- Es un checkpoint de continuacion de entrenamiento: los resultados de evaluacion del step6000 original no deben atribuirse a este modelo sin una evaluacion propia.
- El recuento de parametros no esta verificado en la informacion proporcionada; 27B proviene del nombre e identificador del modelo base.
- La cuantizacion 3-bit degrada de forma notable la KL en conversacion (0,4097 frente a 0,0574 del 6-bit); puede ser insuficiente para tareas que exijan alta fidelidad.
- La model card indica que la cuantizacion 3-bit "no alcanza 4,5 bits por peso" y que esta pensada para entornos con memoria limitada.
- Riesgo de alucinacion: no se han publicado metricas de alucinacion ni sesgos; al ser un 27B cuantizado, el riesgo es mayor que en el BF16.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- El comportamiento real con contextos largos (hasta 262.144 tokens) no se ha evaluado y depende del runtime y la memoria.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es un derivado modificado de Qwen3.8-27B y la model card no aclara condiciones especificas adicionales.
- Solo documentado en MLX; la integracion con vLLM, llama.cpp u otros runtimes no esta probada.
- No se ha probado en macOS segun la propia model card; el ejemplo se ejecuto en una NVIDIA H200 con MLX CUDA.
- El modo de pensamiento consume tokens antes de responder y puede agotar el limite sin producir respuesta final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- ETA0-preview-27B (step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
