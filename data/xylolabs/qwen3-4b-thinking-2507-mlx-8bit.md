# Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit es una cuantizacion a 8 bits del modelo Qwen3-4B-Thinking-2507 de Qwen (Alibaba), empaquetada en formato MLX para su ejecucion sobre Apple Silicon con la libreria `mlx-lm`. El modelo base es un transformer decoder-only de 4.000 millones de parametros disenado para generacion de texto con razonamiento explicito (modo thinking), y esta version cuantizada reduce el peso del repositorio a 4,3 GB (4,274 GB de pesos segun la model card) manteniendo una concordancia Top-1 media del 98,3 % frente a BF16.

El problema que resuelve esta variante es concreto: permitir ejecutar localmente un modelo de razonamiento de 4B en equipos Apple Silicon con 16 GB de memoria unificada, manteniendo 32K de contexto, sin necesitar GPUs dedicadas. La cuantizacion a 8 bits conserva una divergencia KL media de 0,0020 respecto a BF16 en WikiText-2, chat y prosa reservada, lo que la sitúa como la variante de mayor fidelidad de la familia publicada por Xylolabs.

Es relevante ahora porque el ecosistema MLX para Apple Silicon ha madurado lo suficiente como para servir como via de despliegue local seria para modelos de razonamiento, y porque la licencia Apache 2.0 del modelo base permite uso comercial sin las restricciones adicionales habituales en otros pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base: Qwen3-4B-Thinking-2507) |
| Parametros totales | 4B (modelo base); el recuento de parametros de esta variante no esta verificado en la informacion disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32K (segun la model card: "fit with 32K context in 16 GB of unified memory") |
| Tipos de cuantizacion | 8 bits; la familia Xylolabs publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato MLX (libreria `mlx` / `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el entrenamiento del Qwen3-4B-Thinking-2507 de Qwen, un transformer decoder-only de 4B parametros con modo de razonamiento explicito, en el que el modelo genera una traza de pensamiento antes de la respuesta final. La model card de esta variante no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; esos datos corresponden a la model card del modelo base y no estan en la informacion proporcionada.

La innovacion de esta publicacion es la cuantizacion. Xylolabs aplica un esquema de 8 bits sobre los pesos BF16 del modelo base y reporta metricas de fidelidad frente a BF16 en tres dominios (WikiText-2, chat y prosa reservada): divergencia KL media de 0,0020 y concordancia Top-1 media del 98,3 %. Las variantes de 3 y 4 bits quedan por debajo de 4,5 bits por peso, mientras que la de 8 bits se situa en 4,274 GB de pesos. La model card enlaza un documento `BENCHMARKS.md` con la metodologia y los datos de otros publicadores.

## Capacidades

- Generacion de texto y razonamiento en modo thinking: el modelo produce trazas de razonamiento antes de la respuesta, usando etiquetas think.
- Conversacion multi-turno: el pipeline esta etiquetado como `conversational`.
- Razonamiento matemático y logico propio de los modelos de la familia Qwen3-Thinking.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas para esta variante.
- Ejecucion local en Apple Silicon via `mlx-lm`, con carga directa desde Hugging Face.

## Casos de uso

- Asistente de razonamiento local en un MacBook: ejecutar el modelo con `mlx_lm.generate` sobre Apple Silicon con 16 GB de memoria unificada, sin GPU dedicada ni conexion a la nube, gracias a los 4,274 GB de pesos en 8 bits y al soporte de 32K de contexto.
- Prototipado de aplicaciones de chat con contexto largo: la ventana de 32K permite mantener conversaciones extensas o analizar documentos de varias decenas de miles de tokens en un entorno de desarrollo con `mlx-lm`.
- Evaluacion de la fidelidad de cuantizaciones: la tabla de KL y Top-1 frente a BF16 permite decidir entre 3, 4, 6 y 8 bits segun presupuesto de memoria, con datos medidos y no estimaciones.
- Pipelines de generacion de codigo en local para desarrolladores con portatil Mac: el modelo puede integrarse en scripts con `mlx-lm` para autocompletado o generacion de fragmentos sin salida a servicios externos.
- Investigacion sobre razonamiento en modelos pequenos: un 4B con modo thinking y 32K de contexto es un objetivo manejable para estudios de trazas de razonamiento, ablaciones y analisis de errores en una sola maquina.
- Integracion en agentes de desarrollo: la model card proporciona un prompt de arranque para que un agente de codigo ejecute el modelo en `mlx-lm`, util para entornos automatizados de evaluacion.
- Uso comercial en producto: al estar bajo Apache 2.0, puede embeberse en aplicaciones propietarias siempre que se respeten las obligaciones de la licencia.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la fidelidad de la cuantizacion frente a BF16 (divergencia KL media y concordancia Top-1 media en WikiText-2, chat y prosa reservada). No se han publicado resultados de benchmarks de la tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Fichero | Tamano (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs 3-bit | 2,061 | 0,0979 | 87,1 % |
| Xylolabs 4-bit | 2,318 | 0,0612 | 88,6 % |
| Xylolabs 6-bit | 3,269 | 0,0041 | 96,9 % |
| **Xylolabs 8-bit** | 4,274 | 0,0020 | 98,3 % |

## Requisitos de hardware

- Memoria: los pesos ocupan 4,274 GB; segun la model card, el modelo cabe con 32K de contexto en 16 GB de memoria unificada de Apple Silicon.
- Plataforma: exclusivamente Apple Silicon (MLX); no es un formato ejecutable en GPUs NVIDIA o AMD sin conversion previa.
- GPU recomendadas: no aplica; el destino son chips de Apple. No se documentan requisitos para A100, H100 o RTX 4090.
- Opciones de despliegue: `mlx-lm` es la via documentada (`mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit --prompt "Hello"`). No se documenta vLLM, llama.cpp, Ollama ni TGI para estos pesos; requeririan convertir los pesos a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4B (base) | 32K | MLX, 8 bits | Apache 2.0 | KL media 0,0020, Top-1 98,3 % frente a BF16 |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit | 4B (base) | 32K | MLX, 6 bits | Apache 2.0 | 3,269 GB, KL 0,0041, Top-1 96,9 % |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4B (base) | 32K | MLX, 4 bits | Apache 2.0 | 2,318 GB, KL 0,0612, Top-1 88,6 % |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4B | 32K | safetensors | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria |

No se dispone en la informacion proporcionada de modelos externos de distinta familia con los que comparar metricas de tarea.

## Limitaciones y advertencias

- Dependencia de Apple Silicon: los pesos están en formato MLX y solo se cargan con `mlx-lm`; para GPUs NVIDIA o para despliegues en servidor hace falta otra cuantizacion u otro formato.
- La cuantizacion a 8 bits introduce pequenas diferencias frente a BF16 (concordancia Top-1 del 98,3 %, KL media de 0,0020), que pueden acumularse en cadenas de razonamiento largas.
- Riesgo de alucinacion propio de los modelos de razonamiento de 4B: no hay metricas de tarea publicadas en la informacion disponible que cuantifiquen este riesgo.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento fuera del ingles o el chino sin datos.
- No hay informacion sobre sesgos del modelo en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero hay que conservar el aviso de licencia y el texto de la licencia en las redistribuciones; no se documenta ninguna restriccion adicional por parte de Xylolabs.
- Elrecuento de parametros de esta variante no esta verificado en Hugging Face; no se deben inferir tamanos de peso ni requisitos de VRAM a partir de ese dato.
- La model card no documenta soporte de tool calling ni function calling; si se integra en agentes, hay que validarlo empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion en el model zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-8bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Benchmark de cuantizaciones (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
