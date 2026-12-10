# Suarify/kucing-tts-elena-0.2

## Resumen

Kucing TTS: Elena es un modelo compacto de sintesis de voz (text-to-speech) para malayo, desarrollado por Suarify como parte de la serie Kucing TTS. Se distribuye como un unico fichero ONNX cuantizado en int8 de 8,46 MB (aproximadamente 7,9 millones de pesos), pensado para ejecutarse en el navegador mediante WebGPU o WASM, o en un solo hilo de CPU en Node.js y Python. La voz Elena es una voz femenina calmada y clara que actua como hablante por defecto de la serie.

El modelo resuelve el problema de la sintesis de voz en malayo en entornos con recursos muy limitados: no requiere GPU dedicada ni infraestructura de servidor, y su huella de disco completa (pesos, G2P, configuracion y codigo de inferencia) ronda los 8,7 MB. Esto lo hace adecuado para aplicaciones web, dispositivos embebidos y prototipos donde el coste de despliegue es un factor critico.

La relevancia actual del modelo radica en su enfoque de eficiencia extrema combinada con una licencia Apache 2.0 permisiva, en un ecosistema donde la mayoria de los TTS de calidad requieren modelos de cientos de megabytes o gigabytes. No obstante, es un modelo independiente de Suarify, no un producto oficial de Kitten TTS, y su calidad esta explicitamente limitada: no es calidad de estudio y su front-end de texto es un G2P basado en reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con cabecera source-filter estilo Paradee; decoder basado en ONNX; front-end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS; el texto largo se trocea en chunks) |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |
| Frecuencia de muestreo | 24 kHz |
| Tamano del fichero | 8.456.419 bytes (8,46 MB / 8,06 MiB) |
| Tamano del repo | Aproximadamente 8,7 MB (incluye G2P, config y codigo) |
| Tarea | Text-to-speech (style_text_to_speech_2) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de sintesis de voz con un decoder definido como cabecera source-filter estilo Paradee. El front-end de texto es un G2P (grapheme-to-phoneme) basado en reglas desarrollado por el propio proyecto, especifico para malayo. Los pesos se exportan a ONNX con cuantizacion int8 y constantes en fp16, junto con bases DFT generadas, lo que permite la ejecucion en WebGPU y WASM sin operaciones en float64.

El entrenamiento se realizo sobre audio de un profesor (teacher) en malayo clonado con Chatterbox; la unica referencia tomada de Kitten TTS 2 Eleanor fue audio de referencia sintetizado a partir de su vector de voz pico-en bajo licencia Apache 2.0. El autor declara explicitamente que no se incluyen pesos, codigo ni vectores de voz de Kitten TTS. La version 0.2 mantiene los pesos de la 0.1 sin cambios y solo modifica el grafo para hacerlo compatible con WebGPU (sin operaciones float64, limites de slice int64 acotados). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Sintesis de voz en malayo a partir de texto, con salida en float32 a 24 kHz.
- Voz femenina calmada y clara (Elena) como hablante por defecto de la serie Kucing TTS.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python en un solo hilo de CPU.
- Conversion de texto a fonemas mediante G2P basado en reglas para malayo.
- Troceado automatico de texto largo en chunks para sintesis.
- API sencilla en Python (`Kucing.from_pretrained(...)`) y JavaScript (`speak(...)`).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de contenido web en malayo: integracion en el navegador mediante WebGPU o WASM para leer articulos o notificaciones en voz alta sin enviar texto a un servidor, gracias a su tamano de 8,46 MB y su ejecucion local.
- Asistentes de voz para aplicaciones moviles o de escritorio en malayo: el modelo cabe en el presupuesto de recursos de un dispositivo embebido y puede ejecutarse en un solo hilo de CPU, lo que simplifica la integracion en apps ligeras.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en malayo en tiempo real (aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime) para lectores de pantalla y sistemas de navegacion por voz.
- Prototipado rapido de interfaces conversacionales: la API de Python y JavaScript permite generar audio de prueba en pocas lineas, util para validar flujos de voz antes de invertir en modelos de mayor calidad.
- Generacion de avisos y mensajes pregrabados en malayo: sintesis por lotes de frases cortas (saludos, alertas, instrucciones) en pipelines de CI/CD o tareas programadas en Node.js, con un coste de computo minimo.
- Educacion y aprendizaje de malayo: reproduccion de frases y vocabulario con una voz clara para materiales didacticos, aceptando las limitaciones de pronunciacion de nombres y prestamos del ingles.
- Demos y espacios de Hugging Face: el modelo se ejecuta en el navegador sin backend, lo que permite desplegar demos interactivas de TTS en Spaces con recursos gratuitos.

## Benchmarks y rendimiento

Medido con Whisper large-v3 sobre 40 frases en malayo no vistas en entrenamiento, solo para la voz Elena:

| Metrica | Estudiante (Elena) | Profesor (referencia) |
|---|---|---|
| CER medio | 8,43% | 11,64% |
| CER mediana | 4,0% | 4,85% |

| Metrica de velocidad | Valor |
|---|---|
| Throughput en 1 hilo de CPU (ONNX Runtime) | Aproximadamente 24x tiempo real |
| Throughput en navegador (WASM) | Aproximadamente 4,4x tiempo real |

No se han publicado resultados de UTMOS ni de pruebas de escucha humana. El CER se mide con transcripcion de Whisper, que es un proxy imperfecto de la escucha humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ONNX int8 de 8,46 MB puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecucion en navegador; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; el requisito principal es memoria RAM del orden de decenas de megabytes.
- Opciones de despliegue: ONNX Runtime (Python, Node.js), navegador con WebGPU o WASM, y el paquete `@suarify/kucing-tts` para JavaScript.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en navegador con WASM, segun mediciones del autor sobre la voz Elena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kucing TTS: Elena 0.2 | Aproximadamente 7,9M | No aplica | Malayo | Apache 2.0 | ONNX int8 | 8,46 MB, ejecucion en navegador y CPU |
| Kitten TTS 2 (Eleanor, referencia) | No disponible | No aplica | Ingles (pico-en) | Apache 2.0 | No disponible | Fuente del audio de referencia; no se incluyen sus pesos |
| Chatterbox (clonacion usada para el teacher) | No disponible | No aplica | No disponible | No disponible | No disponible | Usado para generar el audio del profesor en malayo |

No se dispone de datos publicados de otros modelos TTS en malayo en la informacion proporcionada para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Calidad no de estudio: el propio autor indica que el modelo no es de calidad profesional.
- Pronunciacion imperfecta de nombres, acronimos y prestamos del ingles debido al G2P basado en reglas.
- No hay puntuacion publicada de code-switching (mezcla de idiomas).
- El troceado de texto largo puede alterar el ritmo de la sintesis.
- El CER se midio con Whisper large-v3, un proxy imperfecto de la percepcion humana; no hay pruebas de escucha humana ni UTMOS.
- Solo soporta malayo; no es multilingue.
- Es un modelo independiente de Suarify, no afiliado ni respaldado por los autores de Kitten TTS.
- Licencia Apache 2.0 permisiva para uso comercial, pero se recomienda indicar que la voz es sintetica al usarla, segun pide el autor.
- Alucinacion en el sentido de texto generado no aplica (es TTS), pero si puede producir pronunciaciones erroneas o prosodia irregular en textos complejos.
- El repo figura con tamano de 0.0 GB en los metadatos de Hugging Face, aunque la model card indica aproximadamente 8,7 MB; posible inconsistencia en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-0.2
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-web
