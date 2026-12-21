# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-3bit es una cuantizacion en 3 bits para Apple Silicon (formato MLX) del modelo Mistral 5 Nano Preview de Mistral AI, un modelo de mezcla de expertos (MoE) con 95.200 millones de parametros totales y 6.700 millones activos. El modelo original fue desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition, y esta variante cuantizada la publica Xylolabs para su ejecucion local en hardware Apple con memoria unificada.

La cuantizacion emplea 3 bits afines calibrados (group_size=64) para los expertos MoE enrutados, 8 bits afines (group_size=64) para las proyecciones de texto no enrutadas, y mantiene los pesos de vision en BF16. El repositorio ocupa 48,2 GB, lo que permite ejecutar un modelo de 95B en equipos Apple Silicon con suficiente memoria unificada (Mac Studio o MacBook Pro de gama alta).

Es relevante porque combina una ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) y razonamiento configurable (low/high/max) en un paquete que cabe en una unica GPU H100/H200 en su version original, y en un solo equipo Apple tras esta cuantizacion. La licencia es la Mistral 5 Ecosystem Open-Weight License, con restricciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia mistral_large5 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 3-bit (expertos enrutados, group_size=64) + 8-bit (proyecciones de texto no enrutadas) + BF16 (vision) |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors MLX + tekken.json (tokenizer) |

Datos adicionales: tamano del repositorio 48,2 GB, 3,85 bits por peso (bpw), tokenizer n4-v6 con vocabulario de aproximadamente 262k tokens, pipeline image-text-to-text.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parametros totales y 6,7B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. Emplea precision MXFP4 en el modelo original y un tokenizer n4-v6 de aproximadamente 262.000 entradas. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante cuantizada de Xylolabs aplica cuantizacion afin calibrada selectiva: los expertos MoE enrutados se cuantizan a 3 bits con group_size=64, las proyecciones de texto no enrutadas se mantienen en 8 bits con group_size=64, y los pesos de vision permanecen en BF16. El resultado es un modelo de 48,16 GB con 3,85 bpw. Segun la model card, la divergencia KL media frente a la referencia MXFP4 + BF16 es de 0,03744, con una tasa de acuerdo top-1 del 92,66% y 7/7 en comprobaciones de respuesta.

El modelo incorpora razonamiento configurable por peticion con tres niveles (low, high, max; por defecto high), lo que permite ajustar el equilibrio entre latencia y precision. El repositorio incluye un cargador Metal independiente (mlx_mistral_large5.py) porque el soporte upstream de mistral_large5 en mlx-lm aun estaba pendiente en el momento de la publicacion.

## Capacidades

- Generacion de texto en aproximadamente 50 idiomas.
- Razonamiento multi-paso con esfuerzo configurable (low, high, max).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Generacion de codigo y asistencia en tareas de programacion.
- Resumen y traduccion de documentos largos gracias a la ventana de 1M tokens.
- Flujos agenticos y sesiones extendidas con contexto de hasta 1M tokens.
- Razonamiento matematico y tareas de analisis complejo.
- Ajuste de esfuerzo de razonamiento por peticion para controlar latencia frente a precision.
- Soporte de tool calling y function calling segun las guias de prompting del modelo base (descomposicion explicita de tareas y definicion de herramientas).
- Capacidad de fine-tuning local en Apple Silicon (mencionada como uso previsto por el autor del modelo base).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interaccion sin truncar y con esfuerzo de razonamiento bajo para respuestas rapidas.
- Generacion de codigo en produccion: con 6,7B parametros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores con coste de inferencia reducido.
- Analisis de documentos extensos: informes financieros, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada, aprovechando la ventana de 1M tokens para resumen, extraccion de entidades y preguntas y respuestas sobre el documento.
- Copilotos con entrada de imagen: al aceptar texto e imagen, el modelo sirve para asistentes que interpretan capturas de pantalla, diagramas tecnicos o documentos escaneados y devuelven texto estructurado.
- Flujos agenticos de varios pasos: con esfuerzo de razonamiento max y descomposicion explicita de tareas, el modelo puede orquestar llamadas a herramientas en sesiones largas de agentes, manteniendo el estado en el contexto de 1M tokens.
- Traduccion y localizacion multilingue: con aproximadamente 50 idiomas soportados, es adecuado para traducir documentacion tecnica o contenido de producto manteniendo terminologia consistente en lotes grandes.
- Ejecucion local en Apple Silicon: esta variante MLX 3-bit permite a desarrolladores e investigadores probar y ajustar un modelo de 95B en un Mac con memoria unificada suficiente, sin depender de GPUs en la nube.
- Investigacion y fine-tuning local: el modelo base se presenta como apto para que investigadores lo ejecuten y ajusten localmente, y la cuantizacion reduce la barrera de memoria para experimentacion.

