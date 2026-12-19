# strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K

## Resumen

Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K es una cuantizacion en formato GGUF (Q4_K) del modelo Qwen3-ForcedAligner-0.6B de Alibaba Qwen, preparada por el usuario strangelab para su uso con la libreria audio.cpp. El modelo original realiza alineamiento forzado (forced alignment): dado un audio y su transcripcion exacta, devuelve las marcas temporales a nivel de palabra. Esta version cuantizada reduce el paquete de descarga un 33,15 % respecto al Q8_0 de referencia (763.885.600 bytes frente a 1.142.622.368 bytes) manteniendo una precision practicamente identica en las pruebas publicadas.

La relevancia de esta ficha radica en que permite ejecutar alineamiento forzado de forma completamente offline en CPU, sin GPU ni servicios en la nube, con un modelo de 0,6B de parametros. Es util para generar subtitulos sincronizados, anotar corpus de audio para entrenamiento de ASR o TTS, y producir datasets de marcas temporales en ingles, japones y coreano.

El modelo esta publicado bajo licencia Apache 2.0 y se distribuye como un unico paquete GGUF de aproximadamente 0,8 GB, orientado a despliegue local en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base Qwen/Qwen3-ForcedAligner-0.6B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 0,6B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (esta ficha); el autor compara con Q8_0 como referencia |
| Idiomas soportados | en, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria audio.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ForcedAligner-0.6B, un modelo de la familia Qwen3 especializado en alineamiento forzado. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni el corpus de entrenamiento del modelo original. Esta ficha se centra en la version cuantizada Q4_K, que aplica cuantizacion de 4 bits con el esquema K-quants de GGUF sobre los pesos del modelo base, reduciendo el tamano del paquete en 378.736.768 bytes (33,15 %) respecto al Q8_0.

La model card del autor documenta que la cuantizacion Q4_K preserva el comportamiento del Q8_0 en las pruebas realizadas: en el conjunto ICSI (576 fronteras de palabra), ambos formatos aciertan 349 fronteras dentro de 50 ms, y Q4_K incluso reduce ligeramente las fronteras con error superior a 200 ms (32 frente a 37). En el conjunto AMI (496 fronteras), Q4_K acierta 385 dentro de 50 ms frente a 383 de Q8_0. En japones y coreano, las unidades coincidentes con Q8_0 son 138 de 138 y 102 de 102 respectivamente. No se documenta en la informacion disponible si el modelo base emplea RLHF, DPO u otras tecnicas de ajuste.

## Capacidades

- Alineamiento forzado de audio con texto suministrado: devuelve marcas temporales a nivel de palabra para transcripciones exactas.
- Generacion de marcas temporales para subtitulos sincronizados.
- Soporte multilingue limitado a ingles, japones y coreano.
- Ejecucion completamente offline sobre CPU (las pruebas del autor se realizaron en Apple M4 CPU).
- Integracion con la libreria audio.cpp mediante formato GGUF.
- Segmentacion en japones y coreano (evaluada en FLEURS segun la model card).
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada mas alla del propio alineamiento.

## Casos de uso

- Generacion de subtitulos sincronizados: dado un video con transcripcion conocida, el modelo produce marcas temporales por palabra que permiten renderizar subtitulos con resaltado karaoke o sincronizacion fina, ejecutandose en local sin depender de APIs.
- Anotacion de corpus para entrenamiento de ASR: en pipelines de datos, se alinea automaticamente cada clip con su transcripcion para obtener etiquetas a nivel de palabra, reduciendo el trabajo manual de anotacion.
- Evaluacion de sistemas ASR: comparando las marcas temporales del modelo con las de un ASR en produccion se detectan desalineaciones y se mide la calidad temporal de las transcripciones.
- Produccion de datasets para TTS: las marcas por palabra permiten segmentar audios largos en unidades alineadas con el texto, utiles para entrenar modelos de sintesis con control temporal.
- Indexacion y busqueda en archivos de audio: con marcas por palabra se puede construir un indice que permita saltar al instante exacto donde se pronuncia un termino en grabaciones de reuniones o podcasts.
- Transcripcion de reuniones en ingles (ICSI, AMI): el autor valida el modelo sobre excerpts de reuniones ICSI y AMI, por lo que es adecuado para alinear transcripciones de reuniones con marcas por palabra.
- Procesamiento offline en entornos sin GPU: al ejecutarse en CPU con audio.cpp, encaja en portatiles, servidores sin acelerador o dispositivos embebidos para tareas de alineamiento por lotes.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor (no verificados de forma independiente, segun el campo `verified: false` del model-index). Las pruebas se realizaron en Apple M4 CPU con los valores por defecto nativos de CPU.

| Metrica | Q4_K (esta ficha) | Q8_0 (referencia) |
|---|---|---|
| Tamano del paquete (bytes) | 763.885.600 | 1.142.622.368 |
| Ahorro de descarga frente a Q8_0 | 33,15 % | — |
| ICSI: fronteras dentro de 50 ms (de 576) | 349 | 349 |
| ICSI: fronteras con error > 200 ms o ausentes (de 576) | 32 | 37 |
| ICSI: intervalos positivos dentro del audio (de 288) | 288 | 287 |
| AMI: fronteras dentro de 50 ms (de 496) | 385 | 383 |
| AMI: fronteras con error > 200 ms o ausentes (de 496) | 31 | 30 |
| AMI: intervalos positivos dentro del audio (de 248) | 247 | 247 |
| Japones: unidades coincidentes con Q8_0 (de 138, 5 clips) | 138 | — |
| Coreano: unidades coincidentes con Q8_0 (de 102, 5 clips) | 102 | — |

