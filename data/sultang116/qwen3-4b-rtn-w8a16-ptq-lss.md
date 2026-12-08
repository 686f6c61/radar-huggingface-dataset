# Sultang116/Qwen3-4B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-4B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-4B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) del tipo weight-only, con pesos en enteros de 8 bits y activaciones en bfloat16 (W8A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion). El modelo no introduce ninguna innovacion arquitectonica: hereda integramente la arquitectura, el tokenizador y el comportamiento del Qwen3-4B original.

El objetivo declarado es puramente de investigacion: servir como artefacto de medicion en un estudio sobre como la cuantizacion post-entrenamiento afecta al comportamiento de modelos LLM empleados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento). No esta ajustado ni evaluado para otros usos, y el autor lo etiqueta explicitamente como checkpoint de investigacion.

Su relevancia practica es limitada pero concreta: demuestra que una cuantizacion RTN W8A16 con grupo de 128 y simetrica mantiene la perplejidad practicamente intacta respecto al modelo base en bfloat16 (+0,48% en WikiText-2), y ofrece un formato compatible con vLLM y el kernel Marlin, lo que permite desplegar los 4.022 millones de parametros del modelo en un espacio de aproximadamente 4,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16: pesos int8, activaciones bfloat16, grupo de 128, simetrica, observer memoryless_minmax, sin calibracion (RTN) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors, compressed-tensors pack-quantized |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B en la revision 1cfa9a7208912126459214e8b04321603b3df60c. No se ha realizado ningun entrenamiento adicional ni ajuste fino: el proceso consiste en aplicar RTN (round-to-nearest) sobre los pesos del modelo base, sin calibracion ni datos de calibracion, con cuantizacion por grupos de tamano 128, esquema simetrico y observer memoryless_minmax. Las activaciones permanecen en bfloat16, de ahi la denominacion W8A16 (weight-only). La capa lm_head queda excluida de la cuantizacion y se conserva en bfloat16.

Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, con un fichero recipe.yaml que documenta la receta exacta y un agent30_build.json con los metadatos de construccion. El autor verifica la carga e inferencia con vLLM 0.25.0 usando el kernel Marlin. El checkpoint incluye un fingerprint (ckpt_sha) y hashes SHA-256 por fichero en SHA256SUMS, lo que permite verificar la integridad de los pesos descargados.

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen3-4B base.
- Razonamiento y matematicas: capacidades propias del modelo original, sin evaluacion especifica en esta ficha.
- Generacion de codigo: no evaluada en este checkpoint.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible para este checkpoint cuantizado.
- Vision o audio: no disponibles.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir el efecto de PTQ (RTN, GPTQ, AWQ a 8 y 4 bits) sobre tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, comparando contra el modelo base en bfloat16. Se usaria como una de las condiciones experimentales del estudio.
- Reproducibilidad de experimentos de cuantizacion: gracias al fingerprint ckpt_sha y a SHA256SUMS, sirve para replicar exactamente los resultados de un pipeline de evaluacion sobre pesos cuantizados.
- Pruebas de integracion con vLLM: util como checkpoint de referencia para validar el soporte de compressed-tensors y del kernel Marlin en despliegues vLLM 0.25.0.
- Despliegue ligero en entornos con VRAM limitada: con aproximadamente 4,5 GB de pesos, permite servir un modelo de 4.000 millones de parametros en GPU de gama media para tareas de generacion de texto de baja exigencia.
- Benchmarking de perplejidad: sirve como punto de comparacion (13,712 en WikiText-2 raw) frente a otras variantes cuantizadas del mismo modelo base a 8 y 4 bits.
- Docencia y formacion: ejemplo didactico de receta RTN W8A16 con compressed-tensors, con recipe.yaml y metadatos de construccion completos.

## Benchmarks y rendimiento

Unicos datos publicados en la informacion disponible: perplejidad de tokens sobre WikiText-2 raw test, ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ.

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Qwen3-4B-RTN-W8A16-PTQ-LSS | 13,712 | +0,48% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB solo para pesos en int8; sumando activaciones en bfloat16, cache KV y overhead del runtime, se recomienda un minimo de 8 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 4080 o RTX 3090 para uso en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor). No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-RTN-W8A16-PTQ-LSS | 4.022 M | no disponible | safetensors int8 (W8A16) | Apache-2.0 | PPL 13,712 en WikiText-2 |
| Qwen/Qwen3-4B (bf16) | 4.022 M | no disponible | safetensors bf16 | Apache-2.0 | PPL 13,645; modelo base de referencia |
| Otras variantes cuantizadas de Qwen3-4B (GPTQ, AWQ, 4 bits) | 4.022 M | no disponible | safetensors | Apache-2.0 | No evaluadas en la informacion disponible |

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe emplearse en produccion sin evaluacion propia.
- Sesgos: no evaluados en la informacion disponible; hereda los sesgos del Qwen3-4B base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion W8A16 puede alterar marginalmente la distribucion de salida, aunque el incremento de perplejidad es de solo +0,48%.
- Limitaciones de contexto e idioma: no documentadas en la informacion disponible para este checkpoint.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen3-4B conviene revisar la licencia del modelo base y conservar los avisos de atribucion.
- Sin evaluacion de tool calling ni de agentes: no hay garantias documentadas de que estas capacidades del modelo base se preserven tras la cuantizacion.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa del checkpoint.
- Compatibilidad limitada: solo se ha verificado con vLLM 0.25.0 y kernel Marlin; otros runtimes pueden no soportar el formato compressed-tensors pack-quantized.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del estudio (anonimo): https://anonymous.4open.science/r/ptq-lss-6112
