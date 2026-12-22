# SextusEmpericus/sladd-ner-v2

## Resumen

sladd-ner-v2 es un modelo de clasificación de tokens (token classification) en noruego bokmål, desarrollado por SextusEmpericus para la plataforma Sladd (Virtu Tech AS). Su propósito es detectar datos personales e información identificativa en documentos de la administración pública noruega para poder redactarlos antes de compartirlos o publicarlos. Se basa en una arquitectura BERT (presumiblemente NbAiLab/nb-bert-base-ner, aunque la base no está documentada oficialmente) y se distribuye únicamente como exportación ONNX cuantizada a INT8 para su uso con Transformers.js.

El modelo etiqueta cada token con etiquetas BIO de trece tipos: nombres de personas (PERSON, RELATIVE_NAME, ROLE_NAME), números de identidad nacional, fechas de nacimiento, teléfonos, correos electrónicos, números de cuenta bancaria, direcciones, códigos postales, ubicaciones, organizaciones, identificadores de caso e información de salud en texto libre. No genera texto: únicamente etiqueta palabras del documento que recibe.

Fue el modelo principal de Sladd entre el 15 y el 16 de marzo de 2026 y, desde entonces, se mantiene como respaldo de sladd-ner-v4 y sladd-ner-v3. Es relevante como ejemplo de modelo especializado en PII para un idioma de bajos recursos como el noruego, empaquetado para ejecución en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), no documentada explícitamente; se infiere de la base probable NbAiLab/nb-bert-base-ner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX cuantizado) |
| Idiomas soportados | noruego bokmål (nb), noruego (no) |
| Licencia | other (licencia personalizada "sladd-ner-v2"); cambios de Sladd con todos los derechos reservados; base probable bajo CC BY 4.0 |
| Formato de pesos | ONNX (onnx/model_quantized.onnx); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer encoder tipo BERT para clasificación de tokens con etiquetas BIO. La model card indica que tiene la misma arquitectura y las mismas etiquetas que sladd-ner-v3, que se basa en NbAiLab/nb-bert-base-ner, y que la configuración de entrenamiento del proyecto en esa época nombraba nb-bert-base-ner. Sin embargo, no hay registro de qué modelo base se usó exactamente y el archivo del tokenizador no es idéntico al de sladd-ner-v3. Los cambios introducidos por Sladd consisten en asignar el conjunto de etiquetas descrito, exportar a ONNX y cuantizar a INT8; solo existe el archivo ONNX cuantizado.

Los datos de entrenamiento no están documentados. Un comentario de código de la época indica que se entrenó con documentos sintéticos en el lenguaje de la administración pública noruega, pero no se conserva registro del conjunto de datos. No hay información sobre número de tokens, composición del dataset ni sobre técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de clasificación de tokens).

## Capacidades

- Clasificación de tokens (NER) con etiquetas BIO sobre texto noruego.
- Detección de nombres de personas mediante tres etiquetas: PERSON, RELATIVE_NAME y ROLE_NAME.
- Detección de identificadores: NATIONAL_ID, ACCOUNT_NUMBER, CASE_ID, PHONE y EMAIL.
- Detección de datos de localización: ADDRESS, POSTCODE_LOCATION y LOCATION.
- Detección de fechas de nacimiento (BIRTHDATE), organizaciones (ORG) e información de salud en texto libre (HEALTH_INFO).
- No genera texto; únicamente etiqueta palabras del documento de entrada.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).
- Capacidad multilingüe limitada al noruego (nb/no); otros idiomas quedan fuera de su ámbito de diseño.
- En Sladd funciona como una de tres capas: reglas y listas de palabras detectan números de forma fija y el modelo añade nombres e información sin forma fija.

## Casos de uso

- Redacción de PII en documentos administrativos: el modelo etiqueta nombres, identificadores y direcciones en textos de la administración pública noruega para que una capa posterior los oculte antes de compartir el documento.
- Integración en el navegador con Transformers.js: al distribuirse como ONNX INT8, puede ejecutarse en cliente sin enviar el documento a un servidor, lo que reduce la exposición de datos sensibles.
- Preprocesado de expedientes y casos: la etiqueta CASE_ID permite localizar números de caso y referencia para anonimizar documentación antes de publicarla o reutilizarla.
- Detección de información de salud en texto libre: la etiqueta HEALTH_INFO permite señalar fragmentos con datos clínicos en informes narrativos.
- Cumplimiento normativo y auditoría interna: como capa de apoyo para revisar documentos antes de su publicación, mostrando al usuario cada hallazgo para que decida qué redactar.
- Procesamiento de documentos escaneados con OCR: puede aplicarse sobre el texto extraído por OCR, teniendo en cuenta que los errores de OCR se propagan a las etiquetas.
- Filtrado previo en pipelines de datos: como paso de anonimización en la ingesta de corpus noruegos antes de almacenarlos o entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,1 GB y solo contiene un ONNX cuantizado a INT8, por lo que la inferencia es viable en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; por el tamaño del artefacto, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la ejecución en CPU es práctica.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del archivo cuantizado.
- Opciones de despliegue: Transformers.js con `dtype: 'q8'` (uso previsto por el autor); al ser ONNX, también puede ejecutarse con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sladd-ner-v2 | no disponible | no disponible | no disponible | other (personalizada) | ONNX INT8 en HF |
| sladd-ner-v3 | no disponible | no disponible | no disponible | no disponible | HF (sucesor en Sladd) |
| sladd-ner-v4 | no disponible | no disponible | no disponible | no disponible | HF (modelo principal en Sladd) |
| NbAiLab/nb-bert-base-ner | no disponible | no disponible | no disponible | CC BY 4.0 | HF |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa entre estos modelos.

## Limitaciones y advertencias

- Modelo antiguo: fue sustituido como modelo principal de Sladd por sladd-ner-v4 y sladd-ner-v3; lo que falla y lo que etiqueta incorrectamente no está documentado.
- Ámbito restringido a documentos noruegos de la administración pública; otros idiomas y otros tipos de texto quedan fuera de su diseño.
- Los resultados dependen del texto de entrada; en documentos escaneados, los errores de OCR se trasladan a las etiquetas.
- Riesgo de falsos negativos y falsos positivos: puede omitir datos personales y marcar palabras que no lo son; las etiquetas son sugerencias y requieren revisión humana antes de compartir o publicar un documento.
- Licencia restrictiva: los cambios de Sladd tienen todos los derechos reservados y el modelo se publica para que Sladd lo descargue en el navegador del usuario; para cualquier otro uso debe contactarse con hakon@sladd.no. Los términos solo cubren los cambios de Sladd, no limitan lo que CC BY 4.0 permite para nb-bert-base-ner.
- Modelo base no documentado: no hay registro de qué base se usó, aunque se atribuye a NbAiLab/nb-bert-base-ner por similitud de arquitectura y etiquetas.
- La Biblioteca Nacional de Noruega no participa en Sladd ni respalda el modelo.
- Solo existe el archivo ONNX cuantizado a INT8; no hay pesos en safetensors ni versiones sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/SextusEmpericus/sladd-ner-v2
- Licencia del modelo: https://huggingface.co/SextusEmpericus/sladd-ner-v2#license
- Sladd: https://sladd.no
- sladd-ner-v3: https://huggingface.co/SextusEmpericus/sladd-ner-v3
- sladd-ner-v4: https://huggingface.co/SextusEmpericus/sladd-ner-v4
- NbAiLab/nb-bert-base-ner: https://huggingface.co/NbAiLab/nb-bert-base-ner
- NbAiLab/nb-bert-base: https://huggingface.co/NbAiLab/nb-bert-base
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
