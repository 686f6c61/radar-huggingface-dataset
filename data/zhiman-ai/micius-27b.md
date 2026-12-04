# zhiman-ai/Micius-27B

## Resumen

Micius-27B es un modelo multimodal de tipo vision-language desarrollado por zhiman-ai, orientado especificamente a tareas de ingenieria y, en particular, a la ingenieria de semiconductores. Acepta entradas de texto, imagen y video, y combina un decodificador causal con un codificador visual. Cuenta con 27.356.728.560 parametros (segun los tensores del checkpoint publicado) y una ventana de contexto nativa de 262.144 tokens, lo que lo situa en la gama alta de contexto para modelos de su tamano.

El modelo se presenta como la version publica de "Micius-Flash" descrita en el informe tecnico de noviembre de 2026, y su propuesta de valor no es la inteligencia general sino la especializacion vertical: conocimiento de semiconductores, generacion de codigo de hardware (Verilog, VHDL, netlists), comprension de esquematicos, PCB y formas de onda, y capacidad agentica con uso de herramientas. El entrenamiento se apoya en un pipeline de "knowledge tree" con sintesis de datos y validacion por ejecucion (compilacion, simulacion, sandbox), y una destilacion multi-profesor on-policy para consolidar capacidades.

Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas: el diseno electronico y de hardware, donde los benchmarks especificos (VerilogEval, RTLLM, ChipBench, PCB-Bench) muestran ventajas notables frente a referencias del mismo tamano. Su licencia, sin embargo, es estrictamente no comercial para investigacion, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal con codificador visual (vision-language) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | zhiman-non-commercial-research-license-v1.0 (uso no comercial de investigacion) |
| Formato de pesos | safetensors BF16, 12 shards, aproximadamente 54,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal con un codificador visual que procesa imagenes y video de forma nativa, integrando las representaciones visuales en el flujo del decodificador. El checkpoint publicado contiene 27.356.728.560 parametros en precision BF16 repartidos en 12 shards de safetensors (unos 54,7 GB), lo que sugiere un modelo denso sin mezcla de expertos, aunque el autor no detalla la configuracion interna de capas ni el tamano del codificador visual.

El entrenamiento se organiza en un "data flywheel" de conocimiento cerrado: primero se construye y expande un arbol de conocimiento de semiconductores (conceptos, dependencias, estandares, referencias, codigo y papers); despues se sintetizan tareas de razonamiento, codigo, vision y agenticas a partir de esos nodos y de evidencia fuente; y finalmente se valida calidad, dificultad, solubilidad y correccion mediante compilacion, simulacion y ejecucion en sandbox, realimentando los fallos hacia los nodos debiles. El informe menciona mas de 20 datasets con aproximadamente 15.000 registros. En post-entrenamiento se entrenan profesores especializados y se destila on-policy multi-profesor (MOPD) hacia un modelo estudiante para consolidar conocimiento de dominio, codigo de hardware, comprension multimodal y comportamiento agentico en un unico modelo.

## Capacidades

- Generacion de texto y razonamiento profundo, con modo de razonamiento extendido.
- Comprension multimodal nativa de imagenes y video: diagramas, esquematicos, formas de onda, layouts, documentos tecnicos.
- Generacion y comprension de codigo de hardware: Verilog, VHDL, netlists, scripts de diseno y verificacion.
- Razonamiento sobre circuitos, PCB y dominios de fisica y microelectronica.
- Capacidades agenticas con uso de herramientas (tool calling / function calling) y razonamiento multi-paso.
- Verificacion por ejecucion en tareas de codigo (compilacion, simulacion, sandbox).
- Capacidades matematicas de nivel competitivo (evaluado en HMMT).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Generacion de RTL en produccion: el modelo puede producir modulos Verilog o VHDL a partir de especificaciones en lenguaje natural o de diagramas de bloques, apoyandose en su alto rendimiento en VerilogEval-v2 y RTLLM-v2 para acelerar el diseno de hardware.
- Revision de esquematicos y PCB: con entrada de imagen, puede interpretar esquematicos y layouts para detectar inconsistencias o responder preguntas de diseno, adecuado por su entrenamiento especifico en PCB-Bench y CircuitSense.
- Agente de ingenieria de semiconductores: integrado en pipelines con tool calling para consultar documentacion, lanzar simulaciones y verificar resultados, aprovechando su puntuacion en Semiconductor Agent y PCB Agent.
- Asistencia en verificacion y DRC: puede generar reglas y transformar descripciones en comprobaciones de diseno, con resultados destacados en Rule2DRC y PyHDL-Eval.
- Analisis de documentacion tecnica larga: su contexto de 262.144 tokens permite procesar manuales, datasheets y papers completos en una sola pasada para extraer especificaciones y responder consultas.
- Formacion e investigacion en ingenieria electronica: util como tutor que razona sobre conceptos de microelectronica y fisica, con soporte de imagenes para explicar circuitos y formas de onda.
- Prototipado agentico de flujos de diseno: automatizacion de tareas multi-paso que combinan lectura de diagramas, generacion de codigo y verificacion por ejecucion.

