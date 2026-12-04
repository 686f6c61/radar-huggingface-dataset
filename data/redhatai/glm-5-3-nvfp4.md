# RedHatAI/GLM-5.3-NVFP4

## Resumen

GLM-5.3-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo zai-org/GLM-5.3, publicado por Red Hat AI (RedHatAI). Se trata de una compresion a 4 bits (formato FP4 E2M1) tanto de pesos como de activaciones, disenada especificamente para inferencia sobre hardware Blackwell (B200). El modelo base es un transformer de tipo MoE con atencion dispersa (arquitectura GlmMoeDsaForCausalLM) de aproximadamente 435.000 millones de parametros totales, orientado a generacion de texto, razonamiento y codigo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala frontier con un consumo de memoria drasticamente reducido frente al checkpoint original en FP8, manteniendo una recuperacion de calidad superior al 95% en la mayoria de benchmarks de razonamiento e instrucciones. El checkpoint esta empaquetado en formato compressed-tensors y se sirve con vLLM, con soporte para decodificacion especulativa mediante un draft model DSpark.

El modelo esta disponible bajo la licencia glm-5.3 (etiquetada como "other"), soporta ingles y chino, y su repo ocupa 1353,1 GB en Hugging Face. Es una opcion practica para despliegues en produccion que necesiten razonamiento matemático y agéntico de alto nivel con hardware de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmMoeDsaForCausalLM (transformer MoE con atencion dispersa) |
| Parametros totales | 435.002.791.154 (~435B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) en pesos y activaciones; capas no-MoE re-cuantizadas a su precision original; escalado de dos niveles |
| Idiomas soportados | en, zh |
| Licencia | glm-5.3 (other) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea una arquitectura MoE con atencion dispersa (DSA), implementada en la clase GlmMoeDsaForCausalLM. El checkpoint NVFP4 no modifica la topologia del modelo: aplica cuantizacion de pesos y activaciones a FP4 (E2M1) con escalado de dos niveles, manteniendo las capas no-MoE en su precision original para preservar calidad. La calibracion se realizo con muestras `perfectblend` y observadores de tipo imatrix expandido, usando LLM Compressor con descompresion/compresion por capas experimental.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es la propia cuantizacion NVFP4 optimizada para Blackwell, junto con el soporte de decodificacion especulativa mediante el draft model DSpark y el parser de razonamiento `glm45`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel (MATH-500, AIME 2025, GSM8K Platinum).
- Razonamiento cientifico y de dominio (GPQA Diamond).
- Generacion y resolucion de codigo en tareas de ingenieria de software (SWE-bench Verified).
- Seguimiento estricto de instrucciones a nivel de prompt (IFEval).
- Modo de razonamiento con parser dedicado (`glm45`), que separa el razonamiento interno de la respuesta final.
- Decodificacion especulativa con draft model DSpark y MTP (multi-token prediction).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de competicion (AIME 2025, MATH-500) con precision superior al 89%, adecuado para tutores automaticos o verificacion de soluciones paso a paso.
- Ingenieria de software automatizada: con un 76,2% en SWE-bench Verified, puede integrarse en pipelines de resolucion de issues y generacion de parches sobre repositorios reales.
- Agentes de codigo en produccion: el soporte de decodificacion especulativa y el parser de razonamiento permiten desplegar agentes multi-paso con latencia controlada en vLLM.
- Evaluacion cientifica automatizada: su rendimiento en GPQA Diamond (90,4%) lo hace util para responder preguntas de nivel experto en dominios cientificos.
- Asistentes conversacionales bilingues en y zh: cobertura nativa de ambos idiomas para atencion al cliente o soporte tecnico en mercados angloparlantes y chinos.
- Generacion de contenido estructurado con instrucciones estrictas: el 85,7% en IFEval sugiere robustez en tareas de formato controlado, como generacion de JSON o plantillas.
- Despliegue de alto rendimiento en clusters Blackwell: la cuantizacion NVFP4 reduce el footprint de memoria, permitiendo servir el modelo con tensor-parallel-size 4 en 4xB200.

## Benchmarks y rendimiento

Evaluacion realizada con lighteval sobre vLLM en 4xB200, temperatura 1.0, parser `glm45` y KV cache FP8 E4M3. La recuperacion es relativa al modelo base ejecutado en el mismo harness.

| Categoria | Benchmark | GLM-5.3-NVFP4 | GLM-5.3 (FP8) | Recuperacion |
|---|---|---|---|---|
| Seguimiento de instrucciones | IFEval (prompt-level strict) | 85,70% | 89,77% | 95,5% |
| Razonamiento | GSM8K Platinum (strict-match) | 96,69% | 97,52% | 99,1% |
| Razonamiento | MATH-500 (pass@1) | 96,27% | 95,07% | 101,3% |
| Razonamiento | AIME 2025 (pass@1) | 89,58% | 92,50% | 96,8% |
| Razonamiento | GPQA Diamond (pass@1) | 90,40% | 92,42% | 97,8% |
| Codigo | SWE-bench Verified | 76,2% | 77,2% | 98,7% |

La model card incluye ademas una grafica de rendimiento (interactividad, throughput agregado y tasa de peticiones completadas) sobre el dataset `math_reasoning` con decodificacion especulativa, aunque no se proporcionan cifras numericas en texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 1353,1 GB, lo que da una referencia del espacio en disco necesario. La inferencia requiere multiples GPUs de alta gama.
- GPU recomendadas: NVIDIA B200 (hardware objetivo de NVFP4), configuracion de referencia 4xB200 con tensor-parallel-size 4.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090, etc.) dado el tamano del modelo (~435B parametros).
- Despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype fp8_e4m3`, `--reasoning-parser glm45` y `--tensor-parallel-size 4`. Soporte de decodificacion especulativa via MTP o DSpark.
- Latencia y throughput: no se proporcionan cifras numericas; la model card remite a una grafica sobre `math_reasoning`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-5.3-NVFP4 | ~435B | NVFP4 (FP4 E2M1) | no disponible | glm-5.3 (other) | Hugging Face |
| zai-org/GLM-5.3 | ~435B | FP8 (baseline) | no disponible | glm-5.3 (other) | Hugging Face |
| RedHatAI/GLM-5.3-speculator.dspark | no disponible | no disponible | no disponible | no disponible | Hugging Face (draft model) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad respecto al baseline FP8: entre 0,9% y 4,5% segun el benchmark; el mayor deterioro se observa en IFEval (95,5% de recuperacion) y AIME 2025 (96,8%).
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion inherente a modelos de gran escala, no cuantificado en la model card.
- La cuantizacion NVFP4 esta optimizada para hardware Blackwell; el rendimiento en otras arquitecturas no esta documentado.
- Licencia "other" (glm-5.3): es necesario revisar los terminos concretos antes de uso comercial.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio.
- El checkpoint depende de la pila de vLLM y compressed-tensors; no se documenta soporte en llama.cpp u otros motores.
- No se dispone de informacion sobre sesgos especificos ni sobre la longitud de contexto maxima.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Draft model DSpark: https://huggingface.co/RedHatAI/GLM-5.3-speculator.dspark
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de observadores imatrix: https://docs.vllm.ai/projects/llm-compressor/en/latest/guides/observers/#imatrix-observer
- lighteval: https://github.com/huggingface/lighteval
