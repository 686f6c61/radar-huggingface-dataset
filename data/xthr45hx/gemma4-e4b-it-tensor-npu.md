# xThr45hx/Gemma4-E4B-IT-Tensor-NPU

## Resumen

Gemma4-E4B-IT-Tensor-NPU es una compilación comunitaria de Gemma 4 E4B desarrollada por el usuario xThr45hx, que adapta el modelo multimodal de Google (texto, imagen y audio) para ejecutarse sobre la NPU Tensor de los teléfonos Pixel 8, 9, 10 y 11 sin necesidad de root. El objetivo es llevar la inferencia en dispositivo (on-device) de un modelo de 4.000 millones de parámetros al hardware de aceleración neuronal de Google, aprovechando el formato propietario `.litertlm` y la librería LiteRT-LM.

La build está cuantizada a 4 bits en los pesos (W4A16) con caché KV en int8 y utiliza decodificación especulativa mediante un drafter de 4 capas entrenado para tal fin. Según las mediciones del autor en un Pixel 11 Pro XL, alcanza entre 18 y 22 tokens por segundo en la app Edge Gallery con un contexto máximo de 4.096 tokens, y ocupa entre 2,0 y 2,4 GB de RAM.

Es relevante ahora porque muestra una vía práctica de ejecutar modelos de la familia Gemma 4 con capacidades de visión y audio directamente en la NPU de un smartphone moderno, sin depender de `llama.cpp` ni de servicios en la nube, aunque con advertencias importantes sobre hardware no probado y la naturaleza no oficial del empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio) con drafter MTP de 4 capas para decodificación especulativa |
| Parametros totales | 4.000 millones (E4B) |
| Parametros activos | no disponible |
| Estructura | 42 capas en el modelo principal, 4 en el drafter |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos int4 (W4A16), activaciones int16, KV cache int8; drafter con pesos int8 y cabeza int4; tablas de tokens en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Modelo base | google/gemma-4-E4B-it y google/gemma-4-E4B-it-qat-q4_0-unquantized |
| Libreria | litert-lm |
| Tamano del repo | 15,3 GB |
| Variantes | Una por chip: Tensor G3 (Pixel 8), G4 (Pixel 9), G5 (Pixel 10), G6 (Pixel 11) |

## Arquitectura y entrenamiento

La ficha describe una arquitectura principalmente transformer con 42 capas ejecutadas en la NPU, complementada con un drafter de 4 capas para decodificación especulativa y una cabeza de predicción de tokens. Las tablas de vocabulario y los codificadores de imagen y audio se ejecutan respectivamente en CPU y GPU/CPU, según el reparto por componente indicado por el autor. El reparto permite compartir una única copia de los pesos grandes entre el modelo y el drafter, ahorrando aproximadamente 1,1 GB.

No se detallan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). Esta build es una cuantización/empaquetado sobre los pesos publicados por Google, sin reentrenamiento adicional más allá del drafter ya incluido en el modelo base. Como innovación técnica destacada, se emplea decodificación especulativa con un drafter MTP (multi-token prediction) que llega a duplicar la velocidad de generación.

## Capacidades

- Generación de texto en conversaciones de chat multi-turno hasta 4.096 tokens de contexto.
- Capacidades multimodales: interpretación de imágenes (lectura de carteles, capturas de pantalla) y transcripción de audio (voz a texto con verificación literal según las pruebas del autor).
- Decodificación especulativa con drafter MTP integrada, que mejora el rendimiento de generación.
- Razonamiento sobre matemáticas básicas (con advertencia explícita sobre errores en cálculos).
- Ejecución completamente local en dispositivo en la NPU Tensor, sin conexión a red y sin root.
- Soporte en la app Google Edge Gallery y en LiteRT-LM por línea de comandos.
- Visión y audio conmutables desde la interfaz (recomendado desactivarlos en teléfonos con 8 GB de RAM).

## Casos de uso

- Asistente de chat local en el móvil: el modelo mantiene conversaciones de hasta 4.096 tokens completamente offline sobre la NPU, apropiado para escenarios de privacidad en los que no se quiere enviar texto a la nube.
- Accesibilidad para lectura de carteles y documentos: la pipeline de visión permite fotografiar un texto y transcribirlo o responder preguntas sobre él sin servicios externos, verificado por el autor con lectura de carteles en ambos teléfonos probados.
- Dictado y transcripción de voz: la entrada de audio se procesa en CPU y produce transcripciones literales, útil para notas de voz o dictado de mensajes.
- Análisis de capturas de pantalla con preguntas: según las mediciones del autor, una pregunta sobre una captura que genera 858 tokens se responde a 20,9 tok/s en el Pixel 11 Pro XL.
- Prototipado de apps de IA en Android con la librería LiteRT-LM: la app de muestra TPU de Google y Box incluyen la librería NPU, lo que facilita la integración en aplicaciones propias.
- Investigación en rendimiento de inferencia cuantizada en NPU móvil: la ficha documenta comparativas de tokens por segundo con y sin decodificación especulativa entre 9,0 y 19,6 tok/s en LiteRT-LM 0.20.1, material válido para estudios de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K. Los únicos datos de rendimiento aportados son pruebas funcionales y medidas de velocidad del autor:

