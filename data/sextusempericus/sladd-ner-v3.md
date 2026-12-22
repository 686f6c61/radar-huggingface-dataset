# SextusEmpericus/sladd-ner-v3

## Resumen

sladd-ner-v3 es un modelo de clasificación de tokens (NER) en noruego bokmål orientado a la detección de datos personales e información identificativa (PII) para su posterior redacción o anonimización. Lo publica SextusEmpericus (Sladd / Virtu Tech AS) como capa NER de su producto Sladd, y está construido sobre el modelo noruego NbAiLab/nb-bert-base-ner del National Library of Norway, al que se añadieron etiquetas propias y se entrenó adicionalmente.

Se distribuye exclusivamente como exportación ONNX cuantizada a INT8 para su uso con Transformers.js en el navegador, con un tamaño de repositorio de 0,9 GB. No genera texto: únicamente etiqueta tokens con esquema BIO en 14 tipos de entidad, entre ellos PERSON, NATIONAL_ID, BIRTHDATE, PHONE, EMAIL, ACCOUNT_NUMBER, ADDRESS, POSTCODE_LOCATION, LOCATION, ORG, CASE_ID y HEALTH_INFO.

Su relevancia es acotada: la propia model card indica que fue el modelo principal de Sladd entre el 16 de marzo y el 9 de octubre de 2026, y que desde entonces sladd-ner-v4 lo sustituye como modelo principal, quedando este como respaldo. La licencia de los cambios de Sladd es restrictiva y reserva todos los derechos, por lo que su uso fuera de Sladd requiere contacto con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base), encoder transformer para clasificación de tokens; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX cuantizado) |
| Idiomas soportados | noruego bokmål (nb), noruego (no) |
| Licencia | other (license_name: sladd-ner-v3); los cambios de Sladd reservan todos los derechos; el modelo base NbAiLab/nb-bert-base-ner es CC BY 4.0 |
| Formato de pesos | ONNX (onnx/model_quantized.onnx, más una copia en la raíz del repositorio) |

## Arquitectura y entrenamiento

El modelo parte de NbAiLab/nb-bert-base-ner, un BERT base entrenado por el National Library of Norway sobre el corpus NorNE (Norwegian Named Entities), a su vez derivado de NbAiLab/nb-bert-base. Sladd redefinió el conjunto de etiquetas a 14 tipos de entidad en formato BIO (incluyendo subtipos de nombre como RELATIVE_NAME y ROLE_NAME, además de entidades específicas de administración pública como CASE_ID y HEALTH_INFO) y realizó un entrenamiento adicional sobre datos propios. Posteriormente exportó el modelo a ONNX y lo cuantizó a INT8.

Los datos de entrenamiento adicionales proceden de dos fuentes: declaraciones publicadas por un organismo público noruego, troceadas en fragmentos, y documentos plantilla generados por scripts de Python que rellenan plantillas con valores aleatorios. En ninguno de los dos casos intervino un modelo de lenguaje en la generación del texto. Las etiquetas fueron asignadas por script y no por anotadores humanos, y la model card reconoce errores de etiquetado: muchos números de expediente aparecen etiquetados como números de teléfono. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación de tokens con esquema BIO para 14 tipos de entidad: PERSON, RELATIVE_NAME, ROLE_NAME, NATIONAL_ID, BIRTHDATE, PHONE, EMAIL, ACCOUNT_NUMBER, ADDRESS, POSTCODE_LOCATION, LOCATION, ORG, CASE_ID y HEALTH_INFO.
- Detección de PII en texto noruego de administración pública, pensada para alimentar flujos de redacción.
- Ejecución en navegador mediante Transformers.js con el pipeline `token-classification` y `dtype: 'q8'`.
- No genera texto; no es un modelo generativo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión o audio).
- Capacidad multilingüe limitada al noruego (nb/no) según la propia model card.

## Casos de uso

