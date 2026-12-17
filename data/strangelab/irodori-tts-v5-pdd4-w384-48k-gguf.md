# strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF

## Resumen

Irodori-TTS-v5-PDD4-w384-48k-GGUF es una cuantizacion en formato GGUF de un modelo de sintesis de voz (text-to-speech) en japones, publicada por el usuario strangelab sobre el modelo base `dena-ai/Irodori-TTS-v5-Small-PDD-4step` y su variante ya cuantizada `sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF`. El modelo incorpora el decodificador de audio Semantic-DACVAE-Japanese-32dim-Distilled-Decoder de dena-ai y esta empaquetado para su uso con las herramientas `speech.cpp` (0.19.0) e `irodori-cpu` (0.2.0), ambas orientadas a ejecucion local en Apple Silicon.

La particularidad de esta publicacion es que fija el decodificador a la configuracion **w384-48k** y elimina el resto de decodificadores del paquete original, reduciendo el tamano de descarga entre un 19,2 % y un 27,8 % segun la cuantizacion. Con 1.220.565.460 parametros en los pesos completos y un repositorio de 2,3 GB, el modelo esta pensado para sintetizar voz japonesa a 48 kHz en local, sin necesidad de grabacion de referencia: la voz se describe mediante una leyenda textual (`--voice-caption`).

