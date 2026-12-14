# ruhai-lin/MixerLoop

## Resumen

MixerLoop es una familia de modelos de lenguaje de pequena escala publicada por el desarrollador independiente ruhai-lin en Hugging Face. El repositorio agrupa checkpoints de tres arquitecturas relacionadas (GDN canonico, MixerLoop y FullLoop) organizados por conjunto de datos, presupuesto de tokens procesados y semilla de entrenamiento. No se trata de un modelo listo para produccion, sino de un artefacto de investigacion comparativa: su proposito es medir como distintas variantes de arquitectura rinden bajo un presupuesto de computo identico.

Los checkpoints efectivamente publicados corresponden a modelos de 13M y 100M parametros entrenados sobre ClimbMix con presupuestos de 1.000 millones y 10.000 millones de tokens procesados respectivamente (semilla 1337). Las cifras de parametros reales son 12.896.380 para MixerLoop-13m, 100.447.266 para MixerLoop-100m y 100.444.194 para GDN-100m. El resto de directorios del repositorio son etiquetas de experimentos planificados, no modelos entrenados.

La relevancia actual del proyecto es metodologica: emplea el conjunto de 22 tareas Karpathy CORE con la agregacion Core_v2 y publica los resultados como fracciones centradas, lo que permite comparar arquitecturas alternativas a la atencion estandar (variantes de DeltaNet con compuertas) en regimenes de bajo parametro. La model card advierte que los pesos requieren codigo de registro personalizado y la libreria FLA; Transformers estandar no reconoce estos tipos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated DeltaNet (GDN); variantes MixerLoop y FullLoop |
| Parametros totales | 12.896.380 (13M) / 100.447.266 (100M MixerLoop) / 100.444.194 (100M GDN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento/evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP32) |
| Idiomas soportados | no disponible (entrenado sobre ClimbMix, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors por subdirectorio) |

## Arquitectura y entrenamiento

MixerLoop se construye sobre Gated DeltaNet (GDN), una variante de attention lineal con mecanismo de decaimiento y compuertas que sustituye la atencion cuadratica estandar por una recurrencia lineal. Sobre esa base, el autor define dos variantes adicionales, MixerLoop y FullLoop, cuyo detalle interno no se documenta en la model card mas alla de la etiqueta. El codigo de registro de los tipos de modelo y la dependencia de FLA (Flash Linear Attention) estan fijados al commit 54a37b8 del repositorio GitHub del proyecto.

El entrenamiento usa ClimbMix como corpus, con contexto de 1024 tokens y batch global de 128. Las ejecuciones de 1B contienen 7.630 pasos de optimizador (1.000.079.360 tokens procesados) y la de 10B contiene 76.294 pasos (10.000.007.168 tokens procesados), todas con semilla 1337. Para los modelos de 13M se ejecutaron tres semillas (42, 1337 y 2026) y se reporta la media, dado el mayor ruido entre ejecuciones. No se menciona uso de RLHF, DPO ni ajuste por preferencias; el entrenamiento parece ser de modelado de lenguaje puro a escala de investigacion.

## Capacidades

- Modelado de lenguaje autoregresivo a escala muy pequena (13M y 100M parametros).
- Evaluacion en tareas de conocimiento comun (HellaSwag, PIQA, ARC, OpenBookQA, COPA, Winograd, Winogrande).
- Tareas de lectura comprensiva y QA extractivo (SQuAD, CoQA, BoolQ, CommonsenseQA).
- Tareas sinteticas y logicas de BIG-bench (dyck_languages, cs_algorithms, operators, repeat_copy_logic, language_identification).
- Razonamiento aritmetico-logico de nivel basico (LSAT AR de AGI-Eval).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita.
- No se documenta modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion comparativa de arquitecturas de attention lineal: el repositorio permite ejecutar GDN, MixerLoop y FullLoop con el mismo corpus, presupuesto de tokens y semilla, aislando el efecto de la arquitectura sobre el rendimiento CORE.
- Reproduccion de experimentos a escala reducida: con 13M parametros y 1.000 millones de tokens procesados, un unico experimento es asequible en una GPU consumer, lo que facilita la replicacion de resultados academicos.
- Estudio de escalado de leyes en regimen sub-1B: la pareja 13M/100M con presupuesto 10B permite ajustar curvas de escalado en el extremo de bajo parametro.
- Validacion de pipelines de evaluacion CORE v2: el CSV publicado con las 22 tareas y el agregado Core_v2 sirve como referencia para verificar implementaciones del evaluador de Karpathy.
- Analisis de sensibilidad a la semilla: la publicacion de tres semillas en los modelos de 13M permite cuantificar la varianza entre ejecuciones y su impacto en las conclusiones comparativas.
- Docencia y formacion en arquitecturas eficientes: el codigo de registro y la dependencia de FLA ofrecen un ejemplo funcional de como integrar capas lineales con compuertas en el ecosistema Transformers.
- Pruebas de infraestructura de entrenamiento: el modelo es util para validar configuraciones de batching, precision mixta BF16 y checkpoints antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de CORE v2 (fracciones centradas, no porcentajes; media de tres semillas en 13M, semilla 1337 en 100M):

