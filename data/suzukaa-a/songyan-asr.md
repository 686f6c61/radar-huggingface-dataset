# Suzukaa-a/songyan-asr

## Resumen

SongyanASR v4.3 es un sistema de reconocimiento automático del habla (ASR) orientado a la inferencia 100 % en dispositivo (on-device), desarrollado por Suzukaa-a. Cubre reconocimiento de mandarín, cantonés, inglés y cambio de código (code-switching) entre chino/cantonés e inglés, e incluye un postprocesador de texto hablado orientado a evitar alucinaciones. Se distribuye en tres niveles de tamaño (S, M y L) en un formato propietario `.syasr`, más un módulo compartido `.sypost`.

El modelo se publica como pesos puros sin código de inferencia estándar (no hay safetensors ni GGUF), lo que implica que el usuario debe disponer del runtime SongyanASR para cargarlos. Su relevancia radica en la combinación de reconocimiento multilingüe con cambio de código en un tamaño reducido (desde 325 MiB), apto para dispositivos con recursos limitados, y en la inclusión de un postprocesador que reduce inserciones espurias en silencios.

No se dispone de información sobre la arquitectura interna (transformer, conformer, etc.), el número de parámetros ni los datos de entrenamiento más allá de la declaración de que las fuentes son permisivas comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (formato propietario `.syasr`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen tres niveles S/M/L en tamaños fijos) |
| Idiomas soportados | Chino mandarín (zh), cantonés (yue), inglés (en) y cambio de código CN/YUE–EN |
| Licencia | GPL-3.0-only |
| Formato de pesos | `.syasr` (ASR) y `.sypost` (postprocesador), formato propietario |

Tamaños de los ficheros publicados:

| Fichero | Nivel | Tamano |
|---|---|---|
| `songyan_asr_l_1312mb.syasr` | L (Flagship) | 1.431 MiB |
| `songyan_asr_m_567mb.syasr` | M (Balanced) | 567 MiB |
| `songyan_asr_s_315mb.syasr` | S (Compact) | 325 MiB |
| `songyan_postproc_v1.sypost` | Compartido | 22,3 MiB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo (no se especifica si es un transformer, conformer, híbrido o SSM), ni el número de parámetros, ni la longitud de contexto de audio, ni el volumen o composición del corpus de entrenamiento. Tampoco se indica si hubo ajuste por RLHF, DPO u otras técnicas de alineación.

Lo único documentado es que todos los modelos base, profesores y corpus de entrenamiento declarados son 100 % permisivos comercialmente (`Apache-2.0`, `MIT`, `CC-BY`, `CC0`). El sistema se acompaña de un postprocesador `.sypost` v2 descrito como "zero-hallucination spoken post-processor", con una latencia declarada de aproximadamente 2,8 ms y métricas de conservación de precisión (`keep_acc = 95,86 %`) y compuesta (`composite = 0,9289`).

## Capacidades

- Reconocimiento automático del habla en mandarín, cantonés e inglés, con soporte de cambio de código CN/YUE–EN.
- Reconocimiento de cantonés con caracteres específicos (`佢`, `喺`, `唔`, `嘅`, `咗`).
- Inferencia 100 % en dispositivo (on-device), sin dependencia de servicios en la nube.
- Postprocesado de texto hablado orientado a evitar alucinaciones, con una tasa declarada de 0/20 inserciones en silencio para los tres niveles.
- Soporte de hotwords con métricas separadas de positivos y negativos (`pos` / `neg`).
- Tres niveles de compromiso tamaño/precisión (S, M, L) seleccionables según recursos.
- No se documenta soporte de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- Subtitulado y transcripción offline en dispositivos móviles o embebidos: el nivel S (325 MiB) permite ejecutar ASR local sin conexión en terminales con memoria limitada, útil para notas de voz, grabaciones de reuniones o transcripción de audio en movilidad.
- Atención al cliente en Hong Kong y regiones con bilingüismo cantonés-inglés: el soporte de cambio de código CN/YUE–EN y de caracteres cantonés específicos permite transcribir conversaciones reales donde el hablante alterna idiomas dentro de la misma frase.
- Generación de subtítulos para contenido audiovisual en mandarín y cantonés: el nivel L (1.431 MiB) ofrece la menor tasa de error en `FLEURS` (3,62 % en `cmn`, 4,65 % en `yue`), adecuado para postproducción donde la precisión prima sobre el tamaño.
- Dictado por voz en aplicaciones de productividad: el postprocesador `.sypost` con 0/20 inserciones en silencio reduce el texto espurio en pausas, un problema habitual en dictado continuo.
- Sistemas de transcripción con vocabulario específico: el soporte de hotwords permite sesgar el reconocimiento hacia nombres propios, marcas o términos técnicos con métricas de positivos y negativos documentadas.
- Procesamiento de audio en entornos sin conectividad o con requisitos de privacidad: al ser on-device y con pesos puros, el audio no sale del dispositivo, lo que encaja en escenarios sanitarios, legales o industriales con restricciones de confidencialidad.
- Evaluación e integración en pipelines de investigación en ASR multilingüe: los tres niveles permiten comparar compromisos de tamaño y precisión en un mismo conjunto de pruebas (`FLEURS`, `hk8545`, `seame_dev_man`).

