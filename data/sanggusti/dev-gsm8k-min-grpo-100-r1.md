# sanggusti/dev-gsm8k-min-grpo-100-r1

## Resumen

`sanggusti/dev-gsm8k-min-grpo-100-r1` es un checkpoint de ajuste fino derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (ajuste por preferencias nativo) sobre lenguas de bajos recursos. Concretamente, se ha entrenado con GRPO (Group Relative Policy Optimization) sobre el conjunto de datos GSM8K traducido al idioma `min` (minangkabau), con el objetivo de mejorar el rendimiento aritmetico en ese idioma.

El modelo se distribuye en formato safetensors con la libreria `transformers`, ocupa 3,9 GB en el repositorio y esta etiquetado con el tipo de arquitectura `qwen3_5_text`. Se trata de un checkpoint de desarrollo ("pilot/smoke run"), no de un lanzamiento estable: la propia model card advierte de que los hiperparametros mas alla del nombre del run no estan registrados en el repositorio.

Su relevancia es fundamentalmente metodologica: sirve como evidencia empirica de que el ajuste por preferencias con GRPO sobre un modelo base de ~2B parametros puede aplicarse a tareas de razonamiento matematico en una lengua de bajos recursos, manteniendo a la vez un rendimiento razonable en ingles (0,7938 de exactitud en el split de evaluacion en `en` frente a 0,2585 en `min`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluacion tambien en `en` |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de HF no esta disponible) |
| Formato de pesos | safetensors |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de entrenamiento | GRPO con LoRA (r=16, alpha=32, dropout=0,05) |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con arquitectura transformer y etiqueta de tipo `qwen3_5_text` en Hugging Face. Sobre ese modelo base se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32` y `lora_dropout=0,05`, dirigido a un conjunto amplio de modulos: `in_proj_qkv`, `k_proj`, `up_proj`, `in_proj_z`, `down_proj`, `gate_proj`, `in_proj_a`, `q_proj`, `v_proj`, `in_proj_b`, `out_proj` y `o_proj`. La presencia de modulos `in_proj_*` sugiere componentes de tipo SSM o hibridos en la arquitectura base, aunque la model card no lo detalla.

El metodo de optimizacion es GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo sin modelo critico que compara respuestas dentro de un grupo para estimar la ventaja. El entrenamiento se realiza sobre GSM8K en el idioma `min` (minangkabau), dentro de un estudio de "native-preference-tuning" cuyo objetivo es evaluar si el ajuste por preferencias transfiere capacidades de razonamiento matematico a lenguas de bajos recursos. La model card no registra el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de SFT o DPO; la tabla de "Training data" aparece vacia. El checkpoint se describe explicitamente como un "dev run" fuera del registro oficial del estudio.

## Capacidades

- Generacion de texto autoregresiva en el idioma `min` y en ingles.
- Razonamiento matematico de tipo GSM8K (problemas aritmeticos de varios pasos) tras el ajuste con GRPO.
- Evaluacion con el scorer `numeric_match_locale`, lo que indica que el modelo produce respuestas numericas comparables localmente.
- Decodificacion determinista soportada (temperatura 0,0 en la evaluacion) y generacion hasta 2048 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste se limita a GSM8K.
- Capacidades multilingues: limitadas a `min` y `en` segun la evaluacion publicada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar como GRPO con LoRA afecta al rendimiento en minangkabau frente al modelo base.
- Evaluacion comparativa de metodos de RLHF/GRPO: util para medir el delta de exactitud entre el modelo base y el checkpoint ajustado sobre el split de `gsm8k-min`.
- Generacion de soluciones aritmeticas en minangkabau: el modelo puede responder problemas de GSM8K en `min` con una exactitud del ~25,85 %, util como linea base en tareas educativas o de traduccion asistida.
- Prototipado de pipelines de evaluacion multilingue: el scorer `numeric_match_locale` y los splits `gsm8k-min` y `gsm8k-en` permiten montar benchmarks reproducibles con intervalos de Wilson al 95 %.
- Estudio de transferencia cross-lingue: comparar el rendimiento en `en` (0,7938) frente a `min` (0,2585) para analizar la brecha de capacidades entre idiomas de altos y bajos recursos.
- Base para ajustes adicionales: al ser un LoRA sobre Qwen3.5-2B, puede combinarse con otros adaptadores o continuar el entrenamiento con datos adicionales de `min`.
- Generacion de texto general en minangkabau: aunque no es su objetivo principal, el modelo hereda las capacidades generativas del base Qwen3.5-2B.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes, con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048 e intervalos de Wilson al 95 %:

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2585 [0,236; 0,283] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7938 [0,771; 0,815] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los valores de referencia del modelo base y los deltas no estan registrados en la model card (aparecen como `?`). No se han publicado resultados de MMLU, HumanEval, GSM8K estandar ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parametros no esta verificado y la model card no lo documenta; el tamano del repositorio (3,9 GB) incluye pesos y posibles artefactos de entrenamiento, por lo que no debe usarse para inferir VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real del modelo base Qwen3.5-2B, que no se detalla en la informacion proporcionada.
- Opciones de despliegue: al publicarse en safetensors con `transformers`, es desplegable con la libreria `transformers` y, presumiblemente, con servidores compatibles (vLLM, TGI) si el modelo base lo soporta; no se documentan conversiones a GGUF ni a Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-grpo-100-r1` | no disponible (base Qwen3.5-2B) | no disponible | min: 0,2585; en: 0,7938 (scorer `numeric_match_locale`) | MIT | Hugging Face (124 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | ~2B (segun nombre) | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Otros checkpoints de ajuste GRPO sobre Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada solo incluye el checkpoint y su modelo base.

## Limitaciones y advertencias

- Checkpoint de desarrollo ("pilot/smoke run"): los hiperparametros mas alla del nombre del run no estan registrados en el repositorio, lo que dificulta la reproducibilidad.
- Brecha de rendimiento entre idiomas: 0,2585 en `min` frente a 0,7938 en `en`, lo que indica que el ajuste en minangkabau no alcanza el nivel del ingles en la misma tarea.
- La tabla de datos de entrenamiento aparece vacia en la model card; no se documenta el numero de filas, revision ni cobertura del dataset.
- Los valores de referencia del modelo base y los deltas no estan publicados, por lo que no puede cuantificarse la mejora atribuible al ajuste GRPO.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- Licencia MIT declarada en la model card, pero el campo de licencia de la ficha de Hugging Face no esta disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de uso comercial.
- No se documentan capacidades de tool calling, agentes, vision ni audio; el alcance es exclusivamente texto y razonamiento aritmetico.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Uso en produccion: no recomendado sin una evaluacion adicional, dado el caracter de checkpoint de desarrollo y la ausencia de datos de contexto, cuantizacion y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-grpo-100-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
