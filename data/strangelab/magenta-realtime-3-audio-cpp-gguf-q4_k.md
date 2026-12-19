# strangelab/Magenta-RealTime-3-audio.cpp-GGUF-Q4_K

## Resumen

Magenta RealTime 3 Q4_K para audio.cpp es una cuantización en formato GGUF del modelo google/magenta-realtime-3, una arquitectura de generación musical en tiempo real de Google orientada a tareas de audio-a-audio. La conversión la ha realizado el usuario strangelab (Strange Lab) de forma independiente, con el objetivo de reducir el peso del paquete de referencia Q8_0 de audio.cpp (3,59 GB) hasta 2,46 GB, un ahorro de 1,13 GB.

El modelo resuelve un caso concreto: generar acompañamiento instrumental (por ejemplo, una línea de bajo) a partir de una grabación de guitarra, en modo offline, sobre hardware de consumo. El paquete incluye el códec y el codificador de texto, por lo que no requiere componentes externos. Con 2.582.965.736 parámetros en los metadatos del Hub, está pensado para ejecutarse en Apple Silicon con Metal mediante el CLI de audio.cpp v0.9.8.

Es relevante porque demuestra que es posible ejecutar modelos de generación musical de ~2,6 mil millones de parámetros en un Mac M4 con 24 GB de RAM unificada, aunque a un ritmo más lento que el tiempo real: seis clips de ocho segundos tardaron 118,68 s en total con Q4_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/magenta-realtime-3, audio-a-audio) |
| Parametros totales | 2.582.965.736 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (este repo); Q8_0 y F16 disponibles en repos de audio.cpp |
| Idiomas soportados | No disponible (modelo de audio; el prompt de texto del ejemplo está en inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (audio.cpp); 201 matrices convertidas a Q4_K, 863 tensores sin cambios |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Se sabe que el modelo original es google/magenta-realtime-3, un modelo de generación musical en tiempo real con pipeline audio-to-audio, y que este repositorio es una cuantización Q4_K del paquete F16 de audio.cpp.

La conversión afecta a 201 matrices (pasadas de F16 a Q4_K) y deja 863 tensores intactos. El autor advierte de que convertir F16 a Q4_K durante el arranque produce muestras distintas, por lo que la cuantización debe hacerse una sola vez y reutilizar el archivo resultante. El paquete incluye el códec y el codificador de texto. No se han publicado datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo base.

## Capacidades

- Generación de acompañamiento musical audio-a-audio: a partir de una grabación de guitarra genera una pista de bajo estéreo a 48 kHz.
- Control mediante prompt de texto (por ejemplo, "Warm electric bass guitar") y opciones de petición como `target_role=bass` y `seed`.
- Modo offline por lotes: procesa un archivo de audio y devuelve otro archivo WAV.
- Salida de 7,96 segundos por cada 8 segundos de entrada (se descarta el primer frame de 40 ms).
- Ejecución local en Apple Silicon con backend Metal y número de hilos configurable.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento multilingüe ni modo de pensamiento.

## Casos de uso

- Añadir una línea de bajo a una grabación de guitarra: el modelo toma un WAV a 48 kHz y devuelve una pista de bajo estéreo que se importa como pista separada en la DAW; es adecuado porque el paquete incluye códec y codificador de texto y funciona sin conexión.
- Maquetas musicales en local: un músico puede generar acompañamiento en un Mac M4 con 24 GB sin depender de servicios en la nube, a costa de un procesado más lento que el tiempo real.
- Prototipado de arreglos: generar varias tomas con distintas semillas (`seed`) y prompts de texto para explorar variaciones antes de grabar en estudio.
- Investigación en generación musical: usar el modelo como referencia reproducible con un benchmark publicado (GuitarSet, 192 intervalos de cuarto de segundo) para comparar cuantizaciones Q4_K frente a Q8_0.
- Evaluación de cuantizaciones: el repositorio incluye métricas comparativas entre Q4_K y Q8_0 (tiempo de ejecución, acierto de acorde y raíz), útil para estudiar el impacto de la cuantización en modelos de audio.
- Integración en pipelines de audio offline: el CLI de audio.cpp permite automatizar la generación por lotes de pistas de acompañamiento sobre un directorio de grabaciones.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), sobre seis interpretaciones de GuitarSet (un extracto de ocho segundos por intérprete, 192 intervalos de cuarto de segundo, Apple M4 con 24 GB, Metal, audio.cpp v0.9.8, un proceso por clip):

