# Sesch/PseudoDoc-AI

## Resumen

PseudoDoc AI 4.2 B es un modelo de reconocimiento de entidades nombradas (NER) especializado en documentos administrativos y legales de alemán e italiano, desarrollado por Sesch (Alex Laimer) para la aplicación de escritorio PseudoDoc, orientada a la seudonimización local de datos sensibles. Se basa en el modelo Fastino GLiNER2.5 Multi, sobre el que se ha realizado un ajuste fino regional y una conversión a ONNX con un exportador de fronteras propio (gliner25-rs).

El modelo resuelve la detección de diez clases de entidades (entre ellas empresas, organismos públicos, personas, direcciones, identificadores fiscales e IBAN) en textos de documentos, con un enfoque geográfico en el Tirol del Sur, Tirol del Norte, Trentino y Véneto. Su relevancia radica en que permite inferencia completamente local y offline, sin enviar datos sensibles a servicios en la nube, y en que la distribución incluye únicamente los pesos de inferencia en formato ONNX (FP16 en almacenamiento, FP32 en cómputo), con un límite de entrada de 512 tokens y 256 posiciones de palabra en la cabeza de fronteras.

El repositorio ocupa 0,6 GB y no puede cargarse directamente con un pipeline genérico de Transformers: requiere el tokenizador original y los dos grafos ONNX utilizados conjuntamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (encoder transformer con cabeza de fronteras separada, exportado a ONNX) |
| Parametros totales | 4,2 B (según la denominación del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; 256 posiciones de palabra en la cabeza de fronteras; 768 características ocultas |
| Tipos de cuantizacion | FP16 en almacenamiento y FP32 en cómputo (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | alemán (de) e italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dos grafos: encoder y cabeza de fronteras) |

## Arquitectura y entrenamiento

El modelo deriva de Fastino GLiNER2.5 Multi (revisión `aaecfe45db1d828c963717054ccb868e8ad1f1d5`), un modelo de etiquetado de tokens basado en GLiNER2 (paper arXiv:2507.18546). Sobre esa base se aplicó un ajuste fino regional y una conversión mediante el exportador de fronteras gliner25-rs (revisión `580c57b2a33e1f70a72204db82ef95a44707ec3a`). La inferencia utiliza dos grafos ONNX de forma conjunta: el encoder en FP16/FP32 y una cabeza de fronteras con 256 posiciones de palabra, límite de entrada de 512 tokens y 768 características ocultas. El manifiesto enumera las diez consultas (clases) en orden.

El entrenamiento empleó pasajes preparados, nombres regionales, organizaciones, topónimos, material de contratación pública e identificadores sintéticos, con foco geográfico en Tirol del Sur, Tirol del Norte, Trentino y Véneto. Las fuentes acreditadas incluyen AgID IPA, ISTAT (CC BY 4.0), datos derivados de OpenStreetMap (ODbL) y TED (Suplemento del Diario Oficial de la UE). Los registros de entrenamiento, los pasajes de evaluación y el pipeline de entrenamiento no se distribuyen. No se documenta el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas en diez clases, con foco en documentos administrativos y legales.
- Detección de empresas, organismos públicos, personas, direcciones, identificadores fiscales e IBAN, entre otras clases.
- Etiquetado de tokens con fronteras de span explícitas (cabeza de fronteras con 256 posiciones de palabra).
- Inferencia local y offline en CPU mediante ONNX Runtime, orientada a privacidad.
- Soporte multilingüe limitado a alemán e italiano.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- La lógica completa de ventaneo y decodificación está en el código fuente del proyecto (`src/detect/gliner.ts`), no en los pesos.

## Casos de uso

- Seudonimización de documentos administrativos: el modelo detecta personas, empresas y organismos públicos en pasajes de hasta 512 tokens para sustituirlos por marcadores antes de compartir el documento, gracias a su ajuste específico en entidades regionales.
- Anonimización de contratos y licitaciones públicas: la inclusión de material de TED en el entrenamiento permite localizar nombres de empresas y organismos en textos de contratación, con detección de identificadores fiscales e IBAN.
- Procesamiento de expedientes con datos personales en escritorio: la inferencia local en CPU con ONNX Runtime evita enviar información sensible a la nube, requisito habitual en entornos sanitarios, jurídicos o de administración pública.
- Extracción de entidades para indexación documental: el etiquetado de tokens con fronteras explícitas permite alimentar índices o bases de datos con nombres de personas, direcciones y organizaciones detectados en documentos en alemán e italiano.
- Cumplimiento normativo en regiones bilingües: el soporte conjunto de alemán e italiano y el foco en Tirol del Sur, Tirol del Norte, Trentino y Véneto encajan con documentos bilingües de esas zonas.
- Integración en pipelines de redacción: el código fuente incluye ventaneo y decodificación, de modo que el modelo puede insertarse en un editor local que resalte y sustituya entidades candidatas antes de la revisión humana.
- Detección de IBAN e identificadores fiscales en documentos financieros: la evaluación interna reporta cobertura completa en el 100 % de los IBAN y los identificadores fiscales anotados (87/87 en ambos casos), lo que lo hace útil como primera pasada de cribado.

## Benchmarks y rendimiento

Evaluación interna del 13 de diciembre de 2026 sobre el checkpoint ajustado antes de la conversión a ONNX, con un conjunto congelado de pasajes escritos a propósito con algunas referencias regionales reales. La cobertura cuenta spans anotados cuyo texto completo quedó cubierto por las predicciones, incluyendo spans demasiado largos o mal tipificados.

| Grupo | Anotados | Base cubierto | 4.2 B cubierto |
|---|---:|---:|---:|
| Empresas | 444 | 175 | 412 |
| Organismos públicos | 60 | 53 | 59 |
| Personas | 171 | 158 | 169 |
| Direcciones | 99 | 63 | 99 |
| Identificadores fiscales | 87 | 40 | 87 |
| IBAN | 87 | 43 | 87 |
| Total | 948 | 532 (56,1 %) | 913 (96,3 %) |

En las diez clases y 348 documentos de evaluación, 1.133 de 1.236 spans de referencia coincidieron exactamente en fronteras y clase, con 1.273 predicciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB en FP16, por lo que la inferencia en CPU es viable (probado en macOS arm64 con backend CPU).
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución local en CPU con ONNX Runtime.
- Cabe en GPU de consumo: no se documenta; por tamaño (0,6 GB de pesos) es previsible que quepa en cualquier GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (Python 3.12, `numpy==2.5.4`, `tokenizers==0.22.2`, `onnxruntime==1.23.2`); no es compatible con pipelines genéricos de Transformers, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PseudoDoc AI 4.2 B | 4,2 B | 512 tokens | de, it | Apache-2.0 | Hugging Face (ONNX) |
| Fastino GLiNER2.5 Multi (base) | no disponible | no disponible | multilingüe | no disponible | Hugging Face |
| GLiNER2 (referencia del paper) | no disponible | no disponible | multilingüe | no disponible | arXiv:2507.18546 |

La comparativa se limita al modelo base declarado y al paper de referencia; no se dispone de datos de otros modelos NER comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de falsos positivos, texto no detectado y detalles identificativos residuales; el propio autor advierte de que nunca debe confiarse en el modelo para certificar anonimato.
- En la evaluación se omitieron algunas personas y organizaciones, y otras comparativas mostraron regresiones en nombres personales y direcciones.
- Los resultados no miden OCR, extracción de PDF, los grafos exportados ni la aplicación completa, y no predicen el rendimiento en documentos nuevos.
- El límite de 512 tokens obliga a ventanear documentos largos; la lógica de ventaneo y decodificación debe implementarse aparte.
- Solo cubre alemán e italiano, con foco geográfico en Tirol del Sur, Tirol del Norte, Trentino y Véneto; el rendimiento fuera de esas regiones o idiomas no está evaluado.
- La distribución contiene únicamente pesos de inferencia; no se incluyen datos de entrenamiento, pasajes de evaluación ni el pipeline.
- No es cargable con un pipeline genérico de Transformers; requiere el tokenizador original y los dos grafos ONNX.
- Licencia Apache-2.0 para los pesos publicados, con obligaciones de atribución recogidas en LICENSE y NOTICE; las fuentes de datos subyacentes tienen sus propias licencias (CC BY 4.0, ODbL).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Sesch/PseudoDoc-AI
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1/tree/aaecfe45db1d828c963717054ccb868e8ad1f1d5
- Proyecto PseudoDoc: https://pseudodoc.org/en/
- Código fuente: https://github.com/Schesch/PseudoDoc-AI/tree/v0.3.0-alpha.1
- Paper GLiNER2: https://arxiv.org/abs/2507.18546
- Contacto del autor: https://www.alexlaimer.com/
- AgID IPA: https://indicepa.gov.it/
- ISTAT: https://www.istat.it/
- OpenStreetMap: https://www.openstreetmap.org/copyright
- TED: https://ted.europa.eu/