- Redacción de PII en documentos administrativos noruegos: el modelo etiqueta nombres, identificadores nacionales, direcciones y números de cuenta para que una capa posterior los sustituya o enmascare antes de compartir el documento.
- Anonimización previa a publicación de actas o declaraciones de organismos públicos: se aplica sobre el texto extraído y se revisan las etiquetas antes de publicar.
- Procesamiento en el navegador del usuario: al distribuirse como ONNX INT8 para Transformers.js, permite etiquetar documentos localmente sin enviar el contenido a un servidor, lo que encaja con requisitos de privacidad.
- Capa complementaria a reglas y listas de palabras: la model card indica que en Sladd el modelo es una de tres capas, y aporta detección de entidades sin forma fija (nombres, información de salud en texto corrido) que las reglas no capturan.
- Clasificación de expedientes y referencias: la etiqueta CASE_ID permite localizar números de caso y referencias, aunque con el caveat de confusión con PHONE documentado por el autor.
- Filtrado previo en pipelines de OCR de documentos escaneados: se ejecuta sobre el texto OCR y marca candidatos a PII para revisión humana, teniendo en cuenta que los errores de OCR se propagan a las etiquetas.
- Evaluación comparativa interna frente a sladd-ner-v4: al conservarse como modelo de respaldo, sirve para comparar detecciones y como fallback en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB y el artefacto principal es un ONNX cuantizado a INT8, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible. Al estar orientado a Transformers.js y a ejecución en navegador, el caso de uso previsto es CPU (incluido WebAssembly/WebGPU en el navegador) más que GPU de datacenter.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM dado el tamaño del artefacto INT8, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: Transformers.js (`pipeline('token-classification', ..., { dtype: 'q8' })`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación de tokens no encaja en servidores de inferencia generativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sladd-ner-v3 | no disponible (BERT base, ONNX INT8) | no disponible | NER / PII en noruego | other (sladd-ner-v3, derechos reservados sobre los cambios) | Hugging Face, solo ONNX |
| NbAiLab/nb-bert-base-ner | no disponible (BERT base) | no disponible | NER en noruego (NorNE) | CC BY 4.0 | Hugging Face |
| sladd-ner-v4 | no disponible | no disponible | NER / PII en noruego | no disponible | Hugging Face (modelo principal actual de Sladd) |

Frente a NbAiLab/nb-bert-base-ner, sladd-ner-v3 añade etiquetas específicas de PII administrativa (NATIONAL_ID, ACCOUNT_NUMBER, CASE_ID, HEALTH_INFO, entre otras) y una exportación ONNX INT8 para navegador, pero con licencia restrictiva sobre los cambios y con etiquetado automático sujeto a errores. Frente a sladd-ner-v4, la propia model card indica que v4 detecta mucha más información de salud en texto corrido y es el modelo principal desde el 9 de octubre de 2026.

## Limitaciones y advertencias

- Información de salud: el modelo es débil en esta categoría y pierde gran parte de la información de salud en texto corrido; sladd-ner-v4 detecta bastante más.
- Nombres en mayúsculas: en algunos diseños de documento etiqueta solo una parte del nombre.
- Dominio restringido: está hecho para documentos noruegos de administración pública; otros idiomas y otros tipos de texto quedan fuera de su ámbito previsto.
- Dependencia del texto de entrada: en documentos escaneados, los errores de OCR se propagan a las etiquetas.
- Etiquetado de entrenamiento generado por script: la model card reconoce etiquetas incorrectas, en particular números de expediente marcados como teléfonos.
- Riesgo de falsos negativos y falsos positivos: el modelo puede omitir datos personales y marcar palabras que no lo son; se exige revisión humana antes de compartir o publicar un documento.
- Licencia: los cambios de Sladd reservan todos los derechos y el modelo se publica para que Sladd lo descargue en el navegador del usuario; cualquier otro uso requiere contactar con hakon@sladd.no. Los términos no limitan lo que CC BY 4.0 permite para nb-bert-base-ner por separado.
- El National Library of Norway no participa en Sladd ni respalda el modelo.
- Números de identidad nacional generados aleatoriamente en los datos de plantilla pueden tener dígitos de control válidos y no se sabe si alguno pertenece a personas reales.
- El repositorio contiene una copia duplicada del ONNX en la raíz que Sladd no carga, lo que infla el tamaño descargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SextusEmpericus/sladd-ner-v3
- Licencia del modelo: https://huggingface.co/SextusEmpericus/sladd-ner-v3#license
- sladd-ner-v4: https://huggingface.co/SextusEmpericus/sladd-ner-v4
- Modelo base: https://huggingface.co/NbAiLab/nb-bert-base-ner
- Modelo base del base: https://huggingface.co/NbAiLab/nb-bert-base
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Sitio de Sladd: https://sladd.no
