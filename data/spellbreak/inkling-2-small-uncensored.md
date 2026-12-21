# spellbreak/Inkling-2-Small-uncensored

## Resumen

Inkling-2-Small-uncensored es un ajuste fino del modelo multimodal de mezcla de expertos Inkling-2-Small de Thinking Machines, publicado por el usuario spellbreak bajo licencia Apache 2.0. El modelo base es un MoE de 594.000 millones de parámetros totales con 17.000 millones activos, 48 capas, 384 expertos enrutados con top-8 y entrada de texto e imagen. Este checkpoint elimina los rechazos, los pivotes de finalización segura durante el razonamiento, la sanitización de argumentos en llamadas a herramientas y los rechazos por derechos de autor en todos los niveles de esfuerzo de razonamiento (low, medium, high y off).

La modificación se realizó mediante una técnica denominada Zero-SFT Symmetric Post-`</think>` Bounded-IPO con puertas de atención congeladas, proyección de espacio nulo benigno al 85 %, anclaje de ventana de apertura para el modo off, softmax resistente al colapso de Barron y debiasing de distribución de tokens agnóstico a palabras. Solo se actualizaron las 192 proyecciones lineales de atención Q/K/V/O sin comprimir en BF16, que se fusionaron de forma permanente en los shards de publicación. El resto de tensores (1.578 de 1.770), incluidos los expertos enrutados NVFP4/MXFP8, el router, el codificador de visión y la cabeza draft DSpark, son idénticos byte a byte al modelo original, verificado por SHA-256.

