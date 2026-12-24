# sanggusti/dev-gsm8k-en-kto-pref-r1

## Resumen
`sanggusti/dev-gsm8k-en-kto-pref-r1` es un adaptador LoRA de investigacion obtenido por ajuste de preferencias con KTO (Kahneman-Tversky Optimisation) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" en una ejecucion de desarrollo no registrada, con el objetivo de medir el efecto del ajuste de preferencias en tareas de razonamiento aritmetico del conjunto GSM8K en ingles.

El checkpoint se distribuye en formato de libreria `transformers` con pesos `safetensors` y declara la tarea `text-generation`. El repositorio ocupa 3,9 GB, aunque la card no documenta los datos de entrenamiento, la composicion del dataset ni la configuracion de la decodificacion empleada en la evaluacion. Es relevante ahora como artefacto reproducible de un experimento metodologico: incluye una medicion de precision en un conjunto de evaluacion de 1319 ejemplos con intervalos de Wilson al 95% (0,7491 [0,725, 0,772]), pero es un checkpoint de desarrollo, no un modelo listo para produccion.

El autor lo etiqueta con los descriptores `low-resource`, `indonesian-languages`, `preference-tuning`, `research`, `lora` y `kto`, y la licencia es MIT.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base `Qwen/Qwen3.5-2B` (tipo `qwen3_5_text`), ajustado con adaptadores LoRA (KTO) |
| Parametros totales | No disponible (adaptador LoRA; el autor no documenta el recuento del checkpoint ni del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos `safetensors` sin cuantizar; no se publican variantes GGUF/INT8) |
| Idiomas soportados | Ingles (`en`) segun la card y la etiqueta `language: [en]`; el resto de idiomas heredados del base no se documentan |
| Licencia | MIT |
| Formato de pesos | `safetensors` (formato de la libreria `transformers`) |

Configuracion del adaptador declarada en la card:

| Hiperparametro | Valor |
|---|---|
| `lora_r` | 16 |
| `lora_alpha` | 32 |
| `lora_dropout` | 0,05 |
| `target_modules` | `in_proj_qkv`, `k_proj`, `down_proj`, `in_proj_a`, `in_proj_z`, `o_proj`, `gate_proj`, `up_proj`, `v_proj`, `in_proj_b`, `out_proj`, `q_proj` |

## Arquitectura y entrenamiento
El adaptador se entrena sobre el modelo text-only de la familia Qwen 3.5 de 2B parametros (`qwen3_5_text`). Los modulos objetivo del LoRA incluyen proyecciones de atencion estandar (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` y `out_proj`, configuracion compatible con un bloque de atencion con mecanismos de estado tipo SSM/Gated DeltaNet en el modelo base. El metodo de ajuste es KTO (optimizacion de preferencias basada en la teoria de Kahneman-Tversky), no supervisado clasico ni RLHF con recompensa explicita.

Los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion ("Training data not recorded in the repo for this run"). La evaluacion indica que se uso el conjunto `sanggusti/gsm8k-en@7b1298ef` en ingles, con la condicion "dev eval (outside the matrix)". No se documenta el numero de tokens, la composicion del dataset, la longitud de secuencia, el esquema de mezcla de preferencias ni si hubo fases adicionales de RLHF o DPO. El autor remite a `data/dataset_revisions.json` para los pines de datos y a `docs/experiments.md` (seccion 3) para el registro del estudio, ficheros no presentes en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles mediante el pipeline `text-generation` de `transformers`.
- Razonamiento aritmetico y resolucion de problemas verbales de matematica del estilo GSM8K, con una precision medida de 0,7491 sobre 1319 ejemplos.
- Ajuste de preferencias con KTO orientado a alinear respuestas en ingles; el autor declara `conversational` y `endpoints_compatible`.
- Capacidades heredadas del modelo base `Qwen/Qwen3.5-2B` (razonamiento general, codigo, multilingue) no documentadas de forma especifica para este adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidad especial de thinking mode, vision o audio: no disponible.

## Casos de uso
- Investigacion academica sobre ajuste de preferencias: el checkpoint permite comparar el efecto de KTO frente a SFT o DPO sobre un modelo base de 2B en tareas de aritmetica verbal, usando la medicion de 0,7491 como linea base reproducible.
- Reproduccion de experimentos en GSM8K en ingles: se puede evaluar el adaptador con el mismo scorer `numeric_match_locale` y el conjunto `sanggusti/gsm8k-en@7b1298ef` para verificar los intervalos de Wilson publicados.
- Ablaciones de hiperparametros LoRA: la configuracion publicada (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05` y la lista completa de `target_modules`) permite replicar el setup y variar un solo factor para aislar su efecto.
- Prototipado de tutoria matematica en ingles en un entorno de pruebas: el modelo responde a problemas de varios pasos de GSM8K y sirve como base para un asistente de ayuda a tareas escolares antes de promocionar a un modelo mayor.
- Estudio de "native-preference-tuning" entre idiomas: aunque este run es en ingles, las etiquetas del proyecto incluyen `indonesian-languages` y `low-resource`, por lo que sirve como referencia inglesa frente a runs posteriores en indonesio.
- Evaluacion de la deriva de contexto: al ser un modelo de 2B con adaptador LoRA, se puede medir con bajo coste en GPU de consumo el deterioro de precision al aumentar la longitud de la conversacion, un experimento de calibracion previo a usar modelos mayores.
- Benchmarking interno de infraestructura de inferencia (`transformers`, `vLLM` o `llama.cpp`): su tamano reducido permite medir latencia y throughput de despliegue antes de subir a modelos de mayor escala.

