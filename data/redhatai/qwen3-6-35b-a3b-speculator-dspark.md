# RedHatAI/Qwen3.6-35B-A3B-speculator.dspark

## Resumen

RedHatAI/Qwen3.6-35B-A3B-speculator.dspark es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por RedHatAI sobre el modelo base Qwen/Qwen3.6-35B-A3B. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia de inferencia sin alterar la distribucion de salida del modelo verificado.

El borrador emplea la arquitectura DSpark, una extension de DFlash que incorpora una cabeza de Markov (dependencia intra-bloque entre tokens) y una cabeza de confianza (prediccion de aceptacion por posicion). Con 950.254.081 parametros, el modelo es aproximadamente 37 veces menor que el objetivo de 35B, lo que permite mantenerlo residente en memoria junto al modelo verificado con un coste adicional reducido.

Su relevancia practica radica en que la decodificacion especulativa es una de las tecnicas de aceleracion de inferencia mas extendidas en despliegues de produccion con vLLM, y este borrador esta entrenado y validado especificamente para el modelo Qwen3.6-35B-A3B, con tasas de aceptacion publicadas por posicion y por tipo de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (borrador especulativo sobre DFlash, con cabeza de Markov y cabeza de confianza) |
| Parametros totales | 950.254.081 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.000 tokens (longitud de secuencia usada en entrenamiento y en el despliegue de referencia: `--max-model-len 16002`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Libreria | speculators |
| Tamano del repositorio | 8,0 GB |
| Hardware de validacion | Nvidia H100 |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DSpark. DSpark extiende DFlash anadiendo dos componentes: una cabeza de Markov que modela la dependencia entre tokens dentro del mismo bloque propuesto, y una cabeza de confianza que estima la probabilidad de aceptacion de cada posicion del bloque. En la configuracion de entrenamiento documentada se usan bloques de 8 tokens (`--block-size 8`), rango de Markov de 256 (`--markov-rank 256`), cabeza de Markov de tipo vanilla, 5 capas (`--num-layers 5`) y extraccion de caracteristicas de las capas 2, 10, 20, 30 y 37 del modelo objetivo (`--target-layer-ids`).

El entrenamiento se realizo con la libreria Speculators sobre un subconjunto de Magpie-Align/Magpie-Llama-3.1-Pro-300K-Filtered y del split `train_sft` de HuggingFaceH4/ultrachat_200k, con respuestas regeneradas por Qwen3.6-35B-A3B. La funcion de perdida combina entropia cruzada y distancia de variacion total con pesos 0,1 y 0,9 (`{"ce": 0.1, "tv": 0.9}`), con un coeficiente de 1,0 para la cabeza de confianza. Se entrenaron 5 epocas con tasa de aprendizaje 3e-4 y longitud total de secuencia de 16.000 tokens. El computo de entrenamiento fue proporcionado por Lambda.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre Qwen3.6-35B-A3B, con bloques de hasta 8 tokens por paso.
- Prediccion de aceptacion por posicion mediante la cabeza de confianza, lo que permite truncar el bloque propuesto cuando la confianza decae.
- Modelado de dependencias intra-bloque mediante la cabeza de Markov, que mejora la coherencia de las propuestas frente a borradores sin dependencia entre tokens.
- Integracion con vLLM mediante el metodo `dspark` y el campo `speculative-config` en el arranque del servidor.
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling ni razonamiento multi-paso por si mismo, y no tiene capacidades multilingues o multimodales documentadas.
- Reutiliza la plantilla de chat del modelo base Qwen/Qwen3.6-35B-A3B, por lo que el endpoint recomendado es `/chat/completions`.

## Casos de uso

- Aceleracion de servidores vLLM en produccion: se configura como borrador en `speculative-config` junto a Qwen3.6-35B-A3B y se obtiene una reduccion de latencia por token en tareas de chat, con tasas de aceptacion medias de 3,4 a 5,0 tokens por paso segun el tipo de tarea.
- Generacion de codigo asistida: en HumanEval la tasa de aceptacion en la primera posicion es del 82,0% y la longitud media aceptada de 4,58 tokens, lo que hace al borrador especialmente adecuado para asistentes de codigo donde las continuaciones son predecibles.
- Razonamiento matematico: en el conjunto `math_reasoning` se alcanza la mayor longitud media aceptada (5,03 tokens) y un 84,0% de aceptacion en la primera posicion, por lo que es el escenario de mayor ganancia de throughput.
- Reduccion de coste en despliegues con tensor parallelism: al ocupar menos de 1.000 millones de parametros, el borrador cabe en las mismas GPU que el modelo verificado con una fraccion minima de VRAM adicional, lo que permite acelerar inferencia sin ampliar el cluster.
- Servicios de RAG y resumen: con longitudes medias aceptadas de 3,92 y 3,64 tokens respectivamente, el borrador aporta ganancias moderadas pero consistentes en pipelines de recuperacion aumentada y sintesis de documentos.
- Traduccion y generacion de texto largo: las tareas de traduccion (3,46 tokens de media) y escritura (3,76) mantienen tasas de aceptacion en la primera posicion superiores al 70%, utiles en servicios de traduccion automatica y redaccion asistida.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible para medir el impacto de las cabezas de Markov y de confianza frente a borradores DFlash o EAGLE en el mismo modelo objetivo.

## Benchmarks y rendimiento

Tasas de aceptacion por posicion publicadas por el autor (porcentaje de tokens aceptados en cada posicion del bloque de 8):

| Dataset | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 | Longitud media |
|---|---|---|---|---|---|---|---|---|---|
| HumanEval | 82,0% | 66,2% | 54,1% | 44,1% | 36,4% | 29,9% | 24,7% | 20,4% | 4,58 |
| math_reasoning | 84,0% | 70,3% | 59,8% | 51,2% | 43,5% | 37,0% | 31,2% | 26,5% | 5,03 |
| qa | 71,8% | 50,9% | 37,4% | 28,0% | 20,9% | 16,0% | 12,1% | 9,2% | 3,46 |
| question | 73,5% | 53,1% | 39,5% | 30,4% | 24,2% | 19,5% | 15,6% | 12,7% | 3,68 |
| rag | 78,2% | 57,1% | 44,1% | 34,7% | 27,3% | 21,2% | 16,4% | 13,1% | 3,92 |
| summarization | 74,2% | 53,6% | 40,4% | 30,6% | 23,5% | 17,8% | 13,7% | 10,5% | 3,64 |
| tool_call | 71,7% | 50,8% | 36,1% | 26,3% | 19,5% | 14,7% | 11,2% | 8,6% | 3,39 |
| translation | 70,7% | 51,2% | 37,8% | 28,4% | 21,2% | 15,7% | 11,9% | 8,8% | 3,46 |
| writing | 74,4% | 54,3% | 40,8% | 31,6% | 25,2% | 20,3% | 16,5% | 13,4% | 3,76 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, GSM8K, HumanEval) en la informacion disponible; los datos anteriores miden exclusivamente la aceptacion del borrador.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,9 GB en BF16/FP16 para los 950 millones de parametros, mas overhead de activaciones y cache; el repositorio ocupa 8,0 GB en disco.
- El modelo debe convivir con Qwen3.6-35B-A3B, por lo que la VRAM total del despliegue la determina el modelo verificado, no el borrador.
- Hardware de validacion documentado: Nvidia H100.
- Configuracion de despliegue de referencia: `vllm serve Qwen/Qwen3.6-35B-A3B --tensor-parallel-size 2` con `speculative-config` apuntando a este borrador, `num_speculative_tokens: 8` y `method: "dspark"`.
- El script de entrenamiento documentado usa 4 GPU para vLLM (`CUDA_VISIBLE_DEVICES=0,1,2,3`, `--tensor-parallel-size 4`, `--max-model-len 16002`, `--enforce-eager`) y 4 GPU adicionales para el entrenamiento con `torchrun --nproc_per_node 4`.
- No se documentan opciones de despliegue en llama.cpp, Ollama ni TGI: la integracion esta soportada por vLLM a traves de la libreria Speculators.
- Latencia y throughput: no disponibles como cifras absolutas; la ganancia depende de la longitud media aceptada (3,39 a 5,03 tokens por paso segun la tarea).

