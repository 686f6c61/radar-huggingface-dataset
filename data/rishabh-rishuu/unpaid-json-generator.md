# rishabh-rishuu/Unpaid-JSON-Generator

## Resumen

Unpaid JSON Generator es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B de Alibaba, publicado por el usuario rishabh-rishuu en Hugging Face. Su proposito es muy concreto: convertir datos no estructurados (CSV desordenados, volcados de errores de servidor, notas libres) en objetos JSON validos y conformes a RFC, sin ningun tipo de texto conversacional alrededor. El modelo ha sido deliberadamente "lobotomizado" para eliminar la cortesia y el dialogo, de modo que el primer token generado sea siempre `{` o `[`.

Tecnicamente es un transformer decoder-only denso de aproximadamente 1.540 millones de parametros, derivado de la familia Qwen2.5, con una receta de SFT completo en BF16 sobre 15.000 pares esquema-JSON verificados con AST. Su ventana de contexto operativa es reducida (entre 1.024 y 2.048 tokens), lo que refleja su enfoque en tareas de serializacion cortas y no en conversaciones largas.

Su relevancia practica esta en el nicho de la generacion de salidas estructuradas: elimina la necesidad de post-procesado para limpiar bloques de codigo Markdown o prefacios del tipo "Aqui tienes el JSON", y respeta los tipos de dato (numeros frente a cadenas frente a booleanos). Es un modelo pequeno, con licencia Apache 2.0, disponible tambien en GGUF para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 - 2.048 tokens (segun model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (~980 MB); pesos safetensors en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only denso con atencion causal estandar. El ajuste fino se realizo mediante SFT completo en BF16 sobre 15.000 pares de esquema y JSON verificados con AST (arbol de sintaxis abstracta), lo que garantiza que las salidas de entrenamiento eran JSON sintacticamente validos. Se aplico un enmascaramiento agresivo con `-100` en la entropia cruzada sobre todas las etiquetas conversacionales, de modo que la funcion de perdida solo penaliza los tokens del JSON y no los del prompt ni los de control de ChatML.

El resultado es un modelo que conserva la tokenizacion y el formato de chat ChatML de Qwen2.5, pero cuya distribucion de salida esta fuertemente sesgada hacia la serializacion JSON. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa. La model card no detalla la composicion exacta del dataset mas alla de los 15.000 pares y su verificacion AST.

## Capacidades

- Generacion de JSON valido y conforme a RFC a partir de datos no estructurados.
- Garantia practica de que el primer token es `{` o `[`, sin prefacios conversacionales.
- Ausencia de bloques de codigo Markdown en la salida, lo que elimina el post-procesado.
- Respeto de tipos de dato: distingue numeros (`42`), cadenas (`"42"`) y booleanos (`true`).
- Serializacion de CSV, volcados de errores y notas libres a objetos JSON con claves definidas.
- Soporte del formato de chat ChatML con roles system, user y assistant.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Normalizacion de CSV a JSON en pipelines de datos: el modelo recibe cabeceras y filas de un CSV y devuelve objetos JSON con los tipos correctos, lo que permite insertar directamente en una base de datos o en un bus de eventos sin limpieza intermedia.
- Parseo de volcados de errores de servidor: dado un log desordenado, el modelo extrae campos como codigo de error, marca temporal y mensaje en un JSON estructurado util para sistemas de monitorizacion.
- Extraccion de entidades de notas libres: convierte texto no estructurado en objetos JSON con claves predefinidas, adecuado para enriquecer registros en CRM o sistemas de ticketing.
- Generacion de payloads para APIs: al garantizar JSON valido desde el primer token, el modelo puede alimentar directamente llamadas HTTP en backends sin capa de validacion adicional.
- Preprocesado para pipelines de LLM: actua como etapa de estructuracion previa que transforma entradas caoticas en JSON limpio antes de pasarlas a un modelo mayor.
- Inferencia en el borde o en CPU: con su cuantizacion Q4_K_M de ~980 MB y velocidades de 14-55 tok/s en CPU, es viable en dispositivos sin GPU para tareas de serializacion en tiempo real.
- Generacion de fixtures de prueba: produce objetos JSON de ejemplo a partir de esquemas, util para tests automatizados.

## Benchmarks y rendimiento

La model card reporta un unico benchmark medido con TPN Workbench (lm-eval, temperatura 0) sobre el commit `0b91045`:

| Benchmark | Puntuacion | ± stderr | Ajuste |
|---|---:|---:|---|
| ARC-Challenge | 41,0 | 1,4 | – |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de validez JSON. El dato de ARC-Challenge debe interpretarse con cautela: es un modelo especializado en serializacion y no en razonamiento de sentido comun, por lo que su puntuacion refleja en gran medida el modelo base subyacente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 4-5 GB en total).
- VRAM estimada en Q4_K_M: alrededor de 1 GB para pesos, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para Q4_K_M basta con 2 GB.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors; compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados segun la model card: ~14-55 tok/s en CPU y 120+ tok/s en hardware moderno con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unpaid JSON Generator | ~1,54B | 1.024-2.048 | JSON estricto | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-Coder-1.5B (base) | ~1,54B | 32.768 (segun modelo base) | Codigo y texto general | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 (segun modelo base) | Chat e instrucciones | Apache 2.0 | Hugging Face |

La ventaja del modelo frente a su base es la garantia de salida JSON limpia sin post-procesado; la contrapartida es la perdida de capacidades conversacionales y de contexto largo. Frente a Qwen2.5-1.5B-Instruct, el modelo especializado no sirve para dialogo general pero elimina la necesidad de tecnicas de constrained decoding o de limpieza de Markdown. No se dispone en la informacion proporcionada de comparativas de rendimiento medidas entre estos modelos.

## Limitaciones y advertencias

- Modelo especializado: no es adecuado para conversacion, razonamiento general ni tareas fuera de la serializacion JSON.
- Ventana de contexto muy reducida (1.024-2.048 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: puede inventar claves o valores si el esquema de entrada es ambiguo o incompleto.
- No se documentan evaluaciones especificas de validez JSON ni de robustez ante entradas malformadas.
- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen2.5-Coder hereda los sesgos del corpus de entrenamiento original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El tono de la model card es informal y no sustituye a una evaluacion tecnica rigurosa; conviene validar la salida en produccion con un validador de esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishabh-rishuu/Unpaid-JSON-Generator
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- TPN Workbench (evaluacion): https://bench.trueperformancenetwork.com
- Modelos con tag tpn-workbench: https://huggingface.co/models?other=tpn-workbench
