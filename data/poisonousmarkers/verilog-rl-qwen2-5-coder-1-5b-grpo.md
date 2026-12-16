# PoisonousMarkers/verilog-rl-qwen2.5-coder-1.5b-grpo

## Resumen

`verilog-rl-qwen2.5-coder-1.5b-grpo` es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct orientado a la generacion de codigo Verilog/SystemVerilog sintetizable. Lo desarrolla el usuario PoisonousMarkers y aplica un pipeline en dos fases: primero un supervised fine-tuning (SFT) sobre datos de descripciones de modulos, y despues un entrenamiento con GRPO (Group Relative Policy Optimization) en el que la recompensa es binaria: si el modulo generado supera una simulacion con Icarus Verilog frente a un testbench.

El modelo tiene 1.543.714.304 parametros (1,5B) y hereda la arquitectura Qwen2 de su base, con una ventana de contexto de 32.768 tokens segun la documentacion de la familia Qwen2.5. El interes practico esta en que demuestra que es posible mejorar de forma medible la generacion de RTL con refuerzo verificado por simulador usando una unica GPU de consumo (RTX 4060 de 8 GB), lo que abre la puerta a especializaciones de bajo coste en nichos de hardware.

En VerilogEval v2 (152 problemas reservados) pasa de un 10,3% de pass@1 en la base a un 24,1% tras SFT + GRPO, con una mejora adicional del 20,9% al 24,1% atribuible al refuerzo. El repositorio contiene los pesos fusionados del checkpoint "rl-500", seleccionado sobre validacion y no sobre el benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-Coder-1.5B-Instruct; no indicada explicitamente en la model card) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atencion causal, RoPE y las mejoras estandar de la familia Qwen2 (RMSNorm, SwiGLU, GQA). Sobre esa base se aplica primero un SFT con prompts de especificaciones estilo VerilogEval que piden un modulo llamado `TopModule`, usando un system prompt de ingeniero de hardware digital y la instruccion de responder con un unico bloque de codigo Verilog.

La segunda fase es GRPO, una variante de policy optimization sin critic que estima ventajas relativas dentro de un grupo de muestras por prompt. La recompensa es una senal binaria obtenida al compilar y simular el modulo generado con Icarus Verilog contra un testbench: 1 si pasa, 0 si no. El entrenamiento se ejecuto en una unica RTX 4060 de 8 GB. El autor indica que el checkpoint publicado ("rl-500") se eligio sobre un conjunto de validacion de 64 problemas, nunca sobre VerilogEval, y que los resultados reportados son medias de tres semillas de entrenamiento (el repositorio contiene la primera).

Una observacion tecnica relevante del autor: el refuerzo aumenta la frecuencia de respuestas correctas en problemas ya alcanzables por el modelo, pero no resuelve clases nuevas de problemas; las maquinas de estados siguen siendo debiles y entrenar con disenos mas pequenos no aporto ganancia.

## Capacidades

- Generacion de codigo Verilog y SystemVerilog-2012 sintetizable a partir de especificaciones de interfaz en texto.
- Produccion de modulos con nombre y puertos concretos (`TopModule`), respetando anchos de bit declarados en la especificacion.
- Razonamiento de diseno digital basico: conteo de bits, logica combinacional, disenos pequenos de tipo VerilogEval.
- Formato conversacional (chat template de Qwen2) con system prompt de ingeniero de hardware.
- Capacidades heredadas de Qwen2.5-Coder-1.5B-Instruct: generacion de codigo en lenguajes de software, explicaciones y dialogo tecnico en ingles.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, vision ni audio.
- No dispone de modo de razonamiento explicito (etiquetas think) ni de decodificacion especulativa propia.

## Casos de uso

