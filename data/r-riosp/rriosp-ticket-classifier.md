# r-riosp/rriosp-ticket-classifier

## Resumen

El modelo rriosp-ticket-classifier es un clasificador de intenciones (intent classifier) desarrollado por el usuario r-riosp, orientado al dominio del reparto de comida y el comercio electronico en portugues de Brasil. Se trata de un fine-tuning del modelo BERTimbau Base (neuralmind/bert-base-portuguese-cased), un BERT entrenado especificamente en lengua portuguesa, y su funcion es categorizar tickets de atencion al cliente en cuatro clases para permitir el enrutamiento automatico de las solicitudes hacia el equipo adecuado.

El modelo resuelve un problema acotado pero frecuente en operaciones de soporte: la triage manual de reclamaciones. Clasifica cada mensaje entrante en ATRASO_ENTREGA, ITEM_FALTANTE, PROBLEMA_PAGAMENTO o ELOGIO, de modo que un backend puede derivar cada ticket al flujo correspondiente sin intervencion humana inicial. Con 108,9 millones de parametros, es un modelo encoder compacto que puede ejecutarse en CPU o en GPUs de gama baja con latencia muy reducida.

Es relevante por su caracter de prueba de concepto: el propio autor indica que se entreno con un dataset sintetico reducido para demostrar una arquitectura MLOps y un pipeline de entrenamiento, y recomienda reentrenar con datos historicos reales antes de llevarlo a produccion. Su interes, por tanto, es mas metodologico que de rendimiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning de neuralmind/bert-base-portuguese-cased |
| Parametros totales | 108.926.212 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del BERTimbau base es 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar de PyTorch, no documentada) |
| Idiomas soportados | portugues de Brasil (etiqueta pt-br en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un BERT base con 108,9 millones de parametros, heredado de BERTimbau Base, un modelo encoder bidireccional preentrenado en portugues. Sobre esa base se anade una cabeza de clasificacion de secuencias con cuatro etiquetas de salida. El entrenamiento se realizo con PyTorch y la libreria Transformers, usando el optimizador AdamW, una tasa de aprendizaje de 2e-5 y 3 epocas, segun detalla la model card.

No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que se trata de un conjunto sintetico reducido creado para la prueba de concepto. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un clasificador supervisado. Tampoco se indican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal: es un fine-tuning convencional de un encoder BERT para clasificacion.

## Capacidades

- Clasificacion de texto en cuatro categorias de soporte: ATRASO_ENTREGA, ITEM_FALTANTE, PROBLEMA_PAGAMENTO y ELOGIO.
- Devuelve probabilidades por clase (con top_k=None en el pipeline de Transformers), lo que permite aplicar umbrales de confianza y derivar casos ambiguos a revision humana.
- Especializado en portugues de Brasil y en el vocabulario del dominio de food delivery y e-commerce.
- Inferencia rapida en CPU y GPU por su tamano de encoder compacto.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio.
- No se documentan capacidades multilingues mas alla del portugues.

## Casos de uso

- Enrutamiento automatico de tickets en un helpdesk: cada mensaje entrante se clasifica y se asigna al equipo de logistica, reembolsos o calidad segun la etiqueta predicha, reduciendo el tiempo de primera respuesta.
- Priorizacion de reclamaciones por retraso: los tickets clasificados como ATRASO_ENTREGA pueden activar automaticamente consultas al sistema de seguimiento y respuestas con el estado del pedido.
- Deteccion de problemas de pago para escalado a fraude o finanzas: los casos PROBLEMA_PAGAMENTO se derivan a un flujo con verificacion de transacciones PIX o estornos.
- Analitica de voz del cliente: agregar las etiquetas predichas sobre volumenes historicos de tickets para medir la proporcion de reclamaciones por tipo y detectar tendencias operativas.
- Filtrado y enrutamiento de feedback positivo: los ELOGIO se separan del flujo de incidencias y se dirigen a encuestas de satisfaccion o a programas de fidelizacion.
- Preetiquetado para anotacion humana: el modelo propone una categoria a cada ticket nuevo, que un agente revisa y corrige, acelerando la construccion de un dataset real para reentrenar el clasificador.
- Clasificacion en tiempo real en un backend FastAPI o Flask: el pipeline de Transformers se integra como microservicio con latencia de milisegundos por peticion en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (108,9 M de parametros); en torno a 0,25 GB con cuantizacion a int8.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no necesita A100 ni H100. Una T4, L4 o RTX 3060 en adelante ofrece margen sobrado.
- Cabe en cualquier GPU de consumo e incluso en CPU: es viable en portatiles sin GPU dedicada para volumenes moderados.
- Opciones de despliegue: pipeline de Transformers, TorchServe, FastAPI con Transformers, ONNX Runtime y, con conversion previa, llama.cpp u Ollama no son el camino natural para un encoder BERT; la via estandar es Transformers u ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de pocos milisegundos por muestra en GPU y de decenas de milisegundos en CPU, sin cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rriosp-ticket-classifier | 108,9 M | no disponible | Clasificacion de tickets en pt-br | no disponible | Hugging Face |
| neuralmind/bert-base-portuguese-cased | 108,9 M | 512 tokens (BERT base) | Modelo base de lenguaje pt | no disponible en la informacion | Hugging Face |
| BERT base multilingue (bert-base-multilingual-cased) | 177,9 M | 512 tokens | Modelo base multilingue | Apache 2.0 (segun el modelo original de Google) | Hugging Face |

La comparacion con alternativas especializadas en clasificacion de tickets en portugues no esta disponible en la informacion proporcionada. Frente a BERTimbau Base, este modelo anade la cabeza de clasificacion y el ajuste al dominio, pero pierde la versatilidad de un modelo de lenguaje general. Frente al BERT multilingue, ofrece un vocabulario y preentrenamiento especificos de portugues, a costa de no cubrir otros idiomas.

## Limitaciones y advertencias

- Es una prueba de concepto entrenada con un dataset sintetico reducido; el propio autor recomienda reentrenar con datos historicos reales antes de usarla en produccion.
- No hay informacion sobre sesgos del dataset de entrenamiento; al ser sintetico, puede no reflejar la distribucion real de tickets ni la variedad linguistica de los usuarios.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de clasificacion erronea con alta confianza en casos fuera de dominio o ambiguos.
- Solo cubre cuatro categorias y portugues de Brasil; mensajes en otros idiomas o de otras tematicas quedaran mal clasificados.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es un riesgo legal a resolver antes de cualquier despliegue.
- La longitud de contexto no esta documentada en la model card; conviene verificar el limite real del tokenizador antes de usarla con mensajes largos.
- Con 43 descargas y 0 likes, no hay evidencia de validacion por parte de la comunidad ni de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/r-riosp/rriosp-ticket-classifier
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