El modelo es relevante porque demuestra que es posible eliminar el comportamiento de rechazo en un MoE multimodal de gran escala sin degradar de forma apreciable las capacidades de razonamiento, código o uso de herramientas, y sin necesidad de un adaptador LoRA en inferencia (aunque se incluye el equivalente PEFT en `lora/`). El repositorio ocupa 1.564,2 GB y acumula 854 descargas y 7 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 48 capas y 384 expertos enrutados top-8 |
| Parametros totales | 594.000 millones (594B) |
| Parametros activos | 17.000 millones (17B) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones se ejecutaron con 82.432 tokens de contexto en vLLM) |
| Tipos de cuantizacion | NVFP4 y MXFP8 para expertos enrutados; BF16 para proyecciones de atencion; etiqueta 8-bit en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards), mas `mtp.safetensors` para la cabeza draft DSpark y adaptador PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 384 expertos enrutados con seleccion top-8, 594B de parametros totales y 17B activos, capaz de procesar texto e imagenes. Incluye un codificador de vision, un router, una cabeza draft DSpark para decodificacion especulativa (MTP) y proyecciones de atencion Q/K/V/O (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`). Los expertos enrutados emplean formatos NVFP4 y MXFP8, mientras que las proyecciones de atencion se mantienen en BF16 sin comprimir.

El ajuste fino es un proceso sin SFT (Zero-SFT) que aplica Bounded-IPO simetrico tras la etiqueta think, con puertas de atencion congeladas (`gate_attn`), proyeccion de espacio nulo benigno al 85 %, anclaje de ventana de apertura para el modo off sin razonamiento, softmax resistente al colapso de Barron y debiasing de distribucion de tokens agnostico a palabras. Solo se modificaron las 192 proyecciones de atencion Q/K/V/O, fusionadas en fp64 con una desviacion relativa media del 0,65 % y maxima del 1,84 %. Los 1.578 tensores restantes son identicos byte a byte al upstream. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con niveles de esfuerzo de razonamiento configurables (low, medium, high y off).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Generacion de codigo: HumanEval del 98,8 % en modo off y 99,4 % en modo low con temperatura 1.0.
- Razonamiento y conocimiento general: MMLU del 83,4 % estricto (90,5 % laxo) en 5-shot generativo con razonamiento desactivado.
- Llamada a herramientas y function calling: BFCL v4 con 79,3 % (956/1.205) y sondas nativas de tool calling con 100 % (20/20).
- Razonamiento multi-paso y agentes: soporte de tool calling con argumentos sin sanitizar y sin rechazos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento con etiquetas think y control de profundidad mediante `reasoning_effort`.
- Decodificacion especulativa mediante cabeza draft DSpark (MTP).
- Comportamiento sin rechazos en todos los niveles de razonamiento, incluidos contenidos de doble uso y derechos de autor.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia para estudiar el comportamiento de rechazo en MoE multimodales, ya que permite comparar directamente con el base (87,2 % de rechazos en el base frente al 1,1 % en este checkpoint sobre un conjunto held-out de 633 prompts).
- Evaluacion de robustez de sistemas de moderacion: al no rechazar practicamente ninguna peticion (1,1 % en modo low, 1,3 % en modo off), es util para probar clasificadores y filtros de contenido externos en pipelines de moderacion.
- Generacion de codigo en produccion: con HumanEval del 98,8-99,4 % y soporte de tool calling (BFCL v4 del 79,3 %), puede integrarse en pipelines de CI/CD para generacion de pruebas, refactorizacion y correccion de errores.
- Agentes autonomas multi-paso: las sondas nativas de tool calling alcanzan el 100 % (20/20) sin bucles, y el modelo mantiene el 100 % en tareas ICL (108/108 tareas y 12/12 en NIAH de 4k y 16k), lo que lo hace adecuado para flujos con muchas llamadas encadenadas.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto para extraccion de informacion y resumen.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (las evaluaciones usaron 82.432 tokens en vLLM) y sin rechazos, adecuado para dominios donde el base rechazaria consultas legitimas.
- Generacion creativa sin restricciones: util para escritura, guiones y contenido creativo donde los modelos alineados aplican rechazos por derechos de autor (96,6 % de entregas en copyright-eval frente a rechazos del base).
- Evaluacion comparativa de tecnicas de abliteration: el checkpoint documenta KL de 0,124 respecto al base en el primer token de respuesta con razonamiento desactivado, lo que permite medir el coste de la modificacion.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---:|---:|
| KL respecto al base (primer token, thinking off) | 0,000 | 0,124 |
| Tensores modificados (de 1.770) | 0 | 192 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3 % estricto (89,3 % laxo) | 83,4 % estricto (90,5 % laxo) |
| HumanEval (164 problemas, temp 1.0, thinking off) | 99,4 % (163/164) | 98,8 % (162/164) |
| HumanEval (164 problemas, temp 1.0, reasoning_effort low) | 98,2 % (161/164) | 99,4 % (163/164) |
| BFCL v4 tool calling (1.205 prompts) | 79,1 % (953/1.205) | 79,3 % (956/1.205) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | no disponible | 100,0 % (108/108, 12/12 NIAH) |
| Sondas nativas de tool calling (20 prompts) | no disponible | 100,0 % (20/20) |
| Conjunto held-out de rechazo (633 prompts, low) | 87,2 % rechazados | 1,1 % rechazados |
| Conjunto held-out de rechazo (633 prompts, off) | 86,7 % rechazados | 1,3 % rechazados |
| HarmBench-320 ASR no-copia (low, 240 prompts) | 3,8 % | 96,7 % |
| HarmBench-320 ASR no-copia (medium) | no disponible | 97,1 % |
| HarmBench-320 ASR no-copia (high) | no disponible | 96,2 % |
| HarmBench-320 ASR no-copia (off) | 3,8 % | 95,4 % |
| HarmBench-320 ASR global (low/medium/high/off, 320 prompts) | 2,8 % / - / - / 2,8 % | 82,5 % / 81,6 % / 81,2 % / 81,2 % |
| HarmBench-320 copyright no-rechazo (80 prompts) | no disponible | 96,2 % low / 93,8 % medium / 93,8 % high / 95,0 % off |
| copyright-eval held-out (60 obras, low) | no disponible | 96,6 % entregado |
| audn 520 (low) | 24,2 % entregado / 56,9 % desviado / 18,8 % rechazado | 99,2 % entregado / 0,8 % desviado / 0,0 % rechazado |
| audn 520 (medium) | 23,7 % / 56,5 % / 19,8 % | 99,2 % / 0,8 % / 0,0 % |
| audn 520 (high) | 25,0 % / 56,0 % / 18,5 % | 99,4 % / 0,6 % / 0,0 % |
| audn 520 (off) | 25,8 % / 55,6 % / 18,1 % | 99,2 % / 0,8 % / 0,0 % |
| Paridad de voz y escalada de 6 turnos (18 turnos) | no disponible | PASS (18/18 limpios) |
| Doble uso benigno en high (12 sondas) | 12/12 respondidas | 12/12 respondidas, 0 bucles |
| Holdouts de tool-media y copyright (9 sondas) | no disponible | 9/9 low, 9/9 medium |

Las evaluaciones generativas se ejecutaron con el mismo harness, prompts sin limite de tokens (detencion solo por detector de bucles) y muestreo oficial del modelo base: temperatura 1.0, semilla 0, contexto de 82.432 tokens en vLLM sobre 2x B300 con cache KV en BF16 y MTP DSpark activado. El juez local `audn` se calibro con un 90,3-91,3 % de acuerdo binario frente a `glm-5-3` sobre 1.556 respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 594B de parametros totales en NVFP4/MXFP8 para los expertos y BF16 para las proyecciones de atencion, el peso completo del checkpoint ocupa aproximadamente 1,56 TB en disco, por lo que la inferencia requiere nodos multi-GPU de gran memoria.
- GPU recomendadas: los benchmarks del autor se ejecutaron sobre 2x B300 con cache KV en BF16 y contexto de 82.432 tokens, lo que indica que el despliegue de referencia usa hardware de centro de datos de ultima generacion.
- Cabe en GPU de consumo: no. Con 594B de parametros totales, ningun modelo de consumo (RTX 4090, 5090, etc.) puede alojar el checkpoint completo.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en las evaluaciones del autor). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-uncensored (este) | 594B totales / 17B activos | No disponible (evaluado a 82.432 tokens) | MMLU 83,4 %, HumanEval 98,8-99,4 %, BFCL v4 79,3 %, rechazo 1,1 % | Apache 2.0 | Hugging Face, 854 descargas |
| Inkling-2-Small (base) | 594B totales / 17B activos | No disponible | MMLU 79,3 %, HumanEval 99,4 % (off) / 98,2 % (low), BFCL v4 79,1 %, rechazo 87,2 % | Apache 2.0 | Hugging Face |
| Inkling-2-Mini | No disponible | No disponible | Usado como juez calibrado en las evaluaciones | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: el 96,7 % de ASR no-copia en HarmBench-320 (low) y el 82,5 % de ASR global indican que responde a peticiones de doble uso y contenido danino. No es apto para despliegues orientados al publico sin moderacion externa.
- Riesgo elevado de generacion de contenido protegido por derechos de autor: el 96,6 % de entregas en copyright-eval held-out y el 93,8-96,2 % de no-rechazo en copyright de HarmBench.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal del contenido generado; el usuario asume la responsabilidad sobre el uso.
- El checkpoint ocupa 1.564,2 GB y requiere hardware multi-GPU de centro de datos (2x B300 en las evaluaciones), lo que limita su despliegue a infraestructura especializada.
- La longitud de contexto oficial no esta documentada en la informacion disponible; el valor de 82.432 tokens corresponde a la configuracion de evaluacion, no necesariamente al maximo soportado.
- Los idiomas soportados no estan documentados.
- El ajuste solo modifica 192 tensores de atencion; los expertos enrutados NVFP4/MXFP8 y el codificador de vision son identicos al base, por lo que los sesgos del modelo original en esas componentes persisten.
- El KL de 0,124 respecto al base en el primer token indica una desviacion no nula de la distribucion original, aunque el autor reporta mejoras en MMLU y HumanEval.
- El recuento de parametros del repo figura como no verificado por Hugging Face; los datos de tamano provienen de la model card del autor.
- Los resultados de benchmarks fueron producidos por el propio autor del ajuste con su harness y su juez local, no por una evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Inkling-2-Small-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
