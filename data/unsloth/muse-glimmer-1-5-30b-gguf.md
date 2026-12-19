# unsloth/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5-30B es un modelo multimodal de pesos abiertos desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parametros que acepta texto, imagen y video como entrada y produce texto como salida, orientado a programacion agentica y ejecucion local de agentes de IA. La ficha que nos ocupa es la cuantizacion GGUF publicada por Unsloth, pensada para inferencia local con llama.cpp y Unsloth Desktop.

La version 1.5 mantiene el tamano de parametros de Muse Glimmer 1.0 pero incorpora entrada de video y una ventana de contexto de 1.048.576 tokens, lo que permite mantener en una misma conversacion multiples archivos fuente, registros de pruebas y resultados de herramientas. El modelo anade razonamiento controlable con cuatro niveles (`low`, `medium`, `high` y `xhigh`, siendo `xhigh` el valor por defecto) y capacidades de llamada a herramientas y planificacion multi-paso.

Su relevancia actual radica en que ofrece capacidades de agente de codigo con contexto de un millon de tokens en un modelo denso de 30B que, segun las estimaciones de Unsloth, cabe en 12-14 GB de RAM/VRAM con cuantizacion dinamica de 2 bits y en unos 17 GB con 4 bits, lo que lo situa al alcance de equipos de consumo y estaciones de trabajo con GPU unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador visual) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinamico Unsloth v3.1 en 2, 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de la version original en safetensors) |

Datos adicionales de arquitectura: dimension oculta de 6656, 52 capas, patron de atencion `[Local, Local, Local, Global]` repetido con ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia de 19.968, codificacion posicional RoPE (theta = 500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen. El codificador de percepcion tiene ~1,8B de parametros, 50 capas, anchura 1536 y tamano de parche 14. Fecha de corte de conocimiento: 28 de febrero de 2026.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un codificador visual ViT-G/14 de unos 1,8B de parametros acoplado al modelo de lenguaje. La atencion alterna tres capas locales con ventana deslizante de 2048 tokens y una capa global, patron que reduce el coste computacional en secuencias muy largas manteniendo acceso global periodico. Las capas locales usan RoPE con theta de 500.000, y la atencion incorpora compuertas. La proyeccion de clave/valor con relacion GQA de 16:1 reduce el tamano de la cache KV, factor clave para sostener contexto de un millon de tokens en memoria local.

Los datos de entrenamiento proceden de fuentes multimodales publicas y de terceros, junto con informacion de productos y servicios de Meta, curados y enriquecidos por Meta y sus proveedores. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Entre las innovaciones destacadas por el autor figuran la entrada de video, el razonamiento controlable en cuatro niveles y la decodificacion especulativa en runtimes compatibles para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Programacion agentica: trabaja sobre un repositorio de codigo, escribe correcciones y ejecuta pruebas.
- Llamada a herramientas y funciones (tool calling) con planificacion secuencial y uso de resultados intermedios.
- Razonamiento multi-paso y ejecucion de agentes, con trazas de razonamiento mas cortas y menos pasos en tareas complejas segun Meta.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Contexto largo de 1.048.576 tokens para mantener archivos fuente, registros y resultados de herramientas en la misma conversacion.
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).
- Modo de razonamiento con etiquetas think y nivel de esfuerzo ajustable.

## Casos de uso

- Agente de codigo sobre repositorio completo: con 1M de tokens de contexto puede cargar varios archivos fuente, el historial de commits y los registros de pruebas, localizar un fallo, proponer un parche y ejecutar la suite de pruebas en un unico bucle de agente.
- Reproduccion de errores a partir de video: al aceptar grabaciones de pantalla, se le puede entregar un video del fallo junto con el codigo y pedirle una prueba que reproduzca el problema, util en equipos de QA y soporte de desarrollo.
- Asistente de terminal y automatizacion de tareas de sistema: su rendimiento en Terminal-Bench 4.1 (34,9 frente a 0,5 de la version 1.0) lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y deciden el siguiente paso.
- Analisis de documentacion tecnica extensa: la ventana de 1M tokens permite resumir o consultar manuales, especificaciones y registros de incidencias completos sin trocear el material.
- Despliegue local en estacion de trabajo: con cuantizacion dinamica de 4 bits (~17 GB de RAM/VRAM) puede ejecutarse en una GPU de consumo de gama alta o en un Mac con memoria unificada, para desarrollo sin dependencia de la nube.
- Automatizacion de pipelines de integracion continua: mediante tool calling puede invocarse desde un orquestador para revisar diferencias de codigo, ejecutar comandos y devolver diagnosticos estructurados.
- Atencion tecnica asistida por imagen: al aceptar capturas de pantalla o video, puede diagnosticar errores de interfaz o de configuracion a partir de evidencia visual.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5-30B | Muse Glimmer 1.0-30B |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar. Los unicos datos numericos de rendimiento proporcionados por Meta en la model card son los de Terminal-Bench 4.1.

