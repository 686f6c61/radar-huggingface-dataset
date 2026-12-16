# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de "native-preference-tuning" identificado como `s01c_language_medium`, con semilla 66, orientado a mejorar el razonamiento aritmetico en javanes (`jv`), un idioma de bajos recursos. El ajuste se realizo con LoRA sobre todas las capas lineales y un conjunto de datos de 325 pares de preferencia derivados de GSM8K en javanes.

El modelo no es un lanzamiento generalista, sino un artefacto de investigacion reproducible: la model card documenta hiperparametros completos, revisiones exactas de los datasets y resultados de evaluacion con intervalos de confianza de Wilson. Su interes radica en que muestra una mejora medible en javanes (+4,70 puntos de exactitud frente al base) manteniendo practicamente intacto el rendimiento en ingles (+0,68 puntos), lo que sugiere que el ajuste por preferencias no degrada de forma apreciable las capacidades del modelo original.

Al estar construido sobre un modelo de 2B parametros con ventana de contexto de hasta 3072 tokens durante el entrenamiento, es un candidato util para experimentos de bajo coste en idiomas infrarrepresentados y para validar metodologias de preference tuning antes de escalar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el modelo base es Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo del ajuste; el base Qwen3.5-2B soporta multilingue, pero no se detalla la lista |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene aplicando LoRA (r=16, alpha=32, dropout=0,05) sobre todas las capas lineales del modelo base `Qwen/Qwen3.5-2B`, incluyendo los modulos de atencion y de proyeccion del bloque SSM/Mamba-like presentes en la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que indica que el base combina atencion con componentes de estado recurrente. El ajuste emplea KTO (`loss_type: kto`) con beta=0,1, learning rate 5e-6, cosine scheduler con 0,5 ciclos, warmup del 3 %, 3 epocas, batch efectivo de 4 (batch 2 por dispositivo x 2 pasos de acumulacion), `max_grad_norm` 1,0 y `max_length` 3072.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-jv-rft-pairs` en su revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y una cobertura declarada de 0,325. Se trata de pares de preferencia generados mediante rejection fine-tuning (RFT) sobre GSM8K traducido al javanes. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento aritmetico de tipo GSM8K, con enfasis en javanes.
- Razonamiento en ingles heredado del modelo base (exactitud del 79,76 % en GSM8K-en).
- Ajuste por preferencias que favorece respuestas correctas frente a incorrectas en tareas de matematicas de primaria.
- Capacidad multilingue limitada al base Qwen3.5-2B; el ajuste solo refuerza javanes.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documenta modo de decodificacion especulativa ni otras optimizaciones de inferencia.

## Casos de uso

- Investigacion en preference tuning para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 66, hiperparametros fijados) para estudiar como KTO afecta a un modelo de 2B en javanes frente a ingles.
- Evaluacion de regresion multilingue: permite medir el coste de un ajuste especifico en javanes sobre el rendimiento en ingles (delta de +0,68 puntos en GSM8K-en), util para calibrar tecnicas de mitigacion de olvido catastrofico.
- Generacion de soluciones aritmeticas en javanes: con una exactitud del 28,20 % en GSM8K-jv, es adecuado para prototipos de tutoria matematica en ese idioma, siempre que se validen las respuestas.
- Banco de pruebas de pipelines de entrenamiento LoRA/KTO: los hiperparametros y las revisiones de dataset estan fijados, lo que facilita reproducir el experimento en entornos de investigacion con GPU de gama media.
- Generacion de datos sinteticos de preferencia: el checkpoint puede usarse para muestrear respuestas en javanes que alimenten nuevas rondas de RFT o DPO en el mismo dominio.
- Estudio de transferencia entre idiomas: comparar el comportamiento del modelo en GSM8K-en y GSM8K-jv permite analizar cuanto conocimiento aritmetico se transfiere a traves del ajuste en un idioma de bajos recursos.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | KTO nativo en javanes | 0,2820 [0,258; 0,307] | 1319 | 0,2350 | +4,70 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 2B parametros en fp16 requiere del orden de 4-5 GB de VRAM, pero el recuento de parametros del repo no esta verificado y no se debe inferir el tamano a partir de el.
- GPU recomendadas: no disponible. Por el tamano del base (2B), cabria esperar ejecucion en GPUs consumer como RTX 3060 12 GB o RTX 4090, pero no se documenta.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: el repo usa la libreria `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa. El checkpoint es un ajuste especifico de `Qwen/Qwen3.5-2B` sobre GSM8K en javanes; los unicos puntos de referencia documentados son el propio modelo base en GSM8K-en (0,7908) y GSM8K-jv (0,2350). No se han publicado comparaciones con otros modelos de la misma categoria (por ejemplo, otros ajustes de Qwen3.5-2B o modelos multilingues de tamano similar) en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como "research artifact" y remite a los informes del estudio para el alcance.
- Exactitud baja en javanes: 28,20 % en GSM8K-jv, insuficiente para uso en produccion sin validacion humana.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo de 2B ajustado con 325 pares de preferencia, la fiabilidad en tareas abiertas es limitada.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto: `max_length` de entrenamiento de 3072 tokens; no se especifica la ventana nativa del modelo base.
- Restricciones de licencia: MIT segun la model card, pero la licencia del modelo base Qwen3.5-2B debe verificarse por separado antes de uso comercial.
- Caveat de produccion: el recuento de parametros del repo no esta verificado y no se debe usar para estimar VRAM; ademas, el checkpoint solo ha sido evaluado en GSM8K-en y GSM8K-jv.
- Idiomas: el ajuste se limita a javanes; el comportamiento en otros idiomas distintos del ingles no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
