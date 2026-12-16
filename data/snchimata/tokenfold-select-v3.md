# snchimata/tokenfold-select-v3

## Resumen

Tokenfold Select v3 es un modelo encoder de 149,6 millones de parametros desarrollado por el usuario snchimata y publicado en Hugging Face bajo licencia Apache-2.0. Su funcion no es generar texto, sino actuar como capa de seleccion aprendida en pipelines de recuperacion aumentada (RAG), agentes de codigo y flujos con muchas llamadas a herramientas: recibe una consulta y un conjunto de grupos de texto y devuelve una puntuacion de relevancia por grupo.

La arquitectura es un encoder conjunto de 22 capas derivado de `cross-encoder/ettin-reranker-150m-v1`, con pesos en FP32 (602 MB) y una variante cuantizada a INT8 para CPU (272 MB). A diferencia de tecnicas de poda a nivel de subword o de reescritura generativa, el modelo puntua grupos completos, de modo que la aplicacion decide que bloques conservar y puede copiarlos byte a byte, manteniendo el control exacto del presupuesto de tokens.

Es relevante porque separa la seleccion de contexto de la generacion: elimina el coste y el riesgo de alucinacion de un paso generativo de resumen, y permite integrar una puntuacion contextual (la consulta y los grupos vecinos comparten la misma entrada del encoder) en infraestructura existente de CPU o CUDA. El modelo esta orientado exclusivamente al ingles y su uso requiere el loader incluido, no `AutoModel.from_pretrained()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer conjunto de 22 capas (arquitectura personalizada Tokenfold, derivada de Ettin) |
| Parametros totales | 149.606.401 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (original, 602 MB) e INT8 para CPU (272 MB, encoder cuantizado con cabeza de puntuacion en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, PyTorch y ONNX |
| Modelo base | cross-encoder/ettin-reranker-150m-v1 |
| Tamano del repositorio | 0,9 GB |
| Libreria | PyTorch |
| Requisitos de runtime | Python 3.12, Torch 2.11.0 (CPU o CUDA con BF16); CUDA exige GPU compatible con BF16 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 22 capas que procesa de forma conjunta la consulta y los grupos de texto vecinos dentro de cada ventana admitida. La puntuacion de cada grupo se calcula en el contexto de la consulta y de los grupos que lo acompanan, no de forma aislada, lo que permite capturar dependencias entre fragmentos. La salida es una lista de puntuaciones flotantes sin normalizar por grupo, donde un valor mayor indica mayor relevancia predicha; no son probabilidades calibradas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo parte del checkpoint `cross-encoder/ettin-reranker-150m-v1` y se ha adaptado a la tarea de puntuacion conjunta a nivel de grupo. El repo incluye un loader propio (`tokenfold_select_v3.ettin.EttinDevelopmentScorer`) con verificacion de integridad mediante hashes del bundle y del checkpoint, y el autor indica explicitamente que debe usarse ese loader en lugar de las clases estandar de Transformers. La inferencia en CUDA emplea parametros en FP32 con autocast BF16; en CPU se ejecuta en FP32 sin GPU.

## Capacidades

- Puntuacion de relevancia de grupos de texto frente a una consulta, con contexto de grupos vecinos.
- Seleccion de pasajes en pipelines RAG antes de asignar presupuesto de contexto.
- Puntuacion de grupos de codigo fuente completos, permitiendo que la aplicacion proteja firmas, instrucciones y bloques obligatorios.
- Seleccion entre salidas de herramientas en flujos con muchas llamadas, sin paso generativo de reescritura.
- Seleccion de turnos o grupos de conversacion condicionada por la consulta, con historial obligatorio impuesto por la aplicacion.
- Soporte de inferencia en CPU (FP32 o INT8) y en GPU CUDA con BF16.
- No genera texto, no reescribe contenido y no realiza poda a nivel de token o subword.
- No dispone de modo de razonamiento, vision, audio ni tool calling propio; el modelo devuelve puntuaciones que la aplicacion consume.

## Casos de uso

- RAG en produccion: puntuar los pasajes recuperados frente a la pregunta activa antes de construir el prompt, de modo que el asignador descarte grupos con puntuacion baja y respete un limite exacto de tokens.
- Agentes de codigo: dividir el repositorio en grupos de archivos o funciones y puntuarlos frente a la tarea; la aplicacion conserva por regla las firmas y bloques requeridos y usa las puntuaciones solo para el resto.
- Flujos con muchas herramientas: cuando varias llamadas devuelven salidas extensas (logs, JSON, respuestas de API), puntuar cada grupo de salida y seleccionar los relevantes sin anadir una llamada generativa de resumen.
- Gestion de contexto conversacional: puntuar turnos o bloques de historial frente al mensaje actual para decidir que mantener en la ventana, imponiendo la aplicacion el historial obligatorio.
- Enrutado de contexto en pipelines de CI/CD: clasificar artefactos de build o informes de test por relevancia respecto a una consulta de depuracion antes de adjuntarlos a un informe o a un agente.
- Filtrado previo en sistemas de busqueda empresarial: reordenar y recortar resultados de un buscador lexico o vectorial antes de servirlos a un modelo generativo, reduciendo coste de inferencia y ruido en el prompt.
- Despliegue en entornos sin GPU: la variante INT8 de 272 MB permite ejecutar la seleccion en CPU en servidores modestos, manteniendo la generacion en otro servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 149,6 M de parametros, los pesos FP32 ocupan aproximadamente 600 MB y los INT8 unos 150 MB, a los que se suma el estado de activaciones y el contexto de la ventana.
- GPU recomendadas: cualquier GPU CUDA compatible con BF16 (el autor exige BF16 para CUDA); no se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: por tamano de pesos, cabe en GPUs de consumo con soporte BF16, aunque no se han publicado mediciones.
- CPU: soportada en FP32 sin GPU y mediante la variante INT8 de 272 MB; el encoder se cuantiza y la cabeza de puntuacion permanece en FP32.
- Despliegue: loader propio `tokenfold_select_v3` instalado con `pip install --no-deps ./tokenfold-select-v3/loader`; el SDK no instala el stack de ML de forma implicita. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI (son motores de generacion, no aplicables a este encoder).
- Latencia y throughput: no disponibles.
- Nota operativa: el autor recomienda ejecutar la puntuacion en un proceso dedicado con limites de recursos externos y modo offline (`HF_HUB_OFFLINE`, `TRANSFORMERS_OFFLINE`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tokenfold Select v3 | 149,6 M | No disponible | Puntuacion conjunta de grupos con contexto de vecinos | Apache-2.0 | Hugging Face, pesos FP32 e INT8 |
| cross-encoder/ettin-reranker-150m-v1 | ~150 M | No disponible | Reranking de pares consulta-documento | No disponible en la informacion | Hugging Face (modelo base) |
| Rerankers cross-encoder genericos (p. ej. familia MiniLM) | ~22-110 M | No disponible | Reranking de pares consulta-documento | Variable segun modelo | Hugging Face |

Frente a un cross-encoder de reranking clasico, Select v3 puntua grupos completos dentro de una ventana compartida con la consulta y los grupos vecinos, en lugar de pares aislados consulta-documento. Frente a enfoques de poda de tokens o resumen generativo, conserva el texto original sin reescritura, a cambio de trasladar al asignador de la aplicacion la responsabilidad de construir una combinacion valida. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion documentada en otros idiomas.
- Las puntuaciones son flotantes sin normalizar y no probabilidades calibradas: no deben usarse como umbrales absolutos sin calibracion propia.
- El modelo no genera texto comprimido ni garantiza que la combinacion de grupos seleccionados sea sintacticamente valida ni que preserve la respuesta; esas comprobaciones recaen en la aplicacion.
- Los limites de grupo los define la aplicacion; un agrupamiento deficiente degrada la seleccion.
- Requiere el loader incluido y versiones fijadas de dependencias (Python 3.12, Torch 2.11.0); no es compatible con `AutoModel.from_pretrained()`.
- CUDA exige GPU con soporte BF16; no hay fallback automatico de dispositivo ni de precision.
- No se han publicado benchmarks, por lo que el rendimiento real frente a un reranker estandar no esta cuantificado.
- Riesgo de sesgo y de alucinacion en la puntuacion no evaluado en la informacion disponible; al no generar texto, el riesgo de alucinacion se limita a ordenaciones erroneas de relevancia.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; revisar las obligaciones del modelo base Ettin.
- Repositorio con muy poca adopcion (26 descargas, 0 likes) y sin pipeline declarado: madurez de produccion no demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snchimata/tokenfold-select-v3
- Variante INT8 para CPU: https://huggingface.co/snchimata/tokenfold-select-v3/blob/main/int8/README.md
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