## Requisitos de hardware

- VRAM/RAM estimada con GGUF dinamico Unsloth (chats cortos, segun estimaciones basadas en Muse Glimmer 1.0): 2 bits 12-14 GB; 3 bits 14-15 GB; 4 bits 17 GB; 6 bits 20-22 GB; 8 bits 34 GB.
- Unsloth recomienda empezar por la cuantizacion dinamica de 4 bits para 18 GB de RAM/VRAM o la de 2 bits para 12-14 GB.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB de VRAM (por ejemplo, gama RTX 4080/4090) usando 2 o 4 bits; en Mac con memoria unificada sumando RAM y VRAM.
- GPU de centro de datos (A100, H100) soportadas para cuantizaciones mayores o contexto completo; no se proporcionan cifras especificas de rendimiento por GPU.
- Opciones de despliegue: llama.cpp (se requiere una compilacion compatible con el archivo `mmproj` de la version 1.5 para imagen y video), Unsloth Desktop, y runtimes compatibles con GGUF; la model card menciona decodificacion especulativa en runtimes soportados.
- Contexto: empezar con 8192 tokens para chats cortos; el contexto completo de 1M exige mucha mas memoria. Dejar margen para la cache KV y el proyector visual al usar imagen o video.
- Latencia y throughput: no disponible. Si los pesos superan la memoria disponible, el volcado a disco ralentiza la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5-30B | ~29,6B denso | 1.048.576 | Texto, imagen, video | Apache 2.0 | Pesos abiertos (HF) |
| Muse Glimmer 1.0-30B | ~29,6B denso | no disponible en la informacion | Texto e imagen (sin video) | Apache 2.0 | Pesos abiertos (HF) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion proporcionada es frente a Muse Glimmer 1.0: mismo tamano de modelo, misma huella de hardware esperada en igual cuantizacion y contexto, pero la 1.5 anade video, contexto de 1M+ tokens y una mejora de 0,5 a 34,9 en Terminal-Bench 4.1. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el entrenamiento incluye datos de productos y servicios de Meta, lo que puede introducir sesgos no declarados.
- Riesgo de alucinacion: no se cuantifica; como en cualquier modelo de lenguaje, las salidas deben verificarse, especialmente en tareas de codigo y ejecucion de herramientas.
- Idiomas soportados: no disponibles; no hay garantia documentada de rendimiento multilingue.
- Contexto: aunque la ventana es de 1M tokens, el contexto completo requiere mucha memoria y puede provocar volcado a disco y ralentizacion; se recomienda empezar con 8192 tokens.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero deben cumplirse las condiciones de la licencia.
- Requisitos de runtime: imagen y video exigen una compilacion compatible de llama.cpp y el archivo `mmproj` de la version 1.5; sin ellos, la entrada multimodal no funciona.
- Las estimaciones de RAM/VRAM se basan en Muse Glimmer 1.0 y en chats cortos; deben comprobarse los tamanos reales de los archivos GGUF antes de descargar.
- Fecha de corte de conocimiento: 28 de febrero de 2026; el modelo no conoce informacion posterior.
- La ficha corresponde a una cuantizacion de terceros (Unsloth), no a los pesos originales de Meta; la precision puede diferir de la version en safetensors.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de archivos GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuracion del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Guia de Unsloth para Muse Glimmer 1.5: https://unsloth.ai/docs/models/muse-glimmer
- Documentacion de GGUF dinamicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Compilacion de llama.cpp con soporte multimodal: https://github.com/ggml-org/llama.cpp/pull/35153
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