## Benchmarks y rendimiento

Resultados reportados por el equipo de Micius (porcentajes, mayor es mejor). No son una reproduccion independiente.

| Categoria | Benchmark | Micius-27B | Referencia mismo tamano |
|---|---|---:|---:|
| Razonamiento y conocimiento | SemiBench | 49,70 | 42,51 |
| Razonamiento y conocimiento | SuperGPQA (Circuits) | 72,22 | 70,37 |
| Razonamiento y conocimiento | SuperGPQA (Emfield) | 86,36 | 84,09 |
| Razonamiento y conocimiento | SuperGPQA (Microelec) | 84,00 | 76,00 |
| Razonamiento y conocimiento | SuperGPQA (Physics) | 70,49 | 63,93 |
| Vision | RFSchemBench | 72,40 | 66,80 |
| Vision | PCB-Bench | 80,60 | 80,00 |
| Vision | CircuitSense | 71,00 | 69,80 |
| Codigo | CVDP-static | 58,90 | 43,70 |
| Codigo | VerilogEval-v2 | 86,80 | 77,80 |
| Codigo | RTLLM-v2 | 79,10 | 65,10 |
| Codigo | ArchXBench | 53,50 | 50,70 |
| Codigo | NetlistBench | 83,80 | 69,80 |
| Codigo | VHDLBench | 76,20 | 70,90 |
| Codigo | Pluto | 72,40 | 62,10 |
| Codigo | NotSoTiny | 16,10 | 14,70 |
| Codigo | Rule2DRC | 48,30 | 4,90 |
| Codigo | PyHDL-Eval | 65,80 | 19,60 |
| Codigo | CreativEval | 79,20 | 71,70 |
| Codigo | ChipBench | 50,40 | 39,10 |
| Agentico | Semiconductor Agent | 62,41 | 45,22 |
| Agentico | GameCraft-Bench | 50,50 | 32,10 |
| Agentico | PCB Agent | 83,30 | 60,00 |
| General | HMMT | 87,90 | 81,82 |
| General | MMLU-Pro | 84,20 | 83,60 |

El informe resume un promedio de 64,2 % en 12 benchmarks de codigo de hardware, 15,0 puntos por encima de la referencia del mismo tamano, y 62,4 % en Semiconductor Agent.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB por GPU para inferencia comoda con contexto largo.
- Cuantizacion: no se publican pesos cuantizados oficiales; con cuantizacion a 8 bits se situaria en torno a 27-30 GB y a 4 bits en torno a 14-16 GB, aunque estos valores son estimaciones y no estan confirmados por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; en consumer GPU solo seria viable con cuantizacion agresiva (por ejemplo RTX 4090 de 24 GB a 4 bits, con limitaciones de contexto).
- Despliegue: compatible con transformers; para produccion se valorarian vLLM o TGI (soporte no confirmado para esta arquitectura), y llama.cpp/Ollama requeririan conversion a GGUF no publicada oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Micius-27B | 27,4B | 262.144 | Multimodal, ingenieria y semiconductores | No comercial (investigacion) | Hugging Face |
| Modelos generalistas de ~27B | ~27B | variable | Proposito general, texto/multimodal | variable | Amplia |
| Referencia mismo tamano (informe) | mismo tamano | no disponible | Proposito general | no disponible | no disponible |

Las referencias del informe no se identifican por nombre, por lo que la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Licencia estrictamente no comercial para investigacion: prohibido su uso en productos o servicios comerciales sin autorizacion.
- Los benchmarks son reportados por el propio equipo y no han sido reproducidos de forma independiente.
- Riesgo de alucinacion en dominios fuera de su especializacion; el sesgo hacia ingenieria no garantiza correccion en conocimiento general.
- Idiomas soportados no documentados; el rendimiento fuera de los idiomas de entrenamiento es incierto.
- El modelo esta especializado en semiconductores y hardware; su rendimiento en tareas generales puede quedar por debajo de modelos generalistas del mismo tamano.
- No se publican pesos cuantizados ni guias de despliegue en produccion, lo que complica la integracion.
- Requiere hardware de gama alta (80 GB o mas) para inferencia en BF16 con contexto completo.
- Verificar siempre la correccion de codigo de hardware generado mediante simulacion o compilacion antes de usarlo en flujos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiman-ai/Micius-27B
- Pagina del proyecto: https://zhiman.tech/models/micius
- Paper (arXiv 2611.10015): https://arxiv.org/abs/2611.10015
- Hugging Face Daily Paper: https://huggingface.co/papers/2611.10015
- Demo online: https://platform.zhiman.cn/console/chat
- Acceso API: https://platform.zhiman.cn/console
- Licencia: https://huggingface.co/zhiman-ai/Micius-Flash/blob/main/LICENSE
