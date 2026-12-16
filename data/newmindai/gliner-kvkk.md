# newmindai/gliner-kvkk

## Resumen

`newmindai/gliner-kvkk` es una conversión a ONNX del modelo `newmindai/gliner2.5-kvkk-tr-v2`, un modelo de reconocimiento de entidades nombradas (token classification) basado en GLiNER2 y orientado a la detección de datos personales (PII) en textos en turco. Lo publica el usuario `newmindai` bajo licencia Apache 2.0 y su propósito explícito es ejecutarse íntegramente en el navegador del usuario, de modo que el texto no abandone el dispositivo.

La arquitectura subyacente es un encoder mDeBERTa cuantizado a 4 bits con precisión media (`encoder_q4f16.onnx`, 190 MB) más una cabeza de extracción de spans en precisión completa (`head.onnx`, 5 MB). El modelo está especializado en el marco legal turco KVKK (equivalente a la GDPR europea) y define 21 etiquetas de entidades. No es un modelo generativo: no produce texto, solo etiqueta spans sobre una entrada dada.

Su relevancia radica en el despliegue: permite anonimización y detección de PII en cliente, con WebGPU para el encoder y WebAssembly para la cabeza, lo que evita enviar documentos sensibles a servidores externos. La contrapartida es una cobertura imperfecta: el propio autor advierte de que un texto procesado no queda garantizadamente anonimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder mDeBERTa (GLiNER2) + cabeza de spans (span head) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el autor recomienda ventanas de ~150 palabras con 30 de solapamiento y máximo 32 inicios de span por pasada |
| Tipos de cuantizacion | Encoder en 4 bits con precisión media (q4f16); cabeza en precisión completa |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_q4f16.onnx`, `head.onnx`), más `tokenizer.json`, `tokenizer_config.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo es una conversión de `newmindai/gliner2.5-kvkk-tr-v2` (revisión `ed6f23e310bb3353df2ef6d8ba8f54c6be8daf88`) a formato ONNX para inferencia en navegador. La arquitectura sigue el esquema GLiNER2: un encoder transformer (mDeBERTa) que codifica el texto y una cabeza que puntúa pares (etiqueta, candidato de span) mediante `pair_logits`, acompañada de `indices`, `valid` y `null_logits`. El modelo exporta únicamente entidades, sin relaciones.

El pipeline de inferencia documentado es: tokenizar el texto palabra a palabra sin tokens especiales, construir `input_ids` a partir de `manifest.prompt` más los tokens de cada palabra, y pasar al encoder las posiciones de palabra (`word_positions`) y de consulta (`query_positions`). La cabeza devuelve logits por etiqueta y candidato; se descartan las etiquetas cuyo `null_logits` supere 0 y se selecciona, por etiqueta, el mejor conjunto de spans no solapados cuyo sigmoide alcance el umbral. El `manifest.json` incluye los SHA-256 de cada fichero, los tokens del prompt, las 21 etiquetas y el umbral.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO. La model card indica que la exportación en precisión completa reproduce las entidades del modelo original en nueve textos inventados con umbral 0,5, y que una compilación anterior de los ficheros de 4 bits produjo las mismas entidades en Chromium.

## Capacidades

- Detección de entidades nombradas (NER) en turco, con 21 etiquetas orientadas a datos personales bajo el marco KVKK.
- Extracción de spans de entidades; no se exportan relaciones entre entidades.
- Ejecución en navegador: encoder en WebGPU (requiere `shader-f16`) y cabeza en WebAssembly.
- Procesamiento local en el dispositivo, sin envío del texto a servidores.
- Ventana de trabajo recomendada de ~150 palabras con 30 de solapamiento para textos largos.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Anonimización en cliente de documentos empresariales turcos: el modelo detecta nombres, números y otras entidades PII antes de que el texto salga del navegador, lo que encaja con requisitos de minimización de datos.
- Cumplimiento KVKK en formularios web: integrado en una aplicación de navegador, marca campos con datos personales antes de enviarlos a un backend.
- Revisión previa de correos o tickets de soporte: se ejecuta localmente para señalar PII antes de reenviar el contenido a un sistema externo.
- Enmascarado de datasets sintéticos o de prueba: el modelo permite sustituir entidades por marcadores en corpus turcos antes de compartirlos.
- Filtrado de registros en pipelines de logging: un paso previo en WebAssembly/WebGPU reduce la exposición de datos personales en logs.
- Prototipado de herramientas de privacidad sin infraestructura GPU: al ejecutarse en el navegador, no requiere servidor de inferencia ni coste de API.
- Auditoría de documentos en el propio dispositivo del usuario final, útil en escenarios donde el texto no puede abandonar el cliente por política interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente cifras de cobertura en pruebas propias: en Chromium 156 sobre un Mac M4, con patrones numéricos y búsqueda de nombres ya encontrados añadidos, se cubrieron 493 de 497 nombres y números conocidos en 166 documentos empresariales turcos sintéticos, con umbral 0,1. Para documentos reales remite a la model card del modelo original, que reporta un recall estricto del 76,9 % sobre 118 documentos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el encoder q4f16 ocupa 190 MB y la cabeza 5 MB en disco, por lo que el pico de memoria en GPU es del orden de unos cientos de MB.
- GPU recomendadas: no disponibles; el autor solo probó WebGPU en Chromium 156 sobre un Mac M4.
- Compatibilidad con GPU de consumo: el encoder requiere WebGPU con soporte de `shader-f16`; no carga sin WebGPU porque el embedding de 4 bits no tiene kernel de CPU en ONNX Runtime Web.
- Despliegue: ONNX Runtime Web (encoder en WebGPU, cabeza en WebAssembly). En ONNX Runtime Web 1.31.1 la cabeza en WebGPU produjo spans rotos, por lo que se recomienda ejecutarla en WebAssembly.
- Latencia y throughput: no disponibles. No se probó en otras GPU ni en otros navegadores.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de NER o de detección de PII en turco.

## Limitaciones y advertencias

- Cobertura incompleta: el autor advierte de que el modelo omite algunos datos personales, por lo que un texto procesado no queda garantizadamente anonimizado.
- Las cifras de cobertura (493/497) proceden de documentos sintéticos; en documentos reales el recall estricto del modelo original es del 76,9 % sobre 118 documentos.
- Solo se probó en Chromium 156 sobre un Mac M4; no hay validación en otras GPU ni navegadores.
- El encoder no funciona sin WebGPU: el embedding cuantizado a 4 bits carece de kernel de CPU en ONNX Runtime Web.
- La cabeza en WebGPU dio spans rotos en ONNX Runtime Web 1.31.1; debe ejecutarse en WebAssembly.
- Limitado al idioma turco (`tr`); no se documenta soporte multilingüe.
- El modelo solo extrae entidades, sin relaciones.
- La ventana efectiva es reducida (~150 palabras con 30 de solapamiento) y el modelo pondera como máximo 32 inicios de span por pasada; ventanas más largas encontraron menos entidades.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Riesgo de alucinación en el sentido de falsos positivos de entidades: no se documentan tasas de precisión, solo de cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/newmindai/gliner-kvkk
- Modelo base: https://huggingface.co/newmindai/gliner2.5-kvkk-tr-v2
- Repositorio GLiNER2: no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
