# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo para lenguas de bajos recursos, en concreto el javanes (`jv`), aplicado a la tarea de razonamiento aritmetico de GSM8K.

El modelo se entrena con LoRA (r=16, alpha=32, todas las capas lineales) sobre un conjunto de 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs`, con 3 epocas, longitud maxima de 3072 tokens y una tasa de aprendizaje de 5e-06. El autor reporta mejoras de +2,96 puntos de exactitud en javanes (0,2350 a 0,2646) y +2,12 puntos en ingles (0,7908 a 0,8120) respecto al modelo base evaluado en la misma particion.

Su relevancia es metodologica mas que de producto: documenta de forma reproducible (revisiones fijadas de dataset, hiperparametros completos, intervalos de Wilson) como el DPO puede mejorar el rendimiento en un idioma de bajos recursos sin degradar el ingles, un compromiso habitual en el ajuste multilingue. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3_5_text` (familia Qwen3.5), con adaptadores LoRA fusionados o entrenados sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros de la ficha de Hugging Face esta sin verificar; el modelo base es Qwen3.5-2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como limite oficial; durante el entrenamiento se uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; ingles (`en`) evaluado como regresion. El modelo base Qwen3.5-2B es multilingue, pero no se detalla la cobertura efectiva tras el ajuste |
| Licencia | MIT (segun la model card; la ficha de Hugging Face no la declara) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre el se aplica un ajuste DPO con perdida sigmoide (`beta` = 0,1) mediante LoRA de rango 16 y alpha 32, con dropout 0,05 y modulos objetivo que cubren todas las proyecciones lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b` e `in_proj_a`. La presencia de estas ultimas sugiere componentes de atencion lineal o hibrida en el bloque base, aunque la model card no lo detalla.

El entrenamiento usa 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con cobertura declarada de 0,325, 3 epocas, batch efectivo de 16 (batch 4 x acumulacion 4, con batch por dispositivo 1), scheduler coseno con 0,5 ciclos, warmup del 3 %, `max_grad_norm` 1,0, `weight_decay` 0,0, truncado `keep_end` y `train_on_inputs` activado. La semilla es 33. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de su origen GSM8K traducido al javanes.

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K.
- Resolucion de problemas matematicos elementales en javanes, con transferencia parcial al ingles.
- Ajuste por preferencias que favorece respuestas correctas frente a incorrectas en el dominio matematico.
- Capacidades heredadas del modelo base Qwen3.5-2B (generacion general, codigo, multilingue), aunque no evaluadas especificamente en este checkpoint.
- No se documenta soporte de tool calling, function calling, modo agente ni modo de razonamiento explicito en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla, revisiones de datos e hiperparametros fijados) para medir el efecto de DPO sigmoide sobre un modelo de 2B en javanes.
- Evaluacion de regresion multilingue: util para comprobar si el ajuste en javanes degrada el rendimiento en ingles, dado que el autor reporta una mejora de +2,12 puntos en la particion `gsm8k-en`.
- Generacion de respuestas de referencia para anotacion: el modelo puede producir soluciones candidatas a problemas GSM8K en javanes que luego se filtran con el scorer `numeric_match_locale` para construir nuevos pares de preferencia.
- Estudio de tecnicas de cuantizacion y destilacion: al ser un modelo de 2B con pesos safetensors, es un candidato manejable para experimentos de cuantizacion y comparacion de latencia en GPUs de consumo.
- Linea base en benchmarks educativos: sirve como referencia para medir cuanto margen queda en razonamiento matematico en javanes, donde la exactitud del 26,46 % indica un techo amplio de mejora.
- Docencia y formacion: ejemplo didactico de un pipeline completo de DPO con LoRA, incluida la configuracion de modulos objetivo y el esquema de evaluacion con intervalos de Wilson.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo de 2048 tokens e intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en la misma particion; el delta se expresa en puntos de exactitud.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO-sigmoide nativo | 0,2646 [0,241; 0,289] | 1319 | 0,2350 | +2,96 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de la clase 2B en safetensors, la carga en precision completa ronda los 4-5 GB de pesos, y en cuantizacion de 8 bits o 4 bits baja a aproximadamente 2-3 GB y 1,5-2 GB respectivamente; estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no se especifican. Para el modelo base de 2B, cualquier GPU con 8 GB o mas de VRAM es suficiente en cuantizacion; para entrenamiento con LoRA se recomienda al menos 16-24 GB (por ejemplo RTX 4090, A10, L4).
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o superiores en cuantizacion, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: al publicarse en formato transformers con safetensors, es compatible con `transformers`, vLLM y TGI; la conversion a GGUF para llama.cpp u Ollama no esta documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3` | Clase 2B (no verificado) | No disponible (entrenado con 3072) | jv 0,2646; en 0,8120 | MIT | Hugging Face, 70 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | Clase 2B | No disponible | jv 0,2350; en 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` (por ejemplo, variantes con otra semilla o metodo) | Clase 2B | No disponible | No disponible | MIT segun la model card | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores en javanes; la comparativa se limita al modelo base y a las variantes del mismo estudio.

## Limitaciones y advertencias

- La exactitud en javanes es baja (0,2646), lo que indica que el modelo no es fiable para resolver problemas matematicos en produccion.
- El conjunto de entrenamiento es muy pequeno (325 filas), por lo que el ajuste puede sobreajustar al dominio GSM8K y no generalizar a otros tipos de problemas.
- Es un artefacto de investigacion; la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Riesgo de alucinacion en respuestas matematicas: el scorer solo comprueba coincidencia numerica, no la validez del razonamiento intermedio.
- No se documentan sesgos especificos, pero el modelo hereda los del base Qwen3.5-2B y los del corpus de traduccion al javanes, no auditados.
- No se especifica la cobertura multilingue efectiva tras el ajuste; el entrenamiento se limita a javanes y la evaluacion a javanes e ingles.
- La licencia MIT figura en la model card pero no en la ficha de Hugging Face; conviene verificar el archivo LICENSE del repositorio antes de un uso comercial.
- No hay variantes cuantizadas publicadas, lo que obliga a convertir los pesos si se quiere desplegar en entornos con poca VRAM.
- El recuento de parametros de la ficha de Hugging Face esta sin verificar; no debe inferirse el tamano real de los pesos a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
