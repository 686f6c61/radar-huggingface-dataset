# OpenFormosa/BlueMagpie-TTS

## Resumen

BlueMagpie-TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por OpenFormosa, orientado a la generación de habla en mandarín y en texto mixto mandarín/inglés (code-switching). Se distribuye como un artefacto de inferencia completo que incluye pesos del modelo, pesos del AudioVAE, tokenizer, configuración y documentación de uso, bajo licencia Apache 2.0. El repositorio ocupa 31,5 GB y acumula 1341 descargas y 30 likes en Hugging Face.

El modelo se apoya en una arquitectura de generación latente con decodificación mediante AudioVAE y ofrece dos modos de condicionamiento mutuamente excluyentes: centroid-only (a partir de un vector de hablante precalculado) y speaker-reference-audio-only (a partir de un audio de referencia del que se extrae un embedding ventaneado, sin necesidad de transcripción). Esta separación de modos y la política de parada configurable (umbral y número de aciertos consecutivos) lo hacen especialmente adecuado para evaluación reproducible y para despliegues con control fino de la duración generada.

Su relevancia actual radica en el soporte nativo de code-switching chino-inglés, un escenario poco cubierto por modelos TTS multilingües genéricos, y en la inclusión de un endpoint de demo con guardas de inferencia separadas de los valores por defecto de evaluación offline. No se han publicado detalles sobre el número de parámetros ni sobre los datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generativa latente con decodificador AudioVAE (detalles del backbone no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa texto por fragmentos; CLI con chunk de 80 caracteres por defecto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (mandarín) e inglés; texto mixto mandarín/inglés |
| Licencia | Apache 2.0 (vectores de hablante incluidos excluidos; solo uso de investigación) |
| Formato de pesos | no disponible (checkpoint PyTorch; pesos del modelo y del AudioVAE, tokenizer y config) |

## Arquitectura y entrenamiento

La información disponible describe el artefacto de inferencia, no los detalles de entrenamiento. El modelo emplea un esquema de generación latente: el texto objetivo se procesa junto con un condicionamiento de hablante (un vector de 192 dimensiones, normalizado L2, en el caso del Speaker B alojado) y se generan latentes que un AudioVAE decodifica a forma de onda a la frecuencia de muestreo nativa del modelo (`model.sample_rate`). La generación se controla mediante `cfg_value` (classifier-free guidance, 2.0 por defecto), `inference_timesteps` (10 por defecto) y una política de parada basada en `stop_threshold` y `stop_consecutive`.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. El repositorio declara explícitamente que no incluye estado del optimizador, estado del scheduler, logs de entrenamiento, registros privados de hablantes, configuraciones locales ni metadatos de los datos de entrenamiento. La release se describe como una "recovery release" de dos modos, en la que las ramas experimentales no se promocionan si degradan la ruta de referencia de hablante en producción.

Como innovación destacable, el modo speaker-reference-audio-only extrae un embedding promediado por ventanas (3,0 s de ventana, 1,5 s de salto) y lo reutiliza para toda la petición, sin requerir transcripción de la referencia. La demo alojada aplica una política de parada adaptativa distinta de la de evaluación offline: arranca en 0,50, baja el umbral solo tras el 75 % de la duración estimada a ritmo nativo, llega a 0,05 al 95 % y acepta un único acierto de parada, con la generación limitada a la estimación nativa más un paso latente.

## Capacidades

- Síntesis de voz en mandarín y en texto mixto mandarín/inglés (code-switching), incluyendo frases como "這是 AI TTS code switching 測試。".
- Condicionamiento de hablante por dos vías: vector centroid precalculado o audio de referencia (mínimo 3 segundos) del que se extrae el embedding sin transcripción.
- Control fino de la generación: `cfg_value`, `inference_timesteps`, `stop_threshold` y `stop_consecutive`.
- Síntesis de texto largo mediante CLI, con troceado por caracteres (`--chunk-chars 80`, `--min-chunk-chars 12`), pausas conscientes de puntuación, crossfade entre fragmentos (`--crossfade-ms 80`), igualación de RMS por fragmento (`--chunk-rms-match-db 4`) y duración mínima derivada de una tasa objetivo (`--target-chars-per-sec 4.0`).
- Reutilización de un único embedding de hablante a lo largo de todos los fragmentos en la síntesis de formato largo, preservando la identidad de voz.
- Modo de reintento opcional (`retry_badcase`) desactivado por defecto en la ruta estándar; la demo no ejecuta ASR, verificación de hablante, reranking de candidatos ni reintentos de validación de salida.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de la referencia de hablante, ni modo de razonamiento.

## Casos de uso

- Síntesis de contenido editorial bilingüe: artículos o guiones que mezclan mandarín e inglés pueden convertirse a audio sin cambiar de modelo ni de voz, aprovechando el soporte nativo de code-switching.
- Audiolibros y narración de formato largo: el CLI trocea el texto preservando puntuación, reutiliza un solo embedding de hablante y aplica crossfade y nivelación de RMS, lo que produce una locución continua y homogénea en archivos de decenas de minutos.
- Localización de vídeo y pódcast: con un clip de referencia de al menos 3 segundos del hablante original (con su consentimiento) se puede generar una pista de voz alternativa manteniendo el timbre, sin necesidad de transcripción de la referencia.
- Pruebas A/B de voces en producto: el modo centroid-only permite fijar un vector de hablante reproducible y comparar variantes de texto o de parámetros de decodificación con condiciones controladas.
- Evaluación reproducible de TTS: los valores por defecto de evaluación offline (`stop_threshold=0.65`, `stop_consecutive=2`, `retry_badcase=False`) permiten repetir experimentos sin selección de candidatos ni best-of-N, lo que facilita la comparación entre configuraciones.
- Generación de avisos y locuciones cortas en aplicaciones: frases como "今天的會議改到下午三點。" se sintetizan en una sola llamada con 10 pasos de inferencia y CFG 2.0, un coste bajo por petición.
- Investigación en control de duración: la política de parada adaptable de la demo (umbral decreciente ligado al porcentaje de duración estimada) sirve como referencia para estudiar el equilibrio entre cortes prematuros y habla sobrante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 31,5 GB, pero ese tamaño incluye pesos del modelo, pesos del AudioVAE, tokenizer y config, y no equivale a la VRAM necesaria en ejecución.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de la model card usa `device="cuda"` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; no se indica si el checkpoint cabe en tarjetas de 8, 16 o 24 GB.
- Opciones de despliegue: la librería propia `bluemagpie` (instalación con `pip install -e ".[speaker]"` más `soundfile`), carga mediante `BlueMagpieModel.from_local`, descarga del snapshot con `huggingface_hub`, y CLI `scripts/generate_tts.py` para texto largo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conocen los parámetros que influyen en el coste, como `inference_timesteps=10` y el troceado por caracteres del CLI.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento de modelos alternativos de TTS con code-switching chino-inglés, por lo que no es posible establecer una comparación con cifras verificables.

## Limitaciones y advertencias

- Solo se documentan chino (mandarín) e inglés; no hay evidencia de soporte para otras lenguas ni para variedades distintas del mandarín.
- Los vectores de hablante incluidos en el paquete están excluidos de la licencia Apache 2.0 y quedan restringidos a uso de investigación; el uso comercial de esas voces concretas no está cubierto.
- Es obligatorio disponer de permiso del hablante para usar audio de referencia o centroides; la model card exige usar solo la propia voz o voces con consentimiento explícito.
- Riesgo de alucinación acústica y de artefactos en la salida: la propia política de parada (umbrales, aciertos consecutivos, límite de duración) existe para contener habla sobrante o cortes prematuros, lo que indica que el modelo puede generar de más o de menos sin ese control.
- La política de parada de la demo y la de evaluación offline son distintas; replicar resultados exige fijar explícitamente los parámetros y no mezclar perfiles.
- El modo speaker-reference-audio-only usa un único embedding promediado para toda la petición, de modo que no reproduce variaciones prosódicas del hablante de referencia más allá del timbre global.
- Los tokens de referencia en bruto se describen como una ruta de investigación evaluada por separado, no como una función estable de producción.
- No se publican detalles de entrenamiento, sesgos del dataset ni evaluaciones de robustez, lo que impide auditar el comportamiento del modelo en dominios o acentos no representados.
- El repositorio es un artefacto de inferencia: no permite continuar el entrenamiento ni reproducir el pipeline de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenFormosa/BlueMagpie-TTS
- Repositorio de código: https://github.com/OpenFormosa/BlueMagpie-TTS
- Demo alojada: https://huggingface.co/spaces/voidful/BlueMagpie-TTS-Demo
