# RheinMetal/PocketTTS-ZH-6L-ONNX

## Resumen

PocketTTS-ZH-6L-ONNX es una exportación a ONNX Runtime del modelo de síntesis de voz PocketTTS-ZH-6L, desarrollado originalmente por hustfyb a partir de la arquitectura Pocket TTS de Kyutai. El modelo realiza clonación de voz en mandarín estándar (putonghua) a partir de una grabación de referencia de entre 3 y 10 segundos, generando audio mono a 24 kHz. Esta versión ONNX está pensada para ejecutarse íntegramente en CPU, sin necesidad de GPU, lo que la hace adecuada para despliegues ligeros y entornos con recursos limitados.

La arquitectura se apoya en un FlowLM de seis capas que opera sobre representaciones latentes del códec Mimi, con un tokenizador SentencePiece de 9.174 palabras. Cada fotograma latente corresponde a 1.920 muestras de audio. El paquete incluye cinco grafos ONNX (codificador Mimi, prefill y step del FlowLM, decodificador Mimi y acondicionador de texto), pesos externos compartidos y utilidades de verificación de integridad.

El modelo es relevante para quienes necesitan TTS con clonación de voz en chino desplegable en CPU con licencia Apache-2.0 y formato ONNX portable. El repositorio ocupa 0,2 GB y la exportación usa opset 17, con capas lineales del FlowLM ya cuantizadas en el checkpoint y activaciones cuantizadas en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM de 6 capas sobre latentes del codec Mimi (TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generacion por bloques de texto; por defecto 4 fotogramas por decodificacion) |
| Tipos de cuantizacion | Capas lineales del FlowLM cuantizadas en el checkpoint; activaciones cuantizadas en runtime; Mimi y resto de calculo en FP32 |
| Idiomas soportados | chino (mandarin estandar, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17) con pesos externos en `flowlm_shared.data`; tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai: un códec neuronal Mimi que codifica la voz de referencia en latentes y un FlowLM de seis capas que genera fotogramas latentes condicionados por el texto y la voz de referencia. La exportación separa el flujo en cinco grafos ONNX: `mimi_encode.onnx` (codificación de la referencia), `conditioner.onnx` (embeddings de texto), `flowlm_prefill.onnx` y `flowlm_step.onnx` (prefill y generación fotograma a fotograma con caché K/V por capa) y `mimi_decode.onnx` (decodificador FP32 con estado convolucional y de atención persistente entre lotes). Los parámetros de proyección de hablante, vector inicial de voz y estadísticas latentes se guardan en `ort_glue.npz`.

No se dispone de detalles sobre el volumen de datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO; la model card remite al repositorio upstream para esa información. La innovación técnica principal de esta ficha es la exportación a ONNX Runtime con cuantización de activaciones en runtime y pesos lineales previamente cuantizados, manteniendo el códec Mimi en FP32. La validación reportada incluye errores L2 relativos inferiores a 0,000003 en codificación Mimi y decodificación por lotes, y del 1,55 % al 4,88 % en el paso del FlowLM frente a PyTorch, atribuibles a diferencias en el muestreo y en las rutas de enteros entre ambos runtimes.

## Capacidades

