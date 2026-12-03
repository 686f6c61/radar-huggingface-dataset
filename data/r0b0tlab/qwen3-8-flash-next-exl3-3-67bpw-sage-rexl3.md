# r0b0tlab/Qwen3.8-Flash-Next-EXL3-3.67bpw-SAGE-REXL3

## Resumen

Qwen3.8-Flash-Next EXL3 3.67 bpw (SAGE-REXL3) es una cuantizacion en formato EXL3 del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por el equipo Qwen y publicado por el usuario r0b0tlab. El modelo base es un transformer MoE (mixture of experts) de aproximadamente 30.790 millones de parametros totales, orientado a generacion de texto y conversacion. Esta version cuantizada reduce el peso a 113,5 GB en 8 shards de safetensors, con un promedio de 3,67 bits por peso en las capas lineales cuantizadas, lo que permite servirlo en un unico NVIDIA DGX Spark (GB10).

La relevancia de esta ficha radica en que es una cuantizacion de muy bajo ancho de bits (3,67 bpw) de un modelo MoE de ~30B, con un KL de 0,0695 frente al modelo BF16 original, lo que indica una divergencia moderada pero medible. El pack incluye una tabla n-gram de 8 bits y un head MTP (multi-token prediction), lo que sugiere un diseno orientado a decodificacion especulativa y a rendimiento en inferencia local.

Es importante senalar que esta es una cuantizacion, no un modelo entrenado: no se ha hecho fine-tuning y los pesos cuantizados aproximan los del modelo fuente. La licencia es qwen-community-1.0, con condiciones especificas para servicios comerciales a gran escala y para uso como Model-as-a-Service.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion completa e hibrida lineal; incluye head MTP |
| Parametros totales | 30.790.150.784 (~30,79B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con prompts de hasta 260K tokens en prefill) |
| Tipos de cuantizacion | EXL3 trellis a 3,67 bpw promedio (4/3 bits en gate y up de expertos enrutados; 5/4 en down; 5-6 en atencion; 6 en heads) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (formato EXL3, libreria rexl3) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con una combinacion de capas de atencion completa (12 capas) y atencion lineal (36 capas), lo que sugiere un diseno hibrido orientado a eficiencia en contextos largos. Incluye expertos enrutados y expertos compartidos, ademas de un head MTP (multi-token prediction) que habilita decodificacion especulativa. La model card del pack no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo fuente y no estan disponibles en la informacion proporcionada.

Esta version concreta es una cuantizacion EXL3 realizada con el cuantizador REXL3. Los pesos lineales del decoder y del head MTP se cuantizaron al formato trellis EXL3 con los anchos indicados en la tabla de especificaciones; la tabla de embeddings n-gram se recodifico a filas de 8 bits; y los shards se reempaquetaron. Los embeddings de tokens, las normas y los tensores de mezcla pequenos se mantienen en bf16 o fp16. No se realizo fine-tuning. El pack incluye 8 shards de pesos mas dos sidecars (la tabla n-gram y el parche de mezcla del head MTP). La huella del pack es `sha256:62ecf4e03140257f7bfde6b691710a12dfdf6d45ffaa01c6a4f490d3304339cc`.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y los tags `conversational`.
- Razonamiento matematico y resolucion de problemas: evaluado en gsm8k con un 98,75% (79/80) en el kit Q200.
- Generacion de codigo: evaluado en humaneval con un 97,5% (39/40).
- Seguimiento de instrucciones: evaluado en ifeval con un 92,5% (37/40).
- Razonamiento complejo: evaluado en hard_reasoning con un 95% (19/20).
- Tool calling y function calling: evaluado en BFCL v4 multi_turn_base hard20 con un 50% (10/20), lo que indica capacidad limitada en escenarios multi-turno con herramientas.
- Decodificacion especulativa mediante head MTP y draft DFlash2, soportada por el runtime REXL3.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la informacion).
- Vision: no incluida; el pack es solo texto y la torre de vision no forma parte de la cuantizacion.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene un 98,75% en gsm8k, por lo que es adecuado para tutoria o verificacion de problemas aritmeticos y algebraicos en entornos educativos o de analisis financiero.
- Generacion de codigo en pipelines de desarrollo: con un 97,5% en humaneval, puede integrarse en asistentes de IDE o en revisiones automatizadas de parches, siempre que se valide la salida con tests.
- Seguimiento de instrucciones en produccion: el 92,5% en ifeval lo hace util para tareas de transformacion de texto, extraccion de datos y formateo de salida con restricciones estrictas.
- Razonamiento multi-paso en analisis de documentos: la ventana de contexto evaluada hasta 260K tokens en prefill permite procesar informes largos, contratos o expedientes completos en una sola pasada.
- Servicio de inferencia local en un unico DGX Spark (GB10): con 113,5 GB y 58,5-58,6 tok/s en decodificacion de un solo stream, es viable para prototipos y despliegues de un solo nodo sin GPU de datacenter.
- Agentes con uso de herramientas en escenarios simples: el 50% en BFCL v4 multi-turno base indica que puede usarse para tool calling de un solo paso o de baja complejidad, pero no para flujos multi-turno criticos sin supervision.
- Evaluacion comparativa de cuantizaciones: el KL de 0,0695 frente al BF16 lo convierte en un punto de referencia util para estudiar el impacto de anchos de 3-6 bits en modelos MoE.

