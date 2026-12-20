# sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion sigmoide, segun el nombre del run) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de *native preference tuning* orientado a idiomas de bajos recursos. El modelo esta especializado en el idioma minangkabau (`min`) y evaluado sobre la tarea de razonamiento aritmetico GSM8K en ese idioma y en ingles.

Se trata de un adaptador LoRA (r=16, alpha=32, dropout=0.05) aplicado sobre el modelo base Qwen3.5-2B, con modulos objetivo que incluyen proyecciones de atencion, MLP y proyecciones internas (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere que el modelo base emplea una arquitectura hibrida con componentes de estado recurrente o atencion lineal ademas de atencion estandar. El checkpoint se distribuye en formato `safetensors` bajo licencia MIT.

Su relevancia es fundamentalmente de investigacion: documenta una metodologia reproducible de ajuste por preferencias para lenguas con pocos recursos, con evaluaciones en minangkabau (28,28 % de exactitud numerica) y en ingles (78,77 %), y forma parte de una matriz de experimentos con configuraciones de hiperparametros y datos versionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B (tipo `qwen3_5_text`), con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repo no es verificable; tamano del repo 3,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Minangkabau (`min`); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre un conjunto amplio de modulos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones internas `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. La presencia de estas ultimas indica que el backbone incorpora mecanismos de atencion lineal o hibridos con estado recurrente, aunque la model card no detalla la arquitectura interna del modelo base.

El entrenamiento corresponde a un metodo de ajuste por preferencias (preference tuning) con funcion objetivo sigmoide, segun la nomenclatura del run (`dpo-sigmoid`). La model card indica que los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion, y que los hiperparametros mas alla de la configuracion del adaptador tampoco se documentan. El estudio de origen (`s01a_language_medium`) referencia ficheros de configuracion de serie, fijaciones de revisiones de dataset y exportaciones de evaluacion en el repositorio del autor, pero no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en el idioma minangkabau y en ingles.
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K.
- Ajuste por preferencias para alinear respuestas en un idioma de bajos recursos.
- Capacidad multilingue limitada: el idioma objetivo declarado es `min`, con evaluacion adicional en `en`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en alineacion para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar metodos de preference tuning (DPO sigmoide frente a otras variantes) sobre un modelo base de 2B en minangkabau.
- Evaluacion de razonamiento aritmetico multilingue: permite medir la brecha de rendimiento entre minangkabau (28,28 %) e ingles (78,77 %) sobre el mismo conjunto GSM8K, util para diagnosticar transferencia cross-lingue.
- Generacion de respuestas conversacionales en minangkabau: puede emplearse en prototipos de asistencia textual en ese idioma, siempre que se valide la calidad con hablantes nativos.
- Linea base para experimentos de ajuste fino posterior: al ser un adaptador LoRA sobre Qwen3.5-2B, facilita experimentar con merges, cambios de rango o combinacion con otros adaptadores.
- Docencia y divulgacion tecnica: ejemplo practico de pipeline completo (dataset versionado, configuracion de serie, evaluacion con intervalos de Wilson) para ensenar metodologia de evaluacion rigurosa.
- Analisis de sesgos y degradacion linguistica: el checkpoint permite estudiar como el ajuste por preferencias en un idioma de bajos recursos afecta al rendimiento en ingles del mismo modelo base.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (metrica primaria), intervalos de confianza de Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluacion.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2828 [0,259, 0,308] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7877 [0,765, 0,809] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio es de 3,9 GB, lo que orienta sobre el espacio en disco de los pesos, pero el recuento de parametros no es verificable y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base Qwen3.5-2B y de la cuantizacion elegida, que no se documenta.
- Opciones de despliegue: la libreria declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para este checkpoint frente a alternativas de la misma categoria (ajustes por preferencias de modelos de ~2B en lenguas de bajos recursos). Como referencia estructural, el modelo base es `Qwen/Qwen3.5-2B`, pero no se incluyen sus metricas en la model card.

| Modelo | Parametros | Contexto | Rendimiento GSM8K (min / en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | no disponible | no disponible | 28,28 % / 78,77 % | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparametros mas alla de la configuracion del adaptador no estan registrados en el repositorio.
- Los datos de entrenamiento no estan documentados en la model card, lo que impide auditar la composicion del dataset y sus posibles sesgos.
- Rendimiento bajo en minangkabau (28,28 % de exactitud numerica en GSM8K), muy inferior al 78,77 % en ingles; no es adecuado para produccion en tareas aritmeticas en ese idioma sin validacion adicional.
- No hay referencia del modelo base en la matriz de evaluacion, por lo que no se puede cuantificar la mejora o el deterioro atribuible al ajuste por preferencias.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de un despliegue comercial.
- El checkpoint es un adaptador LoRA; su uso requiere cargar el modelo base o fusionar los pesos, lo que anade complejidad operativa.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
