# Pahaz/oeg-pii-ru-lite-coreml

## Resumen

OEG PII RU Lite Core ML es una conversión a Core ML del modelo OEGtech/oeg-pii-ru-lite, desarrollado por OEG, especializado en la detección de datos personales (PII) en texto en ruso mediante etiquetado de tokens (NER). La conversión la ha realizado Pahaz de forma no oficial y publica los pesos sin modificar, empaquetados como ML Program en precisión float32 para macOS 13 o posterior. El modelo base es un fine-tuning de redmadrobot-rnd/rubert-base-pii-ner, a su vez derivado de ai-forever/ruBert-base, una arquitectura BERT en ruso.

El modelo resuelve la tarea de identificar entidades personales (nombres, direcciones, identificadores, etc.) en transcripciones y textos en ruso para que aplicaciones como Recorder, una app de macOS que oculta datos personales en transcripciones localmente, puedan operar sin enviar datos a la nube. Su relevancia radica en ofrecer inferencia local en Apple Silicon e Intel Mac con la misma salida que el modelo original (107 spans idénticos en 40 textos de prueba), con una ventana de contexto limitada a 512 tokens y 57 etiquetas de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (derivado de ruBert-base, token-classification) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 a 512 tokens |
| Tipos de cuantizacion | float32 (ML Program); el modelo base se etiqueta como cuantizado |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (`model.mlpackage`), junto con `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en la familia BERT, concretamente sobre ai-forever/ruBert-base, afinado por redmadrobot-rnd para NER de PII en ruso y posteriormente por OEG en oeg-pii-ru-lite. La conversión a Core ML mantiene los pesos originales sin cambios y sustituye únicamente el formato: `model.safetensors` se convierte con coremltools 9.0 sobre PyTorch 2.2.2 y transformers 4.46.3. Como ajuste técnico para evitar NaN en precisión reducida, la máscara de atención añade -10000 al padding en lugar del mínimo float32.

No se dispone de datos sobre el volumen de entrenamiento, composición del dataset, procesos de RLHF/DPO ni innovaciones adicionales en la información proporcionada. La salida del modelo son los logits de 57 etiquetas, cuyos nombres aparecen en el `config.json` del modelo original.

## Capacidades

- Detección de entidades personales (PII) en texto en ruso mediante clasificación de tokens con 57 etiquetas.
- Extracción de spans con bordes, etiqueta y puntuación (validado con coincidencia hasta la milésima frente al modelo original en CPU).
- Procesamiento local en macOS (13 o posterior) mediante Core ML, sin dependencia de servicios en la nube.
- Soporte de entradas de 1 a 512 tokens con `input_ids` y `attention_mask`.
- Inferencia determinista en CPU de Intel Mac y Apple Silicon (M3 Max probado).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multimodalidad: es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso

- Ocultación de PII en transcripciones en macOS: la app Recorder descarga este archivo y ejecuta el modelo en local para redactar datos personales antes de almacenar o compartir transcripciones, aprovechando que todo el procesamiento ocurre en el dispositivo.
- Anonimización previa a análisis de datos: un pipeline en Mac puede pasar documentos en ruso por el modelo para enmascarar nombres, direcciones e identificadores antes de enviarlos a sistemas externos o de entrenamiento.
- Cumplimiento normativo en entornos locales: organizaciones que procesan textos en ruso y no pueden enviar datos fuera del equipo pueden integrar el modelo en aplicaciones nativas de macOS con Apache 2.0.
- Detección de fugas de información en registros: procesar logs o notas de soporte en ruso para localizar PII antes de archivarlos o exportarlos.
- Preprocesado para clasificación posterior: usar los spans detectados como entrada de un pipeline de anonimización o de auditoría de privacidad en aplicaciones de escritorio.
- Prototipado de apps de privacidad en Apple Silicon: gracias a la conversión Core ML, un desarrollador puede integrar el modelo en una app Swift sin montar infraestructura de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es funcional: en 40 textos inventados en ruso, la conversión produjo los mismos 107 spans, con los mismos bordes, etiquetas y puntuaciones hasta la milésima que el modelo original, ejecutándose en CPU de un Intel Mac y un Apple Silicon (M3 Max) el 2026-12-28.

## Requisitos de hardware

- Tamaño del archivo: 660.580.882 bytes (aproximadamente 660 MB) en `oeg-pii-ru-lite-0.1.0-fp32.zip`, en precisión float32.
- Ejecución en CPU de Intel Mac y Apple Silicon (M3 Max) verificada; cabe en equipos de consumo con macOS 13 o posterior.
- En GPU AMD se observaron resultados incorrectos en una ejecución larga y correctos en otra, causa desconocida; Recorder ejecuta el modelo solo en CPU.
- No se recomienda el despliegue con vLLM, llama.cpp, Ollama o TGI: el formato es Core ML ML Program, orientado a Core ML en macOS.
- VRAM y latencia/throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pahaz/oeg-pii-ru-lite-coreml | Core ML (conversión de token-classification) | 1-512 tokens | Ruso | Apache 2.0 | Hugging Face, Core ML |
| OEGtech/oeg-pii-ru-lite | Modelo original (token-classification) | no disponible | Ruso | Apache 2.0 | Hugging Face |
| redmadrobot-rnd/rubert-base-pii-ner | BERT fine-tuned para PII en ruso | no disponible | Ruso | no disponible | Hugging Face |
| ai-forever/ruBert-base | BERT base en ruso | no disponible | Ruso | no disponible | Hugging Face |

## Limitaciones y advertencias

- Conversión no oficial: OEG no la ha realizado ni respaldado; los pesos no se han modificado, pero el formato Core ML es responsabilidad de Pahaz.
- Limitada a ruso; no cubre otros idiomas.
- Ventana de contexto máxima de 512 tokens, insuficiente para documentos largos sin segmentación previa.
- No hay datos de sesgo ni de tasas de falsos positivos/negativos en la información disponible.
- Riesgo de resultados incorrectos en GPU AMD; se recomienda ejecutar en CPU.
- Aunque la licencia es Apache 2.0, el modelo deriva de rubert-base-pii-ner y ruBert-base, cuyas condiciones deben verificarse antes de uso comercial.
- El modelo solo emite etiquetas y logits; el enmascarado o redacción de PII debe implementarse por separado.
- Requiere macOS 13 o posterior; no es portable a Linux o Windows en formato Core ML.

## Enlaces

- Hugging Face: https://huggingface.co/Pahaz/oeg-pii-ru-lite-coreml
- Modelo base: https://huggingface.co/OEGtech/oeg-pii-ru-lite
- Modelo previo de NER: https://huggingface.co/redmadrobot-rnd/rubert-base-pii-ner
- Modelo BERT base: https://huggingface.co/ai-forever/ruBert-base
- Aplicación Recorder: https://pahaz.8iq.dev/recorder/
- Repositorio original: no disponible en la información proporcionada
