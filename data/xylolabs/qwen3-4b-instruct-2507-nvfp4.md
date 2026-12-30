# Xylolabs/Qwen3-4B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 es una cuantizacion de pesos en formato NVFP4 del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs. Se trata de un checkpoint de 4.000 millones de parametros del linaje Qwen3 Instruct (generacion de texto conversacional) convertido a FP4 E2M1 con escalas de grupo de 16 elementos y metodologia OBS/GPTQ aplicada sobre las 36 capas del decodificador, mientras que embeddings, normalizaciones y `lm_head` permanecen en BF16.

El checkpoint ocupa 2,82 GB en disco y esta pensado para servirse en vLLM con el backend `modelopt_fp4`, lo que permite ejecutar el modelo con una ventana de 32.768 tokens en GPUs de 12 GB o superiores. La relevancia practica reside en que reduce el peso del checkpoint aproximadamente a la mitad respecto a BF16 manteniendo una divergencia KL media de 0,04018 y una coincidencia top-1 del 92,52% frente al modelo original.

La ficha se centra en la version cuantizada; las capacidades funcionales heredadas corresponden al modelo base Qwen3-4B-Instruct-2507, cuya model card enlaza el autor como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas de decodificador |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507; recuento de parametros no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (FP4 E2M1, grupo de 16, via ModelOpt/OBS-GPTQ); embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible (la ficha no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), repo de 2,8 GB / 2,82 GB de pesos |
| Libreria | transformers (tag), con soporte de text-generation-inference y endpoints compatibles |
| Version de vLLM recomendada | 0.35.0 con `--quantization modelopt_fp4` |
| Revision del checkpoint base | `cdbee75f17c01a7cc42f958dc650907174af0554` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only de Qwen con 36 capas de decodificador. Sobre ese checkpoint, Xylolabs aplica una cuantizacion post-entrenamiento en NVFP4: pesos en FP4 E2M1 con escalas por grupo de 16 elementos, tecnicas OBS (Optimal Brain Scaling)/GPTQ para asignar los pesos cuantizados y escalado de pesos calibrado con las mismas escalas que aplica vLLM. Las activaciones se mantienen en 16 bits (W4A16), de modo que el esquema no requiere cuantizar activaciones para operar en vLLM.

Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible. Tampoco se documenta la calibracion usada para la cuantizacion en terminos de tamano o corpus de calibracion, salvo que la evaluacion de error se realiza sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas reservadas, todas de 512 tokens.

La model card indica un cambio importante el 2026-12-22: se reemplazo `model.safetensors` para que las capas que vLLM fusiona compartan una unica escala y para eliminar las escalas de activacion de los ficheros (el modelo es weights-only). Cualquier descarga anterior a esa fecha debe renovarse.

## Capacidades

- Generacion de texto conversacional de un solo turno y multirrol, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones en modo instruct (la variante 2507 del modelo base).
- Generacion de codigo y tareas de programacion dentro de los 32.768 tokens de contexto.
- Capacidad multilingue: no confirmada en la ficha de esta cuantizacion; depende del modelo base.
- Integracion en servidores con API compatible con OpenAI a traves de vLLM y text-generation-inference.
- Cuantizacion NVFP4 W4A16 para despliegue con bajo consumo de memoria de pesos.
- No se documentan en esta ficha capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Servicio conversacional self-hosted en una GPU de 12 GB: el checkpoint de 2,8 GB de pesos mas 4,8 GB de cache para 32K deja margen para los buffers de vLLM, lo que permite atender chat con contexto largo en una unica tarjeta.
- Inferencia en estaciones de trabajo NVIDIA DGX Spark: el autor publica mediciones especificas en ese hardware (perplejidad 16,1 en WikiText-2 y 13,3 en held-out), por lo que es una opcion para prototipado local con aceleracion FP4.
- Despliegue en produccion como endpoint de generacion de texto mediante `vllm serve` con `--quantization modelopt_fp4` y `--max-model-len 32768`, para integrarlo en aplicaciones que esperan API compatible con OpenAI.
- RAG sobre documentos de hasta 32K tokens: la ventana permitida por vLLM es adecuada para insertar varios fragmentos recuperados y generar respuestas con citas.
- Generacion de codigo asistida en entornos con recursos limitados: al tratarse de un modelo instruct de 4B con contexto largo, puede servir como asistente local en bucles de edicion de codigo.
- Evaluacion comparativa de cuantizaciones: el repo incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para comparar la familia de cuantizaciones NVFP4 frente a BF16 en H200 y DGX Spark.
- Despliegue desde agentes de codigo: la model card ofrece un prompt de arranque rapido para que un agente lo ejecute en vLLM, lo que facilita pruebas automatizadas.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad frente al modelo BF16, no benchmarks de capacidades como MMLU o HumanEval, que no se reportan.

