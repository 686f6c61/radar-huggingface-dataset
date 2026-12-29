# Xylolabs/Speed-2-Decider-MLX-8bit

## Resumen

Speed-2-Decider es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs para una tarea muy concreta: la toma de decisiones tipadas. Dado un estado actual (por ejemplo, un mensaje de cliente o una descripcion de incidente) y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa. La version analizada aqui es la cuantizacion MLX de 8 bits publicada por Xylolabs, pensada para ejecutarse en Apple Silicon mediante mlx-lm.

La relevancia de esta ficha radica en que Speed-2-Decider-MLX-8bit es una build de 0,793 GB de pesos que mantiene un 90,58 % de acuerdo top-1 y un 93,8 % (60/64) en la evaluacion de decisiones, con una divergencia KL media de 0,014588 respecto al modelo original. El modelo base pesa en bfloat16 y proviene de un checkpoint identificado como `e2801430d4b3`; la cuantizacion mapea sin perdidas la clase personalizada `Speed2CausalLM` a un `MixtralForCausalLM` estandar con PCC = 1,000000.

Al tratarse de una build cuantizada y no del modelo original, las especificaciones completas del base (parametros totales, activos, longitud de contexto) no estan documentadas en la informacion disponible y se indican como tales. La licencia Apache 2.0 del base y de la cuantizacion permite uso comercial con las obligaciones habituales de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mapeado a `MixtralForCausalLM` estandar) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (arquitectura MoE, sin detalle de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, `group_size=64` (embeddings atados y atencion a 8 bits; routers MoE en FP16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (0,793 GB) |

## Arquitectura y entrenamiento

Speed-2-Decider es un Mixture-of-Experts entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. El autor de la cuantizacion describe el mapeo de `Speed2CausalLM` a `MixtralForCausalLM` como sin perdidas (PCC = 1,000000), lo que confirma que la arquitectura de bloques es compatible con la familia Mixtral. En la build MLX de 8 bits, los routers MoE se mantienen en FP16 para preservar la precision de la seleccion de expertos, mientras que los embeddings atados y las capas de atencion se cuantizan a 8 bits con `group_size=64`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card del base documenta el formato de prompt (`### User:` / `### Assistant:`), el uso de opciones etiquetadas (`Options: true: yes`) y una funcion auxiliar `decide()` que calcula probabilidades normalizadas sobre todas las opciones, lo que sugiere un entrenamiento orientado a la prediccion de una opcion con log-probabilidad calibrada.

## Capacidades

- Toma de decisiones tipadas: selecciona una opcion de una lista etiquetada dado un estado e instrucciones.
- Probabilidades calibradas: devuelve una distribucion normalizada sobre las opciones candidatas (ejemplo de la card: `{'billing': 0.56, 'shipping': 0.29, 'technical': 0.15}`).
- Generacion de texto conversacional con el formato de prompt citado.
- Clasificacion y enrutado: asignacion de casos a equipos, categorias o acciones.
- Base para razonamiento de un solo paso por invocacion; no consta soporte explicito de tool calling, agentes multi-step, vision ni audio.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta cumplimentado).

## Casos de uso

- Enrutado de tickets de soporte: usar `decide()` con el mensaje del cliente como estado y los equipos (`billing`, `shipping`, `technical`) como opciones para asignar el ticket y ordenar la cola por probabilidad. El modelo devuelve las probabilidades para permitir umbrales de derivacion humana.
- Decisiones de negocio automatizadas: refunds, aprobaciones o escalados, donde las opciones booleanas (`true`/`false`) y la probabilidad calibrada permiten fijar politicas de confianza.
- Triage en pipelines de datos: clasificar eventos o alertas con una lista cerrada de etiquetas, usando el top-1 como etiqueta y las probabilidades como score de confianza.
- Enrutado dentro de un sistema de agentes: decidir "siguiente accion" entre opciones predefinidas antes de invocar una herramienta concreta.
- Ejecucion local en Apple Silicon: la build de 0,793 GB se ejecuta con `mlx_lm.generate` en portatiles y equipos de escritorio con chip M-series, util para prototipado sin GPU.
- Servicios de bajo consumo de memoria: despliegues en entornos con 1 GB de RAM disponible para pesos, donde una cuantizacion de 8 bits mantiene un 93,8 % de acierto respecto al modelo de referencia.
- Evaluacion offline de decisiones: generar datasets de decisiones con probabilidades para analizar calibracion y umbrales antes de produccion.

## Benchmarks y rendimiento

La model card publica comparativas de cuantizaciones contra el modelo de referencia, con KL media, acuerdo top-1 y evaluacion de 64 prompts de decision:

| Cuantizacion | Pesos (GB) | Mean KL | Mean top-1 | 64-prompt decision |
|---|---:|---:|---:|---:|
| MLX 3-bit | 0,416 | 0,045838 | 81,67 % | 53/64 (82,8 %) |
| MLX 4-bit | 0,491 | 0,024807 | 87,34 % | 58/64 (90,6 %) |
| MLX 6-bit | 0,642 | 0,015532 | 90,19 % | 59/64 (92,2 %) |
| MLX 8-bit | 0,793 | 0,014588 | 90,58 % | 60/64 (93,8 %) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para la build MLX de 8 bits: 0,793 GB de pesos; en Apple Silicon el requisito practico es de aproximadamente 1-1,5 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max) mediante MLX. No consta soporte para CUDA en esta build; para NVIDIA existen las variantes GGUF y NVFP4 del mismo autor.
- No cabe en consumer GPU CUDA con el formato MLX; en Apple Silicon cabe en cualquier portatil con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), segun la guia de inicio de la model card. Tambien existen builds GGUF (compatible con llama.cpp y Ollama) y NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma familia o tarea en los datos proporcionados. Como referencia interna, las cuantizaciones del mismo modelo permiten comparar:

| Version | Pesos (GB) | Mean KL | Mean top-1 | 64-prompt decision |
|---|---:|---:|---:|---:|
| MLX 3-bit | 0,416 | 0,045838 | 81,67 % | 53/64 (82,8 %) |
| MLX 4-bit | 0,491 | 0,024807 | 87,34 % | 58/64 (90,6 %) |
| MLX 6-bit | 0,642 | 0,015532 | 90,19 % | 59/64 (92,2 %) |
| MLX 8-bit | 0,793 | 0,014588 | 90,58 % | 60/64 (93,8 %) |

Frente a otros modelos de la misma categoria (decision tipada), la informacion disponible no permite ofrecer una comparativa externa.

## Limitaciones y advertencias

- Es un modelo especializado en decisiones tipadas; su uso como generador de texto general puede degradar la calidad frente a modelos conversacionales genericos.
- Las probabilidades calibradas se obtienen con la funcion `decide()` de la card, que calcula la log-probabilidad agregada de cada opcion; no debe asumirse calibracion fuera de ese esquema.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto; las pruebas deben realizarse con los prompts de la card.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La cuantizacion de 8 bits introduce divergencia KL (0,014588) y un 9,42 % de desacuerdo top-1 respecto al modelo de referencia; para aplicaciones criticas debe validarse el threshold de confianza.
- Los pesos estan en formato MLX y requieren hardware Apple Silicon; en Linux o Windows con CUDA debe usarse la build GGUF o NVFP4.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con las obligaciones de atribucion y aviso de cambios de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