## Benchmarks y rendimiento

La model card de esta variante cuantizada proporciona metricas de calidad de cuantizacion frente a la referencia MXFP4 + BF16 del modelo base:

| Variante | Tamano | bpw | KL media | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48,16 GB | 3,85 | 0,03744 | 0,03521 | 0,02527 | 0,05182 | 92,66% | 7/7 |

Las metricas se midieron sobre WikiText-2, Mistral v15 chat y texto retenido (160x512 tokens). La model card del modelo base menciona el Artificial Analysis Intelligence Index v5.0.2, pero la tabla de resultados no estaba disponible en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 48,2 GB en pesos MLX 3-bit; se necesita memoria unificada suficiente para cargar los pesos mas la cache KV de la ventana de contexto (que crece con el contexto usado, hasta 1M tokens).
- Hardware objetivo de esta variante: Apple Silicon con Metal (Mac Studio o MacBook Pro con memoria unificada de 64 GB o superior, segun el margen necesario para cache KV y overhead).
- Hardware del modelo base original: 1 GPU H100 o H200 en FP8 segun la model card del modelo base.
- Opciones de despliegue: MLX con el cargador incluido mlx_mistral_large5.py; el soporte upstream de mistral_large5 en mlx-lm estaba pendiente en el momento de la publicacion. Para el modelo base en GPU, vLLM, TGI u otros runners compatibles con Mistral.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias de ejecucion: mlx, mistral-common y huggingface-hub, con tokenizer tekken.json incluido en el repositorio.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a otros modelos de tamano o categoria similares. La model card del modelo base afirma que iguala el rendimiento de otros modelos frontera open source, pero no incluye la tabla comparativa concreta.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-3bit | 95,2B | 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (esta variante) |
| Mistral 5 Nano Preview (base) | 95,2B | 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad medible: divergencia KL media de 0,03744 y acuerdo top-1 del 92,66% frente a la referencia MXFP4 + BF16. Para tareas sensibles a la precision, conviene validar frente al modelo base.
- La licencia Mistral 5 Ecosystem Open-Weight License no es una licencia permisiva estandar; deben revisarse sus restricciones de uso comercial antes de desplegar en produccion.
- El modelo base no esta disenado para diagnostico medico, asesoria legal ni otras decisiones de alto riesgo sin revision humana, segun la model card.
- La ventana de 1M tokens incrementa el consumo de memoria de la cache KV; en Apple Silicon el contexto efectivo dependera de la memoria unificada disponible.
- El soporte upstream de mistral_large5 en mlx-lm estaba pendiente, por lo que esta variante depende del cargador Metal independiente incluido en el repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo tiene solo 101 descargas y 0 likes en Hugging Face en el momento de la consulta; es una variante reciente y poco validada por la comunidad.
- Las etiquetas de razonamiento del modelo (etiquetas think) pueden aparecer en la salida si no se gestionan adecuadamente en el postprocesado.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit/blob/main/LICENSE.md
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
