# Tabahi/CUPE-3-mls7

## Resumen

CUPE-3-mls7 (también referido como p3cupe) es un codificador fonético convolucional (CNN) sin contexto, desarrollado por el autor Tabahi, especializado en alineamiento forzado y segmentación de fonemas sobre audio de habla. El modelo genera una distribución de probabilidad sobre un inventario de 66 fonemas (ph66) cada 5 ms, con un campo receptivo de 38,9 ms por frame y ventanas de audio de 120 ms como máximo. Los límites entre fonemas se derivan de un decodificador Viterbi segmentario aplicado sobre la secuencia fonética conocida, leyendo el cruce entre posteriores adyacentes.

La relevancia de este modelo radica en su carácter multilingüe: es la única variante de CUPE v3 entrenada sobre siete idiomas no ingleses (alemán, español, francés, italiano, neerlandés, polaco y portugués), con 100 horas por idioma procedentes de Multilingual LibriSpeech (700 horas totales). Se entrenó desde pesos aleatorios durante cuatro épocas, sin etiquetas de frontera (el modelo nunca vio inglés durante el entrenamiento), lo que lo convierte en una pieza útil para pipelines de alineamiento forzado en lenguas europeas donde no existen anotaciones de límites fonéticos.

Con 13,5 millones de parámetros y un peso de repositorio de 0,2 GB, es un modelo ligero pensado para ejecutarse en CPU. La model card indica que ha sido superado por p4mbfa (`Tabahi/mbfa-<language group>`), que emplea etiquetas estándar de G2P, pero se conserva por compatibilidad con el pipeline ph66 de BFA. La licencia es AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN convolucional sin contexto (context-free), codificador fonético con ventanas de 120 ms |
| Parámetros totales | 13.544.596 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 120 ms de audio por frame; campo receptivo de 38,9 ms; stride de 5 ms entre frames |
| Tipos de cuantización | no disponible |
| Idiomas soportados | de, es, fr, it, nl, pl, pt |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo); checkpoint PyTorch Lightning en formato pickle (`ckpt/`) |

## Arquitectura y entrenamiento

El modelo es un codificador convolucional sin contexto que procesa audio a 16 kHz y produce, cada 5 ms, una distribución sobre 67 etiquetas (índice 0 = SIL, más 66 fonemas ph66; la última ranura, "noise", nunca se entrena). Cada frame ve como máximo 120 ms de audio, con un campo receptivo efectivo de 38,9 ms. Dispone de dos cabezas: una de fonemas (67 clases) y otra de grupos fonéticos (17 clases). El alineamiento forzado se realiza mediante un decodificador Viterbi segmentario sobre la secuencia fonética conocida, con parámetros de decodificación definidos en `config.json` (mínimo 6 frames, soft 10 frames, bonus de onset log-mel de 30,0).

El entrenamiento se realizó sobre Multilingual LibriSpeech MLS_7l_100h: 100 horas de cada uno de los siete idiomas (700 horas, sin inglés), durante cuatro épocas desde pesos aleatorios, con `noise_level` 0.01, objetivos suaves (`soft_target_mix` 1.0), `min_phone_frames` 6, `soft` 4, bonus de onset 30 y rampa 3. El checkpoint publicado (`pa07a`) es el final tras las cuatro épocas, no seleccionado sobre TIMIT. No se emplearon etiquetas de frontera, ya que estas no existen fuera del inglés; por ello las métricas reportadas son sobre TIMIT en inglés, midiendo la transferencia a un idioma no visto. El checkpoint se puede usar como inicialización para `CUPE-3-en`, que continúa el entrenamiento sobre LibriSpeech.

## Capacidades

- Reconocimiento de fonemas: clasificación por frame sobre el inventario ph66 cada 5 ms.
- Segmentación y alineamiento forzado de fonemas: decodificación Viterbi segmentaria sobre una secuencia fonética conocida, con fronteras leídas en el cruce de posteriores adyacentes.
- Clasificación en 17 grupos fonéticos mediante cabeza secundaria.
- Procesamiento multilingüe en siete lenguas europeas (de, es, fr, it, nl, pl, pt).
- Inferencia en CPU (el ejemplo de uso del autor emplea `device="cpu"`).
- Procesamiento por ventanas con solapamiento (`slice_windows` / `stitch_windows`) para audio de duración arbitraria.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio generativo: es un modelo puramente discriminativo de fonética.

## Casos de uso

