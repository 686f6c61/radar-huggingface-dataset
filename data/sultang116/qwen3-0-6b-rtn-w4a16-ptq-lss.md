# Sultang116/Qwen3-0.6B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-0.6B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado derivado de Qwen/Qwen3-0.6B, el modelo denso de 0,6 mil millones de parametros de la familia Qwen3 de Alibaba. Lo publica el usuario Sultang116 como artefacto de investigacion para estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de modelos usados en simulacion social. La cuantizacion aplicada es RTN (round-to-nearest, sin calibracion) en modo weight-only W4A16: pesos en enteros de 4 bits con grupo de 128 y simetria, activaciones en bfloat16.

El interes del checkpoint no esta en su calidad absoluta, sino en su papel como material de un estudio controlado: se compara contra el modelo base en bfloat16 y frente a otras recetas de cuantizacion (GPTQ, AWQ) a 8 y 4 bits, midiendo el impacto en tareas de prediccion de respuestas de encuesta y efectos de tratamiento. La perplexity en WikiText-2 sube un 39,71 % respecto al base, un dato que el propio autor documenta de forma transparente.

Se distribuye con licencia Apache-2.0 heredada del modelo base, en formato compressed-tensors `pack-quantized` y verificado para cargar en vLLM 0.25.0 con el kernel Marlin. Es, por tanto, un artefacto para reproducibilidad e investigacion, no un modelo pensado para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado cuantizado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-0.6B) |
| Tipos de cuantizacion | W4A16: pesos int4, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion weight-only de Qwen3-0.6B. No se reentrena ni se hace fine-tuning: se parte de la revision `c1899de289a04d12100db370d81485cdf75e47ca` del modelo base y se aplica RTN, que redondea cada peso al entero de 4 bits mas cercano dentro de cada grupo de 128, sin calibracion ni datos de ajuste. La simetria del rango y el observer `memoryless_minmax` implican que el rango de cuantizacion se fija por minimo y maximo observados, sin correccion posterior. Las activaciones permanecen en bfloat16 y la capa `lm_head` se excluye de la cuantizacion para preservar la fidelidad de la distribucion de salida.

Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la receta exacta esta en `recipe.yaml` del repositorio, con metadatos de construccion en `agent30_build.json`. El checkpoint incluye un fingerprint `ckpt_sha` y hashes SHA-256 por fichero en `SHA256SUMS`, lo que facilita la verificacion de integridad en estudios reproducibles.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,6 B de parametros.
- Generacion de codigo y matematicas simples, con calidad degradada respecto al base por la cuantizacion agresiva a 4 bits.
- Soporte de tool calling y function calling heredado del formato de chat de Qwen3 (no validado especificamente en este checkpoint).
- Capacidades multilingues heredadas del base (no documentadas en la informacion disponible).
- Modo thinking del base Qwen3 (etiquetas think), no evaluado en este checkpoint cuantizado.
- Inferencia compatible con vLLM 0.25.0 y kernel Marlin.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: usar el checkpoint como una de las condiciones experimentales (RTN W4A16) frente a GPTQ, AWQ y bfloat16 en tareas de simulacion social, midiendo desviaciones en respuestas de encuesta y efectos de tratamiento.
- Reproducibilidad de resultados: el `ckpt_sha` y los hashes por fichero permiten verificar que el artefacto cargado coincide exactamente con el usado en el paper o el estudio asociado.
- Analisis de degradacion por perplexity: comparar la PPL de 29,269 frente a 20,950 del base en WikiText-2 para cuantificar el coste de RTN sin calibracion en modelos pequenos.
- Pruebas de integracion con vLLM: validar pipelines de despliegue con `vllm serve` y el kernel Marlin usando un checkpoint compressed-tensors real de 4 bits.
- Docencia e investigacion en cuantizacion: ejemplo didactico de receta RTN W4A16 con grupo 128 y capa `lm_head` excluida, con todos los metadatos publicados.
- Experimentos de simulacion social a bajo coste: ejecutar barridos de agentes LLM en hardware modesto gracias al reducido tamano del checkpoint (0,5 GB de repositorio).

## Benchmarks y rendimiento

Unica metrica publicada en la model card: perplexity de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, criterio de los papers de GPTQ y AWQ).

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Este modelo (RTN W4A16) | 29,269 | +39,71 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB para los pesos cuantizados a 4 bits, mas overhead de activaciones en bfloat16 y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, L4, A10, A100 y H100; el kernel Marlin esta verificado en vLLM 0.25.0.
- Cabe en GPU consumer: si, incluida cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: vLLM (`vllm serve Sultang116/Qwen3-0.6B-RTN-W4A16-PTQ-LSS`), con soporte de compressed-tensors; otros runners (llama.cpp, Ollama, TGI) no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano reducido sugiere latencias bajas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 596 M | int4 W4A16, grupo 128 | no disponible | 29,269 | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (bf16) | 596 M | ninguna | no disponible | 20,950 | Apache-2.0 | Hugging Face |
| Otras recetas del mismo estudio (GPTQ, AWQ a 8 y 4 bits) | 596 M | GPTQ / AWQ | no disponible | no disponible | Apache-2.0 | referenciadas en el estudio, no enlazadas |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible de calidad: la perplexity sube un 39,71 % respecto al base en bfloat16, un coste alto atribuible a RTN sin calibracion a 4 bits.
- Checkpoint de investigacion: el autor lo declara explicitamente como artefacto para medir el efecto de la cuantizacion en simulacion social, no ajustado ni evaluado para otros usos.
- Sin evaluacion de sesgos ni de alucinacion: no hay datos publicados sobre sesgos, toxicidad o tasa de alucinacion de este checkpoint.
- Idiomas no documentados: no se especifica que idiomas conserva tras la cuantizacion; se asume herencia del base, sin verificacion.
- Contexto no documentado: la longitud de contexto efectiva no se indica en la model card; conviene consultar la del base Qwen3-0.6B.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y este derivado no incluyen garantias; verificar la licencia del base en su repositorio.
- No apto para produccion general: por su tamano y su degradacion, no es recomendable como modelo principal en aplicaciones de usuario final.
- Compatibilidad limitada verificada: solo se ha comprobado la carga en vLLM 0.25.0; otros motores pueden no interpretar correctamente el formato compressed-tensors `pack-quantized`.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Repositorio de llm-compressor: no disponible en la informacion proporcionada
- Repositorio de compressed-tensors: no disponible en la informacion proporcionada
- Documentacion de vLLM: no disponible en la informacion proporcionada
