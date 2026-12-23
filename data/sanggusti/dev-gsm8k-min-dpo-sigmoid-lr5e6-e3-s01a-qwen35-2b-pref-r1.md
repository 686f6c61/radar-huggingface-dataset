# sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion sigmoide, segun el nombre del run) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste fino por preferencias nativo sobre GSM8K en el idioma `min` (minangkabau, Indonesia), configuracion de serie `s01a_language_medium`.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, dropout=0.05) sobre el modelo base, en formato safetensors y con libreria `transformers`. El repositorio ocupa 3,9 GB, aunque el recuento de parametros no esta verificado y no debe inferirse de ese tamano.

Su relevancia es acotada: se trata de un checkpoint de desarrollo (pilot/smoke run) orientado a investigacion sobre ajuste por preferencias en lenguas de bajos recursos, no de un modelo listo para produccion. La model card lo declara explicitamente como dev checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `min` (minangkabau) segun la model card; el base soporta otros idiomas no detallados |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre el base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `Qwen/Qwen3.5-2B`, un modelo de texto de la familia Qwen 3.5. La configuracion del adaptador registrada en la model card es: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, con modulos objetivo `out_proj`, `up_proj`, `down_proj`, `in_proj_a`, `q_proj`, `in_proj_b`, `gate_proj`, `in_proj_qkv`, `in_proj_z`, `o_proj`, `k_proj` y `v_proj`. La presencia de modulos `in_proj_*` sugiere componentes de proyeccion adicionales en la arquitectura del base, pero la model card no describe la arquitectura del base en detalle.

El metodo de ajuste es DPO con funcion sigmoide, con tasa de aprendizaje 5e-6 y 3 epocas segun el identificador del run (`dpo-sigmoid-lr5e6-e3`). Los datos de entrenamiento no estan registrados en el repositorio para este run. La evaluacion se realizo con el scorer `numeric_match_locale` sobre conjuntos de desarrollo de GSM8K en `min` y en `en`, con intervalos de Wilson al 95 %. No hay referencia del modelo base disponible para calcular deltas.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Resolucion de problemas matematicos de tipo GSM8K, evaluada en `min` y `en`.
- Ajuste por preferencias orientado a mejorar la calidad de respuesta en minangkabau.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: la model card solo declara `min`; el comportamiento en otros idiomas no esta documentado.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar DPO sigmoide sobre GSM8K en minangkabau, comparando con otros runs de la serie `s01a_language_medium`.
- Evaluacion comparativa de metodos de alineacion: permite medir el efecto de DPO con funcion sigmoide frente a otras variantes sobre el mismo base y el mismo dataset de evaluacion.
- Experimentos de adaptacion LoRA: al ser un adaptador de rango 16, se puede cargar sobre `Qwen/Qwen3.5-2B` y combinar o sustituir con otros adaptadores en pipelines de investigacion.
- Generacion de respuestas matematicas en minangkabau: uso exploratorio para comprobar la calidad de respuestas en `min` en tareas aritmeticas de primaria (GSM8K), con la precision observada de 0,3184 en dev.
- Baseline para futuros runs: sirve como referencia interna del estudio para comparar configuraciones de hiperparametros (learning rate, epocas, funcion de perdida) en la misma serie.
- Pruebas de regresion multilingue: la evaluacion en `en` (0,7991) permite detectar degradacion del rendimiento en ingles tras el ajuste en `min`.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, intervalos de Wilson al 95 %, n=1319 en ambos casos. No hay referencia del modelo base disponible (`?`).

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,3184 [0,294; 0,344] | 1319 | no disponible | no disponible |
| en | dev eval (fuera de la matriz) | 0,7991 [0,777; 0,820] | 1319 | no disponible | no disponible |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la model card advierte de no inferir tamano de pesos ni VRAM a partir del tamano del repositorio (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye con libreria `transformers` y formato safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El unico punto de referencia es el modelo base `Qwen/Qwen3.5-2B`, del que no se incluyen metricas en la model card.

| Modelo | Parametros | Contexto | GSM8K min | GSM8K en | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | no disponible | no disponible | 0,3184 | 0,7991 | MIT |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card lo califica como dev checkpoint, no apto para produccion.
- Hiperparametros incompletos: mas alla de la configuracion del adaptador LoRA, el resto de hiperparametros no esta registrado en el repositorio.
- Datos de entrenamiento no registrados: no se documenta la composicion del dataset de preferencias utilizado.
- Ausencia de referencia del base: no se puede calcular el delta de rendimiento respecto a `Qwen/Qwen3.5-2B`.
- Precision baja en minangkabau: 0,3184 en GSM8K `min` frente a 0,7991 en `en`, lo que indica una brecha multilingue considerable.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: licencia MIT, sin restricciones adicionales documentadas para uso comercial.
- Contexto maximo: no documentado; no asumir el contexto del modelo base sin verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en minangkabau: `sanggusti/gsm8k-min@d468efb6` (referenciado en la model card)
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card)
