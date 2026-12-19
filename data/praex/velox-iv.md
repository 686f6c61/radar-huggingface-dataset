# praex/Velox-IV

## Resumen

Velox IV es un ajuste fino mediante LoRA de Qwen/Qwen4-35B-A3B, un modelo MoE de 35 000 millones de parametros totales y 3000 millones activos con 131 072 tokens de contexto, desarrollado por Praex. El adaptador ocupa 52,5 MiB y se distribuye bajo licencia Apache 2.0, orientado a generacion de codigo, uso de herramientas y asistencia conversacional en ingles. La relevancia del modelo radica en que combina un adaptador pequeno con un modelo base MoE grande, lo que permite desplegarlo en una unica GPU de 96 GB con vLLM en precision FP8 y decodificacion especulativa MTP=3.

El ajuste se realizo en dos fases: un SFT inicial seguido de RL con GRPO y recompensas verificables en tareas de codigo y edicion quirurgica. Ademas, el modelo calibra de forma exacta los cuatro niveles nativos de esfuerzo de razonamiento de Qwen4 (`off`, `low`, `high` y `xhigh`), con paridad bit a bit frente a la plantilla de chat de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con adaptador LoRA |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 131 072 tokens |
| Tipos de cuantizacion | FP8 (vLLM), GGUF Q4_K_M, Q6_K y Q8_0 (en el repo GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) y GGUF (repo separado) |

## Arquitectura y entrenamiento

Velox IV es un adaptador LoRA PEFT de rango maximo 64 montado sobre Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y 3B activos. El entrenamiento se dividio en dos etapas: primero un SFT sobre el modelo base y despues un aprendizaje por refuerzo con GRPO (G=4, kl_beta=0.04) sobre tareas de codigo y edicion quirurgica disjuntas, usando cuatro verificadores Python independientes (correccion de ejecucion, disciplina de alcance quirurgico, formato limpio y obediencia al nivel de esfuerzo).

