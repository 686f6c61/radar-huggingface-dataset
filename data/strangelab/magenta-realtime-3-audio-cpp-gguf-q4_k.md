# strangelab/Magenta-RealTime-3-audio.cpp-GGUF-Q4_K

## Resumen

Magenta RealTime 3 Q4_K para audio.cpp es una cuantización en formato GGUF del modelo google/magenta-realtime-3, publicada por el usuario strangelab. Se trata de un modelo de audio-a-audio (concretamente de generación musical y acompañamiento) que, dado un fragmento de audio, genera una pista adicional coherente, por ejemplo una línea de bajo para una grabación de guitarra. Incluye el códec y el codificador de texto dentro del propio archivo de pesos, por lo que el despliegue offline no requiere componentes externos.

El interés de esta ficha radica en la cuantización: el archivo Q4_K ocupa 2,46 GB frente a los 3,59 GB del GGUF Q8_0 de referencia, un ahorro de 1,13 GB, lo que facilita la ejecución local en portátiles Apple silicon con 24 GB de memoria unificada. Los datos declarados por el autor muestran además tiempos de ejecución inferiores (118,68 s frente a 160,4 s para seis clips de ocho segundos) con una fidelidad armónica comparable en la comprobación espectral sobre GuitarSet.

Es relevante para desarrolladores que buscan acompañamiento musical generativo totalmente offline, sin dependencias de nube, y con control por prompt de texto y rol instrumental (por ejemplo, `target_role=bass`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia magenta_realtime_3) |
| Parametros totales | 2.582.965.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (GGUF); el repositorio compara contra Q8_0 de referencia |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (incluye codec y codificador de texto) |

## Arquitectura y entrenamiento

No se han publicado en la información disponible detalles de la arquitectura interna (tipo de red, mecanismo de atención, composición del dataset o fases de alineamiento). El modelo base declarado es google/magenta-realtime-3 y esta publicación es una cuantización a Q4_K (4 bits con mezcla de grupos, esquema GGUF) realizada por el usuario strangelab para ser ejecutada con audio.cpp y motor Metal en Apple silicon.

El autor advierte de un comportamiento observado: la conversión de F16 a Q4_K durante el arranque produjo muestras diferentes en un primer clip de guitarra y en un prompt solo de texto, y la nueva pista de bajo puede sonar distinta incluso manteniendo la misma semilla. El pipeline es de audio-a-audio en modo offline, con una entrada de ocho segundos que devuelve 7,96 segundos a 48 kHz (el cliente descarta el primer tramo de 40 ms).

## Capacidades

- Generación de audio-a-audio: produce una pista (por ejemplo, bajo) a partir de una grabación de guitarra.
- Condicionado por texto: acep	ta un prompt de estilo o instrumento (ejemplo del autor: "Warm electric bass guitar").
- Selección de rol instrumental mediante opción de petición (`target_role=bass`).
- Control de reproducibilidad mediante semilla (`seed`), con la advertencia de que la salida puede variar según la cuantización.
- Ejecución offline en Apple silicon (backend Metal) sin servicios en la nube.
- Integración con ACE Music como servicio local en modo instrumental mediante receta JSON.
- No se documentan capacidades de tool calling, agentes, visión o audio de entrada distinto del audio-a-audio.

## Casos de uso

- Acompañamiento instrumental local en un portátil: dado un WAV de guitarra a 48 kHz, generar una línea de bajo y mezclarla como pista independiente; el modelo cabe en 2,46 GB y corre en un M4 con 24 GB.
- Prototipado rápido de composición: iteración sobre variaciones de acompañamiento cambiando el prompt de texto (`"Warm electric bass guitar"`) o el rol (`target_role`), sin dependencias de red.
- Integración en un flujo DAW con audio.cpp CLI: conversión previa a 48 kHz con FFmpeg, generación del WAV y mezcla como pista aparte, verificando la sincronía temporal.
- Servicio local de generación musical: exponer el modelo mediante `acemusic serve` en un puerto libre y consumir clips desde otra aplicación, con el modelo cargado desde un directorio local.
- Experimentación académica en conversión musical (spectral proxy sobre GuitarSet): replicar la evaluación del autor con intervalos de cuarto de segundo y estadísticas de nota fundamental para comparar cuantizaciones.
- Punto de partida para benchmarking de cuantizaciones: comparar Q4_K frente a Q8_0 en tamaño, tiempo de ejecución y fidelidad armónica (101/192 de acierto en la nota de acorde, 44/192 en la fundamental); el Q4_K alcanza 116/192 y 48/192 con menos memoria.
- Evaluación de despliegue offline en dispositivos sin GPU dedicada: solo requiere CPU/Metal y el binario `audiocpp_cli` con el archivo GGUF local.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card, sobre seis interpretaciones de GuitarSet 1.1.0 (un fragmento de ocho segundos por guitarrista, 192 intervalos de un cuarto de segundo), con Apple M4, MOF, audio.cpp v0.9.8 y un proceso por clip; la comprobación es un proxy espectral.

