# Xylolabs/Mistral-7B-v0.3-NVFP4

## Resumen

Mistral-7B-v0.3-NVFP4 es una version cuantizada en formato NVFP4 (4 bits de punto flotante) del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs. El modelo conserva la arquitectura transformer densa de 7.240 millones de parametros del original y su ventana de contexto de 32.768 tokens, pero reduce el peso de los pesos a aproximadamente 4,46 GB mediante cuantizacion NVFP4 con la herramienta ModelOpt de NVIDIA. Se distribuye como un checkpoint de transformers en safetensors, listo para servirse con vLLM usando el backend `modelopt_fp4`.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo coste de memoria para Mistral-7B-v0.3 en GPUs NVIDIA recientes con soporte de FP4 (arquitecturas Hopper y posteriores), manteniendo una fidelidad alta respecto al modelo BF16 de referencia segun las metricas de divergencia KL publicadas por el autor. El modelo es de tipo base, no instruct, por lo que no incorpora plantilla de chat ni mecanismos de moderacion.

La ficha se centra en los datos disponibles en la model card y en la informacion del repositorio; los aspectos no documentados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-v0.3), cuantizado en NVFP4 |
| Parametros totales | 7.240 millones (heredados del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun Mistral-7B-v0.3) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); etiquetado como 8-bit y modelopt en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral-7B-v0.3, es un transformer decoder-only denso de Mistral AI con 7.240 millones de parametros y vocabulario extendido a 32.768 tokens respecto a v0.2. Esta version NVFP4 no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato NVFP4 (punto flotante de 4 bits) mediante ModelOpt de NVIDIA, con variantes W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). El checkpoint ocupa 4,46 GB, aproximadamente la mitad que el modelo en BF16.

El autor reporta metricas de fidelidad frente a Mistral-7B-v0.3 en BF16 medidas en una unica GPU NVIDIA H200 sobre 80 fragmentos de WikiText-2, 39 fragmentos sinteticos de chat y 40 fragmentos de prosa reservados, a 512 tokens. Para la variante W4A16, la divergencia KL media es 0,01435 con una tasa de acuerdo Top-1 del 94,13%; para W4A4, la KL media sube a 0,04023 y el Top-1 baja al 90,55%. No se documentan datos de entrenamiento adicionales, RLHF, DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en modo base (no instruct).
- Razonamiento, codigo y matematicas basicas heredadas del modelo base Mistral-7B-v0.3.
- Ventana de contexto de 32.768 tokens.
- No dispone de plantilla de chat ni modo instruct; requiere fine-tuning o formateo manual para tareas conversacionales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso

- Generacion de texto en produccion con memoria reducida: el checkpoint de 4,46 GB permite desplegar Mistral-7B-v0.3 en GPUs con 8-16 GB de VRAM usando vLLM con `--quantization modelopt_fp4`, manteniendo una fidelidad KL media de 0,014 (W4A16) frente al BF16.
- Fine-tuning ligero sobre el modelo base: al ser un modelo base Apache-2.0, se puede partir de el para adaptar tareas especificas (clasificacion, extraccion, resumen) con LoRA o QLoRA, aprovechando el menor coste de memoria del checkpoint cuantizado.
- Servicio de completado de codigo en entornos con GPU consumer: con 32.768 tokens de contexto, el modelo puede recibir archivos completos como prefijo y generar continuaciones en IDE o pipelines internos.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o articulos que no caben en modelos de 4K-8K.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de NVFP4 frente a BF16 en tareas propias, usando las metricas KL y Top-1 publicadas como linea base.
- Despliegue en entornos de investigacion con presupuesto de VRAM limitado: sirve para prototipar aplicaciones de NLP sobre GPUs Hopper o superiores sin necesidad de un modelo completo en BF16.
- Generacion de datos sinteticos a escala: el bajo coste por token en memoria permite generar grandes volumenes de texto para aumentar datasets de entrenamiento de modelos menores.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor (referencia: Mistral-7B-v0.3 en BF16, medida en una NVIDIA H200, 512 tokens por fragmento):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,46 GB | 0,01483 | 0,01254 | 0,01570 | 0,01435 | 94,13% | 1/7 |
| Xylolabs NVFP4 (W4A4) | 4,46 GB | 0,03837 | 0,03666 | 0,04567 | 0,04023 | 90,55% | 3/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para los pesos en NVFP4, mas overhead de KV cache y activaciones; en la practica, entre 6 y 10 GB segun longitud de contexto y batch.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones del autor), H100, y en general GPUs con soporte de FP4 (Hopper o posteriores). No se garantiza funcionamiento en GPUs sin soporte NVFP4.
- GPU consumer: no disponible; las RTX 40/50 no estan documentadas como compatibles con NVFP4 en esta ficha.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado por el autor); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-NVFP4 | 7,24B | 32.768 | NVFP4 (W4A16/W4A4) | Apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 | 7,24B | 32.768 | BF16 | Apache-2.0 | Hugging Face |
| Mistral-7B-v0.2 | 7,24B | 32.768 | BF16 | Apache-2.0 | Hugging Face |

La diferencia principal frente al modelo base es el tamano (4,46 GB frente a ~14,5 GB en BF16) y la fidelidad medida (KL media de 0,014 en W4A16). No se dispone de comparativas con otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no tiene plantilla de chat ni mecanismos de moderacion, y no debe usarse directamente como asistente conversacional sin fine-tuning.
- Riesgo de alucinacion inherente a un modelo de 7B sin RLHF; la cuantizacion anade una ligera degradacion (KL media 0,014 en W4A16 y 0,040 en W4A4).
- La cuantizacion NVFP4 requiere hardware NVIDIA con soporte FP4; no es portable a GPUs sin esa capacidad.
- Idiomas soportados no documentados; el modelo base esta orientado principalmente a ingles.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Modelo base v0.2: https://huggingface.co/mistralai/Mistral-7B-v0.2
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/accuracy-by-size.csv
