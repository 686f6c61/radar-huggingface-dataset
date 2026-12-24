# Xylolabs/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo microsoft/Phi-4-mini-instruct, realizada y publicada por Xylolabs. Está pensada para ejecutarse en Apple Silicon (chips M de Apple) mediante la librería MLX y ml-explore/mlx-lm, reduciendo el espacio necesario para los pesos hasta los 2,55 GB y permitiendo inferencia de un modelo de la familia Phi-4 en equipos con memoria unificada desde 16 GB.

El modelo resuelve el problema de desplegar un modelo de lenguaje conversacional de nivel pequeño-medio en hardware de consumo de Apple sin necesidad de GPU dedicada ni de servicios en la nube. La cuantización utiliza una mezcla de precisión (4, 6 y 8 bits) con cuantización affine de grupo de tamaño 64 y normas, escalas y sesgos en BF16, lo que busca contener la degradación de calidad frente a la referencia en BF16.

Es relevante porque la familia Phi-4-mini está orientada a tareas de razonamiento, código y conversación con una ventana de contexto de hasta 32K tokens (según la tabla de hardware del README), y esta versión cuantizada facilita su uso local en macOS. La publicación incluye además una versión hermana de 8 bits (Xylolabs/Phi-4-mini-instruct-MLX-8bit) con la que se compara en métricas de divergencia KL y acuerdo top-1. El modelo acumula 294 descargas y 1 like en Hugging Face en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | phi3 (transformer, segun tag `phi3`), cuantizada a 4 bits con mezcla 4/6/8 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de hardware del README) |
| Tipos de cuantizacion | MLX 4-bit OBS, mixta 4-bit/6-bit/8-bit, affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-instruct, pertenece a la familia phi3 según la etiqueta del repositorio, es decir, una arquitectura transformer con las convenciones de la familia Phi (atención causal con disposición de pesos Phi-3). Sobre ese modelo se aplica una cuantización post-entrenamiento de 4 bits en formato MLX realizada por Xylolabs, combinando precisiones de 4, 6 y 8 bits en distintas capas y manteniendo las normas, escalas y sesgos en BF16. La cuantización affine usa grupos de tamaño 64 y se etiqueta como "OBS" en el README, en referencia al algoritmo de cuantización de segundo orden.

No hay información disponible en los materiales proporcionados sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF, DPO, etc.) o innovaciones técnicas del modelo base; esos detalles corresponderían a la model card de microsoft/Phi-4-mini-instruct, que no se ha facilitado. El repositorio indica que la cuantización se realizó sobre un commit concreto del modelo base (`cfbefacb`) y que existe una versión paralela de 8 bits para comparación de calidad.

La precisión de la cuantización se mide en el README frente a la referencia en BF16: en WikiText-2, la divergencia KL media es de 0,106258 con un acuerdo top-1 del 83,59 %, y en texto de validación ("held-out prose") la KL es de 0,139254 con un acuerdo top-1 del 81,32 %. La versión de 8 bits obtiene 0,0775788840056476 y 86,05392156862746 % en WikiText-2, y 0,11291085372879531 y 83,13725490196079 % en held-out.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tipo `conversational`).
- Diseñado para el modelo base Phi-4-mini-instruct, orientado a instrucciones; las capacidades concretas de razonamiento, código y matemáticas del base no están documentadas en esta tarjeta y se asumen heredadas del modelo original.
- Ejecución local en Apple Silicon mediante MLX y mlx-lm.
- No se mencionan en la información disponible capacidades de visión, audio, tool calling, uso de agentes, modo thinking ni multilingüismo específico.

## Casos de uso

- Inferencia local en Mac con memoria unificada: en un MacBook Air o Mac mini de 16 GB caben los pesos de 2,55 GB y se puede mantener un contexto de hasta 32K tokens según la tabla del README, lo que permite ejecutar un asistente conversacional sin conexión ni GPU dedicada.
- Prototipado y desarrollo de aplicaciones Apple Silicon: usando `mlx_lm.generate --model Xylolabs/Phi-4-mini-instruct-MLX-4bit --prompt "Hello"` se obtiene una línea base rápida para integrar generación de texto en apps macOS.
- Asistentes personales de privacidad estricta: al ejecutarse íntegramente en el dispositivo, el modelo permite procesar conversaciones sin enviar datos a servicios en la nube.
- Comparativa de precisión en pipelines de cuantización: el repositorio publica KL y acuerdo top-1 frente a BF16 en WikiText-2 y held-out, útiles como referencia para evaluar el impacto de la cuantización de 4 bits en tareas propias.
- Generación de texto de contexto medio en servicios macOS: con 32K tokens de ventana documentados se pueden resumir documentos o mantener conversaciones largas en un portátil.
- Investigación sobre cuantización MLX: la combinación mixta 4/6/8 bits con grupo g=64 y BF16 en normas sirve como punto de partida para reproducir o comparar esquemas de cuantización con el algoritmo OBS referenciado.

## Benchmarks y rendimiento

| Metrica | Xylolabs MLX 4-bit OBS (2,55 GB) | Xylolabs MLX 8-bit (4,08 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,106258 | 0,0775788840056476 |
| WikiText-2 top-1 | 83,59 % | 86,05392156862746 % |
| Held-out KL | 0,139254 | 0,11291085372879531 |
| Held-out top-1 | 81,32 % | 83,13725490196079 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden fidelidad frente a la referencia BF16, no rendimiento en tareas.

## Requisitos de hardware

- Pesos del repo: 2,55 GB en 4-bit (tamaño del repositorio en Hugging Face: 2,6 GB).
- Memoria unificada mínima documentada: 16 GB (MacBook Air / Mac mini), suficiente para 4-bit con 32K de contexto según la tabla del README.
- Hardware compatible documentado: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- No está pensado para GPU NVIDIA: el formato y la librería son MLX (Apple Silicon). Para GPUs CUDA o CPU sería necesario usar el modelo base GGUF/otras conversiones.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`), librería MLX; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Precision | Tamano | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | 4-bit mixto (4/6/8) MLX | 2,55 GB | 32K | MIT | Este modelo; KL 0,1063 en WikiText-2 |
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | 8-bit MLX | 4,08 GB | 32K | MIT | Version hermana; KL 0,0776 en WikiText-2 |
| microsoft/Phi-4-mini-instruct | BF16 | no disponible | no disponible | MIT | Modelo base de referencia, sin cuantizar |
| Otros modelos de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, introduce degradación medible frente a BF16: el acuerdo top-1 baja al 83,59 % en WikiText-2 y al 81,32 % en texto held-out, y la KL media es de 0,106 y 0,139 respectivamente. Para tareas sensibles a la precisión puede ser preferible la versión de 8 bits o el modelo base.
- El modelo base puede alucinar y tiene sesgos propios; no se documentan en esta tarjeta evaluaciones de seguridad, sesgo o robustez.
- Idiomas soportados no disponibles en la información proporcionada; no se garantiza un rendimiento multilingüe específico sin consultar el modelo base.
- La tabla de hardware documenta hasta 32K de contexto; contextos superiores no están respaldados por la documentación disponible.
- Requiere Apple Silicon y MLX; no es directamente ejecutable en CUDA, CPU con llama.cpp u otras runtimes sin reconversión.
- Licencia MIT según el repositorio, heredada del modelo base; conviene verificar en el modelo base cualquier condición adicional de uso.
- El recuento de parámetros del repositorio aparece sin verificar y no se ha usado para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Versión 8 bits: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs Tensix BFP GPTQ (assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
