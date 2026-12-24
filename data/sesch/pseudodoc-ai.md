# Sesch/PseudoDoc-AI

## Resumen

PseudoDoc AI es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales y sensibles en documentos alemanes e italianos, con foco geográfico en el Tirol del Sur, Tirol del Norte, Trentino y Véneto. Lo desarrolla Sesch (Alex Laimer) y deriva de fastino/gliner2.5-multi-v1 mediante un ajuste fino regional y una conversión a ONNX con el exportador de fronteras gliner25-rs.

El modelo resuelve un problema concreto de cumplimiento y privacidad: localizar nombres de personas, empresas, organismos públicos, direcciones, identificadores fiscales e IBAN en textos administrativos antes de aplicar seudonimización o redacción. Su relevancia radica en que se ejecuta íntegramente en local (CPU incluida) y está orientado a flujos donde los datos no deben salir del entorno.

Técnicamente es un modelo de clasificación de tokens basado en GLiNER2.5 Multi, con dos grafos ONNX que deben usarse conjuntamente: un codificador en FP16 y una cabeza de fronteras separada de 256 posiciones de palabra, límite de 512 tokens de entrada y 768 características ocultas. El repositorio ocupa 0,6 GB y la distribución contiene únicamente pesos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo GLiNER2 (clasificación de tokens con cabeza de fronteras separada), exportado a dos grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada, con cabeza de 256 posiciones de palabra |
| Tipos de cuantizacion | FP16 en almacenamiento, FP32 en cómputo (sin otras cuantizaciones documentadas) |
| Idiomas soportados | alemán (de), italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dos grafos: codificador y cabeza de fronteras) más tokenizador original |

## Arquitectura y entrenamiento

El modelo parte de fastino/gliner2.5-multi-v1 (revisión `aaecfe45db1d828c963717054ccb868e8ad1f1d5`) y se convierte con el exportador gliner25-rs (revisión `580c57b2a33e1f70a72204db82ef95a44707ec3a`). La inferencia requiere el tokenizador original junto con los dos grafos ONNX: un codificador en FP16 con cómputo en FP32 y una cabeza de fronteras independiente de 256 posiciones de palabra y 768 características ocultas. El manifiesto del repositorio enumera las diez consultas (clases de entidad) en orden. No es compatible con un pipeline genérico de Transformers.

El ajuste fino regional se entrenó con pasajes preparados, nombres regionales, organizaciones, topónimos, material de contratación pública e identificadores sintéticos. Las fuentes acreditadas son AgID IPA y ISTAT (ambas CC BY 4.0), datos derivados de OpenStreetMap (ODbL, nombres de calles) y TED, el suplemento del Diario Oficial de la Unión Europea. Los registros de entrenamiento, los pasajes de evaluación y el pipeline de entrenamiento no se distribuyen. No se documenta el uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Extracción de entidades nombradas en diez clases configurables mediante consultas, entre ellas empresas, organismos públicos, personas, direcciones, identificadores fiscales e IBAN.
- Detección con fronteras a nivel de palabra y asignación de clase por entidad, orientada a la redacción selectiva de contenido sensible.
- Inferencia local y offline en CPU; el autor la ha probado en macOS con Apple silicon y backend de CPU.
- Ejecución en dos etapas con decodificador propio para textos largos (el repositorio incluye `src/detect/gliner.ts`), gestionando el límite de 512 tokens.
- Integración con un editor de revisión de sugerencias y con reglas adicionales en la aplicación PseudoDoc Desktop.
- Uso en el editor web de pseudodoc.org, que emplea el modelo base.

## Casos de uso

- Redacción de documentos administrativos: antes de compartir expedientes con terceros, el modelo marca personas, empresas y direcciones para sustituirlas o eliminarlas, manteniendo el resto del texto intacto.
- Cumplimiento de RGPD en contratación pública: detección de organismos, empresas y datos fiscales en pliegos y adjudicaciones antes de su publicación o archivo.
- Preparación de conjuntos de datos de investigación: seudonimización de corpus de texto alemán e italiano procedentes del Tirol y el Véneto preservando la estructura lingüística.
- Verificación de IBAN y números fiscales en flujos documentales: el modelo cubre las 87 referencias de cada clase en la evaluación interna, lo que permite usarlo como primera pasada de enmascarado.
- Anonimización previa al envío a modelos en la nube: ejecutar PseudoDoc AI en local para eliminar identificadores antes de que el texto salga del entorno.
- Revisión asistida en escritorio: combinado con las reglas de PseudoDoc Desktop, ofrece un editor donde un operador confirma o descarta las sugerencias del modelo.
- Pretratamiento de OCR o extracción PDF: aunque la evaluación no mide la calidad de la extracción previa, el modelo puede aplicarse a los pasajes resultantes como paso de marcado de entidades.