| Metrica | Q8_0 (referencia) | Q4_K (este modelo) |
|---|---:|---:|
| Descarga GGUF, bytes | 3.594.652.384 | 2.460.582.048 |
| Intervalos en el acorde correcto (de 192) | 101 | 116 |
| Intervalos en la nota fundamental correcta (de 192) | 44 | 48 |
| Segundos para seis clips, incluida la inicialización | 160,4 | 118,68 |
| Audio estéreo devuelto, segundos | 47,76 | 47,76 |
| Muestras con amplitud absoluta ≥ 0,9999 | 0 | 0 |

El autor señala que la métrica espectral no indica qué toma suena mejor y que ambos archivos tardaron más que el tiempo real en ese Mac; Q4_K terminó antes en los seis clips y las salidas contenían sonidos percusivos.

## Requisitos de hardware

- Fichero Q4_K: 2,46 GB en disco; el Q8_0 de referencia, 3,59 GB. Se ahorran 1,13 GB con Q4_K.
- La evaluación del autor se hizo en Apple M4 con 24 GB de memoria unificada, backend Metal y cuatro hilos de CPU; ambos archivos fueron más lentos que el tiempo real en ese equipo.
- Tiempo de ejecución registrado: 118,68 s para seis clips de ocho segundos (Q4_K), frente a 160,4 s con Q8_0.
- No se proporcionan requisitos para GPU x86 ni cifras de VRAM separada; el binario citado es la release Mac arm64 Metal de audio.cpp v0.9.8.
- Opciones de despliegue documentadas: `audiocpp_cli` (audio.cpp v0.9.8, selección manual del archivo con `--model`) y ACE Music 0.3.4 como servicio local (`acemusic serve`), ambos con motor Metal.
- Resampleo: el binario de Mac requirió libsoxr para remuestrear la grabación de 44,1 kHz a 48 kHz; sin ella el proceso se detuvo.
- No se reportan cifras de latencia ni de throughput por muestra; solo el tiempo total de los seis clips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magenta RealTime 3 Q4_K (este) | 2.582.965.736 | no disponible | GGUF | cc-by-4.0 | Hugging Face (strangelab) |
| Magenta RealTime 3 Q8_0 (audio.cpp) | no disponible | no disponible | GGUF | no disponible | Hugging Face (audio-cpp) |
| google/magenta-realtime-3 (base) | no disponible | no disponible | no disponible | cc-by-4.0 (según la ficha de la cuantización) | Hugging Face (Google) |

No hay datos publicados en la información disponible sobre otros modelos comparables de acompañamiento musical offline.

## Limitaciones y advertencias

- La evaluación declarada es un proxy espectral (frecuencia dominante entre 35 y 180 Hz frente al acorde anotado); el propio autor indica que no permite decidir qué toma suena mejor.
- Las salidas pueden contener sonidos percusivos no deseados; el autor recomienda escuchar antes de mezclar.
- Con la misma semilla, el acompañamiento puede sonar distinto; la conversión de F16 a Q4_K durante el arranque dio muestras diferentes en los casos probados.
- Ambos archivos (Q8_0 y Q4_K) se ejecutaron más despacio que el tiempo real en el M4 evaluado; no es apta para streaming en tiempo real en ese hardware.
- El binario de Mac requirió libsoxr para el remuestreo a 48 kHz; sin esa biblioteca el proceso se detuvo.
- La licencia es cc-by-4.0, por lo que el uso comercial es posible con atribución; el autor no publica términos adicionales.
- No se documentan idiomas soportados, arquitectura interna, ni restricciones específicas de uso; el prompt de texto es en inglés en los ejemplos del autor.
- Requisitos, backend y configuración descritos están orientados a Apple silicon con Metal; no hay datos para GPU x86 ni para otros backends.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Magenta-RealTime-3-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- GGUF Q8_0 de referencia: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF
- GuitarSet 1.1.0 (Zenodo): https://doi.org/10.5281/zenodo.3371780
- audio.cpp v0.9.8 Mac arm64 Metal: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- ACE Music 0.3.4: https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/tag/v0.3.4
- Catálogo de modelos de ACE Music: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/v0.3.4/docs/catalog/models.md#magenta_realtime_3
- Guía de audio.cpp en ACE Music: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/v0.3.4/docs/AUDIOCPP.md#desktop-setup
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Detalles del benchmark: ./benchmark.json (dentro del repositorio de Hugging Face)
