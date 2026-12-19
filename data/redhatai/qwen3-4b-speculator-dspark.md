# RedHatAI/Qwen3-4B-speculator.dspark

## Resumen

RedHatAI/Qwen3-4B-speculator.dspark es un modelo borrador (drafter) para decodificacion especulativa del modelo Qwen/Qwen3-4B, desarrollado por RedHatAI y publicado bajo licencia Apache 2.0. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo Qwen3-4B verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida del modelo verificado.

El speculator emplea el algoritmo DSpark, una extension de DFlash que incorpora una cabeza de Markov (dependencia entre tokens dentro del bloque) y una cabeza de confianza (prediccion de aceptacion por posicion). El borrador consta de un backbone Qwen3 de 5 capas con 1.393.133.569 parametros y propone hasta 8 tokens por paso, con una longitud media aceptada de 3,2 a 5,4 tokens (media global de 4,14) segun el conjunto de evaluacion.

Su relevancia practica es directa para despliegues de Qwen3-4B en vLLM: integrado mediante `--speculative-config` con `method: dspark`, permite reducir la latencia de generacion en tareas de codigo, razonamiento matematico, RAG, tool calling y traduccion, manteniendo intacta la calidad del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (backbone Qwen3 de 5 capas; borrador DSparkDraftModel) |
| Parametros totales | 1.393.133.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de entrenamiento (`seq-length`/`total-seq-len`); el despliegue de ejemplo en vLLM usa `max-model-len 4098` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del modelo base Qwen/Qwen3-4B, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `speculators`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con un backbone Qwen3 de 5 capas que atiende a los estados intermedios del modelo objetivo en las capas 1, 9, 17, 25 y 33 de Qwen3-4B (`--target-layer-ids`). DSpark extiende DFlash con dos componentes adicionales: una cabeza de Markov de rango 256 (`--markov-rank 256`, tipo `vanilla`) que modela la dependencia entre tokens dentro del bloque propuesto, y una cabeza de confianza que predice la probabilidad de aceptacion de cada posicion, entrenada con `--confidence-head-alpha 1.0` y combinada con la cabeza de Markov. El bloque de especulacion es de tamano 7 (`--block-size 7`) y se proponen hasta 8 tokens por paso.

El entrenamiento se realizo con la libreria Speculators (version 0.7.0.dev136) sobre el dataset inference-optimization/Qwen3-8B-Regenerated-Collection, cuyas respuestas fueron regeneradas por Qwen3-8B. La coleccion incluye AutoIF, evol_codealpaca, LMSYS Arena, Magpie, MetaMathQA, Nemotron Chat/Math/STEM, Orca Math, Tulu3, UltraChat, UltraFeedback SFT y UltraInteract. Se uso optimizador AdamW con learning rate 6e-4, weight decay 0.0, scheduler coseno con warmup del 4 %, 10 epocas, longitud total de secuencia 4096, funcion de perdida combinada `{"ce": 0.1, "tv": 0.9}`, decaimiento DFlash con gamma 4.0, hasta 512 anclas y sharding FSDP. El entrenamiento se ejecuto con 7 procesos (`--nproc_per_node 7`) contra un endpoint vLLM del modelo verificador.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen/Qwen3-4B, con hasta 8 tokens propuestos por paso.
- Prediccion de aceptacion por posicion mediante cabeza de confianza, lo que permite ajustar dinamicamente el numero de tokens verificados.
- Modelado de dependencias intra-bloque mediante cabeza de Markov, que mejora la tasa de aceptacion en posiciones avanzadas del bloque.
- Compatibilidad con el endpoint `/chat/completions` de vLLM usando la plantilla de chat de Qwen/Qwen3-4B.
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling ni agentes por si mismo y no tiene capacidades multimodales. Todas esas funciones las aporta el modelo verificado Qwen3-4B.
- El rendimiento de aceptacion varia por dominio: mayor en razonamiento matematico y codigo, menor en resumen y QA.

## Casos de uso

- Aceleracion de inferencia en produccion de Qwen3-4B: desplegar el par Qwen3-4B + speculator en vLLM con `--speculative-config` para reducir la latencia por token en un factor cercano a la longitud media aceptada (4,14 tokens de media), sin reentrenar ni modificar el modelo verificado.
- Servicio de generacion de codigo asistida: en tareas tipo HumanEval la longitud media aceptada es de 4,79 tokens con una tasa de aceptacion del 85,6 % en la primera posicion, lo que lo hace adecuado para autocompletado y generacion de funciones en IDE o pipelines de CI/CD.
- Razonamiento matematico en produccion: en el conjunto math_reasoning se alcanza la mayor longitud media aceptada (5,37 tokens) y un 87,7 % de aceptacion en la primera posicion, util para servicios de resolucion de problemas paso a paso.
- Sistemas RAG con contexto largo: con una longitud media aceptada de 3,82 tokens en el conjunto rag, el speculator reduce el coste de generar respuestas largas condicionadas a documentos recuperados, donde el cuello de botella suele ser la latencia de decodificacion.
- Traduccion automatica de alto volumen: la longitud media aceptada de 4,42 tokens en el conjunto translation lo hace rentable para servicios de traduccion por lotes o en tiempo real donde el throughput importa mas que la latencia individual.
- Asistentes con tool calling: en el conjunto tool_call la longitud media aceptada es de 3,89 tokens, por lo que acelera la generacion de llamadas estructuradas a funciones en agentes que emiten JSON repetitivo.
- Generacion de texto creativo y redaccion: en el conjunto writing la longitud media aceptada es de 4,03 tokens, adecuado para plataformas de redaccion asistida con muchos usuarios concurrentes.
- Evaluacion comparativa de algoritmos de decodificacion especulativa: el modelo sirve como referencia reproducible para medir el impacto de DSpark frente a otros metodos (EAGLE, Medusa, DFlash) sobre un mismo modelo objetivo.

