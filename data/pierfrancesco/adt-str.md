# Pierfrancesco/adt-str

## Resumen

ADT_STR (Automatic Drum Transcription - STR) es un modelo especializado en transcripción automática de batería (automatic drum transcription, ADT), una tarea de recuperación de información musical (MIR) que consiste en convertir una señal de audio en una representación simbólica de los eventos de percusión (por ejemplo, un archivo MIDI). Lo desarrolla el usuario Pierfrancesco y se distribuye a través de Hugging Face con la librería transformers y pesos en formato safetensors.

El modelo se publica en la versión v1.1.0, con un total de 72.279.800 parámetros en el checkpoint principal y tres variantes de configuración (`setting-tau-0.4`, `setting-tau-0.6` y `setting-tau-0.8`), cada una con 69.000.824 parámetros. La variante por defecto es `setting-tau-0.8`. El repositorio ocupa 0,9 GB y acumula 318 descargas.

La novedad principal de la v1.1.0 es la implementación del caché KV en el decodificador transformer, activado por defecto (`use_kv_cache: true`), que según la model card ofrece una inferencia aproximadamente 4 veces más rápida en Apple Silicon MPS (medido entre 3,2x y 4,5x en transcripción de pistas completas). El modelo se distribuye con un paquete propio (`adt_transcriber`) que envuelve la carga, la transcripción y la reproducción del resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador y caché KV (según model card) |
| Parametros totales | 72.279.800 (checkpoint principal); 69.000.824 por variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Variantes | `setting-tau-0.4`, `setting-tau-0.6`, `setting-tau-0.8` (por defecto) |
| Frecuencia de muestreo de entrada | 24.000 Hz (según el ejemplo de la model card) |
| Salida | archivo MIDI |
| Tarea | automatic drum transcription (ADT) |
| Repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La información disponible indica que ADT_STR emplea una arquitectura transformer con decodificador y soporte de caché KV, implementado en la v1.1.0 y activado por defecto. El modelo se exporta desde un repositorio de investigación y se distribuye con un wrapper de Python (`adt_transcriber.ADTTranscriber`) que gestiona la carga de variantes, la transcripción de audio a MIDI y la reproducción del resultado. La entrada se procesa a una frecuencia de muestreo de 24.000 Hz y la salida es un archivo MIDI.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas más allá del caché KV del decodificador. Las tres variantes `setting-tau-0.4`, `setting-tau-0.6` y `setting-tau-0.8` parecen corresponder a distintos umbrales (tau) de decisión en la transcripción, pero la model card no detalla su significado exacto.

## Capacidades

- Transcripción automática de batería: convierte audio en eventos de percusión simbolizados en un archivo MIDI.
- Procesamiento por lotes: `transcribe` acepta una lista de rutas de audio o un tensor por lotes con longitudes válidas y frecuencia de muestreo configurable.
- Caché KV en el decodificador: inferencia acelerada, especialmente en Apple Silicon MPS (3,2x–4,5x en pistas completas), desactivable con `use_kv_cache=False` o `--no_kv_cache`.
- Reproducción de la transcripción: el método `play` genera un archivo WAV de previsualización a partir del MIDI resultante.
- Selección de variante: permite elegir entre tres configuraciones de umbral (`setting-tau-0.4`, `setting-tau-0.6`, `setting-tau-0.8`).
- Integración con transformers y endpoints compatibles (según los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio general ni multilingüismo.

## Casos de uso

- Producción musical asistida: transcribir una grabación de batería a MIDI para editarla, cuantizarla o reemplazar la muestra de sonido en un DAW, usando la variante de umbral adecuada según la densidad de la interpretación.
- Creación de librerías de grooves: procesar por lotes un catálogo de audios con `transcribe([...])` para generar MIDI de referencia y etiquetar patrones rítmicos.
- Educación musical: generar partituras o representaciones MIDI de ejercicios de batería para su análisis y corrección por parte del alumno.
- Investigación en MIR: usar el modelo como baseline o componente en pipelines de recuperación de información musical, con la ventaja del caché KV para procesar pistas largas.
- Análisis rítmico y musicología computacional: extraer eventos de percusión de grabaciones para estudiar tempo, densidad y estructura rítmica.
- Prototipado en local sobre Apple Silicon: gracias a la aceleración MPS con caché KV, es viable transcribir pistas completas en un portátil sin GPU dedicada.
- Previsualización rápida: generar un WAV de preview con `play` para validar la transcripción antes de integrarla en un flujo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la aceleración del caché KV en Apple Silicon MPS: 3,2x–4,5x en transcripción de pistas completas y superior en secuencias largas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 72,3 M de parámetros y pesos safetensors, el checkpoint en precisión completa ronda los 0,29 GB (72.279.800 × 4 bytes), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo está pensado para ejecutarse también en CPU y en Apple Silicon MPS.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; el cuello de botella será el procesamiento de audio, no la memoria.
- Opciones de despliegue: carga mediante `transformers` y el wrapper `adt_transcriber`; los tags indican compatibilidad con endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta una mejora de 3,2x–4,5x con caché KV en MPS; no se ofrecen cifras absolutas de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras soluciones de transcripción automática de batería.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ADT_STR | 72,3 M | no disponible | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- Idiomas no aplicables: es un modelo de audio especializado, no un modelo de texto multilingüe.
- Longitud de contexto no documentada: se desconoce el límite de audio procesable de una vez; para pistas largas puede requerir segmentación.
- Riesgo de errores en la transcripción: al ser un modelo especializado en percusión, puede confundir instrumentos o perder eventos en mezclas densas; no se documentan métricas de precisión (F1, onset accuracy).
- Sesgos de dominio: el rendimiento dependerá del estilo musical, la calidad de grabación y el tipo de batería presentes en los datos de entrenamiento, que no se detallan.
- Dependencia de un wrapper propio: la integración requiere el paquete `adt_transcriber` del repositorio, lo que añade acoplamiento frente a pipelines estándar de transformers.
- Documentación escasa: sin información sobre dataset, entrenamiento ni evaluación, la validación en el caso de uso concreto corre por cuenta del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pierfrancesco/adt-str
- Repositorio de referencia citado en la model card: "this repository" (sin URL explícita en la información disponible)
