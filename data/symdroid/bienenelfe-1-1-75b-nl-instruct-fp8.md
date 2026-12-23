# symdroid/Bienenelfe-1.1-75B-NL-Instruct-FP8

## Resumen

Bienenelfe 1.1 75B NL Instruct FP8 (denominado "symokoli V2" por su autor) es un ajuste fino en neerlandes y cuantizado en FP8 del modelo base Aleph Alpha Bienenelfe 1.1, anteriormente conocido como Kolibri 1.1. Lo desarrolla SymDroid, con sede en Amberes (Belgica), y se presenta como una apuesta de "IA soberana europea" orientada al neerlandes de Flandes, con soporte adicional de ingles y aleman.

El modelo parte de un transformer de arquitectura MoE con 75.112.665.344 parametros totales y se distribuye en formato safetensors cuantizado a FP8, con un repositorio de 77,5 GB. La adaptacion se realizo mediante LoRA SFT sobre el checkpoint anterior del autor (symokoli V1), con 36.503.552 parametros entrenables durante una epoca sobre 23.846 ejemplos del dataset GPT-NL/SFT-Dataset.

Su interes ahora es doble: por un lado, es una de las pocas adaptaciones publicas de un modelo soberano europeo de gran tamano con enfoque especifico en neerlandes; por otro, al estar cuantizado en FP8 y empaquetado para vLLM, busca un despliegue eficiente en hardware NVIDIA reciente, incluido el modulo IGX Thor, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | 75.112.665.344 (75,15B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8) |
| Idiomas soportados | nl, en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: modalidad texto, libreria vLLM, ajuste mediante LoRA SFT con 36.503.552 parametros entrenables, 23.846 ejemplos de entrenamiento, 256 de validacion y 1 epoca. El modelo base es Aleph-Alpha/Bienenelfe-1.1.

## Arquitectura y entrenamiento

La arquitectura es un modelo MoE de 75,15B parametros, heredado de Bienenelfe 1.1 (Kolibri 1.1) de Aleph Alpha. No se detallan en la informacion disponible el numero de expertos, los parametros activos por token ni la longitud de contexto nativa. La adaptacion al neerlandes se realiza por ajuste fino supervisado con LoRA sobre el checkpoint previo symokoli V1, es decir, una segunda ronda de especializacion linguistica incremental.

El entrenamiento uso una revision concreta (a45195f8f91e13ea436faf761fea9ec2d3e33340) del dataset GPT-NL/SFT-Dataset, con 23.846 ejemplos: 14.544 de GPT-NL Instruct, 8.000 de Goeievraag y 1.302 de Aya. Se ejecuto durante 10 horas y 2 minutos en una NVIDIA RTX PRO 6000 Blackwell Max-Q, con perdida de entrenamiento de 1,296, perdida de validacion de 1,5874 y perplejidad de validacion de 4,8908. Los datos crudos de entrenamiento no se distribuyen en el repositorio; el dataset subyacente se cita con licencia CC BY 4.0.

## Capacidades

- Generacion de texto conversacional en neerlandes (con enfasis en neerlandes de Flandes), con soporte adicional de ingles y aleman segun los metadatos de idioma.
- Ajuste instruccional (instruct) mediante SFT sobre datasets de instrucciones en neerlandes.
- Despliegue optimizado para inferencia con vLLM, incluido soporte declarado en NVIDIA IGX Thor (SM110).
- Capacidades de razonamiento, codigo y tool calling: no confirmadas en la informacion disponible; no se documentan en la model card.
- Capacidades de vision o audio: no disponibles; el modelo es exclusivamente de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Atencion al cliente en neerlandes con variante flamenca: el modelo esta ajustado con ejemplos de instrucciones en neerlandes, lo que lo hace adecuado para conversaciones multi-turno en organismos publicos y empresas belgas. La longitud de contexto no esta documentada, por lo que habria que validarla antes de usos con historiales largos.
- Generacion de texto administrativo y legal en neerlandes: redaccion de comunicaciones oficiales o resumenes de documentos en neerlandes, aprovechando la especializacion linguistica y la licencia Apache 2.0 para uso interno sin restricciones.
- Asistentes de codigo para desarrolladores neerlandófonos: aunque no se documentan benchmarks de codigo, el modelo puede integrarse en asistentes que interactuen en neerlandes con soporte de ingles para terminos tecnicos; requiere evaluacion previa en tareas de programacion.
- Despliegue en entornos de soberania europea: al tratarse de una adaptacion de un modelo europeo bajo Apache 2.0 y con pesos FP8, encaja en infraestructuras publicas o reguladas que quieran evitar dependencia de modelos propietarios estadounidenses.
- Inferencia en hardware edge o embebido NVIDIA: la cuantizacion FP8 y los datos publicados en IGX Thor (7,77 tokens/s en decodificacion, TTFT medio de 10,71 s en peticion unica) lo hacen apto para prototipos en dispositivos NVIDIA recientes con concurrency baja.
- Traduccion y adaptacion de contenido entre neerlandes, aleman e ingles: los tres idiomas declarados permiten tareas de reformulacion o traduccion asistida, aunque la calidad real no esta medida con benchmarks publicados.
- Investigacion sobre IA soberana europea: el modelo sirve como base para experimentos academicos sobre adaptaciones LoRA de bajo coste (10 horas en una unica GPU RTX PRO 6000) replicables en laboratorios pequenos.