| Tarea | 13M GDN | 13M MixerLoop | 13M FullLoop | 100M GDN | 100M MixerLoop | 100M FullLoop |
|---|---:|---:|---:|---:|---:|---:|
| hellaswag_zeroshot | 0,034898 | 0,033526 | 0,029675 | 0,132842 | 0,133771 | 0,167231 |
| arc_easy | 0,155069 | 0,152076 | 0,151702 | 0,317621 | 0,341190 | 0,385522 |
| arc_challenge | -0,037922 | -0,054228 | -0,037543 | -0,001138 | 0,018203 | 0,045506 |
| piqa | 0,162858 | 0,167211 | 0,166123 | 0,316649 | 0,334059 | 0,355822 |
| lambada_openai | 0,105764 | 0,117407 | 0,116825 | 0,253639 | 0,246264 | 0,263536 |
| bigbench_dyck_languages | 0,001333 | 0,008333 | 0,005667 | 0,128000 | 0,172000 | 0,093000 |
| agi_eval_lsat_ar | -0,051208 | -0,004831 | -0,016425 | -0,014493 | 0,072464 | 0,049275 |
| bigbench_cs_algorithms | 0,239394 | 0,306566 | 0,221717 | 0,351515 | 0,351515 | 0,352273 |
| boolq | -0,408874 | -0,361661 | -0,354418 | -0,187832 | -0,059070 | -0,054241 |
| **Core** | **0,013949** | **0,017166** | **0,014880** | **0,089402** | **0,112373** | **0,108874** |

En el agregado Core_v2, MixerLoop supera a GDN en ambas escalas (0,017166 frente a 0,013949 en 13M; 0,112373 frente a 0,089402 en 100M). FullLoop queda por debajo de MixerLoop en el agregado pero lidera varias tareas individuales en 100M (hellaswag_zeroshot, arc_easy, piqa). Los valores absolutos son muy bajos en terminos de rendimiento de tarea, coherente con el tamano de los modelos. No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para el modelo de 13M (unos 26 MB de pesos) y alrededor de 200 MB para el de 100M (unos 200 MB de pesos BF16); el peso del repositorio (14,8 GB) corresponde al conjunto completo de checkpoints, no a un unico modelo.
- GPU recomendadas: cualquier GPU con soporte BF16; una RTX 4090 o A100 es sobredimensionada para estos tamanos y solo se justifica para ejecutar barridos completos de evaluacion en paralelo.
- Cabe holgadamente en GPU consumer, incluidas GTX 1080 Ti (FP16), RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Transformers con el codigo de registro del commit 54a37b8 y la libreria FLA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y es poco probable sin portar la arquitectura.
- Latencia y throughput estimados: no disponibles. A estos tamanos la latencia estara dominada por el overhead de Python y del framework mas que por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core_v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixerLoop-100m | 100.447.266 | 1024 | 0,112373 | no disponible | Hugging Face (repo ruhai-lin/MixerLoop) |
| GDN-100m | 100.444.194 | 1024 | 0,089402 | no disponible | Hugging Face (mismo repo) |
| FullLoop-100m | no disponible | 1024 | 0,108874 | no disponible | Hugging Face (mismo repo) |
| MixerLoop-13m | 12.896.380 | 1024 | 0,017166 | no disponible | Hugging Face (mismo repo) |
| GDN-13m | no disponible | 1024 | 0,013949 | no disponible | Hugging Face (mismo repo) |

No se dispone de comparacion con modelos de terceros de tamano equivalente (por ejemplo, GPT-2 small, Pythia-160M o SmolLM-135M) en la informacion proporcionada, por lo que no se puede establecer una comparativa externa fiable.

## Limitaciones y advertencias

- Modelo de investigacion a escala muy reducida: los valores absolutos de CORE v2 (0,017 en 13M, 0,112 en 100M) indican capacidad practica muy limitada para tareas reales.
- No apto para produccion: no hay model card de uso, ni evaluacion de seguridad, ni datos sobre sesgos.
- Riesgo elevado de alucinacion y de generacion incoherente dado el bajo numero de parametros y el corpus de entrenamiento limitado.
- Contexto de solo 1024 tokens, insuficiente para la mayoria de aplicaciones de contexto largo.
- Idiomas soportados no documentados; el corpus ClimbMix es predominantemente ingles, por lo que el rendimiento en castellano es previsiblemente muy bajo.
- Licencia no especificada: no se puede asumir permiso para uso comercial. Es imprescindible contactar con el autor antes de cualquier uso fuera de investigacion.
- Dependencia de codigo externo no empaquetado en PyPI: requiere clonar el repositorio en un commit concreto e instalar FLA; Transformers estandar falla al cargar estos tipos de modelo.
- Muchos directorios del repositorio son etiquetas de experimentos planificados con solo `.gitkeep`; no deben interpretarse como modelos disponibles.
- Los resultados de `legacy/` usan protocolos de evaluacion antiguos y no son comparables con Core_v2.
- Varianza entre semillas significativa en 13M, segun advierte el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ruhai-lin/MixerLoop
- Codigo y registro de modelos (commit 54a37b8): https://github.com/ruhai-lin/MixerLoop/tree/54a37b807601e690bc8d430cbdfbd87252f9bbbe
- CSV de comparacion CORE v2: eval/core_comparison.csv (dentro del repositorio Hugging Face)
- CSV de evaluacion completa: eval/core_eval.csv (dentro del repositorio Hugging Face)
- Paper, blog, demo o documentacion adicional: no disponibles en la informacion proporcionada.
