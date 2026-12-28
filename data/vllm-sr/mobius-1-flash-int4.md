# vllm-sr/mobius-1-flash-INT4

## Resumen

MOBIUS-1 Flash INT4 es una version cuantizada a 4 bits del modelo MOBIUS-1 Flash, un modelo de decision multimodal desarrollado por vllm-sr (organizacion vinculada al proyecto vLLM Semantic Router). A diferencia de un LLM generativo al uso, el modelo recibe un texto, una imagen, un video o un PDF junto con un conjunto de preguntas estructuradas (seleccion multiple, si/no, puntuacion, extraccion de entidades, verificacion, relaciones, cajas delimitadoras o seguimiento) y devuelve una respuesta junto con una medida de confianza.

La relevancia de esta variante esta en el tamano: los pesos ocupan 6,4 GiB, lo que permite cargar el modelo completo (lenguaje y vision) junto con sus seis extensiones en una GPU de 12 GB. La model card reporta una precision del 92,3 % en su propio Decision Bench y una coincidencia del 99 % con la version BF16 sobre 49.971 preguntas internas.

La arquitectura, segun la documentacion del autor, es un "loop transformer" (transformer con bucles) con capacidad multimodal y soporte para video y PDF. El modelo base se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop transformer (transformer con bucles; tres bucles de cuatro capas ejecutados dos veces con los mismos pesos), multimodal con extension modular para seis tareas |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (compressed-tensors); existe version FP8 disponible en el repositorio vllm-sr/mobius-1-flash-FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom code) |

Tamano del repositorio: 7,8 GB. Los pesos cuantizados ocupan 6,4 GiB. Para cargar el modelo junto con las seis extensiones se necesitan unos 9,4 GiB de memoria, segun el autor.

## Arquitectura y entrenamiento

Segun la descripcion de la model card, la arquitectura se organiza en tres bucles de cuatro capas que se ejecutan dos veces reutilizando los mismos pesos, con una lectura del estado y una rama especifica por tipo de pregunta. El nucleo permanece congelado y sobre el se cargan seis extensiones que habilitan tareas como deteccion de objetos, clasificacion de tokens o extraccion de informacion. El modelo es multimodal: procesa texto, imagen, video y PDF.

No se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni la presencia de fases de RLHF o DPO. Tampoco se describen innovaciones de decodificacion (por ejemplo, decodificacion especulativa). La model card hace referencia a la libreria transformers (version 5.17 o superior) y a dependencias como fla-core 0.5.2 para el despliegue con vLLM Semantic Router, lo que sugiere el uso de capas de atencion eficientes, aunque esta conclusion es una inferencia no confirmada por el autor.

## Capacidades

- Clasificacion zero-shot con criterios etiquetados definidos por el usuario (tipo "choice").
- Respuestas booleanas ("noul", equivalente a si/no con salida estructurada).
- Puntuacion (score), extraccion de informacion, deteccion de spans, verificacion de afirmaciones, extraccion de relaciones, deteccion de cajas delimitadoras (object detection) y seguimiento de objetos en video (track).
- Salida con estimacion de confianza: el modelo devuelve la respuesta junto a su nivel de seguridad.
- Procesamiento multimodal: texto, imagen, video y PDF.
- Modo de "doble pensamiento" (segundas pasadas sobre los mismos pesos en los bucles), sin etiquetas think literales en la documentacion.
- No se describe soporte de generacion abierta de texto, tool calling, function calling ni razonamiento multi-paso de agente en la informacion disponible.

## Casos de uso