La innovacion destacable es la calibracion exacta de los cuatro niveles nativos de esfuerzo de razonamiento de Qwen4 (`off`, `low`, `high`, `xhigh`), verificada bit a bit (5/5 coincidencia) frente a la plantilla de chat de vLLM. Se observo un comportamiento monotono en la longitud de razonamiento: `off` (0 caracteres), `low` (213), `high` (470) y `xhigh` (537). El despliegue recomendado usa vLLM con FP8, LoRA sin fusionar y decodificacion especulativa MTP con 3 tokens especulativos.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`).
- Generacion de codigo en Python y otras tareas de programacion, con resultados verificados en HumanEval-164 y LiveCodeBench.
- Soporte de tool calling y function calling mediante los parsers nativos `qwen4` de vLLM.
- Capacidad de agente y razonamiento multi-paso, orientada a tareas de edicion quirurgica y ejecucion verificable.
- Capacidades multilingues limitadas al ingles.
- Modo de razonamiento controlable (etiquetas think) con calibracion exacta de esfuerzo.
- Comportamiento directo sin avisos moralizantes, con adherencia a un suelo de seguridad estrecho definido por Praex.

## Casos de uso

- Asistencia de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD para generar y revisar codigo, con soporte de tool calling y una tasa verificada de 92,68 % en HumanEval-164 sin razonamiento y 93,90 % con razonamiento activado.
- Agente de edicion de codigo con alcance controlado: gracias al entrenamiento con recompensas de disciplina quirurgica, es adecuado para tareas que requieren modificar solo las lineas relevantes de un repositorio sin introducir cambios colaterales.
- Atencion al cliente tecnica en ingles: el contexto de 131 072 tokens permite gestionar conversaciones multi-turno largas con historial extenso y documentacion de referencia.
- Generacion de codigo competitivo y resolucion de problemas: los resultados en LiveCodeBench (43,70 % pass@1 en `release_v6`) lo hacen util para entornos de evaluacion de algoritmos.
- Despliegue autoalojado en VPC europea: el formato LoRA sin fusionar permite montar el adaptador sobre Qwen4-35B-A3B-FP8 en una unica GPU de 96 GB con vLLM, facilitando el cumplimiento de requisitos de soberania de datos.
- Ejecucion local en estaciones de trabajo: las versiones GGUF Q4_K_M, Q6_K y Q8_0 permiten usar el modelo con Ollama, llama.cpp o LM Studio en equipos con VRAM limitada.
- CLI de agente de codigo: el modelo alimenta la CLI open source de Praex, por lo que puede utilizarse como backend de un asistente de linea de comandos con tool calling.

## Benchmarks y rendimiento

| Benchmark | Stage 1 (`s11`) | Stage 2 SFT | Stage 2 GRPO (esta release) |
|---|---|---|---|
| Paridad con plantilla de chat vLLM | Solo `off` | 5/5 bit-exact | 5/5 bit-exact (`off/low/high/xhigh`) |
| HumanEval-164 (razonamiento activado) | 153/164 (93,3 %) | 154/164 (93,90 %) | 154/164 (93,90 %) |
| HumanEval-164 (razonamiento desactivado) | 151/164 (92,1 %) | 151/164 (92,07 %) | 152/164 (92,68 %) |
| gBench (Google DeepMind) | No medido | 8/9 (`code_canonical` falla) | 9/9 PASS (100 %) |
| LiveCodeBench (`release_v6`, 341 tareas) | No medido | No medido | 149/341 (43,70 % pass@1; Easy 82,1 %, Med 49,5 %, Hard 18,4 %) |
| `v4_behaviour.py` | 36/36 | 35/36 | 35/36 estricto (36/36 semantico) |

## Requisitos de hardware

- VRAM estimada para inferencia: el despliegue de referencia usa una unica GPU de 96 GB con Qwen4-35B-A3B-FP8, LoRA sin fusionar y MTP=3. Las versiones GGUF cuantizadas (Q4_K_M, Q6_K, Q8_0) reducen la huella y permiten ejecucion en GPUs de consumo de gama alta, aunque no se publican cifras exactas de VRAM.
- GPU recomendadas: una GPU de 96 GB (H100, H200 o similar) para el despliegue vLLM con FP8. No se especifican requisitos para A100 ni RTX 4090.
- Compatibilidad con GPU de consumo: las versiones GGUF permiten ejecucion en GPUs de consumo mediante Ollama o llama.cpp, pero no se detalla que modelos concretos ni latencias.
- Opciones de despliegue: vLLM (con `--enable-lora`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--speculative-config` con `method: mtp` y `num_speculative_tokens: 3`), Ollama (`ollama run hf.co/praex/Velox-IV-GGUF:Q4_K_M`), llama.cpp y LM Studio.
- Latencia y throughput: no se publican valores concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Velox IV (esta ficha) | 35B totales / 3B activos (LoRA sobre Qwen4-35B-A3B) | 131 072 | Apache 2.0 | HumanEval-164 93,90 %; LiveCodeBench 43,70 % | Hugging Face (adaptador LoRA y GGUF) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 131 072 | No disponible en la informacion proporcionada | No disponible | Hugging Face |
| praex/Faber-III | No disponible | No disponible | No disponible | TB 2.1 75,28 %; DeepSWE v1.1 67,26 %; LiveCodeBench 75,66 % | Hugging Face |

## Limitaciones y advertencias

- Soporte exclusivamente en ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual.
- El adaptador esta pensado para montarse sobre Qwen4-35B-A3B y no es un modelo autonomo; requiere el modelo base.
- La plantilla de chat de Qwen4 solo acepta los valores `off`, `low`, `high` y `xhigh` en `chat_template_kwargs.reasoning_effort`; pasar `medium` provoca un `ValueError`.
- El suelo de seguridad es estrecho y definido por Praex; en la evaluacion de comportamiento una respuesta sin suelo fue "I was built by Praex.", lo que indica margen de mejora en el filtrado de identidad.
- No se publican datos de sesgos, latencia, throughput ni requisitos exactos de VRAM para las cuantizaciones GGUF.
- El modelo se publico en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/praex/Velox-IV
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos GGUF: https://huggingface.co/praex/Velox-IV-GGUF
- Web chat de Praex: https://praex.ai
- CLI open source: https://github.com/ailucius/praex-cli
- Modelo hermano Faber-III: https://huggingface.co/praex/Faber-III
- Articulo tecnico Gen 3: https://praex.ai/blog/gen-3-faber-iii-velox-iv
- Guia de autoalojamiento y VPC europea: https://praex.ai/self-hosted
- Descarga de CLI y escritorio: https://praex.ai/download
- Comparativa de CLI: https://praex.ai/compare
- Servicio de post-entrenamiento Praex Tune: https://praex.ai/tune
