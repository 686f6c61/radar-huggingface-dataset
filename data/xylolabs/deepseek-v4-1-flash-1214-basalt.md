# Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un paquete de cuantizacion en formato Basalt v8 STQ publicado por Xylolabs sobre el modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek AI. Se distribuye como ficheros unicos `.basalt` pensados para estaciones de trabajo NVIDIA Blackwell, combinando un tronco y cabeza en `Q8_0`, embeddings en `Q6_K`, modulo Engram en `Q5_K`, un drafter DSpark en `MXFP8`, vision en BF16 y expertos enrutados con trellis `PAIR1` por experto.

El modelo base es un modelo multimodal image-text-to-text de la familia DeepSeek V4.1 Flash, con arquitectura de mezcla de expertos (MoE) y soporte de razonamiento y agentes. La variante Basalt reduce el peso a 337,92 GB (STQ-2.7bpw) o 271,72 GB (STQ-1.75bpw), con una carga en memoria de 188,8 GiB y 127,1 GiB respectivamente, lo que permite desplegar el modelo en configuraciones de una o varias GPU Blackwell.

Su relevancia radica en que ofrece una cuantizacion de muy bajo peso (por debajo de 4,5 bits por peso) con perdida de fidelidad medida mediante divergencia KL frente al modelo original, y con un ecosistema de formatos alternativos (GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ) para distintos backends.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con modulo Engram, drafter DSpark y torre de vision; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Basalt v8 STQ (Q8_0 tronco/cabeza, Q6_K embeddings, Q5_K Engram, MXFP8 drafter, BF16 vision, trellis PAIR1 en expertos); STQ-2.7bpw y STQ-1.75bpw; tambien GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-2.7bpw y Sushi-STQ-1.75bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (fichero unico); otros formatos en repos separados (GGUF, NVFP4, MLX) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolucion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con arquitectura de mezcla de expertos y capacidades multimodales (image-text-to-text). La model card del modelo base menciona un modulo Engram, un drafter DSpark para decodificacion especulativa y una torre de vision, lo que indica un diseno hibrido orientado a razonamiento, agentes y entrada visual. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante Basalt de Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento en formato STQ (trellis) con asignacion diferenciada de precision por componente (tronco y cabeza en Q8_0, embeddings en Q6_K, Engram en Q5_K, drafter en MXFP8, vision en BF16 y expertos enrutados con trellis PAIR1 por experto). El paquete se sirve mediante la herramienta `basalt`, que soporta ejecucion en una o varias GPU Blackwell con modo `split`.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think en el modelo base).
- Capacidades de agente y uso de herramientas (tool calling / function calling) orientadas a tareas de terminal, navegacion y resolucion de problemas.
- Generacion y edicion de codigo en entornos de agente (evaluado con arnes Claude Code en los benchmarks del modelo base).
- Razonamiento matematico y cientifico de investigacion (THU-ResearchMath).
- Interaccion con entornos de escritorio y sistemas operativos (OSWorld V2.1).
- Decodificacion especulativa mediante drafter DSpark en MXFP8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo base obtiene 13,1 en SWE-sweep y 61,1 en Terminal-Bench 4.1, por lo que puede integrarse en pipelines de CI/CD y arneses de agente tipo Claude Code para resolver tareas de terminal y parches de codigo.
- Automatizacion de escritorio y navegacion: con 83,3 en OSWorld V2.1, es adecuado para agentes que operan interfaces graficas y flujos de trabajo en sistemas operativos.
- Investigacion matematica asistida: con 65,7 en THU-ResearchMath, puede emplearse como asistente de derivaciones y comprobacion de resultados en entornos de investigacion.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas y documentos escaneados combinando vision en BF16 con el tronco cuantizado.
- Despliegue en estaciones de trabajo Blackwell: los paquetes STQ-1.75bpw (127,1 GiB cargados) y STQ-2.7bpw (188,8 GiB cargados) permiten servir el modelo en una o varias GPU Blackwell con `basalt serve`, reduciendo requisitos de memoria frente al modelo original.
- Evaluacion comparativa de cuantizaciones: los datos de KL (WikiText-2, chat y held-out) permiten a equipos de investigacion medir el compromiso entre tamano y fidelidad antes de elegir un pack.
- Servicio de chat multimodal de bajo coste: la licencia MIT y los formatos alternativos (GGUF, MLX) facilitan su integracion en entornos de inferencia locales y en Apple Silicon mediante MLX-4bit/3bit.

## Benchmarks y rendimiento

La model card del paquete Basalt incluye metricas de fidelidad de cuantizacion (divergencia KL frente al modelo original, medidas en 2x NVIDIA H200, 8.176 tokens por split, 40 prompts greedy):

| Pack | Fichero | Tamano | Cargado | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | `DeepSeek-V4.1-Flash-1214-STQ-2.7bpw.basalt` | 337,92 GB | 188,8 GiB | 0,095238 | 0,053625 | 0,075499 | 40/40 |
| Xylolabs STQ-1.75bpw | `DeepSeek-V4.1-Flash-1214-STQ-1.75bpw.basalt` | 271,72 GB | 127,1 GiB | 0,285300 | 0,162303 | 0,172852 | 40/40 |

La model card del modelo base DeepSeek-V4.1-Flash-1214 publica los siguientes resultados (arnes Claude Code para benchmarks de agente de codigo):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 188,8 GiB cargados para STQ-2.7bpw y 127,1 GiB para STQ-1.75bpw, segun la model card.
- GPU recomendadas: NVIDIA Blackwell (la model card indica explicitamente "NVIDIA Blackwell workstations"); las metricas de precision se midieron en 2x NVIDIA H200.
- Compatibilidad con GPU de consumo: no disponible; el tamano de los packs (271,72 GB y 337,92 GB en disco) excede la VRAM de GPU de consumo habituales.
- Opciones de despliegue: `basalt serve <fichero>.basalt` en una o varias GPU Blackwell (`--gpu 0,1 --gpu-mode split`); formatos alternativos GGUF, NVFP4, MLX-4bit y MLX-3bit para otros backends.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Basalt (STQ-2.7bpw) | no disponible | no disponible | KL WikiText-2 0,095; 188,8 GiB cargados | MIT | Hugging Face (Xylolabs) |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | Terminal-Bench 4.1 61,1; OSWorld V2.1 83,3 | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1 39,2; OSWorld V2.1 74,9 | MIT | Hugging Face (deepseek-ai) |
| Minimax M4 | no disponible | no disponible | Terminal-Bench 4.1 56,6; OSWorld V2.1 80,0 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1 68,2; OSWorld V2.1 79,6 | no disponible | no disponible |

La comparativa de parametros, contexto y licencia de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: la divergencia KL aumenta de 0,095 a 0,285 en WikiText-2 al pasar de STQ-2.7bpw a STQ-1.75bpw, por lo que el pack de menor peso puede degradar tareas sensibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base reconoce que aun queda por detras de los modelos propietarios lideres.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: licencia MIT, sin restricciones de uso comercial indicadas en la model card.
- Requisitos de hardware muy elevados: los packs requieren GPU Blackwell y entre 127,1 y 188,8 GiB de memoria cargada, lo que excluye su despliegue en GPU de consumo.
- Dependencia de la herramienta `basalt`: el formato `.basalt` no es estandar y requiere el runtime especifico del autor.
- El modelo base es multimodal image-text-to-text; no se detallan limitaciones de la torre de vision en la informacion disponible.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio del runtime basalt: https://github.com/jesdga95/basalt
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Formato GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Formato Sushi-STQ-2.7bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Formato Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
