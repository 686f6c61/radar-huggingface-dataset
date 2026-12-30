# Xylolabs/Qwen2.5-14B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-MLX-8bit es una cuantizacion de 8 bits en formato MLXdel modelo Qwen/Qwen2.5-14B, desarrollada por Xylolabs para su ejecucion sobre Apple Silicon mediante la libreria mlx-lm de Apple. El modelo base Qwen2.5-14B es un transformer autoregresivo de 14.000 millones de parametros con decodificacion causal, orientado a generacion de texto y conversacion, con una ventana de contexto nativa de 32.768 tokens.

Esta version aplica cuantizacion afin de 8 bits con grupo de 64 (g=64), manteniendo normas, escalas y sesgos en BF16. Segun la model card, el resultado ocupa 15,69 GB en disco y presenta una divergencia KL media de 0,00169 y una concordancia top-1 del 97,65% frente a la referencia BF16 en WikiText-2, y 0,00075 de KL con 98,23% de top-1 en prosa reservada. Se publica junto a una variante de 4 bits (OBS) de 8,54 GB.

Su relevancia practica reside en que permite ejecutar un modelo de 14B con una fidelidad casi identica a BF16 en equipos Mac con memoria unificada de 24 GB o superior, lo que reduce la barrera de hardware frente a despliegues en GPU con BF16 y facilita la inferencia local en portatiles y estaciones de trabajo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Qwen2) con decodificacion causal |
| Parametros totales | 14B (modelo base Qwen2.5-14B); no disponible el desglose exacto en la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (segun la model card; la tabla de hardware lista 32K) |
| Tipos de cuantizacion | 8-bit afin (g=64), normas/escalas/sesgos en BF16; existe variante hermana de 4-bit (OBS) de 8,54 GB |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 15,7 GB (pesos 8-bit: 15,69 GB) |
| Libreria | mlx-lm |
| Modelo base | Qwen/Qwen2.5-14B (commit 97e1e763) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen2.5-14B emplea una arquitectura Transformer de tipo decoder con atencion causal, mecanismos de normalizacion RMSNorm y atencion con posiciones rotatorias. La cuantizacion de Xylolabs se aplica sobre los pesos lineales del transformer en bloques de 8 bits con granularidad de grupo 64, mientras que las norma, escalas y sesgos permanecen en BF16 para preservar precision. La model card no documenta el detalle completo de la arquitectura (cabezas de atencion, GQA, dimensiones internas ni capa de embeddings) ni los procedimientos exactos de cuantizacion posterior al entrenamiento aplicados por Xylolabs.

No se aportan datos en la informacion disponible sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO o SFT, ni innovaciones tecnicas como decodificacion especulativa. La model card de esta cuantizacion se limita a reportar metricas de fidelidad frente a BF16 sobre WikiText-2 y prosa reservada, y una comparativa de divergencia entre las variantes de 8 y 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento textual y matematicas (capacidad heredada del modelo base Qwen2.5-14B; no se detalla en la ficha).
- Generacion de codigo y comprension de lenguajes de programacion (heredada del base, no documentada en la ficha).
- Soporte de formato conversacional y system prompt (la ficha no documenta tool calling ni function calling).
- Ejecucion local en Apple Silicon mediante mlx-lm, sin necesidad de GPU NVIDIA.
- Variante cuantizada 4-bit disponible para hardware con menos memoria unificada.