## Benchmarks y rendimiento
| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,7491 [0,725, 0,772] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Scorer utilizado: `numeric_match_locale` (principal). Los intervalos son Wilson al 95%. La card no reporta configuracion de decodificacion ni referencia del modelo base, por lo que el delta no es calculable. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor no infiere tamano de pesos ni VRAM a partir del recuento de parametros sin verificar. Como referencia, un modelo base text-only de 2B con pesos en `safetensors` en FP16 ocupa aproximadamente 4 GB de VRAM, mas el overhead de contexto y de la capa LoRA (estimacion orientativa, no publicada en la card).
- El repositorio ocupa 3,9 GB, por lo que se necesita al menos ese espacio en disco para descargarlo completo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encaja en GPU de consumo con al menos 8 GB de VRAM, pero el autor no publica mediciones en A100, H100 ni RTX 4090.
- Opciones de despliegue: la card declara `transformers` y `endpoints_compatible`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-kto-pref-r1` | No disponible (LoRA sobre base de 2B) | No disponible | GSM8K-en dev: 0,7491 (n=1319) | MIT | Hugging Face, 88 descargas |
| `Qwen/Qwen3.5-2B` | 2B | No disponible | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |
| Otros adaptadores LoRA de KTO sobre Qwen 3.5 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa no es posible: la card no reporta el rendimiento del modelo base ni de alternativas, y no se dispone de datos de benchmarks de modelos similares en la informacion proporcionada.

## Limitaciones y advertencias
- Checkpoint de desarrollo: el autor lo declara explicitamente como "pilot/smoke run" dentro de una ejecucion no registrada, con hiperparametros no documentados mas alla de la configuracion del adaptador. No debe utilizarse como modelo de produccion.
- Datos de entrenamiento no registrados en el repositorio, lo que impide auditar sesgos, contaminacion con conjuntos de evaluacion o composicion del dataset.
- Riesgo de alucinacion: no se ha medido con un benchmark especifico de fidelidad; la unica metrica publicada es `numeric_match_locale` sobre GSM8K, que no informa sobre alucinacion en otros dominios.
- Cobertura limitada a ingles (`en`) segun la card, pese a las etiquetas sobre idiomas indonesios y de bajos recursos, que probablemente describen el estudio global y no este run concreto.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Sin referencia del modelo base ni configuracion de decodificacion, los resultados de GSM8K no son directamente comparables con otros trabajos.
- Licencia MIT: permisiva para uso comercial, pero al ser un adaptador conviene revisar tambien la licencia y condiciones del modelo base `Qwen/Qwen3.5-2B` antes de redistribuir o desplegar derivados.
- Sin informacion sobre cuantizacion publicada: desplegar en entornos con VRAM limitada exigira convertir los pesos a GGUF o INT8, proceso no validado por el autor.
- Volumen de uso bajo (88 descargas, 0 likes), sin validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-kto-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluacion referenciado: `sanggusti/gsm8k-en@7b1298ef` (repositorio Hugging Face del autor, no se dispone de URL directa en la informacion proporcionada)
- Ficheros internos citados en la card (no disponibles en esta informacion): `data/dataset_revisions.json`, `docs/experiments.md`
