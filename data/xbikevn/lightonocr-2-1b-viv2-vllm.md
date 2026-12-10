# xbikevn/LightOnOCR-2-1B-viv2-vllm

## Resumen

LightOnOCR-2-1B-viv2-vllm es un ajuste fino (fine-tuning) del modelo LightOnOCR-2-1B de LightOn, publicado por el usuario xbikevn en Hugging Face. Se trata de un modelo de aproximadamente 1.005 millones de parametros (1,005.647.872 segun los pesos en safetensors), etiquetado con la arquitectura mistral3 y orientado a generacion de texto con capacidades de OCR (reconocimiento optico de caracteres) heredadas del modelo base. El repositorio se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con transformers.

El modelo se ha entrenado con el Trainer de Hugging Face sobre un dataset no especificado por el autor, con una unica epoca, learning rate de 6e-05 y batch total de 16. La model card es practicamente un esqueleto autogenerado: no documenta el dataset, no describe los usos previstos y no incluye resultados de evaluacion (el model-index aparece vacio). Esto limita seriamente la trazabilidad del ajuste y obliga a tratar el modelo como un experimento sin validacion publica.

Su relevancia actual es, por tanto, limitada y de nicho: resulta interesante como ejemplo de fine-tuning de un modelo OCR pequeno (1B) para despliegue con vLLM, pero carece de la documentacion y las metricas necesarias para recomendarlo en produccion. El sufijo "vllm" en el nombre sugiere que el autor lo preparo para inferencia con vLLM, aunque el repositorio declara library_name transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (segun tag del repositorio) |
| Parametros totales | 1.005.647.872 (aprox. 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base lightonai/LightOnOCR-2-1B, etiquetada como mistral3 en los metadatos del repositorio. Se trata de un transformer decoder-only de aproximadamente 1B parametros, adaptado por LightOn para tareas de OCR y comprension de documentos. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni ventana de contexto efectiva, ya que la model card no los detalla.

El ajuste fino se realizo con el Trainer de Hugging Face (transformers 5.0.0, PyTorch 2.11.0+cu128) durante una sola epoca, con learning rate 6e-05, scheduler lineal con 10 pasos de warmup, optimizador AdamW fused, batch de entrenamiento 4 con acumulacion de gradientes de 4 pasos (batch total 16) y semilla 42. El dataset de entrenamiento no se especifica ("unknown dataset" en la model card) y no se reportan resultados de evaluacion ni curvas de perdida. No hay evidencia de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base.
- OCR y extraccion de texto a partir de imagenes de documentos, segun la vocacion del modelo base LightOnOCR-2-1B.
- Conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere despliegue como API de inferencia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no documentadas; la vision se infiere del proposito OCR del modelo base, pero no se confirma en la model card.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer texto estructurado de imagenes de documentos financieros, aprovechando su origen en un modelo OCR especializado de 1B parametros, lo que reduce coste de inferencia frente a modelos multimodales de mayor tamano.
- Procesamiento de formularios escaneados: extraccion de campos de documentos administrativos en lotes, con despliegue en vLLM para maximizar throughput en pipelines de back office.
- Indexacion de archivos historicos: conversion de PDFs escaneados y documentos antiguos a texto plano para su incorporacion a sistemas de busqueda o bases de datos documentales.
- Automatizacion de entrada de datos en ERP/CRM: lectura de albaranes, pedidos o partes de trabajo en papel y volcado a sistemas internos, con validacion humana posterior.
- Preprocesado para pipelines RAG: generacion de transcripciones OCR que alimentan un sistema de recuperacion aumentada, donde el bajo coste del modelo permite procesar grandes volumenes de documentos.
- Prototipado e investigacion: como punto de partida para experimentos de fine-tuning OCR en dominios especificos (documentos legales, medicos, tecnicos), dado su tamano manejable y licencia permisiva.
- Despliegue en infraestructura modesta: al tratarse de un modelo de 1B parametros, puede servirse en una sola GPU consumer o en CPU con cuantizacion, aunque esta ultima no viene documentada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio declara un unico registro ("LightOnOCR-2-1B-viv2") con la lista de resultados vacia, y la model card no incluye tabla de evaluacion, curvas de entrenamiento ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision fp16/bf16, aproximadamente 2 GB solo para pesos (1.005M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 3 y 6 GB segun longitud de contexto y batch.
- En cuantizacion de 8 bits: en torno a 1-1,5 GB de pesos; en 4 bits, alrededor de 0,5-0,8 GB. No se distribuyen pesos cuantizados oficiales, por lo que habria que generarlos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10). Para mayor throughput, A100 o H100 con vLLM y batching continuo.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en fp16; en 4 bits podria caber en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM (el nombre del repositorio lo sugiere), transformers con pipeline de text-generation, TGI. Para llama.cpp/Ollama seria necesario convertir los pesos a GGUF, conversion no documentada por el autor.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xbikevn/LightOnOCR-2-1B-viv2-vllm | ~1B | no disponible | Apache 2.0 | Hugging Face (15 descargas) | Fine-tuning sin documentar ni evaluar |
| lightonai/LightOnOCR-2-1B (base) | ~1B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo original de LightOn, con documentacion propia |
| Alternativas OCR multimodales de ~1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparacion cuantitativa con el modelo base no es posible con los datos disponibles, ya que el autor no publica metricas de mejora ni de degradacion respecto a lightonai/LightOnOCR-2-1B.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: dataset de entrenamiento desconocido, sin resultados de evaluacion, sin descripcion de usos previstos ni limitaciones declaradas por el autor.
- Riesgo elevado de sobreajuste o degradacion: una sola epoca sobre un dataset no especificado, sin curva de validacion publicada, impide verificar que el fine-tuning mejore al modelo base.
- Riesgo de alucinacion: como modelo generativo, puede producir texto plausible pero incorrecto en la transcripcion OCR, especialmente con documentos de baja calidad, tablas complejas o caligrafia.
- Idiomas no declarados: no se puede asumir soporte multilingue ni calidad uniforme entre idiomas.
- Longitud de contexto no documentada: limita la planificacion de cargas con documentos largos o multi-pagina.
- Sin pesos cuantizados oficiales: el despliegue en CPU o GPUs pequenas requiere conversion manual a GGUF u otros formatos.
- Trazabilidad y confianza: repositorio con 15 descargas, 0 likes y creado por un usuario individual; no hay evidencia de validacion por terceros.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion traslada al integrador toda la responsabilidad de validar el modelo en su dominio.
- El sufijo "vllm" no garantiza compatibilidad verificada con vLLM; conviene probar la carga y el tokenizador antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xbikevn/LightOnOCR-2-1B-viv2-vllm
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-2-1B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
