# udgamlabs/shruti-assamese

## Resumen

Shruti Assamese es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado específicamente para transcribir conversaciones en asamés que incorporan palabras en inglés (code-switching). Forma parte de la familia Shruti, que cubre once idiomas indios, y se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi, con un reentrenamiento completo de los pesos sobre habla asamés e inglesa y la incorporación de 700 piezas de vocabulario asamés. Con aproximadamente 56 millones de parámetros (55.875.913, 8 capas de encoder y 8 de decoder, anchura 512), el modelo se distribuye en un archivo de 29,7 MB con pesos de 4 bits y activaciones de 8 bits para el motor Cactus.

La propuesta de valor del modelo es su eficiencia extrema: funciona en un teléfono, un portátil o un navegador, sin servidor y sin conexión a internet. En un Samsung Galaxy F62 de 2021 transcribe aproximadamente 11 veces más rápido que en tiempo real usando 64 MB de memoria. El modelo produce asamés en escritura asamés (con sus propios caracteres ৰ y ৱ) y mantiene más de la mitad de las palabras inglesas en caracteres latinos, lo que refleja el habla real de la región.

El modelo es relevante porque demuestra que un ASR de menos de 60M de parámetros puede superar en su dominio específico a modelos mucho mayores: según la model card, obtiene un WER de 30,2 en conversaciones reales de asamés con code-switching, frente a 37,9 de SraVaani-1.0 y 39,8 de IndicConformer-600M, modelos aproximadamente 86 y 31 veces más grandes respectivamente. La licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas encoder + 8 capas decoder, anchura 512), basado en Cactus Whistle |
| Parámetros totales | Aproximadamente 56M (55.875.913) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de cualquier longitud según la model card) |
| Tipos de cuantización | 4 bits (pesos) con activaciones de 8 bits en formato .cact; se incluye versión fp32 en safetensors (no probada) |
| Idiomas soportados | Asamés (as), inglés (en), y asamés mezclado con inglés |
| Licencia | Apache-2.0 (modelo); ver términos de los datos de entrenamiento |
| Formato de pesos | .cact (motor Cactus), safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Assamese es un transformer encoder-decoder de 56M de parámetros con 8 capas de encoder y 8 de decoder y anchura 512. Se construye sobre Shruti Hindi, que a su vez deriva de Cactus Whistle (Apache-2.0). Udgam Labs retrenó todos los pesos sobre habla asamés e inglesa y añadió 700 piezas de vocabulario asamés al tokenizador. El modelo está optimizado para el motor de inferencia Cactus, con pesos de 4 bits y activaciones de 8 bits que permiten su despliegue en dispositivos de recursos limitados (nativo y WebAssembly).

Los datos de entrenamiento provienen de cinco fuentes: ai4bharat/IndicVoices, SPRINGLab/SPRING_INX_Assamese_R1, SPRINGLab/SPRING_INX_Assamese_R2, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card advierte que dos de estas fuentes no especifican licencia. No se detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la eficiencia: un modelo de 29,7 MB que funciona íntegramente en el dispositivo, sin servidor ni conexión, con un motor propio (Cactus) que soporta ejecución nativa y en navegador vía WebAssembly.

## Capacidades

- Transcripción de voz a texto en asamés e inglés, con detección automática del idioma.
- Manejo de code-switching asamés-inglés: produce asamés en escritura asamés y mantiene palabras inglesas en caracteres latinos cuando el modelo las conserva en inglés.
- Salida en escritura asamés nativa, incluyendo caracteres propios como ৰ y ৱ.
- Entrada de audio de 16 kHz de cualquier longitud.
- Ejecución en dispositivo (on-device) sin conexión a internet, en teléfono, portátil o navegador.
- Inferencia en tiempo real: aproximadamente 11 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021 con 64 MB de memoria.
- Soporte de WebAssembly para despliegue en páginas web.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio de salida; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y conversaciones informales en asamés con mezcla de inglés: el modelo maneja code-switching de forma nativa y mantiene términos ingleses en caracteres latinos, lo que reduce la corrección manual en entornos bilingües reales.
- Subtitulado y actas de reuniones en oficinas de Assam: al ejecutarse offline en un portátil, permite transcribir sin depender de conectividad ni de servicios en la nube, algo crítico en zonas con internet limitado.
- Aplicaciones móviles de accesibilidad para personas con discapacidad auditiva: el archivo de 29,7 MB y el consumo de 64 MB de memoria permiten integrarlo en apps Android sin penalizar el rendimiento del dispositivo.
- Transcripción en navegador mediante WebAssembly: sitios web de servicios públicos o educativos pueden ofrecer transcripción de audio asamés sin enviar datos a un servidor, mejorando la privacidad.
- Digitalización de archivos orales y entrevistas de campo: investigadores que recogen testimonios en asamés pueden transcribir en el dispositivo durante el trabajo de campo, sin conexión.
- Atención al cliente en centros de llamadas locales: el modelo puede transcribir conversaciones de soporte en asamés e inglés para generar registros y análisis de calidad, ejecutándose en hardware modesto.
- Herramientas educativas para aprendizaje de idiomas: la transcripción con preservación de palabras inglesas en latín facilita materiales didácticos bilingües para estudiantes de Assam.

