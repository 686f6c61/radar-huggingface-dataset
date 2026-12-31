# scrya-com/platos-ears-qwen4

## Resumen

Plato's Ears — Qwen4-35B-A3B Independent Port es un port independiente del sistema Plato's Ears (originalmente sobre GLM-5.3-Flash) a un receptor congelado Qwen4-35B-A3B-NVFP4, desarrollado por scrya-com. El proyecto aplica una técnica de adaptación «zero-backprop» basada en procrustes y conexiones hiper-constreñidas a un manifold de 4 flujos, entrenando las capacidades de transcripción musical ex-vivo sin actualizar ni un solo parámetro del receptor.

El repositorio (0,4 GB) combina tres piezas: el puente hacia Qwen4 para las partes no musicales, un «Note Ear» (transformer de 16,3 M de parámetros, con dos copias entrenadas promediadas y umbral por defecto 0,4) que procesa características de SheetSage2 a 25 Hz para detectar ataques de nota, notas sonando y familia de instrumento (keys, plucked, strings, winds, bass, pad, voice), y el script `song_to_abc.py`, que integra beats y acordes de SheetSage2 para generar notación ABC con hasta cinco partes.

Es relevante ahora porque documenta una alternativa no convencional al fine-tuning clásico (adaptación cross-modal sin backprop mediante procrustes) y porque la versión `bach_real_v2` del 31 de diciembre de 2026 incorpora corales de Bach a 4 voces y conjuntos acústicos reales (URMP, MAESTRO, VSL), elevando el F1 de nota en clips reales retenidos del 62,0 % al 81,6 %. Su uso comercial está restringido en la parte musical por la dependencia de SheetSage2 (CC BY-NC 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; Note Ear (16,3 M parámetros) + puente sobre receptor Qwen4-35B-A3B-NVFP4 congelado (2048-d, 40 capas, 4 flujos de hyper-connections constreñidas a manifold, n-gram hashing PLE en capa 1) |
| Parametros totales | No disponible para el receptor Qwen4-35B-A3B (el nombre indica 35B totales y A3B activos); Note Ear: 16,3 M (dos copias entrenadas promediadas) |
| Parametros activos | No disponible (el identificador A3B sugiere ~3B activos, dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (receptor congelado Qwen4-35B-A3B-NVFP4); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponibles para el modelo; la documentación y la interfaz están en inglés y japonés |
| Licencia | `apache-2.0-and-cc-by-nc-4.0` (Apache-2.0 para el puente Qwen4 y archivos fuera de `note_ear/`; CC BY-NC 4.0 para los pesos de `note_ear/` por dependencia de SheetSage2) |
| Formato de pesos | safetensors, PyTorch (`library_name: pytorch`); SheetSage2 externo en `sheetsage2_bf16.safetensors` |

## Arquitectura y entrenamiento

El sistema parte del receptor Qwen4-35B-A3B-NVFP4 congelado (dimensión 2048, 40 capas, conexiones hiper-constreñidas de 4 flujos limitadas a un manifold y n-gram hashing PLE en la capa 1) y le acopla un bloque «Note Ear» de 16,3 M parámetros entrenado ex-vivo. El Note Ear consume características de SheetSage2 a 25 Hz y predice tres salidas por nota: inicio, sonido sostenido y familia instrumental. La adaptación se realiza sin backprop sobre el receptor, mediante cálculo procrustes y una reconstrucción cross-modal alineada a la dimensión del receptor (2048-d frente a los 4096-d del modelo de origen).

El entrenamiento de la versión `bach_real_v2` añade 1.350 clips nuevos (141.083 notas, 25.557 notas de bajo menores que MIDI 52) a los 3.074 clips sintéticos previos (`clips/`, `clips2/`). Los datos nuevos incluyen 300 corales SATB de Bach de dominio público (corpus music21, BSD-3-Clause), 80 clips de contraste de octava de bajo, 970 clips acústicos reales del split `train` (270 mezclas URMP, 300 stems URMP aislados, 250 ventanas de piano MAESTRO y 150 clips de cuerdas/cello VSL), renderizados con TimGM6mb y FluidR3_GM, dejando MS Basic.sf3 estrictamente fuera del entrenamiento. La evaluación se hace con dos semillas (s0, s1) promediadas sobre 81 clips reales retenidos (`val_real_urmp_maestro`, sin solapamiento de piezas).

## Capacidades

- Transcripción musical de audio a eventos de nota: inicio, sostenimiento y nombre de nota con resolución temporal de 50–100 ms.
- Clasificación de familia instrumental por nota: `keys`, `plucked`, `strings`, `winds`, `bass`, `pad`, `voice`.
- Detección reforzada de líneas de bajo por debajo de MIDI 52 (rango 28–52), con F1 de 62,6 % en la métrica global y 80,4 % en mezclas URMP.
- Generación de partituras en notación ABC con hasta cinco partes combinando las salidas del Note Ear con beats, líneas de compás, tonalidad y acordes de SheetSage2.
- Puente cross-modal hacia Qwen4-35B-A3B congelado mediante adaptaciones procrustes sin entrenamiento de parámetros del receptor.
- Conversión completa de fichero WAV a partitura ABC mediante `song_to_abc.py` dentro del entorno Python de ComfyUI.
- Independencia editorial respecto del proyecto upstream `m-e-acc/platos-ears` y de los autores de SheetSage2.

## Casos de uso

- Transcripción automática de repertorio de cámara: el Note Ear detecta notas con F1 de 88,0 % en mezclas URMP de 2–5 instrumentos reales y `song_to_abc.py` produce una partitura ABC de hasta cinco partes lista para editar en herramientas que consuman ABC.
- Documentación de grabaciones de piano en estudio: con F1 de nota del 74,7 % en ventanas MAESTRO (piano Steinway), se pueden generar borradores de partitura revisables a mano para catálogos de archivo.
- Carga de corales de Bach en formato digital: al entrenar con 300 corales SATB de music21, el modelo es adecuado para pasar grabaciones rendidas de estos corales a ABC con partición por instrumento y línea de bajo identificada.
- Edición asistida con archivos ABC: la salida ABC con cinco partes se integra en editores y pipelines que conviertan a MusicXML o MIDI, manteniendo control de compases, tonalidad y acordes aportados por SheetSage2.
- Investigación en adaptación sin backprop: el repositorio incluye el arnés C++ de empalme, scripts de evaluación y trazas JSON de benchmarks, útiles para reproducir métodos procrustes y hyper-connections en modelos congelados.
- Prototipado dentro de ComfyUI: el script `note_ear/song_to_abc.py` se ejecuta en el entorno Python de ComfyUI con `sheetsage2_bf16.safetensors` en `models/audio_encoders/`, lo que permite añadir transcripción musical a flujos de generación de audio existentes.
- Análisis de línea de bajo en grabaciones reales: con F1 de 80,4 % a 50 ms en mezclas URMP para notas por debajo de 52, sirve para explorar arreglos y comprobar intervalos graves en material acústico.

## Benchmarks y rendimiento

Resultados sobre clips reales retenidos (`val_real_urmp_maestro`, 81 clips, 0 solapamiento de piezas; promedio de 2 semillas):

| Subconjunto / metrica | `v1` (`note_ear_real`, th=0.5) | `v2` (`bach_real_v2`, th=0.4) | Delta media |
|---|---:|---:|---:|
| 81 clips reales — F1 `note` (50 ms) | 62,0 % | 81,6 % | +19,6 pts |
| 81 clips reales — F1 `note+instrument` | 24,2 % | 77,9 % | +53,7 pts |
| 81 clips reales — F1 `note_any_octave` | 66,5 % | 84,1 % | +17,6 pts |
| 81 clips reales — F1 `bass <52` (50 ms) | 31,8 % | 62,6 % | +30,9 pts |
| 81 clips reales — F1 `bass <52` (100 ms) | 39,4 % | 66,1 % | +26,8 pts |
| Mezclas URMP (51) — `note` / `note+instrument` | 64,4 % / 21,1 % | 88,0 % / 82,6 % | +23,6 / +61,5 pts |
| Mezclas URMP (51) — `bass <52` (50 ms / 100 ms) | 46,7 % / 67,0 % | 80,4 % / 87,8 % | +33,7 / +20,8 pts |
| Piano MAESTRO (30) — `note` / `note+instrument` | 59,3 % / 27,6 % | 74,7 % / 72,8 % | +15,5 / +45,2 pts |
| Piano MAESTRO (30) — `bass <52` (50 ms / 100 ms) | 24,9 % / 26,8 % | 56,0 % / 58,1 % | +31,1 / +31,3 pts |

Resultados sobre música sintética retenida (F1 a 50 ms; `note` / `note+instrument`; MS Basic.sf3 nunca usado en entrenamiento):

| Test | `first_version` (solo limpio) | `v1` (`note_ear_real`) | `v2` (`bach_real_v2`) | Delta `v1→v2` (`note+inst`) |
|---|---:|---:|---:|---:|
| `test-tim` (cues de cine, limpio, librería vista) | 87,0 % / 66,9 % | 88,7 % / 61,0 % | 89,4 % / 67,2 % | +6,1 pts |
| `test-ms` (cues de cine, limpio, librería no vista) | 83,0 % / 57,0 % | 86,9 % / 54,1 % | 86,7 % / 61,3 % | +7,2 pts |
| `test-hard` (batería + voz + master, librería no vista) | 53,1 % / 19 % | 75,8 % / 45,4 % | 76,7 % / 47,8 % | +2,4 pts |
| `test-pop` (pop inventado, masterizado) | 49,9 % / 17 % | 76,1 % / 41,8 % | 76,1 % / 42,8 % | +1,0 pt |

La model card menciona además una evaluación de extremo a extremo «grabación → ABC → relectura» con 59 h, pero los resultados numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM del Note Ear: con 16,3 M de parámetros (dos copias promediadas) es del orden de decenas de MB en FP32; cabe en CPU y en cualquier GPU consumer.
- Receptor Qwen4-35B-A3B-NVFP4: los requisitos de VRAM no están disponibles en la información proporcionada; el formato NVFP4 implica hardware NVIDIA Blackwell para aceleración nativa.
- SheetSage2 (`sheetsage2_bf16.safetensors`) es una dependencia externa adicional cuyo consumo de VRAM no se detalla.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU consumer: sí para el Note Ear; para el receptor Qwen4 no hay datos disponibles.
- Despliegue: script Python `note_ear/song_to_abc.py` ejecutado dentro del entorno Python de ComfyUI, con `sheetsage2_bf16.safetensors` en `models/audio_encoders/`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la única referencia temporal es que el Note Ear lee características a 25 Hz (pasos de 40 ms).

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `scrya-com/platos-ears-qwen4` (este modelo) | Port zero-backprop sobre Qwen4-35B-A3B-NVFP4 + Note Ear de 16,3 M; salida ABC | 35B/A3B (según identificador) + 16,3 M | Apache-2.0 + CC BY-NC 4.0 | Hugging Face, 0 descargas, 0 likes |
| `m-e-acc/platos-ears` (upstream) | Plato's Ears original sobre GLM-5.3-Flash (4096-d) | No disponible | No disponible | Hugging Face |
| `m-a-p/SheetSage2` | Transcripción de lead sheets con supervisión sintética (arXiv:2610.05336) | No disponible | CC BY-NC 4.0 | Hugging Face; pesos no incluidos en este repo |

No se dispone de datos de rendimiento comparativos entre estos tres modelos dentro de la información proporcionada.

## Limitaciones y advertencias

- Uso comercial prohibido en la parte musical: todo lo que está en `note_ear/` depende de SheetSage2 (CC BY-NC 4.0) tanto para las características de audio en entrenamiento como en inferencia, y también para beats, compases, tonalidad y acordes del ABC resultante.
- Los pesos de SheetSage2 no se incluyen en el repositorio; hay que obtenerlos por separado.
- MS Basic.sf3 nunca se usó en entrenamiento, por lo que los resultados en librerías de sonido no vistas son sensiblemente peores (`test-hard`, `test-pop`).
- El F1 de notas de bajo por debajo de MIDI 52 sigue siendo el punto más débil: 62,6 % a 50 ms en el global real y 56,0 % en piano MAESTRO.
- El umbral por defecto del Note Ear es 0,4 y las métricas se reportan como media de dos semillas; no se documentan calibraciones por dominio.
- El proyecto es independiente y no está respaldado por el autor upstream, por Esoteric Ventures, por los autores de SheetSage2 ni por el equipo de Qwen.
- La información sobre idiomas, contexto, pipeline, benchmarks del receptor Qwen4 y requisitos de hardware no está disponible.
- Riesgo de alucinación de notas en pasajes poliédricos o con instrumentación densa: la métrica `note+instrument` en `test-hard` sigue en 47,8 %.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta; la madurez del proyecto en producción es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scrya-com/platos-ears-qwen4
- Fichero de licencias: https://huggingface.co/scrya-com/platos-ears-qwen4/blob/main/LICENSES.md
- Write-up interactivo (inglés): https://scrya.com/platos_ears_qwen4
- Write-up interactivo (japonés): https://scrya.com/ja/platos_ears_qwen4
- Proyecto upstream: https://huggingface.co/m-e-acc/platos-ears
- SheetSage2: https://huggingface.co/m-a-p/SheetSage2
- Paper de SheetSage2: https://arxiv.org/abs/2610.05336
- Paper citado (arXiv:1810.12247): https://arxiv.org/abs/1810.12247
- Paper citado (arXiv:2405.07987): https://arxiv.org/abs/2405.07987
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
