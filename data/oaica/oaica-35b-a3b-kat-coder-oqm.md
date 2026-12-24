# oaica/oaica-35b-a3b-kat-coder-oqm

## Resumen

OAICA 35B-A3B KAT-Coder es una variante empaquetada y cifrada del modelo KAT-Coder-V2.5-Dev, derivado a su vez de Qwen3.6-35B-A3B. Lo publica el usuario oaica en Hugging Face y lo distribuye como un contenedor propietario `.oqm` de 34,08 GB dividido en ocho partes de 4 GiB. El modelo combina una arquitectura Mixture of Experts (235B nominales con 3B activos en la denominacion 35B-A3B, segun la nomenclatura del autor) con una torre de vision integrada y soporte nativo de tool calling.

La propuesta resulta relevante para desarrolladores que necesitan un modelo de codigo con ventana de contexto muy grande: 262.144 tokens nativos ampliables a 1.048.576 mediante YaRN x4 en tiempo de ejecucion sin cambiar los pesos. El autor reporta una prueba de recuperacion tipo needle con 948.915 tokens resuelta en 626 segundos, y otra de 336.916 tokens en 113 segundos.

A diferencia de las publicaciones habituales de modelos abiertos, este checkpoint no expone pesos en safetensors ni GGUF: se entrega cifrado, con bloqueo por clave (key id 10, licencia gestionada con arrendamiento) y requiere un servidor propietario `oaica_server` con una `OAICA_LICENSE_KEY` para arrancar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (denominacion 35B-A3B, base Qwen3.6), con fusion de LoRA de tool-calling y torre de vision Qwen3.6 embebida |
| Parametros totales | 35B segun la denominacion del modelo (11.000 millones aproximados no verificables en la info disponible; cifra exacta no disponible) |
| Parametros activos | 3B segun la denominacion (cifra oficial no disponible) |
| Longitud de contexto | 262.144 tokens nativos; 1.048.576 con YaRN x4 en runtime |
| Tipos de cuantizacion | No disponible; KV cache configurable en FP4, F16 e I8 mediante variables de entorno |
| Idiomas soportados | No disponible |
| Licencia | other (BizTransit Sdn Bhd, 891234-X) — contenedor shareware con clave obligatoria |
| Formato de pesos | Contenedor `.oqm` cifrado, 8 partes de 4 GiB (`part-000` a `part-007`), tokenizer TOK1 |

## Arquitectura y entrenamiento

El modelo se presenta como KAT-Coder-V2.5-Dev (Qwen3.6-35B-A3B base) fusionado mediante LoRA de tool-calling, con torre de vision Qwen3.6 incrustada y tokenizer TOK1. La arquitectura de partida es un transformer Mixture of Experts con 35B parametros totales y 3B activos por token, segun la convencion A3B.

No se detallan en la model card los datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni detalles de la fusion. Tampoco se describe el proceso de cifrado del contenedor mas alla de la clave (key id 10) y del esquema de licencia con arrendamiento. La innovacion operativa destacable es la extension de contexto YaRN x4 aplicable en tiempo de ejecucion sin reescritura de pesos, mas la comprobacion de integridad mediante SHA-256 por parte y por fichero completo tras concatenar con `cat`.

## Capacidades

- Generacion de codigo y asistencia en lenguajes de programacion, con especial enfasis en tareas de programacion derivadas del linaje KAT-Coder.
- Tool calling / function calling: el autor verifica `finish_reason=tool_calls` con una llamada real `get_weather({"city":"Kuala Lumpur"})`.
- Vision: torre Qwen3.6 embebida, con una transcripcion "OAICA VISION 42" verificada sobre el contenedor cifrado.
- Contexto largo aplicable a analisis de repositorios completos o documentos extensos gracias a 262.144 tokens nativos, ampliables a 1.048.576 con YaRN.
- Soporte de agentes y razonamiento multipaso por combinacion de tool calling y ventana extendida.
- Capacidad multilingue: no confirmada en la informacion disponible.

## Casos de uso

