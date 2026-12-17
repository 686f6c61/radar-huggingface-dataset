# SZLHOLDINGS/szl-train-puzzles-7b-v1

## Resumen

`szl-train-puzzles-7b-v1` es un repositorio de Hugging Face publicado por SZLHOLDINGS que se presenta como un artefacto de la "estate" interna de la organizacion, etiquetado con los tags `szl-estate`, `estate` y `tooling`. Segun la propia model card, el estado del repositorio es "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)", es decir, un conjunto de scripts y recibos de entrenamiento, no un modelo independiente listo para inferencia.

La auditoria interna del 6 de diciembre de 2026 indica que el repositorio contiene 3 ficheros y que no se encontraron ficheros de pesos del modelo en el arbol recursivo. El campo `base_model` apunta a `Qwen/Qwen2.5-7B-Instruct`, lo que sugiere que el trabajo se plantea como un ajuste o estudio derivado de ese modelo base, aunque no hay pesos publicados que lo confirmen.

Su relevancia es limitada fuera del contexto de SZLHOLDINGS: no hay descargas, no hay likes, no hay pipeline declarado y la propia documentacion lo describe como un artefacto interno de gobernanza y trazabilidad. Para un desarrollador o investigador externo, el repositorio no ofrece un modelo utilizable, sino documentacion de linaje y recibos de auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base declarado, Qwen2.5-7B-Instruct, pero no se publican pesos ni configuracion) |
| Parametros totales | no disponible (el nombre sugiere 7B, sin verificacion en ficheros de pesos) |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (la auditoria indica "Model weight files: none found") |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura efectiva del modelo. El campo `base_model` del repositorio apunta a `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de Qwen con 7.610 millones de parametros y ventana de contexto de 131.072 tokens en su version original, pero esta ficha no puede confirmar que el artefacto de SZLHOLDINGS preserve esas caracteristicas, porque no se han publicado pesos ni ficheros de configuracion.

Respecto al entrenamiento, la model card se limita a describir el repositorio como un "training / study kit" con scripts y recibos, y menciona una auditoria interna ("LAP105 estate-wide model audit", 2026-12-06) con recibos en `SZLHOLDINGS/wave-logs`. No se documentan numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. Tampoco se indica si el ajuste llego a completarse o si los scripts son meramente plantillas.

## Capacidades

- No se documenta ninguna capacidad verificada del modelo resultante.
- El modelo base declarado, Qwen2.5-7B-Instruct, soporta generacion de texto, razonamiento, codigo, matematicas, tool calling y conversacion multilingue, pero estas capacidades no estan confirmadas para este repositorio al no existir pesos publicados.
- No hay evidencia de soporte de agentes, multi-step reasoning ni modos especiales (thinking, vision, audio) en el artefacto.
- El tag `tooling` sugiere que el contenido del repositorio son herramientas o scripts, no un modelo con capacidades de tool calling.

## Casos de uso

- Auditoria de linaje de modelos: el repositorio sirve como recibo de trazabilidad dentro de la gobernanza de SZLHOLDINGS, util para equipos internos que necesitan verificar que un ajuste sobre Qwen2.5-7B-Instruct fue registrado y auditado.
- Reproduccion de experimentos internos: los scripts y recibos permiten a un equipo de la organizacion reconstruir el pipeline de entrenamiento o estudio, siempre que tenga acceso a los datos y al entorno original.
- Referencia de configuracion para ajustes sobre Qwen2.5-7B-Instruct: un ingeniero puede consultar el repositorio como ejemplo de estructura de proyecto de fine-tuning, aunque no hay documentacion tecnica detallada.
- Documentacion de cumplimiento: el sello de gobernanza ("measured truth doctrine") y el indice en `commander-bridge` pueden citarse en informes internos de auditoria de modelos.
- Punto de partida para publicar pesos: si el equipo completa el entrenamiento, el repositorio podria evolucionar a un modelo desplegable, pero hoy no lo es.
- Formacion interna: el "study kit" puede usarse como material didactico sobre el proceso de auditoria y publicacion de modelos dentro de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se puede estimar VRAM de inferencia porque no hay pesos publicados ni configuracion de cuantizacion.
- Si el artefacto llegara a materializarse como un ajuste de Qwen2.5-7B-Instruct en precision bf16, requeriria aproximadamente 15-16 GB de VRAM para los pesos, mas overhead de KV cache; en cuantizacion 4 bits (GGUF Q4_K_M) rondaria 4,5-5 GB, lo que cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090. Esta estimacion es teorica y no esta respaldada por ficheros del repositorio.
- Opciones de despliegue como vLLM, llama.cpp, Ollama o TGI no son aplicables al estado actual del repositorio, al no existir pesos.
- No hay datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/szl-train-puzzles-7b-v1 | no disponible (nombre sugiere 7B) | no disponible | Apache 2.0 | Sin pesos publicados | Study kit / scripts, no modelo desplegable |
| Qwen/Qwen2.5-7B-Instruct | 7.610 M | 131.072 tokens | Apache 2.0 | Si, safetensors y GGUF | Modelo base declarado, ampliamente disponible |
| Qwen/Qwen2.5-7B | 7.610 M | 131.072 tokens | Apache 2.0 | Si | Version base sin instrucciones |
| Mistral-7B-Instruct-v0.3 | 7.240 M | 32.768 tokens | Apache 2.0 | Si | Alternativa de tamano similar con contexto menor |

La comparativa relevante es con Qwen2.5-7B-Instruct: el repositorio de SZLHOLDINGS no anade nada verificable sobre ese modelo base en terminos de pesos, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; no es desplegable ni evaluable con herramientas estandar de inferencia.
- La model card lo califica explicitamente como "TRAINING / STUDY KIT", no como modelo independiente.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni comportamiento en produccion.
- Aunque la licencia declarada es Apache 2.0, el uso comercial de un artefacto sin pesos ni documentacion tecnica carece de sentido practico; cualquier uso derivado deberia partir del modelo base Qwen2.5-7B-Instruct y respetar su propia licencia.
- El repositorio tiene 0 descargas y 0 likes, y su fecha de creacion (2026-12-04) es posterior a la fecha de auditoria interna citada en la propia card (2026-12-06), lo que sugiere posibles inconsistencias de metadatos.
- Los tags `szl-estate` y `tooling` indican un contexto organizativo interno; no hay garantia de mantenimiento ni soporte externo.
- No se debe asumir que el ajuste sobre Qwen2.5-7B-Instruct se haya completado ni que sus resultados sean reproducibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-train-puzzles-7b-v1
- Modelo base declarado: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Indice de gobernanza citado en la card: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Recibos de auditoria citados (ruta interna, no verificable como URL publica): SZLHOLDINGS/wave-logs, mesh/2026-12-06/ouroboros/lap105-model-audit/
