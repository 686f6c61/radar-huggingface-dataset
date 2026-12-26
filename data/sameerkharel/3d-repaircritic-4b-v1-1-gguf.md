# sameerkharel/3D-RepairCritic-4B-v1.1-GGUF

## Resumen

3D-RepairCritic-4B-v1.1 es un modelo de vision-lenguaje de 4.326.350.848 parametros (~4,3B) afinado sobre Qwen3.5-4B y especializado en evaluar escenas 3D: detecta defectos geometricos en renders y sugiere reparaciones, con integracion especifica para Blender mediante MCP. Lo desarrolla el usuario sameerkharel y se publica bajo licencia Apache 2.0. Esta ficha cubre su distribucion cuantizada en GGUF, con variantes Q4_K_M y Q8_0 mas un proyector de vision (`mmproj`) obligatorio para cargar la modalidad visual.

El modelo resuelve un problema concreto de los flujos de trabajo con Blender: convertir la inspeccion visual de una escena en una salida JSON estructurada y determinista (temperatura 0,0 en la configuracion recomendada) que un agente o herramienta MCP pueda consumir para aplicar reparaciones automaticas. Segun la model card, opera en tres modos: solo imagen sin telemetria, telemetria parcial con nombres de piezas y telemetria completa en modo Blender MCP.