## Benchmarks y rendimiento

| Metrica | Valor | Metodo |
|---|---|---|
| KL frente al modelo BF16 | 0,0695 | 58 filas reservadas de 2.048 tokens; logprobs top-20 de REXL3 contra logits fp32 del modelo fuente |
| Decodificacion, un solo stream | 58,5-58,6 tok/s | Baseline GB10 de REXL3: mediana de 5 muestras greedy de 256 tokens, en 3 ejecuciones |
| Prefill | 1158-1162 tok/s a 131K tokens; 1112-1114 tok/s a 260K | Misma prueba, un prompt frio de cada longitud, 3 ejecuciones |
| Q200 gsm8k | 98,75% (79/80) | Q200 a esfuerzo xhigh, temperatura 0; respuestas leidas manualmente (el extractor del kit lee 93,75%) |
| Q200 humaneval | 97,5% (39/40) | Misma ejecucion, grader del kit |
| Q200 ifeval | 92,5% (37/40) | Misma ejecucion, grader del kit |
| Q200 hard_reasoning | 95% (19/20) | Misma ejecucion, revisor independiente |
| Q200 BFCL v4 multi_turn_base hard20 | 50% (10/20) | Misma ejecucion, grader BFCL |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible; los datos anteriores corresponden a esta cuantizacion servida con REXL3 en un GB10.

## Requisitos de hardware

- VRAM/almacenamiento: el pack ocupa 113,5 GB en disco; en inferencia, REXL3 mapea la tabla n-gram desde host, por lo que se necesita memoria unificada o RAM suficiente ademas de la memoria de GPU.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el entorno validado en la model card. No se documentan otras GPU.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; el tamano del pack (113,5 GB) excede la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: exclusivamente el runtime `qwen3.8-flash-next` de REXL3 (commit `72f62f99` en la evaluacion). Otros runtimes EXL3 no pueden cargar el pack tal como se publica; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 58,5-58,6 tok/s en decodificacion de un solo stream y 1112-1162 tok/s en prefill a 131K-260K tokens, medidos en un GB10 con el draft DFlash2 de 4,00 bpw y 16 slots por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next EXL3 3.67 bpw (este pack) | ~30,79B | no disponible | EXL3 3,67 bpw | qwen-community-1.0 | Hugging Face, runtime REXL3 |
| Qwen/Qwen3.8-Flash-Next (BF16) | no disponible | no disponible | BF16 | qwen-community-1.0 | Hugging Face |
| r0b0tlab/Qwen3.8-Flash-Next-DFlash2-EXL3-4.00bpw | no disponible | no disponible | EXL3 4,00 bpw | no disponible | Hugging Face (draft para decodificacion especulativa) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento cuantitativa mas alla del KL de 0,0695 frente al BF16.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado: los pesos aproximan los del fuente y la divergencia medida (KL 0,0695) puede traducirse en degradacion en tareas no evaluadas.
- El rendimiento en tool calling multi-turno es limitado: 50% en BFCL v4 multi_turn_base hard20, insuficiente para flujos de agentes criticos sin validacion.
- Solo texto: la torre de vision no esta incluida, por lo que no admite entradas de imagen.
- Dependencia de un runtime especifico: solo carga con el runtime `qwen3.8-flash-next` de REXL3; otros runtimes EXL3 no son compatibles, lo que limita la portabilidad.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue fuera del ingles y el chino sin evaluacion adicional.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factualidad; como todo modelo generativo, requiere verificacion en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia qwen-community-1.0: incluye condiciones especificas para servicios comerciales a gran escala y para uso como Model-as-a-Service y AI Work Assistant; es necesario revisar el texto de `LICENSE` antes de un despliegue comercial.
- El pack no ha sido validado en hardware distinto del GB10; el rendimiento en otras GPU es desconocido.
- La fecha de creacion (2026-11-30) y el modelo base (Qwen3.8) no pueden verificarse con fuentes independientes en la informacion proporcionada.

## Enlaces

- Hugging Face del pack: https://huggingface.co/r0b0tlab/Qwen3.8-Flash-Next-EXL3-3.67bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Draft DFlash2 para decodificacion especulativa: https://huggingface.co/r0b0tlab/Qwen3.8-Flash-Next-DFlash2-EXL3-4.00bpw
- Repositorio REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
