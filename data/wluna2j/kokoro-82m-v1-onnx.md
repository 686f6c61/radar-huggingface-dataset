# wluna2j/kokoro-82m-v1-onnx

## Resumen
Kokoro-82M v1.0 (ONNX, 8 bits) es una exportación en formato ONNX del modelo de síntesis de voz hexgrad/Kokoro-82M, con 82 millones de parámetros. Lo publica el usuario wluna2j como réplica del export de onnx-community (revisión `1939ad2a8e416c0acfeecc08a694d14ef25f2231`), e incluye los ficheros de licencia y una revisión fija para reproducibilidad. El objetivo es ejecutar text-to-speech en CPU con ONNX Runtime y NumPy, sin depender de PyTorch.

El modelo recibe una cadena de fonemas (no texto) y devuelve una forma de onda a 24 kHz. Cada fichero de voz (`.bin`, 522 KB, float32, forma 510 x 256) actúa como tabla de estilos para controlar el timbre, y el parámetro `speed` permite ajustar la velocidad de locución. Con pesos de 8 bits y un total de 86–92 MB por variante, es una opción muy ligera para despliegues en dispositivos con recursos limitados.

Su relevancia actual radica en la combinación de tamaño reducido (82 M), licencia Apache 2.0, soporte multilingüe declarado para 8 idiomas y un grafo ONNX sencillo (tres entradas y una salida) que facilita la integración en aplicaciones locales, navegadores o servicios con presupuesto de cómputo y memoria muy ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico neuronal exportado a ONNX (la model card original cita StyleTTS2; la ficha no detalla la arquitectura interna) |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto de texto: máximo 510 fonemas por llamada (entrada de hasta 512 ids con 0 en los extremos) |
| Tipos de cuantizacion | 8 bits (pesos en `model_quantized.onnx`, 92 MB) y 8 bits con activaciones de 16 bits (`model_q8f16.onnx`, 86 MB) |
| Idiomas soportados | en, ja, zh, es, fr, hi, it, pt |
| Licencia | Apache 2.0 (incluye avisos para StyleTTS2-MIT y atribución de audio CC BY en NOTICE) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, `onnx/model_q8f16.onnx`), tokenizer en `tokenizer.json` y voces en `voices/<nombre>.bin` (float32) |
| Tamaño del repositorio | 0,2 GB |
| Frecuencia de salida | 24 kHz (float32, forma `[1, num_samples]`) |

## Arquitectura y entrenamiento
El repositorio no documenta el entrenamiento del modelo: no hay datos sobre número de tokens, composición del dataset, ni si se empleó RLHF o DPO. La model card indica que se trata de una réplica sin modificar del export publicado por onnx-community, y que la licencia incluye la atribución de audio CC BY listada por la model card original de hexgrad/Kokoro-82M. La arquitectura citada en el fichero de licencia es StyleTTS2.

El grafo ONNX expone tres entradas —`input_ids` (int64, `[1, sequence_length]`, ids de fonema con 0 en ambos extremos, máximo 512), `style` (float32, `[1, 256]`) y `speed` (float32, `[1]`, con 1.0 como velocidad normal)— y una salida `waveform` (float32, `[1, num_samples]` a 24 kHz). La fila de la tabla de estilo que se usa es `len(phonemes) - 1`. La variante `model_q8f16.onnx` mantiene pesos de 8 bits pero activaciones de 16 bits, con aproximadamente el doble de velocidad y una fidelidad ligeramente inferior.

