# uabbas79/mutqin-phoneme

## Resumen

Mutqin (مُتقِن) es un modelo de reconocimiento de fonemas para recitacion del Coran (tradicion Hafs 'an 'Asim) desarrollado por el usuario de Hugging Face uabbas79. Se basa en un ajuste fino de `facebook/wav2vec2-xls-r-1b` con cabeza CTC (`enc-ctc`) y ~967 millones de parametros, entrenado para transcribir los sonidos recitados (incluyendo vocales cortas, longitud vocalica y sukun) sin conocer previamente la aleya, y para senalar, dado el texto de la aleya, la palabra recitada de forma distinta a las lecturas legales.

Es relevante porque aborda una tarea muy especifica y de alto valor cultural: la deteccion automatica de errores de tajwid en recitaciones coranicas. La version v0.11 anade un modo robusto (`--robust`) para grabaciones con ruido o reverberacion, ademas de verificaciones opcionales de tajwid (`--madd`, `--ghunna`) y una "segunda opinion" para relocalizar banderas de error. Se trata de una release de investigacion, no un producto listo para produccion, con 172 descargas y soporte unicamente para arabe.

El modelo reporta un PER (phoneme error rate) del 0,54 % en el conjunto de test `correct_t1p_test` del Quran Tajweed Benchmark, segun los datos declarados por el autor en el model-index (verificado: falso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R 1B) con cabeza CTC; modelo base `facebook/wav2vec2-xls-r-1b` |
| Parametros totales | 967.470.251 (~967 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 17,7 GB; se menciona fp32 en la model card) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `facebook/wav2vec2-xls-r-1b`, un transformer de reconocimiento automatico del habla de tipo wav2vec2 con ~1.000 millones de parametros, al que se le anade una cabeza de clasificacion CTC para emitir secuencias de fonemas. La salida se organiza en subdirectorios de modelos (`phone/`, `phone_v422/`, `add_h1c/` y cabezas auxiliares), lo que refleja un diseno de ensemble: distintas copias del modelo especializadas en deteccion de errores, telefonIa de banda estrecha y relocalizacion de banderas.

El entrenamiento combina tres fuentes de datos declaradas: `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`. La model card no detalla el numero de tokens ni si hubo fases de RLHF o DPO; al tratarse de una tarea de transcripcion fonetica supervisada con CTC, el entrenamiento es tipicamente por maximizacion de verosimilitud. Las innovaciones tecnicas destacables son: (a) una verificacion automatica de banda telefonica para decidir que modelo puntua cada grabacion; (b) un modo ensemble que fusiona dos modelos de fonemas para band-limited; (c) cabezas ligeras sobre capas intermedias para relocalizar banderas de error; y (d) un modo robusto que enruta todas las grabaciones por los modelos `phone` para reducir falsos positivos en audio ruidoso.

## Capacidades

- Transcripcion de recitacion coranica a nivel de fonema (vocales cortas, longitud vocalica, sukun).
- Deteccion de errores de recitacion a nivel de palabra cuando se proporciona el texto de la aleya.
- Modo robusto (`--robust`) para grabaciones con ruido o reverberacion.
- Verificacion de tajwid opcional: `--madd` (longitud de vocal larga) y `--ghunna` (noon y meem con mushaddad).
- Segunda opinion: un modelo auxiliar puede anadir una bandera cuando los principales no detectan error.
- Relocalizacion de banderas para apuntar a la palabra mas probable de ser errónea.
- Deteccion de errores de vocal o longitud vocalica (`add_h1c/`) en grabaciones sin banderas previas.
- Manejo de audio telefonico de banda estrecha (señal limitada a menos de 4 kHz).
- Soporte multilingue limitado al arabe para recitacion coranica en Hafs 'an 'Asim.
- No se describe soporte de tool calling, vision ni audio general.

## Casos de uso

