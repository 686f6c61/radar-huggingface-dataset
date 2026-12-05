# wilsonzheng0327/Fun-CosyVoice3-0.5B-2512-dspark

## Resumen

Fun-CosyVoice3-0.5B-2512-dspark es un modelo borrador (draft) de decodificación especulativa en formato speculators, diseñado para acelerar la etapa LLM de generación de tokens de voz del modelo de síntesis de voz Fun-CosyVoice3-0.5B-2512 de FunAudioLLM. Lo publica el usuario wilsonzheng0327 y no es un modelo de TTS autónomo: es un componente auxiliar que propone tokens de voz que el modelo objetivo verifica de forma exacta contra su sampler, de modo que la distribución de salida no cambia. Está pensado para servirse con sglang-omni (SGLang 0.5.23) en tareas de clonación de voz en inglés y chino.

La arquitectura es DSpark: tres capas Qwen3 con anchura oculta de 896 (la misma del objetivo), una cabeza de sesgo logit de Markov de rango 256 y una cabeza de confianza que solo se usa en entrenamiento. El checkpoint contiene 237.943.913 parámetros y ocupa 0,5 GB en el repositorio, con pesos en safetensors y código personalizado. Trabaja sobre el vocabulario unificado de 6.760 identificadores de voz y control del objetivo (ids 151.924 a 158.683), con embedding y cabeza congelados procedentes del modelo base.

Su relevancia es práctica: mide ganancias de throughput de hasta 1,52x en chino y 1,41x en inglés a concurrencia 1, con ratios de aceptación de 2,93 y 3,09 tokens de voz por verificación, manteniendo el WER en 1,27% (inglés) y el CER en 0,23% (chino). Es una pieza de infraestructura para despliegues de TTS a escala, no un modelo para usar de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark: 3 capas Qwen3 (hidden 896), cabeza de sesgo logit de Markov de rango 256, cabeza de confianza solo en entrenamiento |
| Parametros totales | 237.943.913 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria speculators, custom_code) |
| Modelo base | FunAudioLLM/Fun-CosyVoice3-0.5B-2512 |
| Tamano del repositorio | 0,5 GB |
| Bloque especulativo | 8 (ancla + 7 propuestas por verificacion) |
| Vocabulario | 6.760 ids de voz y control del objetivo (unificados 151.924 a 158.683) |
| Estados ocultos objetivo | residual de entrada a capas 2, 12 y 21 de 24, mas la salida de la ultima capa |

## Arquitectura y entrenamiento

El borrador es un modelo DSpark de tres capas Qwen3 con anchura oculta de 896, igual que la del objetivo, al que se añaden una cabeza de sesgo logit de Markov de rango 256 y una cabeza de confianza que solo interviene durante el entrenamiento. El embedding y la cabeza están congelados y se toman del modelo objetivo. El borrador consume los estados ocultos del objetivo en cuatro puntos: el flujo residual que entra en las capas 2, 12 y 21 (de 24) y la salida de la última capa. Opera con un bloque de 8 (el ancla más 7 propuestas por verificación, con `sample_from_anchor` desactivado tal como lo sirve sglang-omni) y restringe la generación a los 6.760 ids de voz y control del objetivo. El checkpoint indexa el vocabulario unificado de texto y voz de yuekai/Fun-CosyVoice3-0.5B-2512-LLM-HF, una exportación a Hugging Face del LLM de CosyVoice3, y sglang-omni lo remapea a los ids de voz de la etapa al cargarlo.

El entrenamiento es on-policy: cada secuencia es salida del propio objetivo, generada por el servidor Fun-CosyVoice3 de sglang-omni con su muestreo por defecto (temperatura 0,7, top-p 0,8, top-k 20, redibujado con conciencia de repetición). Cada petición clona una voz de referencia como en el benchmark SeedTTS: el 80% envía la transcripción de referencia (el prompt del LLM lleva los tokens de voz de referencia), el 20% no la envía (prompt solo de texto) y el 5% clona una referencia en el otro idioma. Solo se conservan las peticiones que terminaron en el token de parada, y la pérdida cubre los tokens de voz generados y el token de parada. Se emplearon cuatro rondas con LibriTTS-R (train.clean.360 y train.other.500), transcripciones de AISHELL-1, el corpus de frases Common Voice zh-CN y subtítulos YODAS2 zh000 convertidos a escritura simplificada: 764.237 secuencias en total, de las que 756.620 (222 millones de tokens, prompts incluidos) se usan en entrenamiento y el 1% queda reservado. Se eliminaron de las rondas 3 y 4 las frases presentes en el conjunto de test de SeedTTS. El entrenamiento usó speculators en el commit 7ed657f, con `DSparkDraftModel` y su función de pérdida, sobre el objetivo congelado.

