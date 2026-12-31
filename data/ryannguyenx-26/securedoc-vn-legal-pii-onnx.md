# ryannguyenx-26/securedoc-vn-legal-pii-onnx

## Resumen

SecureDoc AI — Vietnamese Legal PII NER V3 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII) en textos legales en vietnamita. Lo desarrolla el usuario ryannguyenx-26 y deriva mediante fine-tuning de `NlpHUST/ner-vietnamese-electra-base`, un modelo ELECTRA-base preentrenado sobre el corpus VLSP con ventana de 512 tokens.

El modelo cubre 10 clases de PII y se distribuye cuantizado a INT8 en formato ONNX (per_channel=True, aproximadamente 265 MB), lo que permite inferencia en CPU sin ocupar VRAM. Su relevancia práctica radica en que resuelve un caso de uso sensible —anonimización y protección de datos en documentos legales vietnamitas— con un despliegue ligero y sin dependencia de GPU, algo crítico en entornos regulados donde los datos no pueden salir de la infraestructura local.

La model card reporta métricas muy altas en un benchmark held-out de entidades no vistas (F1 de 0,9985 en ONNX INT8 y 0,9992 en PyTorch) y una tasa de falsos positivos del 0,00 % sobre 94 trampas legales diseñadas para confundir al modelo. No obstante, el repositorio no presenta descargas ni likes, y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA-base (encoder transformer con preentrenamiento estilo replaced token detection) |
| Parametros totales | no disponible (modelo base ELECTRA-base; ~110 M habituales, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada del modelo base VLSP) |
| Tipos de cuantizacion | ONNX INT8 (per_channel=True), ~265 MB |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (INT8 cuantizado); pesos originales PyTorch derivados del modelo base |

## Arquitectura y entrenamiento

El modelo parte de `NlpHUST/ner-vietnamese-electra-base`, un ELECTRA-base preentrenado sobre el corpus VLSP en vietnamita con ventana de 512 tokens. Sobre esa base se realizó un fine-tuning para una tarea de token classification con 10 clases de PII orientadas a documentos legales.

El conjunto de entrenamiento descrito en la model card combina 1,5 veces el corpus de PII legal de 10 clases, 4.000 ejemplos de `unimelb-nlp/wikiann` en vietnamita, 4.000 ejemplos de `ai4privacy/pii-masking-openpii-1.5m` en vietnamita y 724 "trampas legales" anti-falso-positivo (entidades legales que no deben clasificarse como PII). Posteriormente el modelo se exportó a ONNX y se cuantizó a INT8 con cuantización por canal. No se detalla si hubo entrenamiento con datos adicionales, destilación ni fases de RLHF/DPO, que en una tarea NER no son habituales.

## Capacidades

- Detección de entidades nombradas (NER) para 10 clases de PII en vietnamita.
- Especialización en dominio legal: entrenado con trampas anti-falso-positivo para evitar confundir términos jurídicos con datos personales.
- Inferencia en CPU mediante ONNX INT8, sin consumo de VRAM.
- Procesamiento de documentos de hasta 512 tokens por fragmento.
- Capacidad de anonimización y enmascaramiento de PII en pipelines de documentos.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Anonimización de expedientes judiciales: el modelo puede etiquetar nombres, direcciones, DNI u otros identificadores en resoluciones y sentencias antes de su publicación, reduciendo el riesgo de fuga de datos personales en documentos que deben hacerse públicos.
- Cumplimiento normativo en despachos de abogados: integrado en un pipeline de ingesta documental, permite auditar contratos y escritos antes de compartirlos con terceros o de almacenarlos en la nube.
- Despliegue en infraestructura sin GPU: al ejecutarse en ONNX INT8 sobre CPU con latencias p50 de 49,2 ms y p95 de 66,6 ms, encaja en servidores modestos o entornos on-premise donde no se permite enviar datos a servicios externos.
- Enmascaramiento previo a entrenamiento de modelos: permite limpiar corpus legales vietnamitas de PII antes de usarlos como datos de entrenamiento o de evaluación de otros modelos.
- Procesamiento por lotes de archivos históricos: la ventana de 512 tokens y el bajo coste de CPU permiten procesar grandes volúmenes de documentos archivados en paralelo con fragmentación por párrafos.
- Filtro de privacidad en correo y mensajería: como paso previo a sistemas de búsqueda o indexación, el modelo puede marcar entidades sensibles en comunicaciones legales internas.

## Benchmarks y rendimiento

Datos reportados en la model card sobre un benchmark held-out de entidades no vistas:

| Runtime | Precision | Recall | F1 | Falsos positivos en trampas | Latencia CPU (p50 / p95) |
|---|---|---|---|---|---|
| PyTorch | 0,9990 | 0,9995 | 0,9992 | no disponible | GPU |
| ONNX INT8 CPU (0 MB VRAM) | 0,9979 | 0,9990 | 0,9985 | 0/94 (0,00 %) | 49,2 ms / 66,6 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los números anteriores proceden únicamente de la model card del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: 0 MB en el runtime ONNX INT8 (inferencia en CPU).
- GPU recomendadas: no aplica para el runtime ONNX INT8; el runtime PyTorch puede ejecutarse en GPU, pero no se especifica modelo recomendado.
- Cabe en cualquier equipo consumer: el modelo cuantizado ocupa unos 265 MB en disco y se ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime (runtime principal documentado); el modelo base PyTorch podría servirse con frameworks estándar, aunque no se documenta.
- Latencia y throughput: p50 de 49,2 ms y p95 de 66,6 ms por inferencia en CPU según la model card; no se especifica el hardware exacto de medida ni el throughput por lote.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ryannguyenx-26/securedoc-vn-legal-pii-onnx | ELECTRA-base + ONNX INT8 | 512 tokens | no disponible | Hugging Face (0 descargas) | Especializado en PII legal vietnamita, 10 clases |
| NlpHUST/ner-vietnamese-electra-base | ELECTRA-base | 512 tokens | no disponible | Hugging Face | Modelo base NER vietnamita generalista |
| Modelos NER vietnamitas basados en PhoBERT | Transformer encoder (RoBERTa-style) | 256-512 tokens | no disponible | Hugging Face | Alternativas NER en vietnamita, no específicas de PII legal |

No se dispone de datos comparativos de rendimiento con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; esto es un bloqueo potencial para producción.
- Repositorio sin tracción (0 descargas, 0 likes) y reciente: no hay evidencia independiente de calidad fuera de la model card.
- Las métricas de la model card (F1 > 0,99) son autorreportadas y proceden de un benchmark propio; conviene validarlas en el dominio objetivo.
- Ventana de 512 tokens: documentos más largos deben fragmentarse, con riesgo de perder contexto en entidades que cruzan fronteras de fragmento.
- Solo vietnamita: no cubre otros idiomas ni mezclas de idiomas.
- Riesgo de sesgo derivado del corpus legal y de las fuentes de PII sintéticas (`ai4privacy`, WikiANN), que pueden no representar la distribución real de documentos legales.
- Aunque la tasa de falsos positivos reportada es 0/94, el conjunto de trampas es pequeño y no garantiza ausencia de falsos positivos en producción.
- No se documenta el pipeline de tokenización ni el formato exacto de salida ONNX, lo que puede complicar la integración.

## Enlaces

- Hugging Face: https://huggingface.co/ryannguyenx-26/securedoc-vn-legal-pii-onnx
- Modelo base: https://huggingface.co/NlpHUST/ner-vietnamese-electra-base
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
- Dataset PII masking: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