- **Correccion de recitacion en aplicaciones de aprendizaje**: el modelo transcribe fonos y compara contra el texto esperado para señalar la palabra donde el estudiante diverge, algo util para plataformas de memorizacion (hifz) con feedback automatizado.
- **Verificacion de calidad en produccion de audio coranico**: un estudio o plataforma editorial puede pasar las grabaciones por el modelo para detectar recitaciones con errores de tajwid antes de publicar, filtrando entre recitaciones validas.
- **Evaluacion en tiempo real de pruebas de recitacion**: en examenes o concursos, el modelo puede servir como primera pasada para localizar candidatos a error, dado el PER declarado del 0,54 % sobre audio de estudio en el benchmark.
- **Transcripcion fonetica para corpus linguistico**: investigadores pueden obtener anotaciones fonemicas automaticas de archivos de `fawazahmed0/quran-audio` para estudios comparativos de recitadores o de variantes de lectura.
- **Procesado de grabaciones de baja calidad**: el modo `--robust` permite usar el modelo con audio telefónico o con reverberacion, escenarios donde los modelos de fonemas reducen falsos positivos.
- **Pipeline de verificacion de tajwid (madd y ghunna)**: al activar `--madd` y `--ghunna` se obtienen veredictos especificos de longitud de vocal larga y de ghunna, utiles para auditar lecciones de tajwid de forma automatica.
- **Investigacion en deteccion de errores de pronunciacion**: el diseno de ensemble y de banderas relocalizadas proporciona una base experimental reutilizable para otros dominios de autocorreccion de lectura.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card). El PER es el metrico reportado; el resto de cifras son las publicadas por el autor en la model card.

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| Quran Tajweed Benchmark, `correct_t1p_test` | PER (phoneme error rate, %) | 0,54 | declarado por el autor; `verified: false` |
| PER en test de estudio (v0.4.2, `phone_v422/`) | PER (%) | 0,54 (v0.4.2 menor que 0,86 de version anterior) | comparativa interna de versiones |
| PER en test telefonico (v0.4.2) | PER (%) | 1,88 (v0.4.1: 4,73) | audio simulado |
| Tajweed Value (v0.8) | Tajweed Value | 51,90 (v0.6: 48,71) | errores reales en test |
| Phone (v0.8) | phone score | 43,48 (v0.6: 41,70) | errores reales |
| Unseen phone (v0.8) | score | 41,42 (v0.6: 39,52) | errores reales |
| Board score (v0.8) | board score | 79,13 (v0.6: 77,30) | errores reales |
| Board score (v0.4, estudio) | board score | 77,35 (v0.3: 77,45; v4.2.2: 74,80) | Tajweed Value 48,86 |
| Board score (v0.4, telefonico) | board score | 71,16 (v0.3: 67,84; v4.2.2: 69,41) | recitaciones correctas mal marcadas: 7,9 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible, pues corresponden a tareas de texto y no aplican a un modelo ASR.

## Requisitos de hardware

- **VRAM estimada**: la model card indica que el ensemble completo necesita una GPU con al menos 16 GB para grabaciones cortas (mas para grabaciones largas), con cuatro modelos de unos 12,6 GB en fp32.
- **GPU recomendadas**: no se listan modelos concretos; por el tamano (~967 M de parametros) y el requisito de 16 GB, encaja en GPU de datacenter como A100, H100 o L40S, y en consumer de gama alta como RTX 4090/3090 si se ejecuta un unico modelo.
- **Consumer GPU**: el modelo base (~1 B de parametros) cabe en una RTX 4090 con cuantizacion, aunque la model card no documenta opciones de cuantizacion; el ensemble completo no cabe en GPUs de gama media-baja.
- **Opciones de despliegue**: `transformers` con `pipeline_tag: automatic-speech-recognition`; el repo es `endpoints_compatible`. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| uabbas79/mutqin-phoneme | ~967 M | no disponible | Apache 2.0 | HF, 172 descargas | Es el modelo analizado; ensemble de 4 modelos |
| uabbas79/quran-phoneme-w2v-bert | no disponible | no disponible | no disponible en esta ficha | HF | Mencionado como fuente de tecnicas (`phone_v422/` v4.2.2) y de cabezas de tajwid; citado como base de comparacion en la model card |
| facebook/wav2vec2-xls-r-1b | ~1 B | no disponible | no disponible en esta ficha | HF | Modelo base preentrenado; no especializado en fonemas coranicos |
| Modelos ASR generales en arabe | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- **Release de investigacion**: la model card la etiqueta explicitamente como `research release`, sin garantias de robustez en produccion.
- **Dominio muy restringido**: solo recitacion coranica en Hafs 'an 'Asim en arabe; no es un ASR general.
- **Metricas no verificadas**: el PER de 0,54 % esta marcado como `verified: false`; proviene del propio autor.
- **Seleccion post-hoc**: la v0.6 se eligio tras comparar variantes en las mismas grabaciones de test, por lo que sus numeros de test son evidencia mas debil que una primera lectura.
- **Falsos positivos**: las recitaciones correctas mal marcadas suben del 7,98 % al 8,48 % y hasta el 11,29 % segun la version; marcador relevante para no penalizar recitadores correctos.
- **Modo robusto**: reduce falsos positivos en ruido a costa de detectar menos errores en audio de studio limpio.
- **Alucinacion/transcripcion erronea**: en grabaciones con errores reales, la transcripcion puede desviarse (12,28 % vs 13,99 % de la version anterior); no sustituye a la revision humana.
- **Requisitos de hardware**: el ensemble completo exige al menos 16 GB de GPU, lo que excluye estaciones modestas.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar atribuciones y las licencias de los datasets de origen (`tarteel-ai/tlog`, `fawazahmed0/quran-audio`, `obadx/muaalem-annotated-v3`).
- **Sesgos**: no se documentan sesgos conocidos; al centrarse en una tradicion de recitacion concreta, puede no generalizar a otras lecturas (qira'at).

## Enlaces

- Hugging Face: https://huggingface.co/uabbas79/mutqin-phoneme
- Modelo relacionado: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-1b
- Dataset: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Benchmark: Quran-Lab/quran-tajweed-benchmark (no se proporciona URL directa en la informacion disponible)
