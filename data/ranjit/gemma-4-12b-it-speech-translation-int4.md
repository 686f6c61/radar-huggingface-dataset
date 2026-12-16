# Ranjit/gemma-4-12b-it-speech-translation-int4

## Resumen

`Ranjit/gemma-4-12b-it-speech-translation-int4` es una familia de variantes comprimidas y cuantizadas de `google/gemma-4-12b-it`, especializadas en traducción directa de voz en inglés a texto en alemán o chino. El autor combina cuantización de 4 bits (formato W4A16 mediante AutoRound), poda de capas, destilación de conocimiento y recorte de vocabulario para reducir el modelo de 22,28 GiB (bf16) a entre 3,56 y 5,07 GiB, manteniendo o incluso mejorando la calidad de traducción medida con COMET sobre el corpus ACL 60/60.

El repositorio contiene múltiples subcarpetas, cada una con un compromiso distinto entre tamaño y calidad: modelos de 48 capas completas (`48L-full`, `48L-de`, `48L-zh`), variantes con paso de cuantización por capa o por matriz (`-4.5G`, `-4.2G`, `-4.0G`, `-3.8G`, `-pm`) y modelos podados a 44, 40 y 36 capas. La variante principal `48L-full` ocupa 5,07 GiB y obtiene COMET 73,43 en inglés→alemán y 78,55 en inglés→chino, frente a 71,74 y 76,33 del modelo base sin comprimir.