| Prueba | Pixel 11 Pro XL (G6) | Pixel 9 Pro XL (G4) |
|---|---|---|
| Chat largo, más de 3.500 tokens | 14/15 respuestas correctas | 15/16 respuestas correctas |
| Recuerda el primer mensaje al final | correcto | correcto |
| Lectura de cartel en imagen | correcto | correcto |
| Transcripción de voz literal | correcto | correcto |
| Coincidencia con precisión completa (512 palabras) | 506/512 | no medido |

Medidas de velocidad en Pixel 11 Pro XL con Edge Gallery 1.0.25 (thinking y decodificación especulativa activadas):

| Escenario | Escritura | Lectura |
|---|---|---|
| Pregunta de texto (281 tokens) | 18,4 tok/s | 164 tok/s |
| Pregunta de voz (192 tokens) | 19,9 tok/s | 212 tok/s |
| Pregunta sobre captura (858 tokens) | 20,9 tok/s | 283 tok/s |

Medidas en LiteRT-LM 0.20.1 con seis preguntas cortas: entre 9,0 y 10,7 tok/s sin decodificación especulativa y entre 13,1 y 19,6 tok/s con ella (una respuesta de 4 tokens fue más lenta, 8,2 tok/s). RAM medida en la app: 2,0 a 2,4 GB.

## Requisitos de hardware

- Hardware objetivo: NPU Tensor de los chips G3 (Pixel 8), G4 (Pixel 9), G5 (Pixel 10) y G6 (Pixel 11).
- Tamaño de archivo por variante: 3,85 GB (G6), 3,81 GB (G5), 3,82 GB (G4 y G3).
- RAM en uso en dispositivo según el autor: 2,0 a 2,4 GB en la app Edge Gallery.
- No funciona en GPU/CPU consumer, ni en `llama.cpp`, ni en navegador, ni en teléfonos que no sean Pixel con soporte Tensor.
- Solo G6 (Pixel 11 Pro XL) y G4 (Pixel 9 Pro XL) han sido probados; las builds G5 y G3 nunca se han ejecutado en sus dispositivos correspondientes.
- Opciones de despliegue: Google Edge Gallery (APK específico por chip, `ai_edge_gallery_app_tensor_g6.apk` o `tensor_g5.apk`), LiteRT-LM CLI desde `/data/local/tmp` sin root, y potencialmente Box y la app de muestra TPU de Google (no probadas por el autor).
- Configuración recomendada: acelerador NPU, máximo 4.096 tokens y decodificación especulativa activada; desactivar imagen y audio en teléfonos con 8 GB de RAM.
- Latencia y throughput: hasta 18-22 tok/s de generación en Pixel 11 Pro XL, hasta 283 tok/s de lectura; siempre esperar valores menores con el teléfono caliente.

## Comparativa con modelos similares

No hay datos comparativos publicados frente a otras builds en la información disponible. Como referencias del mismo modelo, esta build se apoya en google/gemma-4-E4B-it (pesos oficiales sin cuantizar) y google/gemma-4-E4B-it-qat-q4_0-unquantized (variante QAT de Google). El empaquetado comunitario paralelo más habitual, no presente en la información, sería la ejecución de Gemma 4 con `llama.cpp` en CPU/GPU, aunque esta build está restringida a la NPU Tensor. Los datos comparativos numeric con esos modelos no están disponibles.

## Limitaciones y advertencias

- Build comunitaria de xThr45hx, no oficial ni avalada por Google; la licencia Apache 2.0 del repositorio no garantiza que los pesos subyacentes de Gemma tengan el mismo régimen que en el modelo base original.
- Los archivos G5 (Pixel 10) y G3 (Pixel 8) nunca han sido ejecutados en sus dispositivos objetivo: pueden no funcionar o funcionar mal.
- La build G3 reutiliza los programas de la G4; solo cambian etiquetas de chip, sumas de comprobación y nombres, lo cual es un riesgo adicional.
- La decodificación especulativa altera el fraseo de respuestas largas: en 16 de 28 respuestas hubo alguna diferencia, aunque el autor indica que en 15 de esos 16 casos la alternativa era casi equivalente.
- Tasa de error matemático observada: 1 de 15 respuestas erróneas en chat largo en Pixel 11 y 1 de 16 en Pixel 9, ambos en el mismo cálculo (1,6 horas respondido como 1 y 1,2); revisar siempre cálculos.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o agentes multi-paso complejos.
- Solo funciona en teléfonos Pixel con NPU Tensor; no hay soporte en otros SoC ni en `llama.cpp` ni navegador.
- El rendimiento medido por el autor es con el teléfono en frío y cargando; en caliente se degrada.
- No hay información detallada sobre idiomas soportados en la ficha (aunque el modelo base Gemma suele ser multilingüe, este empaquetado no lo detalla).
- El APK de Play Store y el APK genérico de Edge Gallery no incluyen la librería NPU necesaria y no funcionan con estos archivos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/xThr45hx/Gemma4-E4B-IT-Tensor-NPU
- Releases de Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Repositorio Box: https://github.com/jegly/Box/releases
- App de muestra TPU (LiteRT): https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/google/sample_app_tpu
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