## Comparativa con modelos similares

| Aspecto | Qwen3.6-35B-A3B-speculator.dspark | Qwen/Qwen3.6-35B-A3B (objetivo) | Borradores DFlash / EAGLE genericos |
|---|---|---|---|
| Rol | Borrador especulativo | Modelo verificado | Borradores especulativos |
| Parametros | 950.254.081 | 35B totales, A3B activos | no disponible |
| Contexto | 16.000 tokens en entrenamiento | no disponible en esta ficha | no disponible |
| Licencia | Apache 2.0 | no disponible en esta ficha | variable |
| Formato | safetensors | safetensors | variable |
| Integracion | vLLM (`method: dspark`) | vLLM | vLLM / otras |
| Rendimiento | Aceptacion media de 3,39 a 5,03 tokens por paso | Calidad de referencia del sistema | no disponible |

No se dispone de datos de otros borradores concretos para Qwen3.6-35B-A3B en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas equivalentes queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe desplegarse como modelo de chat ni usarse para generar respuestas finales; su unica funcion es proponer tokens para el verificador.
- La aceleracion depende del dominio: la longitud media aceptada cae de 5,03 tokens en `math_reasoning` a 3,39 en `tool_call`, de modo que las ganancias son menores en tareas de llamada a herramientas y en `qa`.
- La tasa de aceptacion decae de forma marcada dentro del bloque (por ejemplo, de 82,0% en la posicion 0 a 20,4% en la posicion 7 en HumanEval), por lo que bloques de 8 tokens solo son rentables si el verificador procesa el bloque en paralelo.
- El borrador esta entrenado especificamente para Qwen3.6-35B-A3B; usarlo con otro modelo verificado invalida las tasas de aceptacion publicadas.
- La ventana de contexto documentada es de 16.000 tokens en entrenamiento y `--max-model-len 16002` en el despliegue de referencia; no hay datos sobre comportamiento con secuencias mas largas.
- No se documentan idiomas soportados ni evaluaciones multilingues del borrador.
- La decodificacion especulativa no altera la distribucion de salida del modelo verificado, pero introduce coste de computo adicional cuando la aceptacion es baja.
- La licencia Apache 2.0 del borrador no exime de verificar la licencia y los terminos del modelo base Qwen3.6-35B-A3B antes de un uso comercial.
- Los pesos se publican solo en safetensors con `custom_code`; no hay variantes GGUF ni cuantizadas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-speculator.dspark
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Libreria Speculators: https://github.com/vllm-project/speculators
- Dataset Magpie-Align/Magpie-Llama-3.1-Pro-300K-Filtered: https://huggingface.co/datasets/Magpie-Align/Magpie-Llama-3.1-Pro-300K-Filtered
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Proveedor de computo de entrenamiento: https://lambda.ai/
