# toramon/monju-mask-ja-02

## Resumen

monju-mask-ja-02 es un modelo de clasificación de tokens (token-classification) especializado en la detección y enmascarado de información personal identificable (PII) y credenciales de autenticación en texto en japonés. Lo desarrolla el autor independiente toramon y es la segunda iteración de la familia monju-mask, tras monju-mask-ja-01. Su propósito es ejecutarse íntegramente en CPU antes de enviar documentos a servicios de IA en la nube, como medida de precaución local.

La innovación principal frente a su predecesor es un enrutador de género documental: en lugar de aplicar un único detector a todos los documentos, el modelo identifica primero el tipo de documento (formato Sumi, formato OpenPII o documento de negocio) y activa un solo detector especializado. Esto mejora sustancialmente el rendimiento en formatos distintos al de entrenamiento original, con un F1 estricto de 98,78 en el corpus Sumi (frente a 76,39 de ja-01) y 89,28 en OpenPII (frente a 39,99).

El modelo no es un transformer generativo, sino un conjunto de componentes ligeros: tres expertos pequeños heredados de ja-01, una GRU ONNX, varios CRF de crfsuite y clasificadores XGBoost. El repositorio ocupa 320 MB y no requiere GPU. Está pensado como herramienta de preprocesado, no como garantía de anonimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto híbrido: 3 expertos pequeños (heredados de ja-01), GRU en ONNX, CRF de crfsuite, clasificadores XGBoost y reglas de enrutado |
| Parametros totales | No disponible (el autor no publica el recuento; el repo ocupa 320 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa documento completo; sin límite declarado) |
| Tipos de cuantizacion | No disponible (los componentes ONNX se distribuyen tal cual; sin variantes cuantizadas publicadas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (GRU), crfsuite (CRF), UBJ (XGBoost), NPY (matriz de compuerta) |
| Tarea | Token-classification (detección de PII) |
| Etiquetas | 8 clases: nombre, dirección, email, teléfono, fecha, cuenta/ID, URL, credenciales |
| Dependencias | numpy, onnxruntime, tiktoken, xgboost, python-crfsuite (sin GPU) |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo no es una red neuronal única sino un pipeline de enrutado en cascada. Primero extrae 15 características de formato (longitud, número de líneas, proporción de tipos de carácter y puntuación) junto con n-gramas de caracteres de 2 a 3. Con ello, un clasificador XGBoost y un CRF deciden si el documento corresponde al formato del corpus Sumi (umbrales 0,8 y 0,9) o al de OpenPII (umbrales 0,5 y 0,99). Si no encaja en ninguno, se evalúa si parece documento de negocio y se elige entre una GRU editada (con probabilidad superior a 0,8) o la media de los tres expertos de ja-01. Finalmente, una etapa de verificación de spans descarta falsos positivos según etiqueta, longitud y contexto (probabilidad de retirada superior a 0,9), preservando direcciones en campos etiquetados y números de identificación con clave.

Los datos de entrenamiento declarados incluyen nvidia/Nemotron-PII-Japan, llm-jp/databricks-dolly-15k-ja, ai4privacy/pii-masking-openpii-1.5m y NagaYu/sumi-ja-pii-corpus. Los CRF especializados se entrenaron con documentos del mismo estilo que los corpus Sumi y OpenPII. No se especifica el número total de tokens ni si hubo RLHF o DPO, dado que no es un modelo generativo. La GRU de la ruta rápida se obtuvo editando directamente la capa de salida del modelo de ja-01 para ajustar fronteras de nombres de dos tokens.

## Capacidades

- Detección y enmascarado de PII en japonés en ocho categorías: nombres, direcciones, correo electrónico, teléfono, fechas, cuentas/identificadores, URL y credenciales de autenticación.
- Enrutado automático por tipo de documento con posibilidad de forzar la ruta mediante `profile="business"` o `profile="openpii"`.
- Verificación contextual de spans para reducir falsos positivos, con excepciones para direcciones en campos etiquetados y números de identificación con clave.
- Detección de nombres repetidos dentro del mismo documento en la ruta de negocio.
- Ejecución completa en CPU, sin llamadas a la nube ni dependencia de GPU.
- Integración con la herramienta Toramon Mask mediante `--backend monju` y API Python (`load_monju_genre`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Saneado previo a envío a LLM en la nube: el modelo enmascara nombres, teléfonos y correos en documentos japoneses antes de que el texto salga del equipo local, con una latencia mediana de 14,69 ms por documento de negocio.
- Procesamiento de documentos corporativos internos: actas de comités de personal, actas semanales de ventas y chats de ventas, donde el autor reporta mejoras de F1 de 91,40 a 96,90, de 88,96 a 92,62 y de 89,86 a 92,60 respectivamente.
- Cumplimiento de privacidad en pipelines de datos: integración en scripts de preprocesado que redactan lotes de documentos antes de almacenarlos o analizarlos, aprovechando que no requiere GPU ni servicios externos.
- Anonimización de corpus para investigación: preparación de conjuntos de texto japonés para su publicación o compartición, aplicando la política de etiquetado OpenPII mediante `profile="openpii"` (F1 de 96,09 en la evaluación correspondiente).
- Redacción en herramientas de escritorio o entornos con recursos limitados: al ejecutarse en CPU con dependencias ligeras, encaja en portátiles y estaciones sin acelerador, con 14,69 ms de mediana y 41,64 ms en el percentil 95 por documento.
- Filtrado de credenciales y URL en registros y tickets de soporte: la categoría de credenciales y la de URL permiten retirar secretos y enlaces antes de reenviar texto a sistemas externos.
- Preprocesado para entrenamiento de modelos japoneses: eliminación de PII de datasets derivados de Dolly-ja o Nemotron antes de reutilizarlos (F1 de 99,18 y 99,97 en las particiones de evaluación reportadas).

## Benchmarks y rendimiento

Resultados de F1 estricto, número de documentos con PII residual y caracteres sobremascarados, con reglas comunes:

| Evaluación | Documentos | ja-01 (F1 / residuales / sobremascarados) | ja-02 (F1 / residuales / sobremascarados) |
|---|---|---|---|
| Monju PII Bench (negocio) | 1.000 | 94,45 / 128 / 4.587 | 95,32 / 111 / 4.086 |
| Sumi test | 2.000 | 76,39 / 1.342 / 30.571 | 98,78 / 193 / 548 |
| Sumi validation (mitad final) | 1.000 | 76,89 / 650 / 14.561 | 99,00 / 90 / 117 |
| Sumi ood | 520 | 80,82 / 278 / 1.023 | 80,16 / 279 / 1.019 |
| Sumi negativos | 2.000 | — / 0 / 9.699 | — / 0 / 9.873 |
| OpenPII japonés (selección automática) | 1.000 | 39,99 / 911 / 1.301 | 89,28 / 302 / 416 |
| privacy-filter-jp bench v2 | 106 | 83,33 / 31 / 18 | 83,33 / 31 / 18 |
| Nemotron-PII-Japan (excluido de entrenamiento) | 1.000 | 99,97 / 1 / 0 | 99,97 / 1 / 0 |
| Dolly-ja derivado | 524 | 99,18 / 4 / 352 | 99,18 / 4 / 352 |

Latencia en Monju PII Bench (1.000 documentos, 4 hilos, incluyendo generación de la redacción):

| Modelo | Mediana | Percentil 95 |
|---|---|---|
| ja-01 | 13,67 ms | 42,42 ms |
| ja-02 | 14,69 ms | 41,64 ms |

La diferencia de F1 en Monju PII Bench es de +0,87 puntos, con intervalo de confianza del 95% de +0,62 a +1,14 según bootstrap a nivel de documento. En OpenPII con `profile="openpii"` forzado, el F1 sube a 96,09 con 127 documentos residuales y 324 caracteres sobremascarados.

## Requisitos de hardware

- VRAM: no requiere GPU; todo el cómputo ocurre en CPU.
- GPU recomendadas: ninguna; el modelo está diseñado explícitamente para CPU.
- Compatibilidad con GPU de consumo: no aplica, no necesita acelerador.
- Memoria y disco: 320 MB de repositorio; dependencias ligeras (numpy, onnxruntime, tiktoken, xgboost, python-crfsuite).
- Despliegue: herramienta Toramon Mask (`--backend monju`) o API Python mediante `load_monju_genre`.
- Latencia: mediana de 14,69 ms y percentil 95 de 41,64 ms por documento de negocio en 4 hilos (Arm Cortex-X925). Los documentos derivados a los CRF especializados terminan en torno a 2 ms.
- Throughput: no disponible de forma explícita; se puede estimar a partir de la latencia por documento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | F1 Sumi / OpenPII | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| monju-mask-ja-02 | Híbrido ONNX+CRF+XGBoost | No disponible (320 MB) | No disponible | 98,78 / 89,28 | CC BY-SA 4.0 | Hugging Face |
| monju-mask-ja-01 | Conjunto de 3 expertos | No disponible | No disponible | 76,39 / 39,99 | No disponible en la información | Hugging Face |
| Detector grande único | No especificado | 130 M–1.400 M | No disponible | No reportado en esta ficha | No disponible | No disponible |
| privacy-filter-jp (modelo del autor del bench) | No especificado | No disponible | No disponible | No disponible (0,894 reportado en la card de ja-01) | No disponible | No disponible |

Los detectores grandes de 130 M–1.400 M parámetros tardan entre 109 y 442 ms en unos 900 caracteres en CPU, frente a los 14,69 ms de ja-02, según las mediciones recogidas en la card.

## Limitaciones y advertencias

- No garantiza la anonimización: el propio autor lo advierte; en documentos de negocio queda PII residual en el 11% de los documentos.
- En el conjunto Sumi ood (textos no ajustados a plantilla) el F1 baja a 80,16, ligeramente por debajo de ja-01 (80,82), y los falsos positivos en negativos no se reducen.
- En privacy-filter-jp bench v2 no alcanza al modelo del autor de ese benchmark (0,894 según la card de ja-01).
- Solo soporta japonés; no hay capacidades multilingües declaradas.
- La selección automática de ruta puede equivocarse; el autor recomienda fijar `profile` cuando se conoce la política de etiquetado.
- La licencia CC BY-SA 4.0 impone atribución y compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial y la redistribución.
- Depende de umbrales heurísticos (0,8, 0,9, 0,99, 0,5) cuyo comportamiento fuera de los corpus de evaluación no está caracterizado.
- No es un modelo generativo: no ofrece razonamiento, código ni tool calling; su uso está limitado al etiquetado de spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toramon/monju-mask-ja-02
- Modelo predecesor: https://huggingface.co/toramon/monju-mask-ja-01
- Repositorio de la herramienta: https://github.com/toramon-shield/toramon-mask
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Dolly-ja: https://huggingface.co/datasets/llm-jp/databricks-dolly-15k-ja
- Dataset OpenPII: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Corpus Sumi: https://huggingface.co/datasets/NagaYu/sumi-ja-pii-corpus