## Benchmarks y rendimiento

La model card publica tasas de aceptacion por posicion (no benchmarks de calidad tipo MMLU o HumanEval, ya que el speculator no genera respuestas propias). Los datos son:

| Dataset | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 | Longitud media |
|---|---|---|---|---|---|---|---|---|---|
| HumanEval | 85,6 % | 71,5 % | 58,9 % | 48,2 % | 39,1 % | 31,4 % | 25,0 % | 19,6 % | 4,79 |
| math_reasoning | 87,7 % | 75,7 % | 65,1 % | 56,3 % | 48,2 % | 40,9 % | 34,6 % | 28,8 % | 5,37 |
| qa | 75,9 % | 56,7 % | 41,7 % | 31,4 % | 23,6 % | 17,6 % | 13,0 % | 9,6 % | 3,70 |
| question | 79,0 % | 60,6 % | 46,6 % | 35,9 % | 27,9 % | 21,7 % | 17,2 % | 13,2 % | 4,02 |
| rag | 78,0 % | 59,8 % | 45,0 % | 33,7 % | 25,0 % | 18,4 % | 13,1 % | 9,5 % | 3,82 |
| summarization | 73,7 % | 51,7 % | 35,2 % | 23,4 % | 15,4 % | 9,7 % | 6,2 % | 4,0 % | 3,19 |
| tool_call | 78,9 % | 60,3 % | 45,8 % | 34,3 % | 25,7 % | 19,0 % | 14,2 % | 10,3 % | 3,89 |
| translation | 83,4 % | 68,2 % | 54,5 % | 42,2 % | 33,4 % | 25,7 % | 19,9 % | 15,0 % | 4,42 |
| writing | 79,0 % | 60,7 % | 46,8 % | 36,1 % | 28,0 % | 21,9 % | 17,2 % | 13,2 % | 4,03 |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la informacion disponible, ya que el speculator no produce respuestas finales evaluables de forma independiente.

## Requisitos de hardware

- VRAM estimada para el speculator: 1.393.133.569 parametros; en precision de 16 bits ocupa aproximadamente 2,8 GB de pesos, mas overhead de activaciones y cache KV del borrador. El repo completo ocupa 6,1 GB en disco.
- El modelo verificado Qwen3-4B requiere su propia VRAM adicional (aproximadamente 8 GB en bf16, no incluido en la cifra anterior).
- GPU recomendadas: el autor valido el modelo en Nvidia H100. Para el speculator en si, cualquier GPU con al menos 4-6 GB libres adicionales sobre el modelo verificado es suficiente; en consumer GPU encaja en RTX 4090, RTX 3090 o incluso RTX 4080 si el modelo verificado se cuantiza.
- Opciones de despliegue: vLLM es el unico backend documentado por el autor (`vllm serve` con `--speculative-config` y `method: dspark`). No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput. El beneficio esperado es proporcional a la longitud media aceptada (3,19-5,37 tokens por paso segun dominio), con hasta 8 tokens propuestos por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RedHatAI/Qwen3-4B-speculator.dspark | Speculator DSpark para Qwen3-4B | 1,39 B (5 capas) | 4096 | Longitud media aceptada 3,19-5,37 tokens | Apache 2.0 | Hugging Face, vLLM |
| RedHatAI/speculators (otros speculators DFlash para Qwen3) | Speculator DFlash | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face |
| EAGLE / EAGLE-3 para Qwen3-4B | Speculator EAGLE | no disponible | no disponible | no disponible | depende del repo | Repos de investigacion |
| Medusa para Qwen3-4B | Speculator Medusa (cabezas) | no disponible | no disponible | no disponible | depende del repo | Repos de investigacion |
| Qwen/Qwen3-4B sin speculator | Modelo objetivo | 4 B | 32 768 (nativo) | Baseline sin aceleracion | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas de DSpark frente a EAGLE o Medusa sobre Qwen3-4B en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe desplegarse sin el modelo verificado Qwen/Qwen3-4B, y no produce respuestas utiles por si solo.
- Solo es compatible con Qwen/Qwen3-4B como modelo objetivo; usarlo con otro modelo invalida las tasas de aceptacion.
- La longitud de contexto de entrenamiento es 4096 tokens; el ejemplo de despliegue usa `max-model-len 4098`. Contextos mas largos no estan validados.
- El rendimiento de aceptacion cae con la posicion dentro del bloque: en summarization la posicion 7 solo alcanza el 4,0 %, por lo que el beneficio real depende del dominio.
- El entrenamiento se realizo sobre respuestas regeneradas por Qwen3-8B, no por Qwen3-4B; puede haber un desajuste distribucional que reduzca la aceptacion en dominios poco representados en el dataset.
- El repo usa `custom_code` y la libreria `speculators`, lo que exige `trust_remote_code` y una version compatible de vLLM con soporte de `method: dspark`.
- No se declaran idiomas soportados; el comportamiento multilingue depende del modelo base Qwen3-4B.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3-4B.
- Riesgo de alucinacion: no aplica al speculator en si, ya que la verificacion la realiza el modelo objetivo; el speculator no altera la distribucion de salida cuando la verificacion es exacta.
- No hay datos publicados de latencia, throughput ni consumo de VRAM en produccion; las estimaciones deben validarse en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3-4B-speculator.dspark
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Libreria Speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/inference-optimization/Qwen3-8B-Regenerated-Collection