Su relevancia actual reside en que permite TTS japones de calidad con cuantizaciones Q4_K y Q8_0 ejecutables en CPU y Metal, con tiempos de proceso inferiores al segundo por frase en un Apple M4 y salidas WAV identicas byte a byte respecto al paquete original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz basado en el paquete Irodori-TTS-v5 con decodificador Semantic-DACVAE; detalles de la red no publicados en la informacion disponible) |
| Parametros totales | 1.220.565.460 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (878 MB) y Q8_0 (1.422 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Frecuencia de muestreo de salida | 48 kHz, mono |
| Decodificador incluido | w384-48k (unico) |
| Aplicaciones compatibles | speech.cpp 0.19.0 (Metal), irodori-cpu 0.2.0 (int8) |
| Modelo base | dena-ai/Irodori-TTS-v5-Small-PDD-4step |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de un sistema de text-to-speech japones derivado de Irodori-TTS-v5-Small-PDD-4step, con un decodificador de audio Semantic-DACVAE-Japanese-32dim-Distilled-Decoder y un esquema de generacion en cuatro pasos (PDD-4step, segun el nombre del modelo base). El paquete GGUF incluye los codificadores de voz y de texto, de modo que la sintesis puede condicionarse por una descripcion textual de la voz en lugar de una grabacion de referencia.

Esta publicacion concreta no es un reentrenamiento, sino una cuantizacion y reempaquetado: se conserva unicamente el decodificador w384-48k y se eliminan los decodificadores adicionales presentes en el paquete original de sakasegawa. No se han publicado en la informacion disponible datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones de decodificacion especulativa.

## Capacidades

- Sintesis de voz (text-to-speech) en japones con salida mono a 48 kHz.
- Condicionamiento de la voz mediante descripcion textual (`--voice-caption`), sin necesidad de grabacion de referencia.
- Control de semilla (`--seed`) para reproducibilidad y de velocidad (`--speed`) del habla.
- Ejecucion local en Apple Silicon, con backend Metal en speech.cpp y precision int8 en irodori-cpu.
- Reproducibilidad determinista: las seis configuraciones probadas generaron WAV identicos byte a byte frente al paquete original.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; el modelo es exclusivamente TTS.

## Casos de uso

- Anuncios de megafonia y estaciones: el ejemplo oficial de la model card genera un anuncio de estacion japones ("次の駅で、青い電車に乗り換えます。") con `speech tts` en menos de un segundo de proceso en un Apple M4, adecuado para avisos pregrabados o generados al vuelo.
- Audiolibros y narracion en japones: la salida a 48 kHz mono y el control de velocidad permiten generar narraciones de forma local y por lotes, sin depender de servicios en la nube.
- Asistentes de voz en aplicaciones macOS/iOS: al ejecutarse con Metal en Apple Silicon y ocupar 878 MB en Q4_K, puede integrarse en aplicaciones de escritorio que necesiten TTS japones sin conexion.
- Prototipado de interfaces conversacionales en japones: la descripcion textual de la voz permite iterar sobre distintos timbres sin grabar muestras, acelerando pruebas de UX.
- Generacion de contenido para aprendizaje de japones: sintesis de frases cortas con velocidad ajustable para materiales de escucha y ejercicios de pronunciacion.
- Automatizacion de avisos en entornos sin GPU dedicada: la variante Q8_0 con irodori-cpu en int8 procesa frases en unos 0,33 s de mediana en CPU (Apple M4), lo que permite generar avisos en servidores o equipos de sobremesa.
- Evaluacion comparativa de decodificadores: al fijar el decodificador w384-48k, sirve como referencia reproducible para medir el impacto de la cuantizacion en calidad y tiempos.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor (no verificados). La prueba consistio en cinco frases cortas en japones con seis configuraciones por aplicacion, en un Apple M4, con el decodificador w384-48k emparejado, una ejecucion por configuracion, semillas identicas y cuatro hilos.

| Metrica | speech.cpp 0.19.0 Q4_K Metal | irodori-cpu 0.2.0 Q8_0 int8 |
|---|---|---|
| Bytes del paquete original | 1.215.863.200 | 1.759.757.216 |
| Bytes del paquete compacto | 877.980.224 | 1.421.874.240 |
| Bytes ahorrados | 337.882.976 | 337.882.976 |
| Reduccion de descarga (%) | 27,79 | 19,2 |
| WAV identicos byte a byte | 6 de 6 | 6 de 6 |
| Mediana de tiempo original (s) | 0,6281 | 0,3767 |
| Mediana de tiempo compacto (s) | 0,5481 | 0,3344 |

Los tiempos incluyen el arranque del proceso y del modelo. El propio autor advierte que la prueba solo establece una descarga menor y que no demuestra una aceleracion general, un menor uso de memoria ni mejor pronunciacion; otras plataformas, pasajes largos, voces de referencia y otros ajustes del decodificador quedaron fuera de la prueba. No se han publicado resultados de benchmarks adicionales (MOS, WER, similitud de hablante) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 878 MB para el archivo Q4_K y 1.422 MB para el Q8_0, segun el tamano de descarga declarado; el consumo real en memoria no se ha publicado.
- GPU recomendadas: Apple Silicon con Metal (probado en Apple M4 con speech.cpp 0.19.0). No se documentan pruebas en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no hay datos para GPUs de consumo x86.
- Opciones de despliegue: `speech.cpp` 0.19.0 (backend Metal, archivo Q4_K) e `irodori-cpu` 0.2.0 (int8, archivo Q8_0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Nota de compatibilidad: irodori-cpu rechaza tanto el archivo Q4_K original como el compacto; para esa aplicacion debe usarse Q8_0. Ambas aplicaciones rechazan el flag `--codec-decoder`, incluso si nombra w384-48k.
- Latencia y throughput: mediana de 0,548 s (speech.cpp Q4_K) y 0,334 s (irodori-cpu Q8_0) por frase corta en Apple M4, incluyendo arranque; no se publican cifras de throughput para pasajes largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF | 1.220.565.460 | no disponible | ja | MIT | GGUF | Solo decodificador w384-48k; 878 MB (Q4_K) / 1.422 MB (Q8_0) |
| sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF | no disponible | no disponible | ja | no disponible | GGUF | Paquete original con decodificadores adicionales; 1.216 MB (Q4_K) / 1.760 MB (Q8_0) |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | no disponible | no disponible | ja | no disponible | no disponible | Modelo base sin cuantizar |

No se dispone de datos sobre otros modelos TTS japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues documentadas.
- La prueba de rendimiento se limita a cinco frases cortas, un Apple M4 y una ejecucion por configuracion; los tiempos pueden variar por caches y no garantizan mejoras generales.
- No se han evaluado plataformas distintas de Apple Silicon, pasajes largos, voces de referencia ni otros ajustes del decodificador.
- El paquete excluye los decodificadores adicionales del modelo original; si se necesita otro decodificador debe usarse el paquete de sakasegawa.
- Las dos aplicaciones rechazan `--codec-decoder`; intentar pasar el flag provoca error.
- irodori-cpu no acepta los archivos Q4_K (ni original ni compacto); requiere Q8_0.
- Los resultados del model-index estan marcados como no verificados (`verified: false`).
- No se han publicado evaluaciones de calidad subjetiva (MOS), inteligencia de pronunciacion ni sesgos del modelo.
- La licencia MIT permite uso comercial, pero el modelo base y el decodificador de dena-ai pueden tener condiciones propias no detalladas en la informacion disponible; conviene revisarlas antes de produccion.
- Riesgo de alucinacion o artefactos de audio no cuantificado en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF
- Descarga Q4_K: https://huggingface.co/strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF/resolve/main/Irodori-TTS-v5-PDD4-w384-48k-Q4_K.gguf
- Descarga Q8_0: https://huggingface.co/strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF/resolve/main/Irodori-TTS-v5-PDD4-w384-48k-Q8_0.gguf
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Paquete GGUF original: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF
- Decodificador: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- speech.cpp 0.19.0: https://github.com/nyosegawa/speech.cpp/releases/tag/v0.19.0
- irodori-cpu 0.2.0: https://github.com/nyosegawa/irodori-cpu/releases/tag/v0.2.0
