# VEILGATETURKISH/veilgate-turkish

## Resumen

VeilGate High v1 es un modelo de reconocimiento de entidades nombradas (NER) orientado principalmente al turco, desarrollado por el colectivo VEILGATETURKISH. Su función es detectar nombres de personas, organizaciones, ubicaciones y direcciones en texto libre y devolver los intervalos de caracteres correspondientes, de modo que puedan enmascararse antes de enviar el texto a un LLM u otro servicio externo. Resuelve, por tanto, un problema de privacidad: filtrar datos identificativos en pipelines de IA sin depender de la nube.

Técnicamente se construye sobre XLM-RoBERTa-large (24 bloques Transformer, dimensión oculta 1.024, 16 cabezas de atención) y añade una cabeza BiLSTM con decodificación CRF, además de una fusión aprendida entre la vista original y la vista en minúsculas del texto. El modelo se distribuye en formato ONNX (FP32 por defecto, con variante INT8 dinámica opcional) y se ejecuta en CPU mediante ONNX Runtime, sin dependencias de PyTorch ni Transformers en producción. El límite de entrada es de 512 subtokens por vista, incluyendo tokens especiales.

La relevancia actual del modelo radica en su enfoque de despliegue local y offline: no realiza peticiones remotas, verifica checksums antes de cargar y está pensado para integrarse en una pasarela de anonimización previa al envío de datos a modelos generativos. La licencia es de tipo "other" (upstream-and-source-notices), lo que obliga a revisar los términos de distribución antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (Transformer encoder) + cabeza BiLSTM + decodificación CRF, con fusión de vistas original y minúsculas |
| Parametros totales | 561.102.427 (pipeline de referencia; el pooler no usado se omite del ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 subtokens por vista, incluidos tokens especiales |
| Tipos de cuantizacion | ONNX FP32 (por defecto) y ONNX dynamic INT8 opcional; el INT8 previo weight-only está retirado |
| Idiomas soportados | tr, en, de, fr, es, it |
| Licencia | other (upstream-and-source-notices); ver LICENSE.md |
| Formato de pesos | ONNX con datos de tensor externos; tokenizer y manifiesto de checksums incluidos |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large` fijado en el commit `c23d21b0620b635a76227c604d44e43a9f0ee389`, con 24 bloques Transformer, tamaño oculto de 1.024 y 16 cabezas de atención. Sobre esa base se añade una cabeza de secuencia BiLSTM y una capa CRF para la decodificación de etiquetas, junto con un mecanismo de fusión aprendida entre dos vistas del texto: la original y la convertida a minúsculas. Un lexer Unicode fijo y grupos de offsets de subtokens nativos pre-tokenizados completan el pipeline de preprocesado.

El esquema de etiquetado es BIO9: la etiqueta `O` más `B-` e `I-` para cada uno de los cuatro tipos (PERSON, ORGANIZATION, LOCATION, ADDRESS). La model card indica que los límites de las entidades se conservan a través de sufijos turcos, cambios de mayúsculas, apóstrofos ausentes y erratas, y que los límites de referencia no se ampliaron para acomodar limitaciones del tokenizador. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; el modelo es exclusivamente de etiquetado de tokens, no generativo.

## Capacidades

- Reconocimiento de entidades nombradas de cuatro tipos: PERSON, ORGANIZATION, LOCATION y ADDRESS, con devolución de intervalos de caracteres Unicode `[start, end)` sobre el texto original.
- Detección de direcciones completas o parciales significativas (barrios, calles, urbanizaciones, edificios), incluyendo separadores internos dentro de un mismo span.
- Distinción contextual entre organización y ubicación (por ejemplo, una universidad como institución frente a su campus físico).
- Soporte multilingüe declarado para turco, inglés, alemán, francés, español e italiano, con enfoque prioritario en turco.
- Ejecución local y offline tras la instalación, sin peticiones de inferencia remotas.
- Verificación de checksums de archivos antes de la carga del modelo.
- Dos variantes de precisión seleccionables (FP32 e INT8 dinámica) mediante el adaptador de inferencia.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión ni audio; es un modelo de clasificación de tokens.

## Casos de uso

- Anonimización previa a LLM: el modelo detecta nombres, organizaciones y direcciones en el texto del usuario y permite enmascararlos antes de enviarlo a un modelo generativo externo, reduciendo la exposición de datos personales.
- Cumplimiento de privacidad en atención al cliente: integrado en una pasarela que procesa conversaciones multi-turno, sustituye entidades identificativas por marcadores antes de registrar o analizar los textos.
- Procesamiento de documentos turcos en local: digitalización y redacción de contratos, formularios o correos en turco sin salida a Internet, gracias a la ejecución offline sobre ONNX Runtime CPU.
- Enmascaramiento en pipelines de datos multilingües: al cubrir tr, en, de, fr, es e it, puede aplicarse a corpus mixtos europeos para eliminar entidades antes de tareas de analítica o entrenamiento.
- Redacción de direcciones en logística: detección de spans de ADDRESS para ocultar direcciones de entrega en registros de pedidos antes de compartirlos con terceros.
- Preprocesado para moderación o auditoría: extracción de entidades en textos de soporte para revisión humana, manteniendo los offsets de caracteres para resaltar las menciones en la interfaz.
- Filtro en pasarelas de API: el gateway devuelve HTTP 422 cuando la entrada supera el límite de 512 subtokens, lo que permite gestionar el troceado de documentos en la capa de aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un archivo `evaluation.json` con resultados por panel, tipo, idioma y escenario, así como mediciones de recursos, pero no se incluyen cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecuta en CPU mediante ONNX Runtime; el repositorio ocupa 7,2 GB, lo que da una idea del espacio en disco necesario para ambas variantes y pesos externos.
- GPU recomendadas: no se especifican; el despliegue de referencia es CPU con ONNX Runtime 1.32.0.
- Cabe en GPU de consumo: no se documenta soporte GPU; el diseño apunta a inferencia en CPU.
- Opciones de despliegue: ONNX Runtime CPU con el adaptador `inference.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el uso de `transformers.pipeline("ner")` no es válido porque omite las cabezas de secuencia y fusión.
- Latencia y throughput: no disponibles; la model card cita mediciones de recursos en `evaluation.json` pero no las reproduce.
- Entorno cualificado: Python 3.12, ONNX Runtime 1.32.0, tokenizers 0.22.2 y NumPy 2.2.6; sin dependencias de Torch ni Transformers en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VeilGate High v1 | 561.102.427 | 512 subtokens por vista | tr, en, de, fr, es, it | other (upstream-and-source-notices) | ONNX FP32/INT8 |
| XLM-RoBERTa-large (base) | ~560 M | 512 tokens | 100 idiomas | MIT | safetensors, PyTorch |
| Modelos NER turcos basados en BERTurk | no disponible | 512 tokens | tr | según variante | PyTorch, a veces ONNX |

La comparación con alternativas concretas de NER turco no está disponible en la información proporcionada; los datos de rendimiento de VeilGate frente a esos modelos tampoco se han publicado en el material consultado.

## Limitaciones y advertencias

- El modelo realiza NER, no chat generativo ni aplicación completa de políticas de privacidad; la etiqueta `O` significa "fuera de esta tarea de anotación", no "seguro para divulgar".
- Un esquema BIO plano no puede expresar entidades solapadas.
- La entrada superior a 512 subtokens provoca `OnnxInputTooLong` (HTTP 422 en la pasarela); no hay truncado silencioso ni división automática en ventanas.
- No se reconstruyen campos de dirección ausentes ni se unen fragmentos repartidos en mensajes separados.
- El modelo no detecta números de identidad (TCKN) como entidad; esos datos quedan fuera de las cuatro etiquetas y requieren detección estructurada aparte.
- Riesgo de alucinación bajo en sentido generativo, pero posible error de clasificación en nombres ambiguos, que la model card indica que se retienen para revisión en lugar de asignarse automáticamente a `O`.
- La licencia "other" con nombre "upstream-and-source-notices" obliga a revisar `LICENSE.md` y `ATTRIBUTION.md` antes de uso comercial; no se garantiza disponibilidad para producción sin cumplir esos avisos.
- El modelo tiene un volumen muy bajo de descargas (13) y un solo like en el momento de la consulta, lo que limita la evidencia de uso en producción.
- La variante INT8 dinámica presenta diferencias de calidad medidas frente a FP32 según la model card, aunque no se detallan las cifras.
- No hay soporte documentado de GPU ni de frameworks de serving de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VEILGATETURKISH/veilgate-turkish
- README en turco: https://huggingface.co/VEILGATETURKISH/veilgate-turkish/blob/main/README.tr.md
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Commit del modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large/tree/c23d21b0620b635a76227c604d44e43a9f0ee389
- Licencia: https://huggingface.co/VEILGATETURKISH/veilgate-turkish/blob/main/LICENSE.md
- Atribuciones: https://huggingface.co/VEILGATETURKISH/veilgate-turkish/blob/main/ATTRIBUTION.md