## Capacidades

- Decodificación especulativa para la etapa LLM de generación de tokens de voz de Fun-CosyVoice3-0.5B-2512, con verificación exacta contra el sampler del objetivo.
- Aceleración de la síntesis de voz en inglés y chino, incluyendo clonación de voz con y sin transcripción de referencia.
- Soporte de clonación de voz cruzada entre idiomas en el 5% de los casos de entrenamiento (referencia en el otro idioma).
- Generación en streaming compatible con el servidor sglang-omni.
- Propuesta de tokens de voz y del token de parada dentro de un bloque de 8.
- No soporta tool calling, function calling, agentes, visión ni audio de entrada: su única función es proponer tokens de voz para el modelo objetivo.

## Casos de uso

- Servicio de TTS en producción con sglang-omni: desplegar el borrador junto al modelo Fun-CosyVoice3-0.5B-2512 mediante `sgl-omni serve` con `speculative_algorithm DSPARK` para elevar el throughput de generación de voz hasta 1,52x en chino y 1,41x en inglés a concurrencia 1, sin alterar la distribución de los tokens de voz.
- Clonación de voz en inglés para aplicaciones de locución: el borrador acepta prompts con los tokens de voz de referencia y mantiene el WER en 1,27%, idéntico al del servidor sin borrador, por lo que es adecuado para doblaje y audiolibros automatizados.
- Clonación de voz en chino mandarín: con un CER de 0,23% y una ganancia de 1,52x a concurrencia 1, encaja en asistentes de voz y atención al cliente en chino donde el coste por petición es crítico.
- Despliegue con varios borradores por nodo: la model card valida dos borradores simultáneos en dos GPU de un mismo nodo con una H200 por borrador, lo que permite escalar horizontalmente el servicio de TTS manteniendo la latencia del primer audio por debajo de la del servidor sin borrador en la mayoría de cargas.
- Reducción de latencia en streaming: el p95 del primer audio mejora entre un 13% y un 31% en las cargas medidas, útil para interfaces conversacionales donde el tiempo hasta el primer fragmento audible es determinante.
- Evaluación comparativa de técnicas de decodificación especulativa: al publicar los scripts de barrido (`benchmarks.eval.speculative_sweep`), los ficheros `summary.md`, `sweep.json` y las configuraciones de servidor en `evals/`, sirve como referencia reproducible frente a otros borradores como SpeechSpec.
- Investigación sobre borradores on-policy para modelos de voz: el detalle del pipeline de datos (LibriTTS-R, AISHELL-1, Common Voice, YODAS2) y de la pérdida permite reutilizar la receta para otros modelos de tokens de voz.

## Benchmarks y rendimiento

Resultados medidos con sglang-omni (SGLang 0.5.23) en una H200 por borrador, dos borradores simultáneos en dos GPU de un mismo nodo, 400 clips de test de SeedTTS por idioma, clonación con transcripción de referencia, streaming y muestreo por defecto. La ganancia es throughput respecto al servidor sin borrador; «Accept» son tokens de voz por verificación.

| Workload | Draft | Accept | c1 | c2 | c4 | c8 | c16 | Primer audio p95 a c16 | Precision |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SeedTTS EN | este borrador | 2,93 | 1,41x | 1,40x | 1,34x | 1,28x | 1,17x | +6,0% | WER 1,27% → 1,27% |
| SeedTTS EN | SpeechSpec yuekai/cosyvoice3_llm_dspark | 2,20 | 1,14x | 1,14x | 1,12x | 1,11x | 1,08x | +1,2% | WER 1,30% → 1,26% |
| SeedTTS ZH | este borrador | 3,09 | 1,52x | 1,50x | 1,42x | 1,34x | 1,21x | +2,7% | CER 0,23% → 0,23% |
| SeedTTS ZH | SpeechSpec yuekai/cosyvoice3_llm_dspark | 2,99 | 1,49x | 1,46x | 1,39x | 1,34x | 1,21x | +5,4% | CER 0,24% → 0,24% |

Repetición del barrido el 2026-11-16 sirviendo el borrador desde este repositorio, con ganancias que coinciden dentro de 0,03x en todas las cargas; el p95 del primer audio a c16 queda a ambos lados del 5% según la ejecución:

| SeedTTS, primer audio p95 a c16 | 2026-11-14 | 2026-11-16 |
|---|---:|---:|
| EN, este borrador | +6,0% | +1,9% |
| EN, SpeechSpec | +1,2% | -0,4% |
| ZH, este borrador | +2,7% | +4,2% |
| ZH, SpeechSpec | +5,4% | +3,3% |