Es relevante porque demuestra que es posible desplegar un modelo multimodal de 12B parámetros para traducción de voz en hardware de consumo (GPU de 8-12 GB de VRAM) sin sacrificar calidad, mediante una combinación poco habitual de técnicas de compresión guiadas por curvas de distorsión de tasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, decoder de 48 capas en la variante full) |
| Parametros totales | 12B (modelo base `google/gemma-4-12b-it`); no se indica el recuento exacto tras la compresión |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 (AutoRound), con paso de cuantizacion por capa y por matriz en variantes `-pm`; comparado con bitsandbytes NF4 en el proceso de desarrollo |
| Idiomas soportados | en, de, zh (los modelos `-de` y `-zh` restringen la salida a su idioma objetivo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; `torch.save(model.state_dict())` para medir tamanos) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it`, un transformer multimodal de 12B parámetros con encoder de audio y decoder de 48 capas. Sobre esa base, el autor aplica un pipeline de compresión en varias etapas: cuantización INT4 W4A16 con AutoRound (en lugar de NF4 de bitsandbytes), poda de capas del decoder (de 48 a 44, 40 o 36), destilación de conocimiento y auto-destilación, recorte de vocabulario (de 262k tokens a 168k para alemán o 52k para chino), y codificación por entropía guiada por curvas de distorsión de tasa (rate-distortion).

La innovación principal es la asignación de un paso de cuantización distinto por capa (`-4.5G`, `-4.2G`, `-4.0G`, `-3.8G`) o por matriz de pesos (`-pm`), elegido a partir de curvas de distorsión de tasa medidas. Según el autor, mantener las 48 capas con cuantización más gruesa en capas menos sensibles supera a eliminar capas: `48L-zh-4.0G` es 0,28 GiB más pequeño que `44L-zh` y obtiene +0,5 COMET; `48L-de-4.5G` es más pequeño que `44L-de` y obtiene +0,6 COMET. Todo el entrenamiento y la evaluación se realizaron exclusivamente sobre el dataset ACL 60/60.

El prompt utilizado es "audio-first" (audio antes que la instrucción), un cambio que por sí solo elevó el COMET de 54,81 a 69,33 en inglés→alemán y de 60,95 a 73,56 en inglés→chino respecto a la cuantización NF4 con prompt estándar. La decodificación usada en evaluación es greedy con `repetition_penalty=1.05` y un máximo de 256 tokens nuevos.

## Capacidades

- Traducción directa de voz en inglés a texto en alemán o chino (speech-to-text translation), sin paso intermedio de transcripción.
- Procesamiento multimodal de audio y texto (`audio-text-to-text`), con encoder de audio integrado en el modelo base.
- Traducción de audio de formato largo: el pipeline incluye segmentación automática (SHAS) y re-alineación con `mweralign` para evaluar sobre charlas completas sin segmentar.
- Los modelos `-de` y `-zh` restringen el vocabulario de salida a su idioma objetivo (alemán conserva latín, griego, dígitos y puntuación; chino conserva los tokens vistos en texto chino).
- El modelo `48L-full` conserva el vocabulario completo (262k tokens) y puede producir texto fuera de los idiomas objetivo.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Traducción simultánea de conferencias y charlas: el modelo traduce audio en inglés a alemán o chino con calidad COMET 73-78 sobre el corpus ACL 60/60, adecuado para subtitulado o doblaje de talks técnicas.
- Subtitulado automático de vídeo en tiempo casi real: con 3,8-5,1 GiB de pesos, puede desplegarse en una GPU de consumo y procesar audio segmentado con SHAS para generar subtítulos traducidos.
- Atención al cliente multilingüe: integrado en un pipeline de audio, permite atender llamadas en inglés y devolver respuestas en alemán o chino sin transcripción intermedia, reduciendo latencia y errores acumulados.
- Traducción de contenido audiovisual para plataformas educativas: el modelo `48L-full` cubre ambos idiomas objetivo en un solo despliegue, útil para MOOCs o vídeos con audiencia alemana y china.
- Investigación en compresión de modelos: las variantes con paso por capa y por matriz sirven como referencia reproducible para estudiar el compromiso entre tasa de compresión y calidad en modelos multimodales.
- Despliegue en edge o entornos con VRAM limitada: las variantes `36L-de` (3,76 GiB) y `36L-zh` (3,56 GiB) caben en GPUs de 8 GB y permiten traducción de voz en dispositivos locales.
- Evaluación de pipelines de traducción de voz: el repositorio incluye métricas sobre segmentación gold y formato largo, útil para comparar estrategias de segmentación en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de evaluación de ACL 60/60 (5 charlas, 416 frases), métrica COMET `wmt22-comet-da` multiplicada por 100. No verificados por terceros.

| Modelo | Capas | Vocabulario | Tamano (GiB) | en→de | en→zh | en→de largo | en→zh largo |
|---|---|---|---|---|---|---|---|
| `48L-full` | 48 | completo (262k) | 5,07 | 73,43 | 78,55 | 71,76 | 78,90 |
| `48L-de` | 48 | alemán (168k) | 4,91 | 73,81 | – | 71,42 | – |
| `48L-zh` | 48 | chino (52k) | 4,72 | – | 78,20 | – | 78,97 |
| `48L-de-4.5G` | 48, paso por capa | alemán (168k) | 4,50 | 72,47 | – | no medido | – |
| `48L-de-4.2G` | 48, paso por capa | alemán (168k) | 4,25 | 71,47 | – | no medido | – |
| `48L-de-4.0G` | 48, paso por capa | alemán (168k) | 4,01 | 69,89 | – | no medido | – |
| `48L-zh-4.0G` | 48, paso por capa | chino (52k) | 4,05 | – | 77,64 | – | no medido |
| `48L-zh-3.8G` | 48, paso por capa | chino (52k) | 3,81 | – | 76,04 | – | no medido |
| `48L-de-4.5G-pm` | 48, paso por matriz | alemán (168k) | 4,49 | 72,94 | – | no medido | – |
| `48L-de-4.2G-pm` | 48, paso por matriz | alemán (168k) | 4,25 | 71,98 | – | no medido | – |
| `48L-zh-3.8G-pm` | 48, paso por matriz | chino (52k) | 3,81 | – | 76,77 | – | no medido |
| `44L-de` | 44 | alemán (168k) | 4,53 | 71,88 | – | 70,29 | – |
| `44L-zh` | 44 | chino (52k) | 4,33 | – | 77,11 | – | 77,71 |
| `40L-de` | 40 | alemán (168k) | 4,15 | 70,20 | – | 66,20 | – |
| `40L-zh` | 40 | chino (52k) | 3,95 | – | 76,28 | – | 75,97 |
| `36L-de` | 36 | alemán (168k) | 3,76 | 66,73 | – | 62,39 | – |
| `36L-zh` | 36 | chino (52k) | 3,56 | – | 74,84 | – | 73,32 |

Progresión desde el modelo original hasta `48L-full` (mismo conjunto de test):

| Paso | Tamano (GiB) | en→de | en→zh |
|---|---|---|---|
| Gemma 4 12B-it, bf16, prompt estándar | 22,28 | 61,49 | 67,35 |
| Gemma 4 12B-it, bitsandbytes NF4, prompt estándar | 7,15 | 54,81 | 60,95 |
| + prompt audio-first | 7,15 | 69,33 | 73,56 |
| + AutoRound W4A16 en lugar de NF4 | 7,25 | 70,69 | 76,14 |

Los datos de la progresión posterior (auto-destilación, poda y recorte de vocabulario) aparecen truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,56 GiB y 5,07 GiB de pesos en INT4 W4A16, más overhead de activaciones, KV cache y encoder de audio. Para `48L-full` (5,07 GiB) se estima un consumo total de 6-8 GB en GPU; para `36L-zh` (3,56 GiB), en torno a 5-6 GB.
- GPU recomendadas: el modelo base de 12B en bf16 requiere GPUs de 24-40 GB (A100 40GB, L40S, RTX A6000). Las variantes cuantizadas caben en RTX 4090 (24 GB), RTX 4080 (16 GB) y, las más pequeñas, en RTX 4070/4060 Ti (8-12 GB).
- Cabe en GPU de consumo: sí, todas las variantes cuantizadas caben en GPUs de 8 GB o más, dependiendo del overhead del pipeline de audio.
- Opciones de despliegue: librería `transformers` (formato safetensors, loader estándar según el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La decodificación usada en evaluación es greedy con `repetition_penalty=1.05` y máximo de 256 tokens nuevos, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→de COMET | en→zh COMET | Tamano | Licencia |
|---|---|---|---|---|---|---|
| `gemma-4-12b-it-speech-translation-int4` (`48L-full`) | 12B (base) | no disponible | 73,43 | 78,55 | 5,07 GiB | Apache 2.0 |
| `google/gemma-4-12b-it` (bf16, prompt estándar) | 12B | no disponible | 61,49 | 67,35 | 22,28 GiB | Gemma (no confirmada en la información) |
| `google/gemma-4-12b-it` (NF4, prompt estándar) | 12B | no disponible | 54,81 | 60,95 | 7,15 GiB | Gemma (no confirmada) |
| `44L-de` / `44L-zh` (misma familia) | 12B (base) | no disponible | 71,88 | 77,11 | 4,53 / 4,33 GiB | Apache 2.0 |

No se dispone de datos de otros modelos de traducción de voz comparables (SeamlessM4T, Whisper + NMT, etc.) en la información proporcionada. La comparativa se limita a las variantes de la propia familia y al modelo base.

## Limitaciones y advertencias

- Solo traduce desde inglés hacia alemán o chino; no cubre otras direcciones ni otros idiomas.
- Los modelos `-de` y `-zh` tienen el vocabulario restringido y no pueden generar texto fuera de su idioma objetivo; para usos mixtos debe usarse `48L-full`.
- Todo el entrenamiento y la evaluación se hicieron exclusivamente sobre ACL 60/60, un corpus de charlas; el rendimiento en dominios distintos (conversación espontánea, ruido, acentos) no está medido.
- Los resultados COMET están declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluación independiente.
- La cuantización INT4 W4A16 introduce pérdida de calidad respecto al modelo bf16 en algunas variantes (por ejemplo, `36L-de` cae a 66,73 COMET frente a 73,43 de `48L-full`).
- Las métricas de formato largo no están medidas en todas las variantes (`-4.5G`, `-4.2G`, `-4.0G`, `-3.8G` y `-pm` aparecen como no medidas).
- El repositorio ocupa 74,5 GB porque contiene todas las variantes; es necesario descargar solo la subcarpeta deseada.
- La licencia del modelo derivado es Apache 2.0, pero la del modelo base (`google/gemma-4-12b-it`) no se detalla en la información disponible; conviene verificar las condiciones de uso comercial del modelo base antes de desplegar.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en contextos largos más allá de la ventana no especificada.
- El pipeline de segmentación para audio largo (SHAS + `mweralign`) se describe para evaluación; su uso en producción requiere integrar esas herramientas por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ranjit/gemma-4-12b-it-speech-translation-int4
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Herramienta de alineación mweralign: https://github.com/mjpost/mweralign
- Subcarpetas destacadas: `48L-full`, `48L-de`, `48L-zh`, `48L-de-4.5G-pm`, `48L-zh-3.8G-pm`, `44L-de`, `44L-zh`, `40L-de`, `40L-zh`, `36L-de`, `36L-zh` (dentro del repositorio principal)
- Dataset ACL 60/60: no se proporciona enlace en la información disponible
- Paper o blog del autor: no disponible
