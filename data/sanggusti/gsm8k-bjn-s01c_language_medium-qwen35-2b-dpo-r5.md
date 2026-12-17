# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de preference tuning nativo orientado a idiomas de bajos recursos. El objetivo concreto es mejorar el rendimiento en aritmetica escolar (GSM8K) en banjar (`bjn`), una lengua de Indonesia con pocos recursos, sin degradar el rendimiento en ingles.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint completo en formato safetensors para la libreria transformers, con un tamano de repositorio de 3,9 GB. Se entrena sobre 422 pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs` durante 3 epocas con LoRA de rango 16 sobre todos los modulos lineales. Su relevancia es metodologica: documenta de forma reproducible el efecto de DPO sigmoid sobre un modelo de 2B de parametros en un idioma de bajos recursos, con evaluacion en banjar e ingles y deltas medidos frente al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que cubren todas las proyecciones lineales del bloque: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones internas `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. La presencia de estas ultimas sugiere componentes de atencion o mezcla con estado recurrente en el bloque base, aunque la informacion disponible no detalla la arquitectura interna.

El entrenamiento usa DPO con perdida sigmoid (`beta` 0,1), learning rate 5e-6, scheduler coseno con warmup del 3 %, 3 epocas, batch efectivo de 4 (batch 4 x acumulacion 4, con per-device batch 1), `max_grad_norm` 1,0, `weight_decay` 0,0, `max_length` 3072, `truncation_mode` keep_end y `train_on_inputs` activado. Los datos son 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con cobertura 0,422. La semilla es 55.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) y en ingles.
- Razonamiento aritmetico de nivel escolar (GSM8K) en banjar, con mejora medida de +2,05 puntos de exactitud frente al base.
- Resolucion de problemas matematicos en ingles con +1,67 puntos frente al base (0,8074 de exactitud).
- Formato conversacional (`conversational` en los tags), apto para pipelines de chat.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidad de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 55, configuracion `s01c_language_medium`) para medir el efecto de DPO sigmoid sobre un modelo de 2B en banjar frente a otros metodos y semillas del mismo estudio.
- Investigacion sobre regresion multilingue: permite analizar si el ajuste en banjar degrada el rendimiento en ingles; los datos publicados muestran una mejora simultanea (+1,67 puntos en GSM8K-en), lo que lo convierte en un caso de estudio de transferencia positiva.
- Tutoria matematica basica en banjar: el modelo puede resolver problemas aritmeticos escolares en ese idioma, util en entornos educativos locales donde no existen modelos ajustados para la lengua.
- Generacion de datos sinteticos en banjar: al estar ajustado con pares de preferencia sobre GSM8K-bjn, puede usarse para producir respuestas de referencia o filtrar candidatos en pipelines de anotacion.
- Prototipado de asistentes conversacionales en banjar: su formato conversacional y su compatibilidad con endpoints permiten desplegarlo como base de un chatbot de bajo coste en un modelo de 2B.
- Linea base para estudios de alineacion: el checkpoint documenta hiperparametros completos (LoRA, DPO, scheduler) y evaluaciones con intervalos de Wilson, lo que facilita replicar o extender el experimento.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max tokens 2048, intervalos de confianza de Wilson al 95 %. El delta es la diferencia en puntos de exactitud frente al modelo base fijado, evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoid nativo | 0,3654 [0,340; 0,392] | 1319 | 0,3450 | +2,05 |
| en | Regresion en ingles, checkpoint DPO | 0,8074 [0,785; 0,828] | 1319 | 0,7908 | +1,67 |

Datos de evaluacion: `sanggusti/gsm8k-bjn@87328ed9` para banjar y `sanggusti/gsm8k-en@7b1298ef` para ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B de parametros y el repositorio ocupa 3,9 GB en safetensors; como referencia orientativa, un modelo de 2B en fp16 requiere del orden de 4-6 GB de VRAM, pero la informacion proporcionada no confirma el tamano exacto de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por el tamano del modelo base (2B) es plausible en GPUs de consumo con 8 GB o mas en cuantizacion de 8 bits o inferior, pero no hay datos verificados.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna del propio estudio, el checkpoint se compara contra su modelo base `Qwen/Qwen3.5-2B` en GSM8K-bjn (+2,05 puntos) y GSM8K-en (+1,67 puntos). No hay datos de otros ajustes DPO, LoRA o modelos de 2B comparables en el material proporcionado.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la identificacion de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta garantizada.
- Exactitud absoluta baja en banjar: 0,3654 sobre 1319 ejemplos, lejos del 0,8074 en ingles; no es adecuado como sistema de resolucion matematica fiable en produccion para banjar.
- Riesgo de alucinacion: como modelo de 2B ajustado con DPO sobre 422 pares, la mejora es marginal (+2,05 puntos) y puede no generalizar fuera del dominio GSM8K.
- Contexto de entrenamiento limitado a 3072 tokens (`max_length`); la longitud de contexto real del modelo base no se detalla en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo se publica con etiqueta `research` y no incluye garantias ni evaluaciones de seguridad.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir del tamano del repo (3,9 GB).
- Uso previsto de investigacion: no hay documentacion de despliegue en produccion, ni de cuantizacion, ni de rendimiento en tareas fuera de GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
