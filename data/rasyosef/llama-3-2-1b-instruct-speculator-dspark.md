# rasyosef/Llama-3.2-1B-Instruct-speculator.dspark

## Resumen
El modelo `rasyosef/Llama-3.2-1B-Instruct-speculator.dspark` es un draft model (borrador) para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo desarrolla el usuario rasyosef y se entrena con el framework `speculators` del proyecto vLLM. Su funcion es proponer bloques de 8 tokens que el verificador `unsloth/Llama-3.2-1B-Instruct` valida en una sola pasada forward, lo que produce una aceleracion sin perdida: la salida es identica a ejecutar solo el verificador.

El modelo tiene 301.776.001 parametros reales (unos 0,3B) en bfloat16, con arquitectura basada en 3 capas de tipo Qwen3, atencion con sliding window de 2048 tokens y un vocabulario de borrador reducido a 32.000 entradas. La longitud media de aceptacion es de 3,15 tokens por paso de verificacion, con un maximo de 4,57 en HumanEval. Es relevante porque permite reducir la latencia de inferencia en produccion sin alterar la distribucion de salida del modelo objetivo, algo critico cuando se necesita determinismo y fidelidad.

El modelo se entreno sobre 100.000 muestras de Open PerfectBlend regeneradas por el propio verificador y esta pensado para su uso con vLLM o llama.cpp. No sirve como modelo independiente y su licencia es la Llama 3.2 Community License, heredada del verificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft basado en 3 capas tipo Qwen3, sliding-window attention de 2048 tokens |
| Parametros totales | 301.776.001 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion del drafter: 2048 tokens) |
| Tipos de cuantizacion | bfloat16 en pesos originales; existe variante GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El drafter es un transformer ligero de 3 capas con hidden size 2048, intermediate size 8192, 32 cabezas de atencion sobre 8 cabezas KV y sliding-window attention con ventana de 2048 tokens. Incorpora una cabeza de confianza con Markov de rango 256 y utiliza estados ocultos auxiliares de las capas 2, 8 y 14 del verificador. El block size es 8, con un vocabulario de borrador reducido a 32.000 tokens para aligerar la cabeza de salida.

El entrenamiento se realizo durante 3 epocas con learning rate 3e-4, optimizador AdamW y schedule coseno con 4% de warmup, sobre 100.000 prompts de Open PerfectBlend regenerados por el verificador y divididos 96/4 en train y validacion. La funcion de perdida combina `ce: 0.1` y `tv: 0.9`. Los prompts se prepararon a 1024 tokens, con longitud de secuencia de entrenamiento de 8192 y hasta 1024 anclas por muestra. Los estados ocultos del verificador se extraian bajo demanda desde un servidor vLLM en ejecucion y se eliminaban tras su uso, sin almacenamiento previo en disco. Se uso speculators 0.8.0.dev207, vLLM 0.28.0, transformers 5.15.1 y torch 2.13.0.

## Capacidades
- Generacion de tokens candidatos para decodificacion especulativa, con bloques de 8 tokens por paso.
- Verificacion sin perdida: la salida greedy coincide exactamente con la del verificador `Llama-3.2-1B-Instruct`.
- Mayor tasa de aceptacion en codigo, matematicas y tool calls, donde el verificador es mas predecible.
- Integracion con vLLM mediante servidor compatible con la API de OpenAI.
- Integracion con llama.cpp mediante `--spec-type draft-dspark` y metadatos sidecar para el block size.
- Reporte de metricas por respuesta (`draft_n` / `draft_n_accepted`) en llama.cpp.
- No soporta tool calling, agentes, vision, audio ni modo thinking por si mismo; esas capacidades dependen del verificador.

## Casos de uso
- Aceleracion de inferencia en produccion con vLLM: desplegar el drafter junto al verificador para reducir la latencia de generacion en endpoints OpenAI-compatible, manteniendo la salida identica al modelo base.
- Generacion de codigo asistida: en tareas tipo HumanEval la aceptacion media alcanza 4,57 tokens por paso, por lo que pipelines de autocompletado o generacion de parches se benefician especialmente.
- Razonamiento matematico: con 4,436 de aceptacion en math_reasoning, es adecuado para servicios que resuelven problemas paso a paso y necesitan baja latencia.
- Herramientas y function calling: con 3,462 de aceptacion en tool_call, mejora la velocidad en agentes que emiten llamadas estructuradas y argumentos JSON.
- Despliegue en llama.cpp sobre hardware de consumo: la variante GGUF Q8_0 permite usar decodificacion especulativa en equipos con GPU consumer, con block size leido de los metadatos.
- Servicios de atencion al cliente con contexto corto: aunque la aceptacion cae en subconjuntos de prosa, sigue aportando cierta aceleracion en qa y summarization si el trafico lo justifica.
- Evaluacion y benchmarking de pipelines de decodificacion especulativa: sirve como referencia para medir acceptance length sobre los subconjuntos de `RedHatAI/speculator_benchmarks`.

