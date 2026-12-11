# zhiman-ai/Micius-27B

## Resumen

Micius-27B es un modelo multimodal de lenguaje y vision desarrollado por zhiman-ai, orientado especificamente a ingenieria cientifica y, de forma destacada, a la ingenieria de semiconductores. Se distribuye bajo el identificador `zhiman-ai/Micius-27B` y corresponde a la variante publicada como Micius-flash-1201 en el informe tecnico de noviembre de 2026. Con 27.356.728.560 parametros, acepta entradas de texto, imagen y video, incorpora razonamiento profundo y ofrece una ventana de contexto nativa de 262.144 tokens.

El modelo resuelve el problema de la falta de especializacion de los LLM generalistas en dominios de hardware: comprension de esquemáticos, disenos de PCB, generacion de codigo HDL (Verilog, VHDL), netlists y tareas de verificacion fisica. Para ello combina un pipeline de datos en bucle cerrado basado en un arbol de conocimiento de semiconductores con destilacion on-policy multi-profesor (MOPD) que consolida profesores especializados en conocimiento, codigo de hardware, vision y agentes.

Su relevancia actual radica en que es uno de los pocos modelos abiertos de 27B con enfoque declarado en ingenieria de semiconductores y soporte nativo de video, aunque su licencia restringe el uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal con codificador de vision (familia qwen3_5) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | zhiman-non-commercial-research-license-v1.0 (uso no comercial de investigacion) |
| Formato de pesos | safetensors BF16, 12 shards, aproximadamente 54,7 GB |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje causal con un codificador de vision acoplado, etiquetado en Hugging Face dentro de la familia `qwen3_5`. Acepta texto, imagen y video como entrada. El checkpoint subido contiene 27.356.728.560 parametros en BF16 repartidos en 12 shards de safetensors (unos 54,7 GB), aunque el repositorio completo ocupa 109,5 GB.

El entrenamiento sigue un pipeline de datos en bucle cerrado: primero se construye y expande un arbol de conocimiento de semiconductores (conceptos, dependencias, estandares, referencias, codigo y papers); despues se sintetizan tareas de razonamiento, codigo, vision y agentes a partir de esos nodos; y finalmente se valida la calidad mediante comprobacion de diversidad, dificultad, solubilidad, correccion de respuestas, soporte en fuentes, compilacion, simulacion y ejecucion. Los fallos de evaluacion se reasignan a nodos debiles para guiar el siguiente ciclo. El informe describe mas de 20 datasets con aproximadamente 15.000 registros. En post-entrenamiento se entrenan profesores especializados, se calienta un modelo estudiante y se consolidan las capacidades con destilacion on-policy multi-profesor (MOPD). Los ejemplos de codigo y agenticos se verifican con compilacion, simulacion o ejecucion en sandbox cuando aplica.

## Capacidades

- Generacion de texto y razonamiento profundo en dominios cientificos y de ingenieria.
- Comprension multimodal nativa de imagen y video: diagramas, esquematicos, formas de onda, layouts, documentos y artefactos de ingenieria.
- Generacion de codigo de hardware: Verilog, VHDL, netlists y tareas de diseno RTL.
- Razonamiento sobre circuitos, PCB y diseno de hardware.
- Uso de herramientas y agentes multi-paso (tool calling / function calling) orientados a tareas de ingenieria.
- Capacidades generales de matematicas y conocimiento (evaluadas en HMMT y MMLU-Pro).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento profundo (deep reasoning) segun la model card.

## Casos de uso

- Generacion de codigo RTL en produccion: el modelo puede producir modulos Verilog y VHDL que se validan en pipelines de CI/CD mediante compilacion y simulacion, apoyandose en sus resultados en VerilogEval-v2 (86,8) y RTLLM-v2 (79,1).
- Revision de esquematicos y PCB: con entrada de imagen puede interpretar diagramas y layouts para detectar problemas, apoyandose en PCB-Bench (80,6) y CircuitSense (71,0).
- Asistente de ingenieria de semiconductores: agente multi-paso que consulta manuales, estandares y repositorios para responder preguntas tecnicas, con contexto de 262.144 tokens para documentacion extensa.
- Verificacion de reglas de diseno (DRC): traduccion de reglas a comprobaciones ejecutables, con un resultado destacado en Rule2DRC (48,3 frente a 4,9 de la referencia).
- Analisis de formas de onda y documentos tecnicos: interpretacion de capturas de osciloscopio, hojas de datos y manuales como entrada de imagen o video.
- Formacion e investigacion: uso como modelo de referencia para estudiar especializacion de dominio y destilacion multi-profesor en entornos academicos, dado que la licencia es de investigacion no comercial.
- Generacion de netlists y tareas de sintesis: apoyo en flujos de diseno con NetlistBench (83,8) como referencia de capacidad.

## Benchmarks y rendimiento

Resultados reportados por el equipo de Micius (porcentajes, mayor es mejor; guion indica no disponible). No son una reproduccion independiente.

| Categoria | Benchmark | Micius-flash | Referencia mismo tamano |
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
| Agentes | Semiconductor Agent | 62,41 | 45,22 |
| Agentes | GameCraft-Bench | 50,50 | 32,10 |
| Agentes | PCB Agent | 83,30 | 60,00 |
| Generales | HMMT | 87,90 | 81,82 |
| Generales | MMLU-Pro | 84,20 | 83,60 |

Resultados destacados del informe: 64,2 % de media en 12 benchmarks de codigo de hardware, 15,0 puntos por encima de la referencia de mismo tamano; 62,4 % en el Semiconductor Agent.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 80 GB.
- En cuantizacion de 8 bits: en torno a 28-30 GB de pesos; en 4 bits: en torno a 14-16 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; multiples GPU para contexto completo de 262.144 tokens.
- Consumer GPU: el modelo en BF16 no cabe en GPUs de consumo. En cuantizacion agresiva (4 bits) podria aproximarse a una RTX 4090 (24 GB), pero sin soporte oficial documentado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Micius-27B | 27,36B | 262.144 | Multimodal, ingenieria de semiconductores | No comercial (investigacion) |
| Modelos generalistas de ~27B | no disponible | no disponible | Texto general | no disponible |
| Referencia "mismo tamano" del informe | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa detallada con alternativas concretas; la unica referencia es la columna "same-size reference" del informe, sin identificar el modelo.

## Limitaciones y advertencias

- Licencia no comercial de investigacion: el uso comercial esta restringido; revisar los terminos de `zhiman-non-commercial-research-license-v1.0` antes de cualquier despliegue productivo.
- Los benchmarks son reportados por el propio equipo y no han sido reproducidos de forma independiente.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Riesgo de alucinacion en dominios tecnicos especializados; se recomienda verificacion con compilacion, simulacion o ejecucion.
- El contexto de 262.144 tokens exige hardware de gran capacidad; el rendimiento a esa longitud no esta documentado.
- Resultados bajos en algunos benchmarks (NotSoTiny 16,1; Rule2DRC 48,3) indican margen de mejora en tareas concretas.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de despliegue distintos de transformers.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiman-ai/Micius-27B
- Pagina del proyecto: https://zhiman.tech/models/micius
- Paper (arXiv): https://arxiv.org/abs/2611.10015
- Hugging Face Daily Paper: https://huggingface.co/papers/2611.10015
- Demo online: https://platform.zhiman.cn/console/chat
- Acceso API: https://platform.zhiman.cn/console
- Licencia: https://huggingface.co/zhiman-ai/Micius-Flash/blob/main/LICENSE
