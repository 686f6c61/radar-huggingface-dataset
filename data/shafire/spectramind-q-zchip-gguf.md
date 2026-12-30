# shafire/SpectraMind-Q-ZChip-GGUF

## Resumen
SpectraMind-Q-ZChip-GGUF es la distribucion cuantizada en formato GGUF del modelo SpectraMind-Q-ZChip Fit 3, un ajuste fino del modelo base chino-ingles SpectraMind-Q, a su vez derivado de la arquitectura Qwen4 en configuracion mixta de expertos. Lo desarrolla shafire (Shafaet Brady Hussain), autor independiente vinculado a TalkToAI y a los proyectos ZChip y ZMath. El modelo se presenta como un modelo en ingles de respuesta corta orientado a matematicas y razonamiento logico, con mejoras frente al modelo base en paneles de evaluacion internos.

La relevancia practica del lanzamiento radica en su paquete de distribucion: incluye un ejecutable nativo para Windows x64 (ZChip.exe) que incorpora un calculador simblico llamado ZMath, un conjunto de ficheros GGUF con cuantizaciones mixtas de imatrix (UD) y enlaces BitTorrent. La intencion del autor es ofrecer una ejecucion completamente local sin necesidad de Python, API keys ni instalacion separada de dependencias.

El modelo se ofrece bajo licencia Apache 2.0, con tags que indican soporte para llama.cpp, Vulkan, LoRA y arquitecturas MoE de Qwen4, aunque la documentacion disponible no detalla la configuracion exacta de parametros por defecto ni la longitud de contexto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (etiqueta Qwen4), con adaptador LoRA de rango 8 en atencion |
| Parametros totales | no disponible (solo se cita "35B-A3B" en el titulo, sin confirmacion en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ3_S, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_M |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base SpectraMind-Q es un ajuste fino sobre una arquitectura Qwen4 en configuracion mixture-of-experts, tal como se desprende de las etiquetas "qwen4" y "mixture-of-experts" de la model card. La variante Fit 3 anade un adaptador LoRA de rango 8 restringido a las capas de atencion, segun el autor, entrenado con "output scales learned from simulated three-qubit circuits". Esta ultima descripcion, junto con las menciones a ZChip y ZMath, apunta a un esquema de ajuste experimental inspirado en simulacion cuantica, aunque no se proporcionan detalles del dataset de entrenamiento, numero de tokens, composicion ni procesamiento posterior (RLHF/DPO).

La documentacion suministrada indica que, sobre 200 preguntas reutilizadas, el adaptador de atencion corrigio 14 respuestas y perdio cuatro respecto al modelo padre, y que las escalas derivadas de la simulacion ZChip modificaron dos respuestas sin cambiar su calificacion. No se informa de innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto en ingles con foco en respuestas cortas.
- Razonamiento logico y matematicas, respaldado por el calculador ZMath integrado en la aplicacion ZChip (que resuelve expresiones aritmeticas como `38 * 57` antes de cargar el modelo).
- "Quantum-simulation" como etiqueta de categoria, aunque probablemente se refiere a la metodologia de ajuste mas que a capacidades fisicas del modelo.
- Conversaciones de tipo "conversational", segun los tags.
- Compatible con runtimes llama.cpp que soporten la arquitectura Qwen4 y su plantilla de chat.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo "thinking".

## Casos de uso
- Resolucion de problemas aritmeticos y algebraicos basicos en local: gracias al modulo ZMath embebido en la aplicacion ZChip, sumas, productos o porcentajes se resuelven sin pasar por el modelo, y el modelo solo interviene en interpretacion o explicacion de problemas.
- Prototipado de asistentes matematicos en entornos educativos sin conexion: el paquete portable para Windows permite ejecutar el modelo en aulas o laboratorios sin infraestructura de nube.
- Evaluacion interna de tecnicas de ajuste LoRA: los datos publicados por el autor (mejora de 27/80 a 36/80 en paneles de matematicas y logica, y de 142 a 152 sobre 200 preguntas) sirven como referencia reproducible para comparar adaptadores de bajo rango en Modelos MoE.
- Distribucion por BitTorrent de checkpoints grandes: los ficheros .gguf acompanados de .torrent y magnet links permiten replicar el modelo sin depender exclusivamente de la infraestructura de Hugging Face, util en entornos con ancho de banda limitado o inestable.
- Despliegue en CPU via llama.cpp con cuantizaciones UD-IQ3_S (30,13 GB) o UD-Q2_K_XL (27,94 GB) como alternativa a la inferencia en GPU cuando la VRAM disponible sea insuficiente.
- Experimentos de investigacion sobre escalado de salida basado en circuitos simulados de tres qubits, citados en la documentation del autor como linea de trabajo de ZChip.

## Benchmarks y rendimiento
La unica informacion publicada en la model card son resultados internos:

| Evaluacion | Modelo padre | Fit 3 |
|---|---|---|
| Replay 200 preguntas (exact scoring) | 142/200 | 152/200 |
| Paneles de matematicas y logica (3 paneles) | 27/80 | 36/80 |

No se han publicado resultados de benchmarks estandar reconocidos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Cuantizaciones disponibles y tamanos de fichero: UD-IQ3_S (30,13 GB), UD-Q2_K_XL (27,94 GB), UD-Q3_K_XL (31,14 GB) y UD-Q4_K_M (35,44 GB). El tamano total del repositorio es de 311,2 GB, lo que incluye todos los ficheros, ademas de los torrents y el ZIP portable.
- El titulo del modelo menciona "35B-A3B", lo que sugiere unos 35.000 millones de parametros totales y alrededor de 3.000 millones activos, aunque la informacion disponible no lo confirma explicitamente.
- Con cuantizaciones de 28 a 35 GB, el modelo no cabe en GPU de consumo en su totalidad a partir de una RTX 4090 (24 GB de VRAM), salvo que se use descarga parcial a RAM con llama.cpp o se recurra a cuantizaciones mas agresivas no listadas.
- Para inferencia completamente cargada en GPU son necesarios al menos dos RTX 4090, una A6000 (48 GB) o una A100/H100.
- Despliegue recomendado: llama.cpp con soporte para la arquitectura Qwen4 y su plantilla de chat; la aplicacion ZChip para Windows x64 incorpora su propio runtime.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind-Q-ZChip Fit 3 (este) | ~35B totales segun titulo, no confirmado | no disponible | 152/200 (panel interno) | Apache 2.0 | GGUF en HF + torrent + ZIP Windows |
| Modelo padre SpectraMind-Q | no disponible | no disponible | 142/200 (panel interno) | no disponible | Hugging Face |
| Otros modelos Qwen4 MoE | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de matematicas GGUF (p. ej. DeepSeek-Math distills, Qwen-Math) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar de forma fiable frente al modelo padre del propio autor.

## Limitaciones y advertencias
- Modelo documentado solo para ingles; el comportamiento en castellano o en otros idiomas no esta evaluado.
- No se describe sexo, composicion ni proceso de entrenamiento, por lo que los sesgos no son verificables.
- Riesgo de alucinacion no cuantificado: la documentacion insiste en que las comprobaciones de integridad solo cubren pesos y niveles de salida, no la veracidad de las respuestas.
- La longitud de contexto no se especifica; no se debe asumir una ventana larga.
- Aunque la licencia es Apache 2.0, la aplicacion ZChip y los enlaces de distribucion implican una dependencia del autor; los usuarios que elijan un runtime generico (llama.cpp) pierden las comprobaciones de integridad.
- Los benchmarks presentados son internos y sobre conjuntos pequenos (200 preguntas y 80 items), insuficientes para extrapolar rendimiento general.
- El tamano del repositorio (311 GB) puede desincentivar el despliegue; conviene descargar solo el fichero cuantizado necesario.
- Modelo con 1 solo "like" pese a 31.026 descargas: la adopcion comunitaria documentada es muy baja, lo que dificulta encontrar soporte.

## Enlaces
- Pagina del modelo: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF
- Modelo base: https://huggingface.co/shafire/SpectraMind-Q
- Aplicacion Windows x64 (ZMath): https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/resolve/main/ZChip-Windows-x64.zip?download=true
- ArtICULO/paper (PDF): https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/blob/main/paper.pdf
- Texto accesible: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/blob/main/paper.md
- Checksums: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/blob/main/SHA256SUMS
- Magnet links: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF/raw/main/torrents/MAGNETS.txt
- Comparativa de textos y respuestas: https://talktoai.org/research/spectramind-q-zchip-fit-3/
- Sitio TalkToAI: https://talktoai.org/
- Proyecto ZChip: https://github.com/ResearchForumOnline/ZChip
- Proyecto ZMath Code: https://github.com/ResearchForumOnline/ZMath-Code
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