## Benchmarks y rendimiento

| Subconjunto | Acceptance length | pos_0 | pos_1 | pos_2 | pos_3 | pos_4 | pos_5 | pos_6 | pos_7 |
|---|---|---|---|---|---|---|---|---|---|
| HumanEval | 4,573 | 83,7% | 68,5% | 56,2% | 46,0% | 36,8% | 28,3% | 21,7% | 16,1% |
| math_reasoning | 4,436 | 83,6% | 68,2% | 55,0% | 43,8% | 34,5% | 25,8% | 19,2% | 13,4% |
| tool_call | 3,462 | 73,3% | 55,5% | 41,3% | 30,1% | 20,2% | 13,3% | 8,1% | 4,3% |
| question | 2,646 | 63,0% | 38,9% | 24,3% | 15,8% | 9,7% | 6,4% | 4,0% | 2,5% |
| writing | 2,636 | 61,7% | 38,8% | 24,4% | 15,8% | 9,9% | 6,2% | 4,1% | 2,6% |
| rag | 2,523 | 64,9% | 39,4% | 23,9% | 13,3% | 6,4% | 2,8% | 1,1% | 0,5% |
| qa | 2,258 | 55,4% | 32,1% | 18,2% | 9,6% | 5,2% | 2,8% | 1,6% | 0,9% |
| summarization | 2,182 | 58,5% | 31,0% | 16,3% | 7,6% | 3,2% | 1,1% | 0,4% | 0,1% |
| translation | 2,021 | 54,6% | 28,6% | 12,6% | 4,3% | 1,3% | 0,5% | 0,2% | 0,0% |

Media ponderada sobre 89.102 pasos de verificacion: 3,148. El suelo es 1,0 y el techo 9,0 con block size 8.

## Requisitos de hardware
- VRAM estimada para el drafter: aproximadamente 0,6 GB en bfloat16 (301,8M parametros), mas la memoria del verificador Llama-3.2-1B-Instruct, que ronda 2,5 GB en bf16 y menos de 1,5 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para ejecutar drafter y verificador juntos; A100, H100, L40S o RTX 4090 son adecuadas para produccion.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) usando el verificador cuantizado en GGUF.
- Opciones de despliegue: vLLM (servidor OpenAI-compatible, carga el verificador automaticamente desde la config), llama.cpp con `llama-server` y `--spec-type draft-dspark`, y variante GGUF Q8_0 publicada por el autor.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo; el beneficio depende del mix de trafico. La aceleracion maxima se concentra en codigo y matematicas, donde la aceptacion media supera 4,4 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rasyosef/Llama-3.2-1B-Instruct-speculator.dspark | 301,8M | no disponible (ventana 2048) | Draft model DSpark para Llama-3.2-1B-Instruct | Llama 3.2 Community | Hugging Face, vLLM, llama.cpp |
| EAGLE / EAGLE-3 draft heads | no disponible | no disponible | Decodificacion especulativa con cabezas de borrador | variable segun implementacion | Repos de investigacion y pesos comunitarios |
| Medusa heads | no disponible | no disponible | Multiples cabezas de decodificacion especulativa | variable | Repos de investigacion |
| Modelos draft genericos de 0,3B-0,5B | 300M-500M | no disponible | Borradores para verificadores mayores | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre este drafter y otras tecnicas de decodificacion especulativa en la informacion proporcionada.

## Limitaciones y advertencias
- Solo funciona con `Llama-3.2-1B-Instruct` como verificador; no es utilizable como modelo independiente.
- La aceptacion cae bruscamente a partir de las primeras posiciones en trafico de prosa (summarization, qa, translation); en translation la aceptacion desde pos_4 es inferior al 2%, por lo que un block size de 8 resulta poco aprovechable en esos casos.
- La aceleracion real depende del mix de trafico del despliegue; no hay garantia de mejora en todos los escenarios.
- Al ser verificacion sin perdida, los sesgos y comportamientos del verificador se mantienen intactos; el drafter no los corrige.
- Licencia Llama 3.2 Community: restricciones de uso comercial y de redistribucion heredadas del verificador; revisar los terminos antes de desplegar en produccion.
- El codigo de entrenamiento `speculators` es Apache-2.0, pero los pesos del modelo no.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion: heredado del verificador, no introducido por el drafter.
- El repo tiene 103 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces
- Hugging Face: https://huggingface.co/rasyosef/Llama-3.2-1B-Instruct-speculator.dspark
- Modelo base/verificador: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Codigo de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Framework speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Benchmarks de especuladores: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
- Variante GGUF: https://huggingface.co/rasyosef/Llama-3.2-1B-Instruct-DSpark-GGUF
