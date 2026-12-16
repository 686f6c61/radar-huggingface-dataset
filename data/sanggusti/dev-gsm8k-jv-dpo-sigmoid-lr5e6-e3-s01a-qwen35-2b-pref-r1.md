# sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con variante sigmoid, segun el nombre del run) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo para lenguas de bajos recursos. El modelo se entrena especificamente para resolver problemas aritmeticos de tipo GSM8K en javanes (codigo de idioma `jv`), un escenario de investigacion sobre transferencia de razonamiento matematico a idiomas con poca representacion en los corpus de entrenamiento.

El checkpoint procede de una ejecucion piloto o de humo ("dev checkpoint") con LoRA de rango 16 sobre todos los modulos lineales, tres epocas y una tasa de aprendizaje de 2e-4. El conjunto de datos de preferencias empleado tiene solo 325 filas, lo que lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion. Su interes radica en documentar la metodologia del estudio (pares de preferencia RFT sobre GSM8K traducido al javanes) y en ofrecer una referencia reproducible de como el ajuste por preferencias afecta al rendimiento matematico en un idioma de bajos recursos frente al ingles.

El modelo se distribuye en formato safetensors con la libreria transformers, ocupa 3.9 GB en el repositorio y registra 44 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) con atencion lineal en modulos de proyeccion (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B soporta multilingue, pero no se detalla la lista |
| Licencia | MIT (segun la model card); el campo de licencia de la ficha de Hugging Face figura como no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3.9 GB |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0.05, all-linear) con objetivo de preferencias DPO sigmoid |
| Semilla | 11 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con modulos de proyeccion propios de una arquitectura de atencion lineal/hibrida (los nombres `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` son caracteristicos de capas de atencion lineal tipo Gated DeltaNet o similar). Sobre esa base se aplica un ajuste LoRA de rango 16 y alpha 32 sobre todos los modulos lineales, con `train_on_inputs=True`, programador coseno con `scheduler_num_cycles=0.5`, warmup del 3 %, `max_grad_norm=1.0`, `weight_decay=0.0`, batch size 4 y 3 epocas. La tasa de aprendizaje es 2e-4.

