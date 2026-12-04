# voffkal/gigaam-v4-onnx-int8

## Resumen

GigaAM-v4 RNN-T ONNX int8 es una conversión no oficial del modelo de reconocimiento automático del habla GigaAM-v4, desarrollada por el usuario voffkal a partir del trabajo original de los equipos de Sber (salute-developers). El modelo original emplea una arquitectura RNN-T (transductor recurrente neuronal) y esta conversión la exporta a ONNX Runtime para su ejecución en CPU, cuantizando el codificador a int8 dinámico. El resultado ocupa 0,3 GB en repositorio, con un codificador de aproximadamente 240 MB frente a los 0,9 GB de la versión en coma flotante.

El modelo resuelve el reconocimiento de voz en ruso con dos cabezas de salida: una cabeza `e2e` que produce texto con puntuación, mayúsculas y dígitos, y una cabeza `raw` que transcribe de forma literal. La innovación principal frente a la exportación oficial `model.to_onnx()` es que el grafo de avance (advance) expone un segundo tensor de salida llamado `frames`, que indica el número de fotograma del codificador asociado a cada token. Esto permite calcular la marca temporal de inicio de cada palabra sin necesidad de alineamientos externos.

La relevancia actual del modelo radica en que ofrece reconocimiento de voz ruso con marcas temporales a nivel de palabra en un paquete ONNX ligero que se ejecuta íntegramente en CPU, con un factor de tiempo real (RTF) de 0,0085 sobre 8 hilos. Está pensado para despliegues en servidores sin GPU o en dispositivos con recursos limitados, y su licencia MIT facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transductor recurrente neuronal), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa la frase completa; no hay ventana declarada) |
| Tipos de cuantizacion | int8 dinámico (QInt8) en el codificador; versión fp32 de referencia también disponible |
| Idiomas soportados | ruso (ru) y inglés (en); el inglés no se ha medido |
| Licencia | MIT |
| Formato de pesos | ONNX (`rnnt_encoder.onnx`, `rnnt_advance.onnx`) más vocabularios JSON SentencePiece |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RNN-T del GigaAM-v4 original: un codificador que recibe características log-mel (`audio_signal [1, 64, T]` junto con `length [1]`) y produce `head_outputs [2, 1, frames, 320]` y `encoded_len`, con dos cabezas en el orden definido en `manifest.json`. El grafo `rnnt_advance.onnx` implementa el bucle voraz completo de decodificación RNN-T, devolviendo `tokens [pasos, 2, 1]` y `frames [pasos, 2, 1]`, donde el valor `-1` indica posición vacía. El vocabulario es SentencePiece con blank = 1024, fuera del rango del vocabulario.

La conversión aplica cuantización dinámica int8 al codificador y añade la salida `frames` al grafo de avance, algo que la exportación oficial no proporciona. La marca temporal de cada token se calcula como `frame × samples / 16000 / encoded_len`, con una duración aproximada de 0,04 s por fotograma; una palabra comienza en el fragmento que lleva el prefijo `▁`. El autor verificó la conversión sobre 400 clips del conjunto SOVA RuDevices: los tokens y los fotogramas coinciden con el grafo oficial y con la decodificación en PyTorch en 400 de 400 clips. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Reconocimiento automático de voz en ruso con dos modos de salida: `e2e` (puntuación, mayúsculas y dígitos) y `raw` (transcripción literal).
- Marcas temporales de inicio de palabra a nivel de token mediante el tensor `frames`.
- Procesamiento de audio de 16 kHz mono en formato WAV.
- Ejecución en CPU mediante ONNX Runtime, con preprocesador log-mel compatible con `gigaam_v3` a través de `onnx-asr`.
- Soporte declarado de inglés, aunque no se ha medido su calidad.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta modos de streaming: los modos de 160, 320 y 640 ms de GigaAM-v4 no están exportados; solo funciona con contexto completo de frase.
- No soporta razonamiento multi-paso ni capacidades de agente.

## Casos de uso

- Transcripción de llamadas de atención al cliente: la cabeza `e2e` genera texto con puntuación y dígitos listo para actas, y las marcas temporales permiten alinear la transcripción con el audio para auditoría o búsqueda.
- Subtitulado y sincronización de vídeo: el tensor `frames` proporciona el inicio de cada palabra, lo que permite generar subtítulos con tiempos ajustados sin necesidad de un alineador forzado adicional.
- Indexación y búsqueda de archivos de audio: transcribir con la cabeza `raw` y almacenar las marcas temporales permite localizar la posición exacta de una palabra o frase en grabaciones largas.
- Despliegue en servidores sin GPU: al ejecutarse en CPU con ONNX Runtime y un RTF de 0,0085 sobre 8 hilos, procesa 1422 s de audio en 12,8 s, adecuado para colas de transcripción por lotes en infraestructura modesta.
- Procesamiento en el borde o en dispositivos con recursos limitados: el codificador int8 de unos 240 MB y el paquete total de 0,3 GB permiten integraciones en entornos con poca memoria.
- Análisis de calidad de conversaciones y métricas de habla: la transcripción literal (`raw`) con tiempos por palabra facilita el cálculo de tasas de habla, pausas y detección de términos concretos en el discurso.
- Investigación en ASR en ruso: la coincidencia verificada con la decodificación en PyTorch en 400 de 400 clips lo convierte en una referencia reproducible para experimentos con ONNX Runtime.