## Capacidades
- Síntesis de voz (text-to-speech) a partir de cadenas de fonemas, con salida de audio a 24 kHz.
- Control de timbre mediante ficheros de voz (`voices/<nombre>.bin`) y de velocidad mediante la entrada `speed`.
- Ejecución en CPU con ONNX Runtime y NumPy, sin PyTorch.
- Soporte multilingüe declarado en la metadata para en, ja, zh, es, fr, hi, it y pt. La fonemización de cada idioma es un paso externo que no forma parte del repositorio.
- Gestión de textos largos mediante segmentación en fronteras de frase (límite de 510 fonemas por llamada).
- No incluye tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso
- Locución de artículos y boletines en dispositivos de bajos recursos: el modelo ejecuta en CPU con ONNX Runtime y ocupa menos de 100 MB por variante, por lo que puede integrarse en un servidor pequeño o en un cliente local para convertir texto segmentado en fonemas y generar audio a 24 kHz.
- Asistentes de voz embebidos en aplicaciones de escritorio o móviles: al no requerir PyTorch ni GPU, el grafo ONNX se integra en aplicaciones nativas con ONNX Runtime y permite respuestas habladas con latencia baja.
- Lectura de notificaciones y contenido dinámico en sistemas IoT o Raspberry Pi: el tamaño reducido (86–92 MB) y la ejecución en CPU hacen viable la síntesis en hardware con poca memoria y sin acelerador.
- Generación de audiolibros y podcasts con voces consistentes: el control de estilo mediante tablas `voices/<nombre>.bin` y el parámetro `speed` permiten fijar un timbre y ajustar la cadencia para narraciones largas divididas por frases.
- Accesibilidad y lectura de pantalla multilingüe: la metadata declara 8 idiomas, útil para aplicaciones que leen interfaces o documentos en varios idiomas, siempre que se aporte un fonemizador adecuado para cada uno.
- Prototipado rápido en notebooks o entornos sin GPU: el despliegue con ONNX Runtime y NumPy reduce la huella de dependencias frente a un stack completo de PyTorch, lo que simplifica la evaluación de voces y la generación de muestras de prueba.
- Servicios de atención telefónica o mensajes pregrabados de bajo presupuesto: la variante `model_q8f16.onnx` aporta aproximadamente el doble de velocidad con una fidelidad algo menor, adecuada cuando prima el tiempo de generación sobre la calidad máxima.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica de forma cualitativa que la variante `q8f16` es aproximadamente el doble de rápida que `model_quantized.onnx`, con una fidelidad ligeramente inferior; no se aportan cifras de latencia, throughput, MOS ni métricas objetivas de calidad.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño de los ficheros (92 MB para `model_quantized.onnx` y 86 MB para `model_q8f16.onnx`) da una cota inferior de memoria, pero la memoria total en ejecución (activaciones, buffers de ONNX Runtime y audio) no se detalla.
- GPU recomendadas: no disponibles. El modelo está pensado para ejecutarse en CPU con ONNX Runtime; no se listan GPU concretas.
- Ejecución en GPU de consumo: no se indica compatibilidad ni rendimiento en GPU de consumo.
- Opciones de despliegue: ONNX Runtime con NumPy, ejecución en CPU sin PyTorch. No se documentan integraciones con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles; solo se afirma que `model_q8f16.onnx` es aproximadamente el doble de rápido que `model_quantized.onnx`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| wluna2j/kokoro-82m-v1-onnx (esta ficha) | 82 M | Hasta 510 fonemas por llamada | en, ja, zh, es, fr, hi, it, pt (declarados) | Apache 2.0 | ONNX, ONNX Runtime en CPU | Réplica fija del export de onnx-community; 0 descargas y 0 likes en el momento de la consulta |
| hexgrad/Kokoro-82M | 82 M | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (según el campo `license` del modelo base) | Modelo base original | Es el modelo base declarado; la información detallada de su ficha no se ha proporcionado |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82 M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | ONNX | Export original del que esta ficha es una réplica sin modificar (revisión `1939ad2a8e416c0acfeecc08a694d14ef25f2231`) |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias
- La entrada no es texto: el modelo espera una cadena de fonemas y descarta los caracteres que no estén en `model.vocab`. La fonemización de cada idioma es un paso externo que no se incluye en el repositorio.
- Límite de 510 fonemas por llamada (512 ids incluyendo los 0 en los extremos); los textos más largos deben segmentarse en fronteras de frase.
- La longitud máxima de entrada puede truncar o fragmentar audios si la segmentación se hace mal, con riesgo de cortes o entonación inconsistente en los bordes.
- Riesgo de alucinación y sesgos: la model card no documenta sesgos conocidos ni evaluaciones de calidad por idioma; la fidelidad de la variante `q8f16` es explícitamente inferior a la de `model_quantized.onnx`.
- Licencia Apache 2.0, pero el repositorio incluye `LICENSE.StyleTTS2-MIT` y `NOTICE` con atribución de audio CC BY del modelo original; conviene revisar estas condiciones antes de un uso comercial o de redistribución.
- Repositorio con 0 descargas y 0 likes y creado/actualizado el 1 de enero de 2027: es una réplica de terceros sin histórico de mantenimiento, por lo que se recomienda fijar la revisión y comprobar la integridad frente al export original de onnx-community.
- No se publican benchmarks, mediciones de latencia ni requisitos de memoria en ejecución, de modo que las cifras de rendimiento en producción deben medirse en el entorno objetivo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/wluna2j/kokoro-82m-v1-onnx
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Export original de ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