- Generacion automatizada de RTL en pipelines de diseno: el modelo recibe una especificacion de interfaz de puertos y devuelve un modulo SystemVerilog que se puede pasar directamente a Icarus Verilog o Verilator en CI para validacion, reduciendo el tiempo de arranque de bloques pequenos.
- Asistente de codificacion en editores para ingenieros de FPGA/ASIC: integrado via transformers o TGI, sugiere implementaciones de modulos combinacionales y secuenciales simples a partir de descripciones en lenguaje natural.
- Generacion de variantes de diseno para exploracion: dado un modulo de referencia, el modelo puede producir alternativas que luego se sintetizan y comparan en area y latencia.
- Prototipado educativo de hardware: util para generar ejemplos de modulos Verilog comentados y funcionales en cursos de diseno digital, con la advertencia de que la salida debe simularse siempre.
- Base para investigacion en RL verificable: el pipeline SFT + GRPO con recompensa de simulador es replicable en una GPU de consumo y sirve como plantilla para especializar modelos en otros lenguajes con verificador (Chisel, SystemC, VHDL).
- Preprocesado de especificaciones tecnicas: convertir descripciones de interfaz en esqueletos de modulo con puertos y anchos correctos antes de la implementacion manual.
- Generacion de testbenches auxiliares: aunque el prompt de entrenamiento pide no incluirlos, el modelo puede redactar testbenches basicos para validar los modulos que produce.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (pass@1, media de tres semillas de entrenamiento; intervalos de confianza bootstrap del 95% entre corchetes; el repositorio contiene la primera semilla):

| Benchmark | Base | SFT | SFT + GRPO |
|---|---:|---:|---:|
| VerilogEval v2 (152 problemas reservados) | 10,3% [7,0; 14,0] | 20,9% [16,0; 26,1] | 24,1% [18,7; 29,7] |
| Validacion (64 problemas) | 14,5% [9,5; 20,1] | 47,2% [37,3; 57,2] | 52,4% [41,6; 63,1] |

VerilogEval v2 no se uso ni para entrenamiento ni para seleccion de checkpoint. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 4-5 GB para secuencias de 512-2048 tokens.
- En cuantizacion de 8 bits: alrededor de 1,6-2 GB de pesos; en 4 bits, aproximadamente 0,9-1,2 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas en fp16 (RTX 3060, RTX 4060, RTX 4070); en cuantizacion 4/8 bits cabe en GPUs de 4 GB. Para despliegue con concurrencia, A10G, L4 o A100.
- Cabe en GPU de consumo: si, incluida la RTX 4060 de 8 GB usada para el propio entrenamiento.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes en el Hub), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VerilogEval v2 pass@1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| verilog-rl-qwen2.5-coder-1.5b-grpo | 1,5B | 32.768 | 24,1% (reportado por el autor) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | 32.768 | 10,3% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 | no disponible | Llama 2 Community | Hugging Face |

La comparativa con modelos mas grandes de proposito general no es directa: el modelo esta especializado en Verilog y los datos de VerilogEval para las alternativas no estan en la informacion proporcionada. Frente a su propia base, la mejora en VerilogEval v2 es de 13,8 puntos absolutos.

## Limitaciones y advertencias

- El codigo generado no esta verificado: debe simularse con Icarus Verilog o Verilator antes de cualquier uso en sintesis o produccion.
- Las maquinas de estados y disenos complejos siguen siendo debiles; el autor lo senala explicitamente.
- El refuerzo mejora la tasa de acierto en problemas ya alcanzables, pero no amplia la clase de problemas que el modelo puede resolver.
- El modelo espera especificaciones estilo VerilogEval con nombre de modulo `TopModule`; fuera de ese formato el rendimiento puede degradarse.
- Entrenado y evaluado solo en ingles; no hay soporte multilingue documentado.
- Tamano de 1,5B: capacidad limitada para disenos grandes, interfaces complejas o razonamiento de temporizacion.
- Riesgo de alucinacion de primitivas, senales o sintaxis no sintetizable, especialmente en modulos secuenciales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El checkpoint publicado es una unica semilla de tres; los intervalos de confianza del benchmark son amplios (18,7-29,7% en VerilogEval v2).
- Uso en produccion: conviene envolver el modelo con un verificador automatico (simulacion + lint) y no confiar en la salida sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PoisonousMarkers/verilog-rl-qwen2.5-coder-1.5b-grpo
- Repositorio de codigo, datos y resultados: https://github.com/PoisonousMarkers/verilog-rl
- Demo gallery junto al modelo base: https://huggingface.co/spaces/PoisonousMarkers/verilog-rl-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
