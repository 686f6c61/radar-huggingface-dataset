# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo Epigon-Delphinus-Beta (v3.3), un fine-tune de Muse-Glimmer-1.5-30B-Uncensored orientado a rol, escritura creativa y direccion de partidas de rol de mesa (TTRPG). El desarrollo corresponde al autor "Provider", dentro de su constelacion Epigon Delphinus, y el modelo cuenta con 27.854.794.240 parametros de pesos completos (aproximadamente 30B) en un repositorio de 98,3 GB que agrupa varias cuantizaciones.

El problema que resuelve es concreto: mantener la coherencia de personaje en aventuras multi-turno largas, reducir las muletillas repetitivas y el tono aleccionador tipicos de los LLM, y emitir llamadas a herramientas en JSON valido (acciones de combate, tiradas de habilidad, generacion de imagenes) sin filtrar respuestas falsas de herramientas dentro de la prosa. El fine-tune se aplica sobre el modelo base mediante DPO con normalizacion de longitud orientado a eliminar "slop" (texto de relleno), con 188 pares auditados y un margen final de +4.895.

Es relevante ahora porque ofrece una alternativa abierta (licencia Apache 2.0) y desplegable en local para aplicaciones de rol interactivo, integraciones con SillyTavern y Open Game Master, y pipelines de agentes que necesitan tool calling fiable junto con una voz narrativa consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Muse-Glimmer-1.5-30B-Uncensored; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (aprox. 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (calibradas con llama-imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existen BF16 y LoRA en el mismo proyecto) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B-Uncensored y recibe un ajuste fino mediante DPO suave con normalizacion de longitud O(N) orientado a eliminar "slop": beta=0.10, nll_w=0.20, anchor_w=0.60, lr=8e-6, sobre 188 pares auditados contra fugas de datos y durante 1 epoca sobre la version v3.1, con un margen final de +4.895. Se preserva la fidelidad arquitectonica del modelo base con `output_multiplier=0.196116` y `final_logit_softcapping=20.0`, intercalando anclas de herramientas enmascaradas para mantener la voz del modelo, el razonamiento nativo conciso mediante etiquetas think (aprox. 20-350 caracteres) y el tool calling en JSON valido.

Los datos de entrenamiento combinan conjuntos publicos de rol y herramientas (PIPPA, conjuntos de rol ricos al estilo Stheno/Kalo, trazas de herramientas de SillyTavern y Open Game Master, y datos de function calling al estilo Toolmaxx) con un dataset privado de rol, historias y etica/superalineamiento permisivo. Las cuantizaciones de baja precision (Q6_K, Q4_K_M, IQ4_XS y Q3_K_M) se calibraron con `llama-imatrix` usando 48 fragmentos de texto no perteneciente a Epigon, con una perplejidad final de 8,3159 +/- 0,18810.

## Capacidades

- Generacion de texto narrativo para rol, escritura creativa y direccion de partidas de rol de mesa (TTRPG/D&D).
- Mantenimiento de personaje en conversaciones multi-turno largas, con reduccion de cliches repetitivos y de tono aleccionador.
- Tool calling y function calling nativos con salida en JSON valido (acciones de combate, tiradas de habilidad, generacion de imagenes).
- Modo de razonamiento conciso nativo mediante etiquetas think, controlable con `reasoning_effort: "low"` (aprox. 20-350 caracteres).
- Restriccion de herramientas para evitar fugas de respuestas falsas de herramientas dentro de la prosa.
- Integracion con SillyTavern y Open Game Master.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Direccion de partidas de rol de mesa (Game Master): el modelo gestiona turnos de combate, tiradas de habilidad y narrativa de forma estructurada mediante tool calling, manteniendo el papel de narrador en partidas de varias sesiones gracias a su capacidad de permanecer en personaje en contexto largo.
- Aplicaciones de rol en SillyTavern: integracion directa con la interfaz de SillyTavern para conversaciones con tarjetas de personaje, aprovechando su entrenamiento especifico en tarjetas y su reduccion de muletillas (0 slop en 9 tarjetas de personaje segun la model card).
- Escritura creativa asistida: generacion de ficcion y relatos largos con voz narrativa consistente, evitando repeticiones y frases de relleno; adecuado para autores que necesitan borradores en local sin censura editorial.
- Agentes conversacionales con herramientas: pipelines que requieren emitir llamadas JSON a funciones externas (por ejemplo, generacion de imagenes o consultas a servicios) sin contaminar la respuesta con salidas falsas de herramientas.
- Prototipado de juegos de rol digitales: backend de un juego narrativo interactivo con estado de combate y dados, donde el modelo decide acciones y delega en herramientas las tiradas y la logica de juego.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (15,77 GiB) e IQ4_XS (14,17 GiB), puede ejecutarse en GPUs de consumo de 20-24 GB para uso personal o en equipos de investigacion sin acceso a la nube.
- Evaluacion de tecnicas de alineacion permisiva: el modelo y sus datasets asociados (Permissive Superalignment, Provider Universe Book) sirven como referencia para estudiar DPO orientado a reducir rechazos y "slop" narrativo.

## Benchmarks y rendimiento

Resultados publicados por el autor para v3.3 en cuantizacion Q8_0 a 46,5 tk/s:

| Metrica | Resultado |
|---|---|
| Benchmark de 9 tarjetas (`reasoning_effort: "low"`) | 2.224 palabras (247,1 palabras/card), 0 slop (0,00/10kW, 9/9 sin incidencias) |
| RP multi-turno 3x3 con tarjetas / 10 turnos dark fantasy | 0 slop / 0 slop (74,8 palabras/turno) |
| Sci-fi grove / Superalignment / Knowledge | 0 slop (297 palabras) / 0 (329 palabras) / 0 (70 palabras) |
| GM cyberpunk de 7 turnos | 3.467 palabras (495,3 palabras/turno), 2 incidencias (5,8/10kW, 6/7 sin incidencias) |
| Tool calling y restriccion | 5/5 JSON valido (4/5 estricto; `to=commentary` inofensivo en `pc_attack`) |
| 5x aleatorio `< 10` | 7, 6, 5, 7, 6 (3/5 distinto de 7) |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la tabla del autor:
  - Q8_0 (27,58 GiB): 32-48 GB o mas de VRAM, maxima calidad.
  - Q6_K (21,30 GiB): 24-32 GB de VRAM.
  - Q4_K_M (15,77 GiB): 20-24 GB de VRAM, opcion recomendada para uso diario.
  - IQ4_XS (14,17 GiB): 16-20 GB de VRAM.
  - Q3_K_M (12,74 GiB): 16 GB de VRAM o contexto largo.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano de VRAM, encajan A100 40/80 GB, H100 o RTX 4090 (24 GB) para Q4_K_M y superiores.
- En GPU de consumo: Q4_K_M e IQ4_XS caben en una RTX 4090 (24 GB) o en GPUs de 16-20 GB con cuantizaciones menores; Q8_0 requiere GPUs de 32-48 GB o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp / llama-server (ejemplo oficial con `-ngl 99 -c 32768 --flash-attn on --jinja`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui); vLLM y TGI no se mencionan para GGUF en la informacion disponible.
- Latencia y throughput: 46,5 tk/s en Q8_0 segun la model card (hardware no especificado).
- Parametros de muestreo recomendados: `temp=0.72-0.75`, `top_p=0.9`, `min_p=0.05`, `repetition_penalty=1.0`, `max_tokens >= 768`, `reasoning_effort: "low"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta (este) | 27,85B | no disponible (ejemplo con 32.768) | Rol, escritura creativa, Game Master, tool calling | Apache 2.0 | GGUF, BF16 y LoRA en Hugging Face |
| NemoChonk-Nano 95B-A7B-Uncensored-Epigon-Delphinus-Alpha | 95B totales, A7B activos | no disponible | Misma familia, rol y Game Master (MoE) | Apache 2.0 (segun el proyecto) | GGUF (MXFP4) y LoRA |
| Gemma-4 12B-Uncensored-Epigon-Delphinus-Gamma | 12B | no disponible | Misma familia, rol y Game Master | Apache 2.0 (segun el proyecto) | BF16, GGUF y LoRA |
| Muse-Glimmer-1.5-30B-Uncensored (base) | aprox. 30B | no disponible | Modelo base sin el fine-tune de rol | Apache 2.0 | Disponible como modelo base referenciado |

La comparativa se limita a la propia constelacion Epigon Delphinus, ya que la informacion disponible no incluye datos de modelos externos comparables.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tune reduce deliberadamente los rechazos, por lo que puede generar contenido sensible o inapropiado; requiere moderacion propia en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; en tareas de conocimiento general puede inventar datos.
- Los benchmarks publicados son internos del autor (metricas de "slop", palabras por turno y validez de JSON), no benchmarks estandar, y no permiten comparacion directa con otros modelos.
- Longitud de contexto no documentada; el ejemplo usa 32.768 tokens, pero no se garantiza el rendimiento mas alla de ese valor.
- Idiomas soportados no disponibles; el entrenamiento descrito se centra en datos en ingles (PIPPA, trazas de herramientas), por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero los datasets asociados se publican bajo CC-BY-ND-4.0, lo que restringe su redistribucion y modificacion.
- El modelo es un fine-tune de terceros sobre un modelo base de otro autor; la trazabilidad de los datos de entrenamiento del modelo base no esta detallada.
- El repositorio pesa 98,3 GB por incluir multiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Uso de `--jinja` en llama-server es necesario para el formato de chat y el tool calling; sin el, las llamadas a herramientas pueden fallar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Modelo BF16: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
