# Suarify/kecil-sean2-malay

## Resumen

kecil-sean2-malay es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado a la generación de voz de un único hablante en bahasa melayu (malayo). El modelo forma parte del proyecto KecilTTS y produce audio mono a 24 kHz a partir de texto en malayo, incluyendo un front-end propio con G2P (grafema a fonema) para malayo, normalizador de texto y léxicos.

Con un peso de 34,8 MB en fp32 (8,5 MB en int8), es un modelo muy ligero pensado para despliegue en entornos con recursos limitados, como servicios de atención al cliente, sistemas de respuesta por voz o aplicaciones embebidas. Su relevancia radica en cubrir el malayo, un idioma con menos recursos que el inglés o el español, con métricas publicadas de error de carácter (CER) en distintos escenarios.

La información disponible es escasa: no se detalla la arquitectura interna, el número de parámetros, la licencia exacta ni los datos de entrenamiento. Las métricas publicadas en la model card se centran en la calidad de la síntesis por tipo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de TTS, KecilTTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (model.onnx, 34,8 MB) e int8 (model_int8.onnx, 8,5 MB) |
| Idiomas soportados | Bahasa melayu (malayo); mal rendimiento en inglés y code-switching |
| Licencia | no disponible (sujeto a los términos del repositorio) |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (no se especifica si es un transformer, un modelo acústico tipo VITS, un vocoder neuronal o una combinación). Se indica que el paquete incluye un front-end (`kecil_tts/`) con G2P para malayo, normalizador de texto, léxicos y runtime, y que el grafo ONNX incorpora una ganancia fija de x1,35 (+2,61 dB), lo que sitúa la salida en torno a -36,9 dBFS RMS / -37,2 LUFS.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el hablante utilizado ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la integración de la normalización de ganancia en el propio grafo.

## Capacidades

- Síntesis de voz (text-to-speech) de un único hablante en bahasa melayu a 24 kHz, salida mono float32.
- Front-end de G2P para malayo, normalizador de texto y léxicos incluidos en el paquete.
- Buena calidad en conversación en malayo (CER 0,055) y en números (CER 0,096).
- Rendimiento aceptable en líneas cortas de servicio al cliente.
- Ejecución mediante ONNX Runtime con control de hilos (`threads=2` en el ejemplo).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Soporte multilingüe limitado: el inglés y los préstamos léxicos obtienen CER 0,202, y las frases con code-switching CER 0,325.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede generar respuestas habladas en malayo para líneas cortas de servicio, donde la model card indica buen rendimiento, integrándose en un sistema de IVR con ONNX Runtime.
- Anuncios y avisos de transporte: la model card incluye como ejemplo la lectura de horarios de vuelo ("Penergangan berlepas..."), lo que lo hace adecuado para locuciones de aeropuertos, estaciones o megafonía con números y horas.
- Asistentes de voz embebidos: con 34,8 MB en fp32 y 8,5 MB en int8, puede desplegarse en dispositivos con poca memoria, como Raspberry Pi o sistemas Android locales.
- Sistemas de accesibilidad: lectura en voz alta de texto en malayo para aplicaciones de lectura de pantalla o notificaciones, aprovechando el normalizador de texto incluido.
- Mensajes de confirmación en comercio electrónico: generación de confirmaciones de pedido o recordatorios con números (CER 0,096 en números) para llamadas o mensajes de voz.
- Prototipado de interfaces conversacionales: el CLI `infer.py` y la API Python permiten generar muestras WAV rápidamente para evaluar la calidad antes de integrar el modelo en producción.
- Contenido educativo en malayo: narración de textos breves o ejercicios, siempre que se evite el code-switching con inglés, donde el modelo rinde peor.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de error de carácter (CER) por tipo de texto:

| Escenario | CER |
|---|---|
| Conversación en bahasa melayu | 0,055 |
| Números | 0,096 |
| Inglés / préstamos léxicos | 0,202 |
| Frases con code-switching | 0,325 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo fp32 ocupa 34,8 MB y el int8 8,5 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime. Cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) puede ejecutarlo, aunque el cuello de botella será el front-end G2P y el runtime, no el modelo.
- Cabe en GPU consumer: sí, en cualquier modelo, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (con configuración de hilos), CLI `infer.py` y API Python `KecilTTS`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput: no disponibles. El ejemplo usa `threads=2`, lo que sugiere ejecución en CPU con paralelismo limitado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no menciona alternativas de TTS en malayo ni ofrece comparaciones con otros sistemas. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Rendimiento deficiente en inglés y préstamos léxicos (CER 0,202) y especialmente en frases con code-switching (CER 0,325).
- Dificultades con nombres raros, marcas y números largos, según la propia model card.
- Textura robótica en algunas palabras.
- La cuantización int8 (8,5 MB) no está probada como equivalente en calidad a fp32; la model card recomienda fp32.
- La salida tiene un nivel bajo (-36,9 dBFS RMS / -37,2 LUFS) por la ganancia fija x1,35 del grafo; puede requerir ganancia adicional aguas abajo.
- Licencia no disponible explícitamente; la model card remite a los términos del repositorio y restringe el uso a aplicaciones legítimas de voz, prohibiendo suplantación o fraude.
- Riesgo de uso indebido para clonación de voz o fraude, aunque el modelo es de un único hablante.
- No se documentan sesgos conocidos ni limitaciones de contexto (no aplica a un modelo TTS).
- Para producción, conviene validar la calidad en el dominio concreto (nombres propios, números largos) y considerar la ganancia de salida.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-sean2-malay
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
