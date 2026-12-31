# Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA

## Resumen

Qwen4-35b-A3B-Terse-Coder-LoRA es un adaptador LoRA independiente en formato PEFT publicado por el usuario Shockem sobre el modelo base Qwen/Qwen4-35B-A3B del equipo Qwen. El adaptador no es un modelo completo: pesa 0,2 GB y debe cargarse junto al modelo base para funcionar. Su objetivo es mejorar el rendimiento en programación del mundo real (Python, desarrollo web con Vue 3, TypeScript, Node y HTML/CSS, y tareas multilingües), afinar el tool calling y reducir aproximadamente a la mitad los tokens de razonamiento (etiquetas think) respecto al modelo base.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador se puede usar como `--adapter` en tiempo de ejecución con el runtime Basalt 0.12.0 o superior sobre el paquete NVFP4 `Qwen4-35B-A3B-NVFP4.basalt`, o mediante PEFT, Transformers y vLLM. También existe una versión cuantizada en GGUF para llama.cpp publicada por el mismo autor.

Es relevante porque demuestra un patrón habitual en el ecosistema open source: adaptadores LoRA ligeros que especializan un modelo MoE grande en tareas de código con un coste de almacenamiento mínimo (0,2 GB frente a decenas de GB del modelo base), manteniendo la licencia Apache 2.0 y la compatibilidad con los runtimes estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base MoE; la arquitectura del base es Mixture of Experts |
| Parametros totales | 35.000 millones en el modelo base (el adaptador LoRA pesa 0,2 GB en el repositorio) |
| Parametros activos | 3.000 millones en el modelo base (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador no se cuantiza como tal; se usa sobre el base en NVFP4; existe una version GGUF del adaptador para llama.cpp publicada en Shockem/Qwen4-35B-A3B-Terse-Coder-GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF disponible en el repositorio separable |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token. El modelo base emplea una arquitectura transformer con mezcla de expertos; el adaptador modifica los pesos del base con matrices de bajo rango entrenadas específicamente para tareas de programación, generación de código, tool calling y agentes.

El autor indica que las evaluaciones se realizaron con las mismas indicaciones, los mismos paquetes NVFP4 de Basalt y los mismos sandboxes Docker, y que las 52 tareas ciegas de evaluación están excluidas permanentemente del entrenamiento. No se informa del número de tokens de entrenamiento, de la composición del dataset ni de si se usó RLHF o DPO. La principal innovación declarada es la reducción de tokens de razonamiento: en la prueba agentic el adaptador usa 242 tokens frente a los 399 del base, y en Hard 25 usa 316 frente a 612, manteniendo o mejorando la precisión. El adaptador también se distribuye como GGUF cuantizado para llama.cpp.

## Capacidades

- Generación de código en Python, TypeScript, Node, Vue 3, HTML y CSS, y tareas de programación multilingüe.
- Razonamiento y resolución de problemas de programación del mundo real, con benchmarks propios de tareas ciegas, multi-dominio y web.
- Tool calling y function calling más limpio que el modelo base, según el autor.
- Flujos agénticos de varios pasos con tool calling múltiple.
- Modo de razonamiento con etiquetas think, con menos tokens de pensamiento que el base.
- Integración en runtimes de inferencia: Basalt 0.12.0+, PEFT, Transformers y vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de código en producción: el adaptador se carga como LoRA sobre el base en vLLM o Transformers para autocompletar, generar funciones y corregir código en pipelines de CI/CD, con la ventaja de que el coste de almacenamiento del adaptador es de 0,2 GB y no requiere redistribuir el modelo completo.
- Desarrollo web con Vue 3 y TypeScript: el autor evalúa explícitamente WebDev (16/20 en el benchmark frente a 13/20 del base), por lo que es adecuado para generar componentes, scripts de Node y hojas de estilo en proyectos frontend y backend web.
- Agentes autónomos con tool calling: el adaptador obtiene 11/12 en Agentic con 242 tokens de razonamiento (frente a 399 del base), lo que reduce el coste por paso en bucles multi-step con llamadas a herramientas.
- Asistentes de programación en IDE o terminal: al reducir los tokens de pensamiento a la mitad, el adaptador es adecuado para escenarios interactivos donde la latencia y el coste por consulta importan, como autocompletado y revisión de código en tiempo real.
- Evaluación y benchmarking de modelos: el autor publica benchmarks ciegos con hardware y sandbox homogéneos, por lo que el adaptador sirve de referencia para experimentos comparativos de LoRA sobre MoE.
- Despliegue en entornos con recursos limitados: al existir una versión GGUF para llama.cpp y trabajar sobre el base cuantizado en NVFP4, el adaptador se puede ejecutar en GPUs de consumo o en servidores con cuantización de 4 bits.
- Tareas de programación multilingüe: el adaptador obtiene 8/8 en Multi-Domain, lo que lo hace adecuado para proyectos con múltiples lenguajes y frameworks en un mismo repositorio.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el adaptador con el modelo base y otros dos modelos de la familia Qwen4 de 35B sobre tareas ciegas distintas del entrenamiento. Los resultados son los siguientes:

| Modelo | Unseen Blind (/52) | Real-World (/12) | Multi-Domain (/8) | WebDev (/20) | Agentic (/12) | Frozen (/100) | Hard 25 (mejor de 3) | Practical (/20) | CC 200 (caps) | HE+ (/164) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (base) | 37/52 (71,2 %) | 7/12 | 6/8 | 13/20 | 11/12 (399t) | 96 | 24/25 (612t) | 20/20 (861t) | 121 (56c) | 151 |
| Qwen4-35B-Unbound (NVFP4) | 38/52 (73,1 %) | 9/12 | 4/8 | 15/20 | 10/12 (298t) | 96 | 25/25 (340t) | 19/20 (852t) | 106 (51c) | 148 |
| Swift-Qwen4-35B-A3B (NVFP4) | 39/52 (75,0 %) | 8/12 | 6/8 | 14/20 | 11/12 (309t) | 96 | 25/25 (452t) | 20/20 (729t) | 123 (52c) | 145 |
| Terse-Coder | 44/52 (84,6 %) | 10/12 | 8/8 | 16/20 | 11/12 (242t) | 97 | 25/25 (316t) | 20/20 (610t) | 119 (43c) | 150 |

Los datos son los publicados por el autor en la model card; no proceden de una evaluación independiente. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K fuera de las métricas propias citadas.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. Con el base en NVFP4 y KV en int8 (configuración recomendada por el autor), la inferencia necesita aproximadamente la memoria de los 35.000 millones de parámetros en 4 bits más el contexto; el adaptador añade 0,2 GB. No se proporcionan cifras exactas de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, se espera que requiera GPUs de clase数据中心 (A100, H100) o GPUs de consumo de alta gama con cuantización; el autor cita ejecuciones en hardware homogéneo con NVFP4 y sandboxes Docker.
- GPU de consumo: no confirmado; la existencia de una versión GGUF para llama.cpp sugiere que es posible con cuantizaciones agresivas, pero no hay datos de VRAM.
- Opciones de despliegue: Basalt 0.12.0+ (`--adapter`), PEFT, Transformers, vLLM y llama.cpp mediante el repositorio GGUF.
- Latencia y throughput: no disponibles. El autor destaca la reducción de tokens de razonamiento (por ejemplo, 316 frente a 612 en Hard 25), lo que implica menor coste de generación por tarea, pero no publica latencias absolutas.

## Comparativa con modelos similares

| Modelo | Base | Licencia | Adaptador o modelo completo | Unseen Blind (/52) | Agentic (/12) | Hard 25 (mejor de 3) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | — | Apache 2.0 | Modelo completo | 37/52 (71,2 %) | 11/12 (399t) | 24/25 (612t) |
| Qwen4-35B-Unbound (NVFP4) | Qwen4-35B-A3B | Apache 2.0 | Modelo completo | 38/52 (73,1 %) | 10/12 (298t) | 25/25 (340t) |
| Swift-Qwen4-35B-A3B (NVFP4) | Qwen4-35B-A3B | Apache 2.0 | Modelo completo | 39/52 (75,0 %) | 11/12 (309t) | 25/25 (452t) |
| Terse-Coder | Qwen4-35B-A3B | Apache 2.0 | Adaptador LoRA (0,2 GB) | 44/52 (84,6 %) | 11/12 (242t) | 25/25 (316t) |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos comparables de la misma categoría fuera de ese conjunto.

## Limitaciones y advertencias

- Los benchmarks son autoevaluados por el autor; no hay evaluación independiente publicada.
- El adaptador no es un modelo completo: requiere cargar Qwen/Qwen4-35B-A3B y no funciona de forma aislada.
- No se informa de sesgos conocidos ni de riesgos de alucinación específicos.
- La longitud de contexto, los idiomas soportados y el número de tokens de entrenamiento no están disponibles; no se puede garantizar comportamiento en tareas fuera del dominio de código.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del base Qwen/Qwen4-35B-A3B.
- El adaptador está enfocado a código y tool calling; no hay evidencia de rendimiento en visión, audio u otras modalidades.
- La integración con el runtime Basalt 0.12.0+ y los paquetes NVFP4 son dependencias específicas del autor; fuera de vLLM, PEFT, Transformers o llama.cpp, la compatibilidad no está garantizada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA
- Repositorio GGUF del adaptador: https://huggingface.co/Shockem/Qwen4-35B-A3B-Terse-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Buy Me a Coffee del autor: https://ko-fi.com/V7W82CRCIY