Entre 1 y 8 peticiones, el primer audio es como máximo un 1,8% más tardío que sin borrador en ambos barridos. No falló ninguna petición. La única carga en la que el primer audio en streaming de este borrador supera en más de un 5% al servidor sin borrador es inglés con 16 peticiones concurrentes (284 a 301 ms).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB y el checkpoint tiene 237,9 millones de parámetros, por lo que el peso en precisión completa ronda 1 GB y menos de 0,5 GB en cuantización de 8 bits.
- GPU validadas en la model card: una H200 por borrador, con dos borradores simultáneos en dos GPU de un mismo nodo.
- GPU consumer: no se documenta su funcionamiento en GPU de consumo; dado el tamaño del borrador (237,9 millones de parámetros) cabría en tarjetas con suficiente VRAM para alojar también el modelo objetivo, pero no hay datos publicados.
- Opciones de despliegue: sglang-omni (SGLang 0.5.23) con `--tts_engine.engine.speculative_algorithm DSPARK` y `--tts_engine.engine.speculative_draft_model_path`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este borrador.
- Latencia y throughput: ganancias de 1,41x en inglés y 1,52x en chino a concurrencia 1; 1,17x y 1,21x a concurrencia 16; p95 del primer audio entre un 13% y un 31% mejor en la mayoría de cargas; a 16 peticiones concurrentes en inglés el primer audio puede llegar a 301 ms frente a 284 ms sin borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accept (EN/ZH) | Throughput c1 (EN/ZH) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este borrador (wilsonzheng0327/Fun-CosyVoice3-0.5B-2512-dspark) | 237,9 M | no disponible | 2,93 / 3,09 | 1,41x / 1,52x | apache-2.0 | Hugging Face, 176 descargas, 1 like |
| SpeechSpec yuekai/cosyvoice3_llm_dspark | no disponible | no disponible | 2,20 / 2,99 | 1,14x / 1,49x | no disponible | Hugging Face |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (objetivo, sin borrador) | 0,5 B (nominal) | no disponible | no aplica | 1,00x | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de TTS autónomo: requiere el modelo objetivo Fun-CosyVoice3-0.5B-2512 y el servidor sglang-omni para funcionar; no puede usarse de forma aislada.
- Solo cubre inglés y chino; no hay soporte documentado de otros idiomas.
- El 5% de los datos de entrenamiento clona referencias en el otro idioma, por lo que la clonación cruzada entre idiomas es limitada y no está evaluada de forma específica.
- Dependencia estricta de la versión del servidor: los resultados se midieron con SGLang 0.5.23 y el commit 7ed657f de speculators; otras versiones pueden alterar el remapeo de ids o el comportamiento del sampler.
- El p95 del primer audio a 16 peticiones concurrentes en inglés puede superar en más de un 5% al del servidor sin borrador (284 a 301 ms), y la variación entre ejecuciones es de varios puntos porcentuales.
- El checkpoint indexa el vocabulario unificado de una exportación de terceros (yuekai/Fun-CosyVoice3-0.5B-2512-LLM-HF); cambios en esa exportación o en el remapeo de sglang-omni pueden romper la correspondencia de ids.
- Riesgo de alucinación no aplica en el sentido habitual, pero el borrador puede proponer tokens que el objetivo rechace; la verificación exacta garantiza que la distribución final no cambie, a costa de descartar propuestas.
- Licencia apache-2.0 en el borrador, pero el uso comercial depende también de la licencia del modelo base Fun-CosyVoice3-0.5B-2512, no disponible en la información proporcionada.
- El repositorio tiene un uso muy bajo (176 descargas, 1 like) y fue creado en noviembre de 2026; no hay evidencia de validación independiente más allá de la model card.
- No se documentan sesgos demográficos ni lingüísticos específicos; los datos de referencia en chino provienen solo de 100 hablantes de AISHELL-1 con audio disponible en el Hub, lo que puede limitar la diversidad de voces clonadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wilsonzheng0327/Fun-CosyVoice3-0.5B-2512-dspark
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Exportación del LLM de CosyVoice3 usada para el vocabulario: https://huggingface.co/yuekai/Fun-CosyVoice3-0.5B-2512-LLM-HF
- Repositorio speculators: https://github.com/vllm-project/speculators
- Repositorio sglang-omni: https://github.com/sgl-project/sglang-omni
- Borrador SpeechSpec comparable: https://huggingface.co/yuekai/cosyvoice3_llm_dspark