## Benchmarks y rendimiento

Evaluación interna del 13 de diciembre de 2026 sobre el checkpoint ajustado antes de la conversión a ONNX. El conjunto congelado contiene pasajes redactados específicamente con algunas referencias regionales reales. La cobertura cuenta los tramos anotados cuyo texto completo quedó cubierto por las predicciones, incluidos tramos demasiado largos o con errores tipográficos.

| Grupo | Anotados | Base cubierto | PseudoDoc AI cubierto |
|---|---:|---:|---:|
| Empresas | 444 | 175 | 412 |
| Organismos públicos | 60 | 53 | 59 |
| Personas | 171 | 158 | 169 |
| Direcciones | 99 | 63 | 99 |
| Identificadores fiscales | 87 | 40 | 87 |
| IBAN | 87 | 43 | 87 |
| Total | 948 | 532 (56,1 %) | 913 (96,3 %) |

En las diez clases y 348 documentos de evaluación, 1.133 de 1.236 tramos de referencia coincidieron exactamente en fronteras y clase, con 1.273 predicciones en total. Se detectaron regresiones en nombres personales y direcciones en otras comparativas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,6 GB en FP16; la inferencia en CPU está soportada y probada por el autor, por lo que el consumo de memoria es reducido (no se publican cifras exactas).
- GPU: no se documentan GPU recomendadas; el modelo está pensado para ejecución local en CPU.
- Cabe en GPU de consumo: sí, por tamaño de repositorio (0,6 GB), aunque no hay pruebas publicadas en tarjetas concretas.
- Despliegue: ONNX Runtime (versión probada 1.23.2) con NumPy 2.5.4 y tokenizers 0.22.2; no admite pipelines genéricos de Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PseudoDoc AI | no disponible (repo 0,6 GB) | 512 tokens | 96,3 % cobertura en evaluación interna (6 grupos) | Apache-2.0 | ONNX local |
| fastino/gliner2.5-multi-v1 | no disponible | no disponible | 56,1 % cobertura en la misma evaluación | no disponible | Hugging Face |
| GLiNER2 (paper) | no disponible | no disponible | no disponible | no disponible | arXiv 2507.18546 |

La única comparativa documentada es frente a su modelo base. No se han publicado resultados frente a otros sistemas de NER o de anonimización.

## Limitaciones y advertencias

- Riesgo de falsos positivos, texto no detectado y restos de identificadores; el autor advierte explícitamente de que el modelo no debe usarse para certificar anonimato.
- La evaluación interna no mide OCR, extracción de PDF, los grafos exportados ni la aplicación completa, y no predice el rendimiento en documentos nuevos.
- Se han observado regresiones en nombres personales y direcciones en determinadas comparativas.
- Cobertura lingüística restringida a alemán e italiano y foco geográfico en Tirol del Sur, Tirol del Norte, Trentino y Véneto; el comportamiento fuera de esa región no está validado.
- Límite de 512 tokens por pasaje, lo que exige segmentación y gestión de solapamientos en textos largos.
- Solo se distribuyen pesos de inferencia; no es posible continuar el entrenamiento ni cargarlo con un pipeline estándar de Transformers.
- Los datos sensibles deben permanecer offline; el autor insiste en no enviar contenido identificable a servicios externos durante el procesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sesch/PseudoDoc-AI
- Repositorio PseudoDoc AI: https://github.com/Schesch/PseudoDoc-AI
- Decodificador para textos largos: https://github.com/Schesch/PseudoDoc-AI/blob/main/src/detect/gliner.ts
- Editor web: https://pseudodoc.org/app/?lang=en
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1/tree/aaecfe45db1d828c963717054ccb868e8ad1f1d5
- Paper GLiNER2: https://arxiv.org/abs/2507.18546
- AgID IPA: https://indicepa.gov.it/
- ISTAT: https://www.istat.it/
- OpenStreetMap: https://www.openstreetmap.org/copyright
- TED: https://ted.europa.eu/
- Autor: https://www.alexlaimer.com/