## Benchmarks y rendimiento

Evaluación sobre SOVA RuDevices test: 400 frases de habla real grabadas con teléfonos, 1422 s en total. Ejecución en CPU con onnxruntime 1.32 sobre Apple Silicon M5.

| Modelo | WER e2e | WER e2e (dígitos a palabras) | WER raw | Tiempo sobre 1422 s |
|---|---|---|---|---|
| GigaAM-v3 e2e int8 (istupakov/gigaam-v3-onnx) | no disponible | 12,63 % | no disponible | no disponible |
| Esta conversión (int8) | 12,56 % | 11,62 % | 10,52 % | 12,8 s |
| Misma conversión (fp32) | 12,27 % | 11,39 % | 10,45 % | 15,6 s |

Comparativas adicionales aportadas por el autor:

| Comparación | Resultado |
|---|---|
| Frente a GigaAM-v3 e2e int8 | −1,0 p. p. de WER; IC 95 % de bootstrap pareado [−2,06; −0,03] |
| Frente a GigaAM-Multilingual-v2 int8 (con indicación `ru`) | 10,74 % frente a 11,62 %: +0,88 p. p. a favor de Multilingual-v2, IC [0,10; 1,62] |
| Velocidad frente a Multilingual-v2 int8 | RTF 0,0085 frente a 0,020 sobre 8 hilos (2,4 veces más rápido) |
| Tamano frente a Multilingual-v2 int8 | Aproximadamente 3 veces menor |
| Golos farfield | 5,32 % (v4) frente a 4,20 % (Multilingual-v2) |

## Requisitos de hardware

- VRAM: no aplica de forma estricta; el modelo está pensado para CPU. El codificador int8 ocupa unos 240 MB en memoria y el paquete completo 0,3 GB.
- GPU recomendadas: no aplica; la conversión está orientada a CPU con ONNX Runtime. No se documenta ejecución en GPU.
- Cabe en cualquier CPU de consumo moderna; el autor lo ejecuta en Apple Silicon M5 con `CPUExecutionProvider`.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), con `infer.py` incluido y la dependencia opcional `onnx-asr` para el preprocesador log-mel. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: RTF de 0,0085 sobre 8 hilos (12,8 s para 1422 s de audio). En Mac, ONNX Runtime activa CoreML automáticamente y resulta 3-4 veces más lento, por lo que `infer.py` fuerza `CPUExecutionProvider`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER e2e (SOVA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta conversión (GigaAM-v4 int8) | no disponible | frase completa (sin streaming) | 12,56 % | MIT | Hugging Face, ONNX |
| GigaAM-v3 e2e int8 (istupakov) | no disponible | no disponible | 12,63 % (dígitos a palabras) | no disponible en la información | Hugging Face, ONNX |
| GigaAM-Multilingual-v2 int8 (voffkal) | no disponible | no disponible | 10,74 % con indicación `ru` | no disponible en la información | Hugging Face, ONNX |

## Limitaciones y advertencias

- El inglés está declarado pero no se ha medido; no hay datos de calidad para ese idioma.
- No se exportan los modos de streaming de GigaAM-v4 (160, 320 y 640 ms): el modelo solo procesa la frase completa, lo que lo hace inadecuado para reconocimiento en tiempo real por fragmentos.
- La cuantización int8 introduce una degradación leve frente a fp32: 12,56 % frente a 12,27 % de WER e2e en SOVA.
- En comparación con GigaAM-Multilingual-v2 int8, es ligeramente peor en precisión (0,88 p. p. de WER) y también en Golos farfield (5,32 % frente a 4,20 %), aunque es 2,4 veces más rápido y tres veces más pequeño.
- Es una conversión no oficial: los pesos y el código de exportación pertenecen a los autores de GigaAM; el autor solo aporta la conversión, la cuantización int8 y la salida `frames`.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base GigaAM-v4 en su repositorio original.
- Riesgo de alucinación y errores propios de ASR: no se documentan sesgos específicos, pero al ser un modelo entrenado principalmente con habla rusa, el rendimiento puede degradarse con acentos no representados o audio ruidoso.
- La verificación de equivalencia se limita a 400 clips de SOVA; no hay garantías fuera de esa distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voffkal/gigaam-v4-onnx-int8
- Repositorio original de GigaAM: https://github.com/salute-developers/GigaAM
- Conversión GigaAM-v3 ONNX (istupakov): https://huggingface.co/istupakov/gigaam-v3-onnx
- Conversión GigaAM-Multilingual-v2 ONNX int8 (voffkal): https://huggingface.co/voffkal/gigaam-multilingual-v2-onnx-int8
