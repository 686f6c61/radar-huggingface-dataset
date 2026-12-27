# Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen3-VL-4B-Instruct de Qwen (Alibaba). Lo publica el usuario Xylolabs en Hugging Face y esta pensado para su uso con `mlx-lm` en hardware de Apple Silicon. El problema que resuelve es doble: reducir la huella de memoria del modelo original de 4 mil millones de parametros a un repositorio de 4.3 GB (4.274 GB de pesos, segun el autor) manteniendo una fidelidad alta frente a la version BF16, y ofrecer una ruta de despliegue directa en Macs mediante el framework MLX.

La ficha tecnica del autor reporta una coincidencia Top-1 del 98,0 % con el modelo BF16 y una divergencia KL media de 0,0026 evaluada sobre WikiText-2, chat y prosa reservada. El pipeline es `image-text-to-text`, es decir, el modelo procesa imagen y texto como entrada y genera texto como salida, con capacidades conversacionales. La licencia es Apache 2.0 y la cuantizacion es compatible con `mlx_lm.generate`.

El modelo base, Qwen3-VL-4B-Instruct, pertenece a la familia Qwen3-VL de Qwen, orientada a comprension visual y lenguaje. Esta version cuantizada hereda las capacidades instructivas del modelo base y anade la ventaja de poder ejecutarse en un Mac de 16 GB con una ventana de contexto de 32K, segun indica el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (vision-lenguaje) cuantizado en 8 bits para MLX |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 32K en un Mac de 16 GB segun el autor; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | 8-bit MLX (el autor publica tambien variantes de 3, 4 y 6 bits) |
| Idiomas soportados | No disponible en la metadata de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (library_name: mlx) |
| Tamano del repo | 4.3 GB (4.274 GB de pesos segun el autor) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un modelo multimodal de la familia Qwen3-VL que combina un encoder visual con un modelo de lenguaje transformer para tareas de imagen-texto a texto. Sobre esa base, Xylolabs aplica una cuantizacion de 8 bits en el formato de MLX, orientado a ejecucion eficiente en Apple Silicon mediante el framework MLX y la libreria `mlx-lm`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se empleo RLHF o DPO. El autor referencia un metodo de cuantizacion en el repositorio `tensix-bfp-gptq`, pero la model card no detalla la tecnica concreta mas alla de indicar que las variantes de 3 y 4 bits estan por debajo de 4,5 bits por peso (bpw) para ahorrar memoria. La evaluacion de fidelidad de la cuantizacion se realiza mediante divergencia KL y acuerdo Top-1 frente al modelo BF16 en WikiText-2, chat y prosa reservada.

## Capacidades

- Generacion de texto en un pipeline conversacional (etiqueta `conversational`) con entrada de imagen y texto (`image-text-to-text`).
- Comprension de imagenes combinada con lenguaje: el modelo base Qwen3-VL esta disenado para tareas vision-lenguaje.
- Conversacion multi-turno con ventana de contexto de 32K en hardware de 16 GB, segun el autor.
- Capacidades instructivas heredadas del modelo base Qwen3-VL-4B-Instruct.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- No consta soporte explicito de tool calling, modo thinking, audio o agentes en la informacion disponible.

## Casos de uso

- Asistente visual local en Mac: el modelo puede analizar imagenes y responder preguntas sobre ellas directamente en un Mac de 16 GB con 32K de contexto, sin depender de servicios en la nube.
- Prototipado de aplicaciones vision-lenguaje en Apple Silicon: permite iterar sobre pipelines de imagen-texto con `mlx-lm` y un repositorio de 4.3 GB, reduciendo tiempos de descarga y requisitos de memoria frente al BF16.
- Analisis de capturas y documentos en escritorio: el pipeline image-text-to-text permite extraer descripciones o resumenes de imagenes en flujos locales de escritorio.
- Chat conversacional multimodal en entornos con privacidad: al ejecutarse localmente, evita enviar imagenes a APIs externas, adecuado para datos sensibles.
- Evaluacion de cuantizacion en investigacion: las metricas publicadas (KL media 0.0026, Top-1 98,0 %) permiten comparar fidelidad entre variantes de 3, 4, 6 y 8 bits del mismo modelo.
- Despliegue de referencia para agentes de codigo: la model card incluye un prompt de inicio rapido para que un agente de codigo ejecute el modelo en `mlx-lm`, util para integrarlo en flujos de desarrollo automatizados.
- Comparacion de rendimiento de cuantizaciones: util como punto de referencia de 8 bits frente a las variantes 3-bit (2.061 GB, Top-1 87,5 %) y 4-bit (2.318 GB, Top-1 88,6 %) para elegir el equilibrio memoria-fidelidad.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16 (no son benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano (GB) | KL media | KL WikiText-2 | KL chat | KL reservado | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2.061 | 0.0929 | 0.1022 | 0.0957 | 0.0809 | 87.5% |
| Xylolabs MLX 4-bit | 2.318 | 0.0561 | 0.0562 | 0.0548 | 0.0573 | 88.6% |
| Xylolabs MLX 6-bit | 3.437 | 0.0030 | 0.0039 | 0.0025 | 0.0027 | 97.7% |
| Xylolabs MLX 8-bit | 4.274 | 0.0026 | 0.0023 | 0.0017 | 0.0037 | 98.0% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4.274 GB de pesos en 8 bits; el autor indica que caben en un Mac de 16 GB junto con 32K de contexto.
- Hardware recomendado: Apple Silicon (Mac con memoria unificada de 16 GB o superior) por el formato MLX.
- No esta pensado para GPU NVIDIA/AMD; la libreria es `mlx`, especifica de Apple Silicon.
- Despliegue: `mlx-lm` con el comando `mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit --prompt "Hello"`. No consta soporte de vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativas de menor memoria del mismo autor: variantes de 3 bits (2.061 GB), 4 bits (2.318 GB) y 6 bits (3.437 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 4B (base) | 32K en 16 GB segun autor | KL 0.0026, Top-1 98.0% vs BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs MLX 6-bit | 4B (base) | No disponible | KL 0.0030, Top-1 97.7% vs BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs MLX 4-bit | 4B (base) | No disponible | KL 0.0561, Top-1 88.6% vs BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face, safetensors |

No se dispone en la informacion proporcionada de modelos comparables de otros autores con datos verificables para esta categoria.

## Limitaciones y advertencias

- El recuento de parametros (4B) proviene del nombre del modelo base y no ha sido verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- La model card no detalla sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion heredado del modelo base; la cuantizacion de 8 bits introduce una divergencia KL media de 0.0026 frente a BF16, aunque pequena, no es nula.
- Idiomas soportados no disponibles en la metadata; no se puede asumir cobertura multilingue sin verificar el modelo base.
- La cuantizacion es especifica de MLX y Apple Silicon; no es directamente portable a otros runtimes sin reconversion.
- El modelo base y esta cuantizacion se distribuyen bajo Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base Qwen3-VL-4B-Instruct.
- No consta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-8bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