- Síntesis de voz en mandarín estándar con salida mono a 24 kHz.
- Clonación de voz zero-shot a partir de una grabación de referencia de 3 a 10 segundos de un único hablante.
- Generación por bloques de texto con decodificación configurable (1, 4, 8 o más fotogramas por lote).
- Normalización de texto con dígitos arábigos (importes, números de pedido) mediante el flujo `wetext` del modelo upstream, que requiere instalación adicional.
- Ejecución íntegra en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Interfaz Python `Pocket6L.synthesize(...)` que devuelve PCM flotante por lotes; el ejemplo de línea de comandos escribe WAV PCM16.
- Integración posible desde Java creando las cachés de las seis capas y cargando el grafo de decodificación FP32 descrito en el manifiesto.
- No soporta tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz para audiolibros y contenido narrado en chino: a partir de una muestra corta del lector autorizado, el modelo genera narración continua por bloques de texto, adecuada para pipelines por lotes en CPU.
- Asistentes de voz embebidos en dispositivos sin GPU: al ejecutarse en ONNX Runtime CPU con 0,2 GB de artefactos, puede integrarse en servidores modestos o entornos de borde para respuestas habladas en mandarín.
- Accesibilidad y lectura de pantalla: conversión de texto a voz con una voz personalizada del propio usuario, útil en aplicaciones de lectura para personas con discapacidad visual.
- Localización de contenidos al chino: doblaje de guiones o subtítulos con una voz de referencia concreta, manteniendo coherencia de timbre entre fragmentos.
- Pruebas de concepto de TTS en investigación: la exportación ONNX con verificación de integridad y scripts de conversión permite comparar la implementación PyTorch con la de ONNX Runtime y estudiar diferencias numéricas.
- Generación de avisos y mensajes cortos en sistemas de atención al cliente: síntesis de respuestas en mandarín con voz de marca autorizada, con la advertencia de que las frases extremadamente cortas o largas presentan limitaciones según el modelo upstream.
- Integración en aplicaciones Java empresariales: el paquete documenta cómo construir las cachés de las seis capas y cargar el grafo de decodificación, lo que facilita su uso en servicios JVM existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta verificaciones de fidelidad numérica frente a la implementación PyTorch: error L2 relativo menor que 0,000003 en la codificación Mimi, menor que 0,0000031 en la decodificación por lotes de 29 fotogramas, y entre 1,55 % y 4,88 % en el paso del FlowLM con el mismo ruido de entrada. También se reportan dos síntesis de 3,60 s y 3,28 s cuya transcripción con SenseVoice coincide con la frase de ejemplo.

## Requisitos de hardware

- Repositorio de 0,2 GB; la inferencia se ejecuta en CPU con ONNX Runtime (validado con ONNX Runtime 1.23.2 en Windows x64 y Python 3.12).
- VRAM estimada: no aplica; el modelo está diseñado para CPU. El consumo de RAM no se detalla en la información disponible.
- GPU recomendadas: no disponibles; no se documenta ruta GPU para esta exportación.
- Cabe en cualquier equipo de consumo: no requiere GPU dedicada; basta con CPU y el entorno Python indicado.
- Opciones de despliegue: ONNX Runtime (Python y Java), con los cinco grafos y pesos externos en el mismo directorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación es por bloques (por defecto 4 fotogramas por decodificación) y puede ajustarse con `--batch 1` para salida fotograma a fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| PocketTTS-ZH-6L-ONNX | no disponible | no disponible | zh | Apache-2.0 | ONNX | Exportación CPU del FlowLM de 6 capas |
| hustfyb/PocketTTS-ZH-6L (upstream) | no disponible | no disponible | zh | Apache-2.0 | PyTorch | Modelo original del que deriva esta exportación |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible | no disponible | Arquitectura base de Kyutai citada como modelo base |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Solo soporta mandarín estándar; no se documentan otros idiomas.
- El modelo upstream presenta limitaciones en frases extremadamente cortas, frases largas, texto exclusivamente en inglés y hablantes nuevos; estas limitaciones se heredan en esta exportación.
- La clonación de voz requiere autorización explícita del titular de la voz; el modelo upstream exige identificar el contenido generado como sintético por IA.
- Riesgo de alucinación y de artefactos audibles: la model card indica que la calidad de timbre y las frecuencias altas aún requieren escucha subjetiva, y que dos ejecuciones independientes producen audio distinto por diferencias de muestreo entre runtimes.
- La normalización de números arábigos depende de `wetext` y de sus recursos lingüísticos; sin ellos solo funciona la lectura de caracteres chinos.
- El uso comercial está permitido por la licencia Apache-2.0, pero debe conservarse el aviso NOTICE con la procedencia y los cambios de la conversión.
- La integridad de los archivos debe verificarse con `SHA256SUMS` y `verify.py`; los pesos externos `flowlm_shared.data` deben permanecer en el mismo directorio y con el mismo nombre que los grafos que los referencian.
- No hay métricas publicadas de latencia, throughput ni calidad perceptual (MOS) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RheinMetal/PocketTTS-ZH-6L-ONNX
- Modelo upstream: https://huggingface.co/hustfyb/PocketTTS-ZH-6L
- Revisión concreta del upstream usada en la conversión: https://huggingface.co/hustfyb/PocketTTS-ZH-6L/tree/dbd96b917b7f85443abf249d456db0ffce0d638d
- Modelo base de arquitectura: https://huggingface.co/kyutai/pocket-tts