## Benchmarks y rendimiento

Solo se han publicado mediciones de rendimiento de inferencia en NVIDIA IGX Thor (SM110 nativo, sin decodificacion especulativa ni tensor parallelism):

| Metrica | Resultado |
|---|---|
| Velocidad de decodificacion | 7,77 tokens/s |
| Throughput efectivo de salida | 6,70 tokens/s |
| Throughput pico de salida | 9,00 tokens/s |
| TTFT medio | 10,71 s |
| Latencia media por token | 128,69 ms |
| Peticiones exitosas | 3/3 |

Las condiciones del benchmark son 1.024 tokens de entrada nominales, 512 tokens de salida, concurrencia de una peticion, prompts sinteticos y sin alineacion de tokens. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la propia model card indica que los benchmarks estandarizados estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: con 75,15B parametros en FP8 (aproximadamente 1 byte por parametro), los pesos ocupan alrededor de 75 GB; con overhead de KV cache y activaciones, se recomienda al menos 80-96 GB de VRAM para inferencia en una sola GPU, o reparto en varias GPUs.
- GPUs recomendadas: NVIDIA H100 80GB, A100 80GB o configuraciones multi-GPU; la model card cita NVIDIA RTX PRO 6000 Blackwell Max-Q para el entrenamiento y NVIDIA IGX Thor para la inferencia benchmarkeada.
- Consumer GPU: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni RTX 5090 (32 GB) en FP8 sin repartir el modelo o cuantizar adicionalmente a formatos de menor precision. No se documentan cuantizaciones GGUF ni formatos aptos para consumer.
- Opciones de despliegue: vLLM es la libreria oficial declarada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en IGX Thor, 7,77 tokens/s de decodificacion y 128,69 ms de latencia media por token en peticion unica. No hay datos para H100, A100 u otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bienenelfe 1.1 75B NL Instruct FP8 (este modelo) | 75,15B (MoE) | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes al momento de la ficha) | Ajuste LoRA en neerlandes; FP8; vLLM |
| Aleph-Alpha/Bienenelfe-1.1 (modelo base) | mismo orden (75B, MoE) | no disponible | segun su repositorio base | Hugging Face | Base multilingue europea sin el ajuste especifico en neerlandes |
| Modelos MoE abiertos de tamano comparable (p. ej. familia Mixtral/Mistral) | similar | distintos | Apache 2.0 / otros | Hugging Face | No confirmado en la informacion disponible |

La comparativa con alternativas concretas queda limitada: la informacion disponible solo identifica con precision el modelo base Aleph-Alpha/Bienenelfe-1.1; no se proporcionan datos de otros modelos comparables para contrastar rendimiento, contexto o benchmarks.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no tiene soporte nativo de vision.
- Las mejoras en neerlandes son, segun la propia model card, cualitativas; no hay evaluaciones estandarizadas independientes.
- Los benchmarks de calidad estan pendientes: no hay MMLU, HumanEval, GSM8K ni evaluaciones de alucinacion.
- La longitud de contexto no esta documentada, lo que dificulta planificar usos con historiales largos.
- El modelo es un ajuste LoRA de una epoca sobre 23.846 ejemplos; con tan pocos pasos, el riesgo de que el ajuste no generalice bien o de sobreajuste linguistico moderado es real.
- El modelo se distribuye en FP8, lo que puede degradar ligeramente la calidad frente al modelo base en precision completa; no se documenta la perdida de calidad asociada.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia publica de validacion por terceros ni de uso en produccion.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el dataset GPT-NL/SFT-Dataset se cita bajo CC BY 4.0, por lo que conviene revisar las obligaciones de atribucion del dataset al redistribuir.
- La model card no documenta politicas de seguridad, filtros de contenido ni evaluaciones de sesgo; en produccion seria necesario anadir capas de moderacion.
- Los benchmarks de rendimiento son de peticion unica y con prompts sinteticos; no reflejan cargas concurrentes reales.

## Enlaces

- Hugging Face: https://huggingface.co/symdroid/Bienenelfe-1.1-75B-NL-Instruct-FP8
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Dataset GPT-NL/SFT-Dataset: https://huggingface.co/datasets/GPT-NL/SFT-Dataset
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Sitio del autor: https://symdroid.eu