Su relevancia radica en el rendimiento reportado sobre 200 escenas de test no vistas: frente al Qwen3.5-4B base, el F1 medio de defectos pasa del 12,0% al 89,2% en modo solo imagen y del 17,2% al 95,8% en modo telemetria completa, con falsos positivos en escenas limpias reducidos del 91,1% al 2,2% (y 0,0% en los modos con telemetria). Los artefactos GGUF ocupan 8,1 GB de repositorio y la model card indica que pueden ejecutarse en una GPU de 6 GB o en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Qwen3.5-4B; proyector de vision `mmproj` independiente |
| Parametros totales | 4.326.350.848 (~4,3B), segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (~2,8 GB), Q8_0 (~4,6 GB); proyector de vision en BF16 (`Qwen3.5-4B.BF16-mmproj.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp y Ollama), con archivo `mmproj` para vision |

## Arquitectura y entrenamiento

La model card no documenta en detalle la arquitectura interna ni el proceso de entrenamiento, mas alla de identificar Qwen3.5-4B como modelo base y describir un ajuste ("RepairCritic") orientado a la critica de escenas 3D. El repositorio incorpora un proyector de vision (`Qwen3.5-4B.BF16-mmproj.gguf`) que debe cargarse junto con los pesos del modelo para habilitar la entrada visual, lo que confirma una arquitectura vision-lenguaje con codificador visual separado. La inferencia se plantea con renderer y parser `qwen3.5`, lo que sugiere que el modelo produce contenido estructurado parseable.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni sobre innovaciones tecnicas especificas. Los datos que si aparecen en la model card son de evaluacion: 200 escenas de test no vistas, tres modos de telemetria y metricas de deteccion de defectos y falsos positivos. La configuracion recomendada fija `temperature 0.0`, coherente con una tarea de clasificacion y extraccion estructurada mas que de generacion creativa.

## Capacidades

- Generacion de texto y salida JSON estricta: la model card reporta 100,0% de JSON valido en modo solo imagen sobre 200 escenas.
- vision-lenguaje: analisis de renders e imagenes de escenas 3D, con proyector de vision obligatorio.
- Deteccion de defectos en escenas 3D, incluyendo el modo de dos defectos ("2-Bug Hard Mode"), con 86,7% de acierto exacto en v1.1.
- Identificacion de la pieza afectada cuando se aporta telemetria parcial (nombres de piezas) o completa.
- Sugerencia de reparaciones orientada a Blender, integrables via Blender MCP.
- Modo conversacional (`conversational` en los tags del Hub).
- Compatible con endpoints OpenAI (`endpoints_compatible` en los tags), mediante `llama-server`.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pipeline de reparacion automatica de escenas en Blender: el modelo recibe un render junto con telemetria completa (modo MCP) y devuelve defectos y piezas afectadas en JSON, con F1 de 95,8% y 0,0% de falsos positivos en escenas limpias segun la model card; un agente MCP aplica las correcciones sin intervencion humana.
- Control de calidad previo a exportacion: antes de renderizar o exportar un activo, se pasa el render por el modelo en modo solo imagen (sin telemetria, ya que F1 es 89,2% y JSON valido 100%) para detectar problemas geometricos visibles.
- Asistente de revision para artistas 3D: el modelo actua como "critico" que enumera defectos concretos en un render y propone reparaciones, reduciendo falsos positivos a 2,2% en modo solo imagen.
- Validacion en CI/CD de activos 3D: como el modelo produce JSON estricto y determinista con temperatura 0,0, se puede integrar en un pipeline que falle la build si el modelo detecta defectos en los renders de prueba.
- Deteccion de regresiones visuales entre versiones de una escena: comparar la salida del critico sobre el render de la version anterior y la nueva para localizar defectos introducidos por cambios manuales o procedurales.
- Entrenamiento o generacion de datos sinteticos: usar el modo de telemetria parcial (nombres de piezas) para etiquetar escenas con conjuntos de datos reducidos que no incluyen telemetria completa, aprovechando el F1 de 86,8% en ese modo.
- Despliegue en estaciones de trabajo modestas: las cuantizaciones Q4_K_M (~2,8 GB) permiten ejecutar el critico en GPU de 6 GB o Apple Silicon, compaginando la revision 3D con Blender en la misma maquina y sin coste de API.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a 200 escenas de test no vistas:

| Benchmark (n = 200 escenas no vistas) | Qwen3.5-4B base | v1.0 (512px) | v1.1 (actual) |
|---|---|---|---|
| Modo 1: solo imagen, sin telemetria | | | |
| JSON estricto valido | 100,0% | 100,0% | 100,0% |
| F1 medio de defectos | 12,0% | 59,3% | 89,2% |
| Coincidencia exacta de defecto | 8,0% | 46,5% | 86,0% |
| Modo duro de 2 defectos, exacto | 0,0% | 57,8% | 86,7% |
| Falsos positivos en escena limpia (menor es mejor) | 91,1% | 93,3% | 2,2% |
| Modo 2: telemetria parcial (solo nombres de piezas) | | | |
| F1 medio de defectos | — | 58,5% | 86,8% |
| Falsos positivos en escena limpia | — | 93,3% | 0,0% |
| Modo 3: telemetria completa (Blender MCP) | | | |
| F1 medio de defectos | 17,2% | 84,8% | 95,8% |
| Coincidencia exacta de defecto | 13,5% | 80,5% | 93,5% |
| Coincidencia exacta de defecto y pieza | 10,0% | 77,5% | 92,0% |
| Falsos positivos en escena limpia | 88,9% | 37,8% | 0,0% |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 2,8 GB con Q4_K_M mas el proyector de vision BF16; aproximadamente 4,6 GB con Q8_0 mas el proyector.
- GPU recomendadas: la model card indica que funciona en GPU de 6 GB o Apple Silicon Mac. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 6 GB de VRAM.
- Opciones de despliegue: `llama-server` de llama.cpp con descarga directa (`llama-server -hf sameerkharel/3D-RepairCritic-4B-v1.1-GGUF:Q4_K_M --port 8080`, que expone una API OpenAI-compatible en `/v1/chat/completions`), y Ollama mediante `Modelfile` con ambos GGUF, `RENDERER qwen3.5`, `PARSER qwen3.5` y `temperature 0.0`.
- Integracion con Blender MCP (`3d-critic-mcp`) mediante la API local de `llama-server`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v1.1 (GGUF) | ~4,3B | No disponible | F1 de defectos 89,2% (solo imagen) / 95,8% (telemetria completa) sobre 200 escenas | Apache 2.0 | GGUF en el Hub de Hugging Face |
| Qwen3.5-4B (modelo base) | No disponible en la informacion | No disponible | F1 de defectos 12,0% (solo imagen) / 17,2% (telemetria completa) sobre las mismas 200 escenas | No disponible en la informacion | No disponible en la informacion |
| 3D-RepairCritic-4B-v1.0 | ~4,3B (misma familia) | No disponible | F1 de defectos 59,3% / 84,8% sobre las mismas 200 escenas | Apache 2.0 | Version anterior del mismo autor |

No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La evaluacion se limita a 200 escenas de test no vistas y a tareas de deteccion de defectos 3D; no hay datos sobre capacidades generales de lenguage, codigo o matematicas.
- El modelo esta afinado para criticar escenas 3D y puede degradarse fuera de ese dominio; no se documenta su comportamiento en otras tareas.
- La calidad depende del modo de telemetria: el F1 en modo solo imagen (89,2%) y en modo parcial (86,8%) es inferior al de telemetria completa (95,8%).
- Riesgo de alucinacion: la model card no lo cuantifica; no obstante, en escenas "duras" de 2 defectos el acierto exacto es de 86,7%, lo que implica ~13% de errores.
- Idiomas soportados no documentados, por lo que la calidad multilingue es desconocida.
- Longitud de contexto no documentada; no se puede asumir capacidad para escenas o conversaciones largas.
- El proyector de vision BF16 es obligatorio: cargar solo el GGUF omite la capacidad visual.
- Temperatura recomendada 0,0: el modelo esta pensado para salida determinista; valores altos pueden degradar el JSON.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; sin restricciones adicionales documentadas.
- El modelo proviene de un autor individual, sin revision por pares ni validacion independiente de los benchmarks reportados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.1-GGUF
- Modelo base: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.1
