# Sultang116/Qwen3-1.7B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-1.7B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado de Qwen/Qwen3-1.7B, publicado por el usuario Sultang116. Se trata de una derivacion experimental, no de un modelo nuevo: aplica cuantizacion post-entrenamiento (PTQ) de solo pesos con redondeo al vecino mas cercano (RTN) a 4 bits, dejando las activaciones en bfloat16 (esquema W4A16). El resultado es un artefacto de investigacion pensado para medir como la cuantizacion afecta al comportamiento de modelos usados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento), comparado con el modelo base en bfloat16.

El modelo hereda toda la arquitectura y capacidades del Qwen3-1.7B original, un transformer denso de 1.720.574.976 parametros con licencia Apache-2.0. La relevancia de esta ficha no esta en el modelo en si, sino en el ecosistema de cuantizacion: demuestra un flujo reproducible con llm-compressor y compressed-tensors, con verificacion de integridad mediante hashes, y una medicion honesta del coste en calidad (un aumento de perplejidad del +36,51 % en WikiText-2). Es util para quien evalue el compromiso entre ahorro de memoria y degradacion de calidad en modelos pequenos.

El checkpoint esta empaquetado en formato compressed-tensors `pack-quantized`, se carga con vLLM 0.25.0 usando el kernel Marlin y ocupa 1,4 GB en el repositorio. No incluye datos de benchmarks de tareas, solo perplejidad, y no declara idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado cuantizado de Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16: pesos int4 (grupo de 128, simetrico, observer memoryless_minmax), activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; libreria vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de la familia Qwen3. Sobre ese modelo no se ha realizado ningun entrenamiento adicional: el checkpoint es el resultado de una cuantizacion post-entrenamiento de solo pesos. El metodo es RTN (round-to-nearest), sin calibracion, con pesos enteros de 4 bits agrupados en bloques de 128 elementos, simetricos y con observer `memoryless_minmax`. Las activaciones permanecen en bfloat16, y la capa `lm_head` se excluye de la cuantizacion y se mantiene en bfloat16 para preservar la calidad de la proyeccion final.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la receta exacta esta en `recipe.yaml`. El autor documenta la integridad del artefacto con un fingerprint de checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`. No se especifican datos de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF/DPO) porque no se ha reentrenado el modelo; toda esa informacion corresponderia al modelo base Qwen/Qwen3-1.7B, no disponible en la informacion proporcionada. La unica metrica de calidad publicada es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens): 22,792 frente a 16,696 del base en bfloat16, un incremento del +36,51 %.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matematicas basicas propias de un modelo de 1,7 B de parametros (sin evaluacion especifica publicada para este checkpoint).
- Generacion de codigo, sujeta a la degradacion introducida por la cuantizacion a 4 bits.
- Carga y generacion verificadas con vLLM 0.25.0 y kernel Marlin.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la informacion disponible.
- Capacidades multilingues: no disponibles de forma explicita (dependen del modelo base).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en este checkpoint.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: usar este checkpoint como brazo W4A16/RTN en un experimento controlado que compare RTN, GPTQ y AWQ a 8 y 4 bits frente al base en bfloat16, midiendo el efecto sobre tareas de simulacion social.
- Simulacion social y prediccion de encuestas: el proposito declarado del autor es medir como la cuantizacion altera la prediccion de respuestas a encuestas y de efectos de tratamiento; el checkpoint sirve como condicion experimental en ese pipeline.
- Validacion de pipelines de cuantizacion: sirve para comprobar que una receta de llm-compressor + compressed-tensors se carga correctamente en vLLM con el kernel Marlin antes de aplicarla a modelos mayores.
- Pruebas de integridad de artefactos: el fingerprint `ckpt_sha` y `SHA256SUMS` permiten verificar reproducibilidad y cadena de custodia en entornos de investigacion.
- Despliegue de bajo coste en prototipos: con 1,4 GB de pesos, permite levantar un servidor vLLM en hardware modesto para pruebas de integracion de API, sin pretension de calidad de produccion.
- Docencia y experimentacion con cuantizacion: util como ejemplo didactico de como se mide la degradacion de perplejidad y de como se estructura una model card con trazabilidad de revision del modelo base.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (W4A16 RTN) | 22,792 | +36,51 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Solo se reporta perplejidad de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para los pesos cuantizados, mas overhead de activaciones, cache KV y runtime de vLLM; en la practica, unos 3-5 GB para contextos moderados (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el kernel Marlin de vLLM esta optimizado para GPUs Ampere y posteriores (A100, H100, RTX 3090, RTX 4090).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares.
- Opciones de despliegue: vLLM 0.25.0 (verificado por el autor, con `vllm serve`); otros motores no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 1,72 B | no disponible | W4A16 RTN int4 | 22,792 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (bf16) | 1,72 B | no disponible | ninguna (bf16) | 16,696 | Apache-2.0 | Hugging Face |
| Otras variantes PTQ de Qwen3-1.7B (GPTQ/AWQ) | 1,72 B | no disponible | W8/W4 GPTQ o AWQ | no disponible | Apache-2.0 (segun derivado) | no verificadas en la informacion disponible |

La comparativa se limita al modelo base y a variantes PTQ mencionadas por el autor (GPTQ, AWQ a 8 y 4 bits), cuyos resultados concretos no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad medible: +36,51 % de perplejidad en WikiText-2 frente al base en bfloat16, un coste alto para un modelo de 1,7 B; no es adecuado para tareas sensibles a la fidelidad del texto.
- Checkpoint de investigacion: el autor lo declara explicitamente como artefacto para estudiar cuantizacion en simulacion social, no afinado ni evaluado para otros usos.
- Sin evaluacion de sesgos ni de alucinacion: no hay datos publicados; los sesgos del modelo base se heredan y la cuantizacion puede amplificarlos.
- Idiomas y contexto no documentados: no se puede garantizar cobertura multilingue ni una ventana de contexto concreta sin consultar el modelo base.
- Sin soporte verificado fuera de vLLM 0.25.0: otros motores (llama.cpp, Ollama, TGI) no estan probados; el formato `pack-quantized` de compressed-tensors puede no ser portable directamente.
- Licencia Apache-2.0 permite uso comercial, pero la calidad degradada y la falta de evaluaciones desaconsejan su uso en produccion sin validacion propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Repositorio de llm-compressor: no disponible en la informacion proporcionada
- Repositorio de compressed-tensors: no disponible en la informacion proporcionada
- Documentacion de vLLM: no disponible en la informacion proporcionada