- Enrutamiento y triaje de tickets de soporte: el modelo puede clasificar el texto de una incidencia en un conjunto de departamentos (devoluciones, facturacion, etc.) y responder si el cliente esta enfadado, tal como muestra el ejemplo de la model card. La salida con confianza permite derivar a un humano los casos de baja certeza.
- Extraccion de informacion en documentos PDF: parsing de facturas, contratos o formularios extrayendo entidades (tipo "extract" y "span") sin necesidad de pipelines de OCR complementarios.
- Deteccion de objetos y seguimiento en video: vigilancia, analisis de trafico o inventarios mediante las extensiones de "box" y "track", utiles en entornos de borde con GPUs limitadas al ocupar 6,4 GiB.
- Verificacion de afirmaciones (fact checking ligero): comprobar si un texto de entrada es coherente con una fuente o clausula documental mediante la tarea "verify".
- Analisis de relaciones sociales o contractuales: extraccion de relaciones (tipo "relation") en informes, articulos o transcripciones.
- Clasificacion zero-shot para moderacion de contenido o filtrado de calidad: aplicar criterios definidos a tiempo de ejecucion sin reentrenar el modelo.
- Enrutamiento semantico en infraestructuras de LLM: integracion con vLLM Semantic Router para decidir que modelo o backend debe atender una peticion, con latencias del orden de cientos de milisegundos (64 respuestas en 309 ms sobre AMD Instinct MI325X segun el autor).

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Decision Bench | 92,3 % (988 de 1.071) | Ejecucion propia del autor |
| Coincidencia con BF16 | 99 % | 49.971 preguntas internas del autor |
| Latencia por lote | 309 ms para 64 respuestas sobre un texto | AMD Instinct MI325X |
| Latencia por decision | 103 ms | Reportado en el banner de la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son internos del autor y no comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: 6,4 GiB para los pesos INT4; unos 9,4 GiB cargando las seis extensiones, lo que permite ejecutar en una GPU de 12 GB.
- GPU recomendadas: AMD Instinct MI325X (referencia medida por el autor con ROCm 7.2); cualquier GPU de consumo con >=12 GB deberia ser suficiente teoricamente (por ejemplo RTX 3060 12 GB, RTX 4070 Super, RTX 4090).
- Caben en consumer GPU con 12 GB o mas (la documentacion menciona explicitamente este umbral).
- Opciones de despliegue: transformers con trust_remote_code (version >=5.17) para pruebas rapidas; vLLM Semantic Router (vllm-srun serve) para el servidor HTTP de decision; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 309 ms para 64 respuestas sobre un texto con AMD Instinct MI325X; 103 ms por decision, segun el autor. No se reportan cifras de throughput en tokens por segundo.
- Dependencias: torch (build ROCm 7.2 para AMD), pillow, fla-core==0.5.2 para vLLM Semantic Router.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 Flash INT4 | Decision model multimodal | 6,4 GiB (cuantizado), base ~13 GiB segun BF16 no especificado | Si (texto, imagen, video, PDF) | Apache-2.0 | Hugging Face (vllm-sr/mobius-1-flash-INT4) |
| MOBIUS-1 Flash BF16 | Mismo modelo sin cuantizar | 7,8 GB de repo segun la informacion del base | Si | Apache-2.0 | Hugging Face (vllm-sr/mobius-1-flash) |
| MOBIUS-1 Flash FP8 | Mismo modelo en FP8 | No disponible | Si | Apache-2.0 | Hugging Face (vllm-sr/mobius-1-flash-FP8) |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables de otro fabricante en la informacion suministrada. La comparativa mas util es frente a las otras dos variantes del mismo modelo (BF16 y FP8) del propio autor.

## Limitaciones y advertencias

- Sesgos: no se ha publicado informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Alucinacion: al ser un modelo de clasificacion y decision, el riesgo se traslada a predicciones erroneas con falsa confianza; la salida de confianza debe utilizarse como umbral de escalado a revision humana.
- Idiomas: no se han publicado los idiomas soportados; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache-2.0, por lo que se permite uso comercial con atribucion y sin restricciones de redistribucion, aunque debe incluirse el NOTICE.
- Requiere trust_remote_code=True en transformers: el codigo personalizado del modelo se ejecuta en el entorno del usuario, con el riesgo de seguridad que ello implica.
- Integracion con vLLM Semantic Router fijada a una revision especifica del repositorio (653c74871410824fbde9c5a723c3a2061a796409): cambios posteriores podrian romper el despliegue.
- Compatibilidad de GPU: la referencia de rendimiento es una GPU AMD Instinct MI325X con ROCm 7.2; el comportamiento en CUDA no esta documentado.
- El modelo es de decision, no generativo: no es adecuado para redactar respuestas abiertas ni para tareas conversacionales multi-turno.
- Los datos de Decision Bench y coincidencia con BF16 son mediciones internas del autor y no verificables externamente.
- Los parametros totales y la longitud de contexto no estan publicados, lo que dificulta estimar costes de despliegue en produccion.

## Enlaces

- Hugging Face (INT4): https://huggingface.co/vllm-sr/mobius-1-flash-INT4
- Modelo base BF16: https://huggingface.co/vllm-sr/mobius-1-flash
- Variante FP8: https://huggingface.co/vllm-sr/mobius-1-flash-FP8
- Demo (Space): https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Coleccion MOBIUS: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Repositorio vLLM Semantic Router: https://github.com/vllm-project/semantic-router
- Licencia: https://huggingface.co/vllm-sr/mobius-1-flash-INT4/blob/main/LICENSE
- Notice: https://huggingface.co/vllm-sr/mobius-1-flash-INT4/blob/main/NOTICE