Evaluacion agregada en ingles (67 clips de ICSI y AMI, 536 palabras, 1072 fronteras):

| Metrica | Valor |
|---|---|
| Clips de reunion en ingles con texto suministrado | 67 |
| Fronteras de palabra evaluadas | 1072 |
| Fronteras dentro de 50 ms | 734 |
| Fronteras con error > 200 ms o ausentes | 63 |

Evaluacion con audio rellenado con ceros (padding a 30 s, 536 palabras):

| Metrica | Q4_K | Q8_0 |
|---|---|---|
| Palabras completamente en la cola de ceros anadida (de 536) | 5 | 4 |
| Fronteras con error > 200 ms (de 1072), padding a 30 s | 75 | 73 |
| Palabras en cola de ceros, recortado a 250 ms | 5 | 4 |
| Fronteras con error > 200 ms, recortado a 250 ms | 77 | 75 |
| Fronteras desplazadas > 200 ms por el padding (de 1072) | 22 | 25 |

Alineamiento de dos transcripciones de cinco minutos en audio.cpp 0.9.8 (AMI EN2002a e IS1009a, 60 a 360 s, 1592 palabras, referencias automaticas):

| Metrica | Q4_K |
|---|---|
| Por grupos: fronteras dentro de 50 ms (de 3184) | 1980 |
| Por grupos: fronteras con error > 200 ms o ausentes (de 3184) | 717 |
| Una marca cada vez: fronteras dentro de 50 ms (de 3184) | 2149 |
| Una marca cada vez: fronteras con error > 200 ms o ausentes (de 3184) | 497 |

Nota del autor: ambos ficheros Qwen rechazaron las dos pistas sin dividir.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta pensado para ejecutarse en CPU; el paquete Q4_K ocupa 763.885.600 bytes (aproximadamente 0,71 GiB) y el Q8_0 de referencia 1.142.622.368 bytes (aproximadamente 1,06 GiB).
- GPU recomendadas: no se especifican en la informacion disponible; las pruebas del autor se hicieron en Apple M4 CPU.
- Cabe en GPU de consumo: si, dado el tamano del paquete Q4_K (menos de 1 GB), cabe en cualquier GPU consumer moderna, aunque la informacion disponible no documenta el rendimiento en GPU.
- Opciones de despliegue: audio.cpp (libreria declarada del modelo); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica que las pruebas se ejecutaron con valores por defecto nativos de CPU en Apple M4.

## Comparativa con modelos similares

La informacion disponible solo permite comparar esta ficha con su propia referencia Q8_0 del mismo modelo base. No se proporcionan datos de otros modelos de alineamiento forzado comparables.

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K (esta ficha) | 0,6B | no disponible | GGUF | Apache 2.0 | 763.885.600 bytes | Cuantizacion Q4_K para audio.cpp |
| Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF Q8_0 (referencia del autor) | 0,6B | no disponible | GGUF | Apache 2.0 | 1.142.622.368 bytes | Referencia de mayor precision y mayor tamano |
| Otros modelos de alineamiento forzado | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Los resultados de benchmarks del model-index estan marcados como `verified: false`; son datos declarados por el autor y no verificados de forma independiente.
- El autor indica que el solapamiento con datos de entrenamiento es desconocido en las evaluaciones en ingles.
- En las pruebas de audio rellenado con ceros, 5 de 536 palabras quedaron completamente dentro de la cola de ceros anadida, lo que indica que el padding puede desplazar marcas temporales; se recomienda recortar el silencio final o usar el clamp de marcas temporales.
- En transcripciones largas (dos pistas de cinco minutos en audio.cpp 0.9.8), el autor reporta que ambos ficheros Qwen rechazaron las pistas sin dividir; es necesario dividir el audio en segmentos.
- En el modo por grupos sobre cinco minutos, 717 de 3184 fronteras tuvieron error superior a 200 ms o faltaron, frente a 497 en el modo de una marca cada vez; el rendimiento empeora en segmentos largos.
- Idiomas soportados limitados a ingles, japones y coreano; no hay evidencia de soporte para castellano en la informacion disponible.
- El modelo requiere que se le suministre el texto exacto de la transcripcion; no realiza reconocimiento de voz por si mismo.
- No se documentan sesgos conocidos ni riesgos de alucinacion en la informacion disponible, aunque al ser un modelo de alineamiento con texto suministrado, el riesgo de generar contenido nuevo es bajo por diseno.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-ForcedAligner-0.6B y de la libreria audio.cpp.
- No se documentan requisitos de version de audio.cpp mas alla de la mencion a la version 0.9.8 en las pruebas de cinco minutos.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Seccion de marcas temporales en ingles: https://huggingface.co/strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K#word-timestamps-for-an-english-transcript
- Seccion de marcas temporales con audio rellenado: https://huggingface.co/strangelab/Qwen3-ForcedAligner-0.6B-audio.cpp-GGUF-Q4_K#word-timestamps-in-padded-audio
