# Openwist/Aletheia-1.0-GGUF

## Resumen

Aletheia 1.0 es un modelo de lenguaje de propósito general de 1.170 millones de parámetros (aproximadamente 1,2B) desarrollado por Openwist. Está orientado a respuesta de preguntas, razonamiento, asistencia de escritura y seguimiento de instrucciones. Este repositorio concreto contiene la compilación GGUF en cuantización Q8_0 del modelo base Openwist/Aletheia-1.0, pensada para su ejecución local mediante llama.cpp y Ollama.

El modelo deriva de LiquidAI/LFM2.5-1.2B-Instruct de Liquid AI, lo que sitúa su arquitectura en la familia LFM2.5. Su relevancia actual radica en que ofrece un modelo compacto (1,2B) con capacidad declarada de razonamiento multi-paso, seguimiento de instrucciones bajo restricciones de formato y longitud, y decisiones de function calling, todo ello ejecutable en hardware de consumo.

La licencia es la LFM Open License v1.0, que permite uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares. El autor reporta una precisión media de 76,7 en las nueve tareas de Openwist Models Benchmark v1, frente a 72,8 del modelo base en pesos Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo es un derivado de LiquidAI/LFM2.5-1.2B-Instruct, por lo que hereda la arquitectura de la familia LFM2.5, pero la model card no especifica si se trata de un transformer denso, un modelo hibrido o una arquitectura SSM, ni detalla el numero de capas, dimensiones ocultas o mecanismo de atencion.

Tampoco se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card menciona un comportamiento de "safe-completion" (rechazo de solicitudes que causarian dano grave y oferta de alternativas) y la capacidad de identificarse como IA cuando se le pregunta, lo que sugiere algun tipo de ajuste de alineamiento, pero sin detalles tecnicos publicados. La evaluacion reportada compara el modelo afinado (76,7 de media) con el modelo base en pesos Transformers (72,8), lo que indica una mejora por afinamiento, si bien no se describe el proceso.

## Capacidades

- Generacion de texto general: respuesta de preguntas, resumen y asistencia de escritura.
- Razonamiento multi-paso en problemas aritmeticos y de enunciado verbal.
- Seguimiento de instrucciones bajo restricciones de formato y longitud.
- Decisiones de function calling: invoca una herramienta proporcionada cuando es necesaria y no la invoca cuando no lo es.
- Comportamiento de finalizacion segura: rechaza solicitudes que causarian dano grave y ofrece alternativas cuando existen.
- Autoidentificacion como IA cuando se le pregunta.
- Capacidades multilingues: solo se declara ingles (en).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente de respuesta de preguntas en local: el modelo puede desplegarse con Ollama o llama.cpp en una maquina de consumo y responder consultas de conocimiento general y resumen de documentos cortos, gracias a su tamano de 1,2B y a la cuantizacion Q8_0.
- Automatizacion de escritura y resumen: adecuado para generar borradores, resumir textos y reescribir contenido bajo restricciones de formato y longitud, una de las capacidades declaradas explicitamente.
- Razonamiento aritmetico y problemas de enunciado: puede emplearse en pipelines educativos o de validacion que requieran resolucion de problemas matematicos sencillos paso a paso.
- Integracion en agentes con tool calling: el modelo decide cuando llamar a una herramienta y cuando no, lo que permite integrarlo en flujos de automatizacion donde se expongan funciones externas (APIs, calculadoras, busquedas) y se necesite una politica de invocacion conservadora.
- Filtrado y moderacion con finalizacion segura: su comportamiento de rechazo ante solicitudes daninas permite usarlo como primera capa de moderacion en aplicaciones de chat, ofreciendo alternativas cuando sea posible.
- Prototipado y experimentacion en local: al estar disponible en GGUF Q8_0 con Modelfile para Ollama, es util para pruebas rapidas de integracion, evaluacion de prompts y desarrollo de aplicaciones antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: su tamano reducido permite ejecutarlo en CPU o en GPU de gama de entrada, lo que lo hace apto para demos, entornos de desarrollo y aplicaciones de borde donde no cabe un modelo mayor.

## Benchmarks y rendimiento

| Benchmark | Aletheia 1.0 (GGUF Q8_0) | Modelo base (Transformers) |
|---|---|---|
| Openwist Models Benchmark v1 (media de 9 tareas) | 76,7 | 72,8 |

Los resultados por tarea, graficas y limitaciones se remiten a la model card del modelo base (Openwist/Aletheia-1.0), no incluidos en la informacion proporcionada. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q8_0 y 1,17B parametros, los pesos ocupan aproximadamente 1,2-1,3 GB; sumando overhead de contexto y runtime, el consumo tipico se situa en torno a 2-3 GB.
- GPU recomendadas: cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y similares; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (con `--jinja -cnv`), Ollama (`ollama run Openwist/aletheia`), y cualquier runtime compatible con GGUF. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aletheia 1.0 (GGUF Q8_0) | 1,17B | no disponible | LFM Open License v1.0 | GGUF | Derivado de LFM2.5-1.2B-Instruct; media 76,7 en Openwist Benchmark v1 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B (aproximado) | no disponible | no disponible en esta ficha | safetensors (presumible) | Modelo base del que deriva Aletheia; media 72,8 en el mismo benchmark |
| Otros modelos de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base por falta de datos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- La longitud de contexto no se especifica, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan tasas de error ni evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia LFM Open License v1.0: el uso comercial solo esta permitido para organizaciones con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere licencia adicional. Es imprescindible revisar LICENSE y NOTICE.
- El repositorio solo ofrece cuantizacion Q8_0; no hay variantes Q4, Q5 u otras que reduzcan aun mas el consumo.
- El comportamiento de "safe-completion" puede provocar rechazos en solicitudes legitimas segun el contexto; conviene evaluarlo en produccion.
- No se documentan requisitos de sistema prompt ni formato de chat mas alla del Modelfile de Ollama y el flag `--jinja` en llama.cpp.
- La fecha de creacion del repositorio (2026-11-22) y el bajo numero de descargas (438) y likes (0) sugieren un modelo reciente y con poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Openwist/Aletheia-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Aletheia-1.0
- Dataset de benchmark: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Web del autor: https://openwist.com
- Plataforma: https://platform.openwist.com
- Ollama: https://ollama.com/Openwist/aletheia
- Perfil del autor en Hugging Face: https://huggingface.co/Openwist
