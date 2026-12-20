# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigacion dentro de un estudio de "native preference tuning" sobre lenguas de bajos recursos, en concreto el javanes (`jv`). El objetivo es mejorar el razonamiento aritmetico en javanes sobre el conjunto GSM8K traducido, manteniendo a la vez el rendimiento en ingles.

El entrenamiento se realizo con LoRA (r=16, alpha=32, dropout 0.05, todos los modulos lineales) sobre un unico dataset de pares de preferencia, `sanggusti/gsm8k-jv-rft-pairs`, con 325 filas y una cobertura declarada de 0.325. El checkpoint resultante se presenta como adaptador/ajuste del modelo base de 2B, con licencia MIT y formato safetensors.

Su relevancia radica en que documenta de forma reproducible un experimento de alineacion en un idioma con pocos recursos (javanes), con evaluacion dual (regresion en ingles y mejora en javanes) y trazabilidad completa de hiperparametros, revisiones de dataset y semilla. No obstante, las cifras absolutas en javanes siguen siendo bajas (0.2745 de exactitud), por lo que debe tratarse como material de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); ajuste LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo de entrenamiento; el base Qwen3.5-2B soporta multilingue, aunque la card no detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. Sobre el se aplico un ajuste LoRA con rango 16, alpha 32 y dropout 0.05, con modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` (estas ultimas asociadas a mecanismos de atencion/estado lineal en la arquitectura base). El metodo de alineacion es DPO con perdida sigmoide (`loss_types: ['sigmoid']`), beta 0.1.

El entrenamiento uso 3 epocas sobre `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, 325 filas, cobertura 0.325), con `batch_size` 4, `per_device_batch_size` 1, `gradient_accumulation_steps` 4, learning rate 5e-6 con scheduler coseno (0.5 ciclos, warmup ratio 0.03), `max_grad_norm` 1.0, `weight_decay` 0.0, `max_length` 3072, `truncation_mode: keep_end`, `train_on_inputs: True` y semilla 77. La evaluacion se hizo con el scorer `numeric_match_locale`, temperatura 0.0 y max tokens 2048, con intervalos de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en el idioma base del modelo (tag `conversational`).
- Razonamiento aritmetico orientado a problemas tipo GSM8K, con mejora especifica en javanes.
- Capacidad multilingue heredada del modelo base Qwen3.5-2B (la card solo declara `jv` como idioma de entrenamiento).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el entrenamiento se centra en problemas de matematicas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de DPO sigmoide con LoRA sobre un modelo de 2B en javanes, gracias a la trazabilidad de hiperparametros y revisiones de dataset.
- Evaluacion de regresion multilingue: util para medir cuanto degrada o mejora el ajuste en javanes el rendimiento en ingles (delta +0.91 puntos en el conjunto de evaluacion en ingles), un paso habitual antes de desplegar modelos adaptados a un idioma minoritario.
- Generacion de datos sinteticos de preferencia: el modelo puede usarse para producir pares de respuesta candidata en javanes que alimenten nuevas rondas de DPO o RLAIF en el mismo pipeline de investigacion.
- Tutoria de matematicas basicas en javanes (prototipo): con exactitud del 27,45 % en GSM8K-jv, es adecuado solo para experimentos controlados o para generar borradores que un sistema posterior verifique, no para uso educativo sin supervision.
- Banco de pruebas de infraestructura de inferencia: al ser un checkpoint de 2B en safetensors, sirve para validar pipelines de `transformers`/vLLM/TGI con modelos pequenos antes de escalar a modelos mayores del mismo estudio.
- Analisis comparativo de metodos de preferencia: al formar parte de una serie (`s01c_language_medium`, semilla 77), permite contrastar DPO sigmoide frente a otras variantes del estudio manteniendo constante el modelo base y el dataset.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95 %, n=1319 por condicion.

| Eval | Condicion | Exactitud | n | Base | Delta (pp) | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.7998 [0.777, 0.821] | 1319 | 0.7908 | +0.91 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO-sigmoide nativo | 0.2745 [0.251, 0.299] | 1319 | 0.2350 | +3.94 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 2B parametros y el repositorio ocupa 3.9 GB, pero no se publican pesos cuantizados ni estimaciones oficiales de VRAM.
- GPU recomendadas: no disponible. Por el tamano del modelo base (2B), es razonable esperar que quepa en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: libreria `transformers` (declarada en la card); compatible con endpoints (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia interna, la propia card ofrece el modelo base `Qwen/Qwen3.5-2B` como punto de comparacion en los benchmarks (0.7908 en ingles y 0.2350 en javanes frente a 0.7998 y 0.2745 del checkpoint ajustado).

| Modelo | Parametros | Contexto | GSM8K-en | GSM8K-jv | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (DPO sigmoide, LoRA r16) | Base 2B (no verificado) | No disponible (max_length de entrenamiento 3072) | 0.7998 | 0.2745 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0.7908 | 0.2350 | No disponible en la informacion proporcionada |
| Otras variantes del estudio `s01c_language_medium` | Base 2B | No disponible | No disponible | No disponible | MIT (segun serie) |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Exactitud baja en javanes: 0.2745 en GSM8K-jv implica que aproximadamente tres de cada cuatro problemas no se resuelven correctamente; el riesgo de respuestas erroneas es alto.
- Riesgo de alucinacion: como todo modelo de 2B ajustado con DPO sobre un dataset pequeno (325 filas), puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio de GSM8K.
- Cobertura limitada del dataset de entrenamiento: 325 filas con cobertura 0.325; el ajuste puede sobreajustar a esos ejemplos y generalizar mal a otros problemas o estilos.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Limitaciones de idioma: la card solo declara `jv`; el comportamiento en otros idiomas distintos del ingles y el javanes no esta evaluado.
- Restricciones de licencia: MIT permite uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base, que no se detalla en la informacion proporcionada.
- Caveat de despliegue: no se publican pesos cuantizados ni guias de despliegue; el uso en produccion requeriria validacion adicional de latencia, VRAM y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