- Alineamiento forzado de corpus de habla en lenguas europeas: dado un audio y su transcripción convertida a secuencia ph66, el modelo localiza los límites fonéticos mediante Viterbi, útil para crear corpus fonéticamente anotados en español, francés, italiano, neerlandés, polaco, portugués o alemán sin depender de etiquetas manuales.
- Anotación de datasets para entrenamiento de TTS: la segmentación por fonemas permite extraer duraciones y fronteras para modelos de síntesis de voz en los siete idiomas cubiertos.
- Investigación en fonética computacional: la salida de posteriores cada 5 ms y los grupos fonéticos permiten analizar realizaciones alofónicas y variación entre lenguas.
- Preprocesado en pipelines de reconocimiento de habla: las fronteras fonéticas pueden alimentar modelos acústicos o sistemas de evaluación de pronunciación.
- Evaluación de pronunciación asistida por ordenador: la comparación entre la secuencia esperada y las posteriores permite detectar desviaciones a nivel de fonema.
- Inicialización de modelos derivados: el checkpoint sirve como `trunk_init_path` para p4mbfa o como punto de partida para `CUPE-3-en` en inglés.
- Despliegue en entornos con recursos limitados: con 13,5 M de parámetros y 0,2 GB de pesos, puede ejecutarse en CPU dentro de servicios de procesado por lotes.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados sobre TIMIT (inglés, no visto en entrenamiento), con 400 clips divididos en mitad `tune` y mitad `holdout`:

| Métrica | Valor |
|---|---|
| `timit_lev_f1_25ms_tune` | 70,96 |
| `timit_lev_f1_25ms_holdout` | 71,70 |
| `timit_lev_f1_25ms_bonus0_holdout` | 65,12 |
| `timit_phone_hit_25ms_bonus0_holdout` | 64,20 |
| `timit_phone_hit_25ms_holdout` | 62,14 |

`lev_f1_25ms` es la F1 de fronteras fonéticas con tolerancia de 25 ms; `phone_hit_25ms` es la proporción de fonemas cuyo onset cae dentro de 25 ms. `bonus0` corresponde al mismo decodificador sin el bonus de onset. Como referencia, el modelo inglés `CUPE-3-en-base` obtiene 76,00 en `lev_f1_25ms`. No se han publicado métricas específicas para los siete idiomas de entrenamiento en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 13,5 M de parámetros; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 3060 o superior) acelera el procesado por lotes, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de memoria; el ejemplo del autor usa CPU.
- Opciones de despliegue: código propio del repositorio `github.com/tabahi/bfa_models` (directorio `p3cupe/`), con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto / ventana | F1 fronteras (TIMIT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CUPE-3-mls7 | 13,5 M | 7 (de, es, fr, it, nl, pl, pt) | 120 ms por frame, stride 5 ms | 71,70 (holdout) | AGPL-3.0 | Hugging Face |
| CUPE-3-en-base | no disponible | inglés | misma arquitectura CUPE v3 | 76,00 | no disponible | Hugging Face |
| p4mbfa (`Tabahi/mbfa-<language group>`) | no disponible | múltiples (estándar G2P) | no disponible | no disponible | no disponible | Hugging Face |

La model card indica que p4mbfa sucede a este modelo y emplea etiquetas estándar de G2P en muchas lenguas; CUPE-3-mls7 se mantiene por compatibilidad con el pipeline ph66 de BFA. No se dispone de datos de benchmarks de p4mbfa en la información proporcionada.

## Limitaciones y advertencias

- El modelo nunca se entrenó con inglés; las métricas de TIMIT miden transferencia, no rendimiento nativo en los siete idiomas de entrenamiento.
- No existen etiquetas de frontera fuera del inglés, por lo que la calidad del alineamiento en los idiomas cubiertos no está cuantificada en la model card.
- La ranura "noise" del inventario ph66 nunca se entrena; no debe esperarse una clase de ruido fiable.
- Requiere una secuencia fonética conocida (transcripción convertida a ph66) para el alineamiento forzado; no realiza reconocimiento libre de habla.
- El checkpoint en `ckpt/` es un pickle de PyTorch Lightning: solo debe cargarse si se confía en el repositorio.
- Licencia AGPL-3.0: el uso comercial implica obligaciones de copyleft sobre el código derivado que se distribuya o se ofrezca como servicio en red; conviene revisar con asesoría legal.
- Modelo superado por p4mbfa según el propio autor; para nuevos proyectos se recomienda evaluar la alternativa.
- No se documentan sesgos específicos ni tasas de error por idioma; no disponibles.
- No apto para tareas generativas, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Tabahi/CUPE-3-mls7
- Repositorio de código: https://github.com/tabahi/bfa_models (directorio `p3cupe/`)
- DOI: https://doi.org/10.57967/hf/12102
- Modelo sucesor: https://huggingface.co/Tabahi/mbfa-<language group> (referencia en la model card)
- Modelo inglés relacionado: `CUPE-3-en` / `CUPE-3-en-base` (referenciado en la model card; URL no disponible)
