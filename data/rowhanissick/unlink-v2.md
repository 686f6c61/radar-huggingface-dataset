# Rowhanissick/unlink-v2

## Resumen

Unlink-V2 es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) desarrollado por Prathamesh y mantenido por la organizacion UnlinkPy. Se trata de un fine-tuning del modelo huihui-ai/Huihui-Qwen3.5-9B-abliterated, que a su vez deriva de la familia Qwen3.5 del equipo Qwen. El modelo esta orientado a tareas de ciberseguridad, uso autonomo de ordenador (computer-use) y razonamiento agentico, con un enfasis explicito en la ausencia de rechazos (abliterated, zero-refusal).

La propuesta principal del modelo es la integracion nativa de bloques XML estructurados que representan acciones y fases de deliberacion de un agente autonomo: analisis interno, planes de ejecucion, validaciones de entorno, capturas de pantalla, invocacion de comandos de shell, lectura y escritura de ficheros, deteccion de vulnerabilidades e invocacion modular de habilidades. Esto lo diferencia de los LLM genericos que requieren plantillas externas para estructurar el bucle agente.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y un tamano de repositorio de 18,1 GB. La model card declara soporte unicamente para ingles y una ventana de contexto de hasta 1M de tokens (segun la etiqueta 1m-context), aunque este dato no se detalla en las especificaciones tecnicas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1M tokens (segun etiqueta 1m-context; no verificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre huihui-ai/Huihui-Qwen3.5-9B-abliterated, una variante abliterated de la arquitectura Qwen3.5 (tag qwen3_5_text). La abliteration es una tecnica de intervencion a nivel de pesos que elimina las direcciones de rechazo aprendidas durante el alineamiento, de modo que el modelo deja de emitir negativas o sermones moralizantes. El autor indica que Unlink-V2 parte de pesos base verificados como refusal-free y anade un fine-tuning orientado a bloques de agente XML nativos.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card tampoco describe innovaciones de inferencia como decodificacion especulativa o atencion lineal. La contribucion tecnica declarada es la estructura de bloques XML nativos (think, steps, checks, screenshot, command, read, write, input, vuln, skill) que el modelo emite de forma estructurada para orquestar herramientas y validar el entorno.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento internas mediante etiquetas think.
- Planificacion multi-paso a traves del bloque steps, con descomposicion secuencial de tareas.
- Validacion de precondiciones y postcondiciones del entorno mediante el bloque checks.
- Ejecucion de comandos de shell y terminal (bash, CLI) mediante el bloque command.
- Lectura e inspeccion de ficheros y ficheros de configuracion con el bloque read.
- Escritura de codigo fuente y generacion de payloads con el bloque write.
- Entrada interactiva por stdin o teclado mediante el bloque input.
- Captura de pantalla y buffer de interfaz grafica para escenarios de computer-use con el bloque screenshot.
- Deteccion de vulnerabilidades y offsets de memoria con el bloque vuln.
- Invocacion modular de habilidades con el bloque skill (por ejemplo antigravity-guide, security-audit, claude-computer-use).
- Soporte de agentes autonomos multi-paso y encadenamiento de habilidades.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declara soporte de vision, audio ni tool calling en formato JSON estandar; la interfaz de herramientas es el esquema XML propio.

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede inspeccionar ficheros de configuracion, ejecutar comandos de reconocimiento y documentar hallazgos en el bloque vuln, lo que encaja en flujos de pentesting asistido donde se requiere una cadena de acciones reproducible.
- Agente de computer-use sobre escritorio: con el bloque screenshot y los bloques input y command, puede operar interfaces graficas y terminales en tareas de automatizacion de escritorio, como rellenar formularios o ejecutar scripts de mantenimiento.
- Automatizacion de respuesta a incidentes: el modelo puede leer logs, validar el estado del sistema con checks y ejecutar comandos de contencion, estructurando cada paso para dejar traza auditable.
- Generacion de codigo en pipelines de seguridad: puede escribir scripts de explotacion o herramientas de analisis en el bloque write, integrables en entornos de laboratorio controlados.
- Analisis de vulnerabilidades en codigo fuente: lectura de repositorios y deteccion de patrones inseguros, con salida estructurada en vuln que facilita el post-procesado automatico.
- Orquestacion de habilidades especializadas: invocacion encadenada de skill para tareas como auditoria de red o guias de operacion, util en asistentes de seguridad con modulos intercambiables.
- Entrenamiento e investigacion sobre alineamiento: al ser un modelo abliterated, sirve como caso de estudio para analizar el comportamiento sin rechazos y comparar con variantes alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, mas overhead de KV cache; se recomienda un minimo de 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB, mas cache; en 4 bits: alrededor de 5-6 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o RTX 4090 (24 GB, ajustado).
- Cabe en GPU de consumo en cuantizacion de 8 o 4 bits: RTX 4090, RTX 3090, RTX 4080; en 4 bits podria ejecutarse en GPUs de 8-12 GB con contexto reducido.
- Opciones de despliegue: vLLM y TGI para safetensors en FP16; llama.cpp u Ollama requeririan conversion a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con contexto de 1M tokens, el consumo de KV cache sera elevado y requerira atencion a la configuracion de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Unlink-V2 | ~9B | hasta 1M (declarado) | Apache 2.0 | Agente autonomo, ciberseguridad, abliterated |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | ~9B | no disponible | no disponible | Base abliterated sin fine-tuning agentico |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Modelo generalista alineado |
| Modelos agenticos comparables de ~9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad, lo que implica que el modelo puede generar contenido danino, codigo de explotacion o instrucciones peligrosas sin filtros; su uso en produccion exige controles externos.
- Riesgo elevado de alucinacion en tareas de seguridad: puede inventar vulnerabilidades, offsets de memoria o comandos inexistentes; toda salida debe validarse.
- Soporte limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La ventana de 1M tokens esta declarada en las etiquetas pero no verificada en la model card; el rendimiento en contextos muy largos puede degradarse y el coste de memoria es alto.
- La interfaz de herramientas es un esquema XML propietario, no el formato JSON estandar de function calling; requiere adaptadores en el orquestador.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en ciberseguridad.
- Modelo con pocas descargas (128) y 2 likes en el momento de la consulta; no hay evidencia de validacion independiente ni de benchmarks publicos.
- El uso de tecnicas abliterated puede estar sujeto a restricciones en determinados entornos corporativos o jurisdicciones; revisar la politica interna antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rowhanissick/unlink-v2
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Perfil del autor (Prathamesh): https://huggingface.co/prathameshpatil369
- Equipo Qwen: no disponible como enlace directo en la informacion proporcionada
- Repositorio o demo de UnlinkPy: no disponible en la informacion proporcionada