Los datos de entrenamiento son el conjunto `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura declarada de 0.325. Se trata de pares de preferencia generados mediante rejection sampling fine-tuning (RFT) sobre GSM8K traducido al javanes: se generan varias respuestas candidatas por problema y se construyen pares preferidos/rechazados segun la correccion numerica. El objetivo de entrenamiento es DPO con funcion sigmoid (variante de preferencias), segun indica el nombre del run (`dpo-sigmoid`).

No se documenta el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases adicionales de RLHF o SFT. El checkpoint es un "dev checkpoint (pilot/smoke run)" y el propio autor advierte que los hiperparametros mas alla del nombre del run no estan registrados en el repositorio.

## Capacidades

- Generacion de texto en javanes orientada a la resolucion de problemas aritmeticos de nivel escolar (GSM8K).
- Razonamiento matematico de varios pasos con cadenas de razonamiento, heredado del modelo base y reforzado mediante pares de preferencia.
- Capacidad multilingue residual: el modelo base Qwen3.5-2B es multilingue, aunque el ajuste se ha centrado en javanes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio matematico.
- No se documenta modo de pensamiento (thinking mode), vision ni audio.
- No se documenta soporte de cuantizacion publicada (GGUF, AWQ, GPTQ).

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 11, LoRA r=16) para medir como DPO sigmoid afecta a la precision en GSM8K javanes frente al base, con intervalos de confianza Wilson al 95 %.
- Evaluacion de transferencia cross-lingue: comparar la precision en `jv` (0.2646) frente a `en` (0.8029) sobre el mismo split de 1319 ejemplos permite cuantificar la brecha de rendimiento entre idiomas en tareas de razonamiento aritmetico.
- Generacion de datos sinteticos de entrenamiento: el modelo puede usarse para producir candidatos de solucion en javanes que alimenten pipelines de rejection sampling o construccion de nuevos pares de preferencia.
- Banco de pruebas de infraestructura de inferencia: al ser un modelo de 2B con pesos safetensors, es adecuado para validar pipelines de transformers, vLLM o TGI en entornos de investigacion antes de escalar a modelos mayores.
- Estudio de alineacion de preferencias: analizar el efecto de hiperparametros (lr, epocas, rango LoRA) sobre la calibracion y la tendencia a respuestas incorrectas en matematicas.
- Docencia y formacion: ejemplo practico de como se construye un dataset de pares de preferencia a partir de GSM8K traducido y se aplica DPO con LoRA sobre un modelo base pequeno.
- Analisis de sesgos linguisticos: medir la degradacion de capacidades en ingles tras un ajuste centrado en javanes (delta de precision en `en` frente al base).

## Benchmarks y rendimiento

Evaluacion declarada por el autor con el scorer `numeric_match_locale` (coincidencia numerica con normalizacion local), temperatura de decodificacion 0.0 y maximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base esta fijada pero no se publica su valor (`?`), por lo que no se puede calcular el delta.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0.2646 [0.241, 0.289] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0.8029 [0.781, 0.823] | 1319 | ? | ? |

Datos de evaluacion: `sanggusti/gsm8k-jv@2b92d78b` para javanes y `sanggusti/gsm8k-en@7b1298ef` para ingles. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de la clase 2B en safetensors (sin cuantizar), se situa en el rango de 4-6 GB en fp16/bf16, pero el recuento de parametros no esta verificado y no se debe tomar como dato del autor.
- GPU recomendadas: no disponible. Por tamano de clase, una RTX 4090 (24 GB) o una A100/H100 permitirian inferencia holgada en bf16; una GPU consumer de 8 GB podria ser suficiente en bf16 para la clase 2B, pero no hay confirmacion en la informacion proporcionada.
- Cabe en GPU consumer: probablemente si para GPUs de 8 GB o mas en bf16, segun la clase de tamano del modelo base; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada). No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1 | no disponible (base Qwen3.5-2B) | no disponible | DPO sigmoid sobre GSM8K javanes | MIT (model card) | Hugging Face, 44 descargas |
| Qwen/Qwen3.5-2B (base) | clase 2B | no disponible en esta ficha | Modelo base multilingue | no disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio s01a_language_medium | clase 2B | no disponible | Variantes de metodo/idioma del mismo estudio | MIT (model card) | Hugging Face (mismo autor) |
| Modelos GSM8K en javanes de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas externas no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base Qwen3.5-2B, cuyo valor de precision en la tabla de evaluacion figura como `?`.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto/smoke run): el autor indica explicitamente que no es un modelo final y que los hiperparametros mas alla del nombre del run no estan registrados.
- Precision baja en javanes: 0.2646 sobre 1319 ejemplos, con intervalo de confianza [0.241, 0.289]. No es adecuado para uso en produccion en tareas matematicas en javanes.
- Brecha idiomatica marcada: 0.2646 en `jv` frente a 0.8029 en `en` sobre el mismo split, lo que sugiere que el ajuste no cierra la diferencia entre idiomas.
- Dataset de entrenamiento muy pequeno: 325 filas con cobertura 0.325, insuficiente para generalizacion robusta.
- Riesgo de alucinacion en razonamiento aritmetico: con precision del 26 % en javanes, una proporcion mayoritaria de respuestas sera incorrecta; cualquier uso requiere verificacion numerica externa.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene confirmar antes de uso comercial.
- Idiomas: solo se declara javanes (`jv`) como idioma de entrenamiento; el comportamiento en otros idiomas no esta evaluado en esta ficha.
- Sin cuantizaciones publicadas: no hay GGUF ni formatos optimizados, lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversion previa.
- Sin datos de contexto maximo, tool calling ni modo de pensamiento: no se debe asumir ninguna de estas capacidades.
- Sesgos: no se documentan sesgos especificos, pero el modelo hereda los del base Qwen3.5-2B y los del corpus GSM8K traducido.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluacion javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Dataset de evaluacion ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Referencias internas del estudio citadas en la model card (no enlazadas): `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` seccion 3