## Benchmarks y rendimiento

Datos de la model card (WER en %, menor es mejor; mismas grabaciones y evaluador para todos los modelos; Shruti Assamese medido en su motor on-device en un Mac el 2 de noviembre de 2026). FLEURS tiene 200 clips; DiarBench, 84 turnos de 19 conversaciones.

| Benchmark | Shruti Assamese | SraVaani-1.0 | IndicConformer-600M | Conversión comunitaria int8 de IndicConformer asamés (198,8 MB) |
|---|---|---|---|---|
| DiarBench (conversaciones reales, palabras inglesas contadas solo si van en letras inglesas) | 30,2 | 37,9 | 39,8 | 42,5 |
| DiarBench (referencia nativa) | 43,2 | 25,9 | 29,1 | 35,3 |
| FLEURS (asamés leído) | 35,1 | 20,2 | 21,9 | 24,3 |

La model card señala que, frente a la referencia nativa en los mismos turnos, SraVaani-1.0 e IndicConformer-600M van por delante (25,9 y 29,1 frente a 43,2), y también en asamés leído (FLEURS 20,2 y 21,9 frente a 35,1). El resultado favorable de Shruti Assamese se obtiene bajo el criterio de contar palabras inglesas solo cuando aparecen en letras inglesas. Ningún lector nativo de asamés ha revisado aún la salida del modelo.

## Requisitos de hardware

- VRAM/memoria estimada: 64 MB de memoria en el dispositivo durante la inferencia (medido en un Samsung Galaxy F62).
- Tamaño del modelo: 29,7 MB en formato .cact (4 bits); se incluye un archivo fp32 safetensors de tamaño no especificado (no probado).
- GPU recomendadas: no requiere GPU; está diseñado para CPU en teléfonos, portátiles y navegadores.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.), aunque no es su objetivo; también en dispositivos móviles y navegadores.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute`, binario `cactus` para línea de comandos, y build `wasm/` para navegador.
- Latencia y throughput: aproximadamente 11 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021.
- Nota: el paquete Python `cactus-compute` envía recuentos de uso anónimos por defecto; se desactiva con `CACTUS_TELEMETRY=0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto | WER DiarBench (criterio letras inglesas) | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Shruti Assamese | ~56M | 29,7 MB (.cact) | Audio de cualquier longitud | 30,2 | 35,1 | Apache-2.0 | Hugging Face, on-device |
| SraVaani-1.0 | ~1.700M (31 veces mayor) | No disponible | No disponible | 37,9 | 20,2 | No disponible | No disponible en la información |
| IndicConformer-600M | ~600M (86 veces mayor) | No disponible | No disponible | 39,8 | 21,9 | No disponible | AI4Bharat |
| IndicConformer asamés int8 (comunidad) | ~600M | 198,8 MB | No disponible | 42,5 | 24,3 | No disponible | Conversión comunitaria |

## Limitaciones y advertencias

- El resultado favorable en DiarBench depende del criterio de contar palabras inglesas solo cuando van en letras inglesas; frente a la referencia nativa, los modelos mayores obtienen mejor WER (25,9 y 29,1 frente a 43,2).
- En asamés leído (FLEURS), Shruti Assamese obtiene peor WER (35,1) que SraVaani-1.0 (20,2) e IndicConformer-600M (21,9).
- Ningún lector nativo de asamés ha revisado la salida del modelo; la calidad percibida por hablantes nativos no está validada.
- La model card documenta errores reales en ejemplos: "চাহখিনি" transcrito como "জাহখিনি" y "flush" como "flash"; los resultados pueden variar entre el motor nativo y el de navegador.
- Dos de las fuentes de datos de entrenamiento no especifican licencia, lo que puede afectar al uso comercial pese a que el modelo sea Apache-2.0.
- El archivo fp32 safetensors incluido no ha sido probado por los autores.
- El modelo solo cubre asamés e inglés; otros idiomas tienen sus propios modelos Shruti.
- Riesgo de sesgo y alucinación no cuantificado en la información disponible; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones e inserciones en la transcripción.
- El paquete Python envía telemetría anónima por defecto; debe desactivarse explícitamente en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-assamese
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en navegador (Udgam Labs): https://udgamlabs.com/models/shruti/assamese
- Código y ejemplos (GitHub): https://github.com/udgamlabs/shruti/blob/main/docs/assamese.md
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Cactus Whistle (Cactus Compute): https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Familia Shruti: Marathi (https://huggingface.co/udgamlabs/shruti-marathi), Tamil (https://huggingface.co/udgamlabs/shruti-tamil), Bengali (https://huggingface.co/udgamlabs/shruti-bengali), Telugu (https://huggingface.co/udgamlabs/shruti-telugu), Gujarati (https://huggingface.co/udgamlabs/shruti-gujarati), Odia (https://huggingface.co/udgamlabs/shruti-odia), Kannada (https://huggingface.co/udgamlabs/shruti-kannada), Urdu (https://huggingface.co/udgamlabs/shruti-urdu), Malayalam (https://huggingface.co/udgamlabs/shruti-malayalam)
- Paper de referencia citado en los tags (arXiv:2310.14654): https://arxiv.org/abs/2310.14654