| Metrica (frente a BF16) | Valor |
|---|---|
| Tamaño de cuantizacion | 2,82 GB |
| WikiText-2 KL | 0,02818 |
| Chat KL | 0,06379 |
| Held-out KL | 0,02857 |
| Mean KL | 0,04018 |
| Coincidencia top-1 | 92,52% |

| Servido en vLLM | Rounded | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 16,1 | 13,3 |
| BF16, NVIDIA H200 | - | 15,6 | 13,1 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 16,1 | 13,3 |
| BF16, NVIDIA DGX Spark | - | 15,6 | 13,1 |

El autor advierte que el fichero redondea solo los pesos; si se usan ademas activaciones de 4 bits, la perplejidad en DGX Spark sube a 16,9 y 13,8, en lugar de 16,1 y 13,3. Las mediciones de KL se hacen sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens, con las escalas de peso que aplica vLLM.

## Requisitos de hardware

- VRAM para pesos: 2,8 GB de checkpoint en disco (2,82 GB de pesos efectivos).
- VRAM para cache KV: aproximadamente 4,8 GB para una ventana de 32.768 tokens.
- VRAM total recomendada: el autor aconseja planificar una GPU de 12 GB teniendo en cuenta los buffers adicionales de vLLM.
- GPUs validadas por el autor: NVIDIA H200 (vLLM 0.35.0) y NVIDIA DGX Spark.
- GPUs consumer: el modelo cabe en tarjetas de 12 GB o superiores en teoria, pero la ruta de ejecucion documentada es NVFP4 via vLLM `modelopt_fp4`, por lo que se requiere hardware NVIDIA con soporte FP4; no se documenta compatibilidad con backends alternativos como llama.cpp u Ollama.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4`; la ficha tambien etiqueta text-generation-inference y endpoints compatibles, pero no se aporta comando de despliegue para TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 | 4B (base) | NVFP4 W4A16 safetensors | 32K (recomendado en despliegue) | apache-2.0 | Hugging Face, 765 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base, BF16) | 4B | BF16 safetensors | hasta 262.144 tokens segun configuracion de Qwen3 (no verificado en esta ficha) | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo checkpoint (GGUF, AWQ, GPTQ, NVFP4 de terceros) | 4B | varios | depende del backend | apache-2.0 | no disponible en la informacion recogida |

En la informacion disponible no se identifican otros modelos comparables de la misma categoria mas alla del propio modelo base y de cuantizaciones equivalentes del mismo checkpoint. Frente a BF16, la version NVFP4 reduce el tamano de pesos a 2,82 GB con un coste medio de KL de 0,04 y de perplejidad de 0,5 puntos en WikiText-2.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado: las capacidades dependen del modelo base Qwen3-4B-Instruct-2507 y no se han vuelto a evaluar con benchmarks de tareas en esta ficha.
- Riesgo de alucinacion inherente a un modelo de 4B, agravado por la perdida de precision de la cuantizacion (top-1 del 92,52% frente a BF16).
- La perplejidad en WikiText-2 empeora de 15,6 (BF16) a 16,1 (NVFP4), y hasta 16,9 si se cuantizan tambien activaciones a 4 bits.
- Los ficheros no incluyen escalas de activacion: el modelo solo puede servirse con configuraciones que reconstruyan las escalas, como vLLM con `modelopt_fp4`. Otros backends pueden fallar o dar resultados inferiores.
- El checkpoint se reemplazo el 2026-12-22; las descargas anteriores pueden contener escalas por capa distintas y perder precision.
- No se declaran idiomas soportados en la ficha; la cobertura multilingue debe consultarse en la model card del modelo base.
- No hay evidencias publicadas de soporte de tool calling, agentes o vision en esta cuantizacion.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar el aviso (NOTICE) del repositorio y la licencia del checkpoint upstream.
- El numero de descargas es bajo (765) y no hay likes, por lo que la validacion de la comunidad es limitada.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM; los datos de memoria provienen de la model card.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-4B-Instruct-2507-NVFP4](https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Guia de ejecucion en el Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-nvfp4/)
- [vllm-project/vllm](https://github.com/vllm-project/vllm)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv)
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