- Auditoria de repositorios completos: la ventana de 262.144 tokens permite cargar arboles de proyecto enteros con sus ficheros clave y pedir revisiones de seguridad o refactors cruzados; con YaRN x4 se pueden abordar monorepos mayores con una sola pasada.
- Agentes de automatizacion con herramientas externas: el modelo esta entrenado y fusionado explicitamente para tool calling, por lo que encaja como planificador dentro de un bucle de agentes que invoca APIs mediante JSON, siempre que el backend `oaica_server` resuelva la licencia.
- Analisis de imagenes tecnicas: la torre de vision integrada sirve para interpretar capturas de interfaz, diagramas de arquitectura o fotos de errores en pantalla y traducirlas a codigo o texto estructurado.
- Asistente de programacion con contexto normativo: el caso documentado en la model card (consulta `get_weather` con Bukit Jalil) ilustra la integracion con API locales para entornos de desarrollo empresarial en region malasia.
- Extraccion de informacion de documentos muy largos: la prueba needle de 948.915 tokens en 626 segundos demuestra viabilidad para localizar evidencias en contratos, expedientes o registros extensos; su uso en produccion requerira GPU con al menos 80 GB.
- Generacion asistida de codigo en pipelines de CI/CD: con el check de `finish_reason` y el formato de llamadas a herramientas se puede integrar en revisiones automatizadas o generacion de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento en contexto largo son los del autor: recuperacion de un needle de 948.915 tokens en 626 s y de 336.916 tokens en 113 s.

## Requisitos de hardware

- Contexto completo de 1M: la model card indica explicitamente que requiere al menos 80 GB de memoria GPU, en linea con un modelo de 35B parametros con KV cache FP4/F16/I8 configurable.
- Contexto nativo de 262k: no se publica cifra exacta; con 35B parametros y KV cache configurable hace falta al menos una GPU de clase datacenter (A100 80 GB, H100 80 GB) o varias consumer.
- GPU consumer: no se garantiza ejecucion comoda, dado el tamano y el cifrado exclusivo `.oqm`; no hay GGUF ni safetensors en el repo que permitan cuantizar a 4 bits en una RTX 4090.
- Despliegue: exclusivamente mediante `oaica_server` (propietario) y contenedor `.oqm`; no hay soporte oficial de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles, salvo los tiempos de la prueba needle mencionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| OAICA 35B-A3B KAT-Coder `.oqm` | 35B (3B activos, segun denominacion) | 262k nativos, 1M con YaRN | other, shareware con clave | Cifrado `.oqm`, solo `oaica_server` |
| Qwen3.6-35B-A3B base | 35B (3B activos) | 262k segun el autor | no verificada en esta ficha | Safetensors en Hugging Face (fuera de esta ficha) |
| KAT-Coder-V2.5-Dev | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas queda limitada porque no se han publicado pesos abiertos ni benchmarks del modelo empaquetado. El dato diferencial frente a la base Qwen3.6 es la fusion del LoRA de tool calling, la torre de vision y el contenedor cifrado con licencia gestionada.

## Limitaciones y advertencias

- Sin pesos verificables: el contenedor `.oqm` esta cifrado y solo se puede inspeccionar su integridad (SHA-256 de cada parte y del fichero concatenado en la model card), no sus tensores.
- Dependencia de licencia: la licencia BizTransit Sdn Bhd exige una `OAICA_LICENSE_KEY` y un `oaica_server` para arrancar; no es un modelo libre para uso comercial sin acuerdo previo.
- Idiomas y sesgos: no se publica informacion sobre cobertura linguistica ni evaluaciones de sesgo; se debe asumir un comportamiento de la base Qwen3.6 sin garantias adicionales.
- Riesgo de alucinacion: no hay evaluaciones de fiabilidad ni de codigo publicado; el uso en produccion requiere validacion humana.
- Formato propietario: la ausencia de safetensors o GGUF impide el despliegue en stacks habituales (vLLM, llamacpp, transformers) y bloquea la cuantizacion estandar.
- Hardware: la ventana de 1M exige 80 GB o mas de memoria GPU; el uso a 262k en hardware consumer no esta soportado explicitamente.
- Repositorio sin traccion: 0 descargas y 0 likes a la fecha de alta; no hay comunidad ni reportes independientes que confirmen rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-kat-coder-oqm
- Model card fuente (incluida en la pagina anterior, con hashes y comandos de servicio)
- Repositorios, papers y demos adicionales: no disponibles en la informacion proporcionada