## Benchmarks y rendimiento

Los resultados publicados en la model card (tasas de error, presumiblemente WER/CER, en porcentaje; menor es mejor):

| Nivel | FLEURS `cmn` | FLEURS `yue` | FLEURS `en` | `hk8545` (HK real) | `seame_dev_man` (CSW) | Hotwords `pos` / `neg` | Silencio |
|---|---:|---:|---:|---:|---:|---|---:|
| L (Flagship) | 3,62 % | 4,65 % | 5,72 % | 4,08 % | 33,03 % | 5,03 % / 4,40 % | 0/20 |
| M (Balanced) | 5,05 % | 6,36 % | 7,56 % | 8,16 % | 38,55 % | 6,19 % / 4,40 % | 0/20 |
| S (Compact) | 7,24 % | 8,20 % | 9,04 % | 8,16 % | 38,07 % | 10,06 % / 4,40 % | 0/20 |
| Postprocesador `.sypost` | — | — | — | — | — | — | `keep_acc = 95,86 %`, `composite = 0,9289`, ~2,8 ms |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el tamaño de los pesos es de 325 MiB (S), 567 MiB (M) y 1.431 MiB (L), más 22,3 MiB del postprocesador. La memoria total dependerá del runtime y del búfer de audio.
- GPU recomendadas: no disponible. El modelo está etiquetado como `on-device`, por lo que el objetivo declarado son dispositivos locales más que GPUs de datacenter.
- Compatibilidad con GPU de consumo: no se documenta; por tamaño de pesos, los tres niveles caben holgadamente en cualquier GPU de consumo moderna, pero no hay confirmación del runtime.
- Opciones de despliegue: no disponibles en la información proporcionada. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.syasr`/`.sypost` es propietario y requiere el runtime SongyanASR.
- Latencia y throughput: solo se documenta la latencia del postprocesador (~2,8 ms). No hay datos de latencia ni throughput del ASR.

## Comparativa con modelos similares

No se dispone de información comparativa con otros modelos en la documentación proporcionada. Como referencia estructural, el modelo se posiciona en la categoría de ASR multilingüe on-device con cambio de código, pero no se han publicado comparaciones directas con alternativas en la información disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SongyanASR v4.3 (S/M/L) | No disponible | No disponible | zh, yue, en + CSW | GPL-3.0-only | `.syasr` / `.sypost` |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia GPL-3.0-only impone obligaciones de copyleft: cualquier distribución de software que integre el modelo debe publicarse bajo GPL-3.0, lo que puede ser incompatible con productos propietarios.
- El formato de pesos es propietario (`.syasr`, `.sypost`), lo que limita la portabilidad y obliga a depender del runtime SongyanASR; no hay conversión documentada a safetensors, GGUF u otros formatos estándar.
- No se documenta la arquitectura, el número de parámetros ni el corpus de entrenamiento, lo que dificulta la auditoría técnica y la reproducibilidad.
- La tasa de error en cambio de código (`seame_dev_man`) es notablemente alta (33,03 % en el nivel L, 38,55 % en M, 38,07 % en S) en comparación con el resto de métricas; el rendimiento en habla code-switched real es sensiblemente peor que en habla monolingüe.
- El nivel S iguala al M en `hk8545` (8,16 %) pero empeora en `FLEURS` y en hotwords positivos (10,06 % frente a 6,19 %), por lo que la elección de nivel afecta de forma desigual según la tarea.
- No hay información sobre sesgos lingüísticos, acentos no cubiertos, ruido ambiental ni dominios de aplicación; el riesgo de alucinación se mitiga con el postprocesador, pero no se documenta su comportamiento fuera de los conjuntos de prueba indicados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- No se documentan requisitos de hardware, latencia del ASR ni opciones de despliegue estándar, lo que dificulta la planificación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Suzukaa-a/songyan-asr
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
