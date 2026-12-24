# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino obtenido mediante DPO (Direct Preference Optimization, variante sigmoide) sobre el modelo base Qwen/Qwen3.5-2B. Lo publica el usuario sanggusti dentro de un estudio abierto de preference tuning para lenguas de bajos recursos, en este caso el javanés (codigo `jv`). El objetivo es mejorar el razonamiento numerico y aritmetico del modelo en javanes sin degradar su rendimiento en inglés.

El checkpoint se ha entrenado con LoRA sobre pares de preferencia derivados del dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas revisadas, revision fijada), con 3 epocas y una longitud maxima de secuencia de 3072 tokens. Los resultados publicados muestran una ganancia de +3,11 puntos en exactitud sobre el base en la evaluacion en javanes (0,2661 frente a 0,2350) y una mejora de +1,90 puntos en la evaluacion de regresion en ingles (0,8097 frente a 0,7908), lo que indica que el ajuste no ha producido olvido catastrofico relevante.

Es relevante porque documenta de forma reproducible una estrategia de adaptacion de un modelo de 2B a un idioma de bajos recursos con datos muy escasos (325 pares), un escenario comun para equipos que trabajan en lenguas minorizadas. El repo pesa 3,9 GB y, por tanto, incluye pesos completos empaquetados, no solo el adaptador LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (tag `qwen3_5_text`), adaptada con LoRA (`lora_trainable_modules: all-linear`) |
| Parametros totales | 2B en el modelo base (Qwen/Qwen3.5-2B); el checkpoint es un fine-tune completo del base, no un adaptador suelto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; durante el entrenamiento se uso `max_length` de 3072 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; el modelo base es multilingue y se evalua tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`; repo de 3,9 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de texto de 2B parametros de la familia Qwen3.5. El autor no describe la arquitectura interna del base en la informacion disponible; solo aparece el tag `qwen3_5_text`, que indica un backbone de texto de la generacion 3.5 de Qwen. El ajuste se hace con LoRA (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`, `all-linear` sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`).

El entrenamiento es DPO con funcion de perdida sigmoide (`loss_types: ['sigmoid']`, `beta: 0.1`), sobre 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revision fijada `0aacaf1a...`), con 3 epocas, `batch_size: 4` (1 por dispositivo, 4 pasos de acumulacion), tasa de aprendizaje 5e-6 con scheduler coseno (`scheduler_num_cycles: 0.5`, `warmup_ratio: 0.03`), `max_grad_norm: 1.0`, `weight_decay: 0.0`, `train_on_inputs: True` y truncamiento `keep_end` con `max_length: 3072`. La semilla es 22. La evaluacion primaria usa el scorer `numeric_match_locale` con decodificacion greedy (temperatura 0.0) y un maximo de 2048 tokens generados, con intervalos de confianza Wilson al 95%.

## Capacidades

- Generacion de texto y razonamiento aritmetico de problemas tipo GSM8K, con respuestas en formato numerico evaluable.
- Ajuste especifico para javanes en tareas de matematicas de escuela primaria.
- Mantenimiento de capacidad en ingles (evaluacion de regresion con 0,8097 de exactitud).
- Generacion conversacional (tag `conversational`), soportada por la pipeline `text-generation`.
- Compatible con `transformers` y con `endpoints_compatible` de Hugging Face.
- Capacidades de vision, audio, tool calling o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de metodos de preference tuning en lenguas de bajos recursos: sirve como punto de control reproducible para medir DPO sigmoide frente a otros metodos sobre el mismo base y dataset.
- Asistente de resolucion de problemas aritmeticos en javanes: el modelo puede resolver ejercicios de primaria con respuesta numerica evaluable automaticamente, lo que encaja con la metrica `numeric_match_locale` usada por el autor.
- Fine-tuning encadenado a partir de este checkpoint: al ser un modelo de 2B bajo licencia MIT, puede servir de punto de partida para otros idiomas indonesios con datasets pequenos (como muestra el uso de solo 325 pares de preferencia).
- Prototipo de tutoria matematica local: la ventana de entrenamiento de 3072 tokens y el tamano de 2B permiten inferencia en hardware modesto con cuantizacion agresiva.
- Pipeline de regresion multilingue: el par de evaluacion `en`/`jv` permite monitorizar degradacion en ingles tras ajustar a un idioma de bajos recursos, util en MLOps.
- Investigacion academica sobre alineacion con pocos datos: el checkpoint y los logs documentados permiten replicar el entrenamiento desde el ledger de experimentos del estudio.
- Generacion de respuestas conversacionales para aplicaciones de chat en javanes, aunque con expectativas moderadas dado el 0,2661 de exactitud aritmetica.

## Benchmarks y rendimiento

El autor publica dos evaluaciones con el scorer `numeric_match_locale` (temperatura 0,0; 2048 tokens maximos; intervalos Wilson al 95%). No hay comparacion con otros modelos, solo frente al base fijado.

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| `en` | Regresion en ingles, checkpoint DPO | 0,8097 [0,788–0,830] | 1319 | 0,7908 | +1,90 |
| `jv` | Checkpoint DPO sigmoide nativo | 0,2661 [0,243–0,291] | 1319 | 0,2350 | +3,11 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa 3,9 GB en el repo (pesos completos), consistente con un modelo de ~2B parametros en precisa alta mas posibles copias.
- VRAM estimada para inferencia: no publicada por el autor. El aviso de la ficha recuerda que el recuento de parametros no verifica el tamano de pesos y no debe usarse para inferir VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el modelo declara `endpoints_compatible` pero no se mencionan pruebas en placas concretas.
- Opciones de despliegue: `transformers` (libreria declarada); no se listan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativa publicada en la informacion disponible. El unico punto de referencia documentado es el propio modelo base Qwen/Qwen3.5-2B, evaluado en la misma particion:

| Modelo | Exactitud `en` | Exactitud `jv` | Licencia |
|---|---|---|---|
| Este checkpoint (DPO sigmoide, r2) | 0,8097 | 0,2661 | MIT |
| Qwen/Qwen3.5-2B (base) | 0,7908 | 0,2350 | no disponible en la informacion |

Otros modelos comparables de la misma categoria: no disponible.

## Limitaciones y advertencias

- Es un artefacto de investigacion; el propio autor remite a los informes del estudio para conocer su alcance.
- La exactitud en javanes es de 0,2661 (IC 95%: 0,243–0,291), muy por debajo del 0,8097 en ingles. No es adecuado como sistema de matematicas fiable en produccion.
- El dataset de preferencia tiene solo 325 filas (cobertura 0,325 declarada), lo que limita la generalizacion.
- La evaluacion es una metrica de coincidencia numerica con un scorer propio (`numeric_match_locale`); no se han publicado evaluaciones humanas ni de calidad de razonamiento.
- No se han publicado analisis de sesgos ni de alucinacion; el riesgo de respuestas plausibles pero incorrectas es relevante en tareas aritmeticas.
- Las etiquetas del autor declaran el javanes, pero el campo `language` de la metadata de Hugging Face figura como no disponible; conviene verificar manualmente la cobertura idiomatica.
- No se indican restricciones adicionales de uso comercial mas alla de la licencia MIT, pero el base Qwen3.5-2B tiene licencia propia que no consta en la informacion disponible.
- El entrenamiento usa `train_on_inputs: True`, lo que puede influir en el comportamiento conversacional del modelo; no hay validacion publica de ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