No se documentan en la informacion disponible capacidades de vision, audio, agentes multi-paso, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en equipos Apple con 24 GB o mas de memoria unificada, gracias a la cuantizacion de 8 bits que mantiene el contexto hasta 8K en configuraciones de 24 GB y hasta 32K en 36 GB o superior.
- Desarrollo y prototipado sin GPU: investigadores y desarrolladores que trabajan en macOS pueden probar prompts y pipelines de generacion de texto con mlx-lm sin infraestructura CUDA, reduciendo el coste de evaluacion.
- Generacion de codigo en local para privacidad: al ejecutarse sin conexion y con pesos descargados localmente, encaja en tareas de asistencia de codigo donde no es deseable enviar datos a API externas, siempre que se valide la calidad de codigo del base.
- Resumen y redaccion de documentos extensos: con el contexto de 32K en equipos de 36 GB o mas, es adecuado para resumir articulos, informes o documentacion tecnica de forma local.
- Evaluacion de cuantizaciones y benchmarking de inferencia: la ficha reporta metricas de KL y top-1 frente a BF16, por lo que el modelo sirve como referencia practica para validar el coste de precision de la cuantizacion 8-bit frente a 4-bit en un mismo flujo de trabajo.
- Integracion via mlx-lm en scripting: al invocarse con `mlx_lm.generate`, se integra en scripts de generacion por lotes o en herramientas de linea de comandos para tareas de transformacion de texto.
- Aprendizaje y formacion tecnica: permite estudiar el efecto de cuantizacion afin (g=64) en un modelo de 14B con metricas publicadas y reproducibles.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y concordancia top-1) sobre WikiText-2 y prosa reservada. No se reportan benchmarks de tareas estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Modelo | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15,69 GB | 0,00169 | 97,65% | 0,00075 | 98,23% |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,06884 | 90,77% | 0,01517 | 94,10% |

## Requisitos de hardware

- VRAM equivalente (memoria unificada): 15,69 GB de pesos en 8 bits; la model card indica que cabe en Mac con 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). La ficha no reporta requisitos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: en el sentido de Apple Silicon consumer si (Mac mini o MacBook Pro de 24 GB); para GPU NVIDIA consumer no se dispone de datos en la ficha.
- Tabla de encaje documentada por el autor:

| Hardware | Memoria unificada | Modelo | Contexto |
|---|---:|---|---:|
| MacBook Pro / Mac mini | 24 GB | MLX 8-bit | 8K |
| MacBook Pro | 36 GB | MLX 8-bit | 32K |
| MacBook Pro / Mac mini | 48 GB | MLX 8-bit | 32K |
| MacBook Pro / Mac Studio | 64 GB | MLX 8-bit | 32K |
| Mac Studio | 128 GB | MLX 8-bit | 32K |
| Mac Studio Ultra | 256 GB | MLX 8-bit | 32K |

- Opciones de despliegue: mlx-lm (libreria recomendada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, dado que los pesos estan en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor remite a BENCHMARKS.md del repositorio para mas datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14B (cuantizado 8-bit) | 32K | KL 0,00169 en WikiText-2; top-1 97,65% | Apache 2.0 | Hugging Face, libreria mlx |
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14B (cuantizado 4-bit OBS) | no disponible en la ficha | KL 0,06884 en WikiText-2; top-1 90,77% | Apache 2.0 | Hugging Face, libreria mlx |
| Qwen/Qwen2.5-14B (BF16) | 14B | 32K | referencia BF16 | Apache 2.0 | Hugging Face, libreria transformers |

No se proporcionan datos de otros modelos comparables (como variantes GGUF o quantizaciones de terceros) en la informacion disponible.

## Limitaciones y advertencias

- Conflicto de datos sobre el contexto: la tabla de hardware limita el contexto efectivo a 8K en configuraciones de 24 GB de memoria unificada, frente a los 32K nativos del base.
- Las metricas reportadas son de fidelidad de cuantizacion (KL y top-1) frente a BF16, no de calidad de tareas; no hay evidencia en la ficha de rendimiento en benchmarks como MMLU, HumanEval o GSM8K.
- El modelo esta vinculado a mlx-lm y al ecosistema Apple Silicon; no es directamente desplegable en vLLM, llama.cpp u otros runtimes sin conversion.
- La model card no documenta idiomas soportados, sesgos conocidos ni riesgos de alucinacion; debe asumirse el comportamiento del base Qwen2.5-14B en esos aspectos.
- El modelo tiene una unica variante hermana 4-bit; no se documentan otros formatos (GGUF, AWQ, GPTQ) en esta ficha.
- Aunque la licencia es Apache 2.0, la responsabilidad de validar la calidad y seguridad del modelo base en produccion recae en el usuario; la ficha no detalla evaluaciones de seguridad.
- No hay informacion sobre velocidad, latencia o throughput; el autor remite a BENCHMARKS.md y a la guia de Model Zoo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets/benchmark de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