| Metrica | Q8_0 (referencia) | Q4_K (este repo) |
|---|---:|---:|
| Tamano de descarga GGUF (bytes) | 3.594.652.384 | 2.460.582.048 |
| Intervalos en acorde (de 192) | 101 | 116 |
| Intervalos en la raiz del acorde (de 192) | 44 | 48 |
| Tiempo total para seis clips, con arranque (s) | 160,40 | 118,68 |
| Audio estéreo devuelto (s) | 47,76 | 47,76 |
| Muestras con amplitud absoluta >= 0,9999 | 0 | 0 |
| Intervalos silenciosos por debajo de -60 dBFS RMS | 1 / 192 | 3 / 192 |

El autor señala que la métrica de acorde es un proxy espectral (frecuencia dominante entre 35 y 180 Hz frente al acorde anotado) y no permite juzgar qué toma suena mejor. Ambos archivos funcionaron más lentos que el tiempo real en ese Mac.

## Requisitos de hardware

- VRAM/RAM: el archivo Q4_K ocupa 2,46 GB en disco; en ejecución se añaden el códec, el codificador de texto y buffers de audio. El autor lo probó en un Apple M4 con 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con Metal (M4 probado). No se documentan pruebas en GPU NVIDIA ni AMD.
- GPU de consumo: cabe en un Mac con 24 GB; no hay datos para GPUs consumer discretas.
- Despliegue: CLI de audio.cpp v0.9.8 (release Mac arm64 Metal), con selección manual de modelo mediante `--model`, backend `metal`, `--threads 4`, `--mode offline`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: seis clips de ocho segundos (47,76 s de audio) tardaron 118,68 s con Q4_K y 160,40 s con Q8_0, incluyendo arranque; es decir, más lento que el tiempo real.
- Requisitos adicionales: FFmpeg para convertir a 48 kHz (`pcm_s16le`) y libsoxr para el remuestreo en el binario de Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---:|---:|---|---|
| Magenta RealTime 3 Q4_K (este repo) | 2.582.965.736 | GGUF Q4_K | 2,46 GB | CC BY 4.0 | audio.cpp, Metal en Mac |
| audio.cpp Magenta RealTime 3 Q8_0 | No disponible | GGUF Q8_0 | 3,59 GB | CC BY 4.0 | Referencia de audio.cpp |
| audio.cpp Magenta RealTime 3 F16 | No disponible | GGUF F16 | No disponible | CC BY 4.0 | Paquete original del que se parte |
| thepatch/Magenta-RealTime-3-GGUF (mrt.cpp) | No disponible | GGUF | No disponible | No disponible | Componentes separados, runtime distinto |

No se dispone de datos de benchmarks de los modelos comparables más allá de los del Q8_0 incluidos en la tabla de rendimiento.

## Limitaciones y advertencias

- El modelo funciona más lento que el tiempo real en el hardware probado (M4, 24 GB): 118,68 s para 47,76 s de audio.
- La salida puede incluir sonidos percusivos; el autor recomienda escuchar antes de mezclar.
- La nueva pista de bajo puede sonar distinta incluso con la misma semilla.
- La métrica de acorde es un proxy espectral: los armónicos y notas de paso pueden afectarla y no mide calidad subjetiva.
- Convertir F16 a Q4_K en el arranque produce muestras distintas; hay que usar el archivo ya cuantizado.
- El binario de Mac requiere libsoxr para remuestrear y falla sin él.
- El modelo base está entrenado con datos de audio: hay que usar audio sobre el que se tenga derecho a procesar.
- Licencia CC BY 4.0: permite uso comercial con atribución; se aplican los términos originales de Google (NOTICE).
- No hay información sobre sesgos, alucinación, idiomas soportados ni contexto máximo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión independiente no oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Magenta-RealTime-3-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- Paquete Q8_0 de audio.cpp: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF
- Paquete F16 de audio.cpp (árbol de archivos): https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF/tree/fb49737d6362de908cd4528406252ca534791cd1
- Alternativa mrt.cpp: https://huggingface.co/thepatch/Magenta-RealTime-3-GGUF
- Release de audio.cpp v0.9.8: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Dataset GuitarSet: https://doi.org/10.5281/zenodo.3371780
