# OSMIA/OSM-IA-Qwen3.8-2B-Uncensored-GGUF

## Resumen

OSM-IA-Qwen3.8-2B-Uncensored-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo empero-ai/Qwen3.8-2B, un modelo de 2 000 millones de parametros derivado por destilacion de Qwen3.8 (2,4T A95B) sobre la base Qwen3.5-2B. El modelo ha sido sometido a un proceso de "abliteration" con Heretic v1.4.0 para eliminar la direccion de rechazo (refusal), de modo que no se niega a responder peticiones consideradas daninas o ilegales. Lo publica el usuario OSMIA como re-subida de atakhadivi/Qwen3.8-2B-Uncensored-GGUF.

La relevancia de esta ficha radica en que combina dos tendencias: la destilacion de modelos grandes a variantes de 2B para ejecucion en dispositivo (telefonos, SBC, CPU) y la modificacion de la capa de seguridad del modelo. La arquitectura es hibrida Qwen3.5 (Gated DeltaNet mas atencion completa), con 1 881 825 088 parametros de pesos segun los metadatos del Hub, y el unico archivo publicado pesa 1,27 GB en Q4_K_M. Es un modelo solo de texto, sin proyector de vision y sin cabeza MTP (decodificacion especulativa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (Gated DeltaNet + atencion completa) |
| Parametros totales | 1 881 825 088 (~1,88B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen3.5-2B) |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion completa, un diseno de la familia Qwen3.5 orientado a reducir el coste de atencion en contextos largos. Sobre esa base, empero-ai/Qwen3.8-2B se obtiene por destilacion desde Qwen3.8 (2,4T A95B, presumiblemente un MoE de 2,4 billones de parametros totales y 95B activos, segun la nomenclatura del autor). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion destacable es la abliteracion aplicada con Heretic v1.4.0 sobre el build insraq/Qwen3.5-2B-EmperoAI-Qwen3.8-Distill-Heretic-Abliterated, que elimina la direccion de rechazo del espacio de activaciones. La conversion a GGUF se realizo con `convert_hf_to_gguf.py --no-mtp`, lo que implica que la cabeza de prediccion multi-token (MTP) no esta incluida y no se puede usar decodificacion especulativa nativa. El modelo conserva el modo de razonamiento del original: las respuestas se abren con un bloque de etiquetas think.

## Capacidades

- Generacion de texto conversacional en modo chat, usando la plantilla de chat embebida en el GGUF.
- Razonamiento explicito mediante bloque de etiquetas think al inicio de la respuesta.
- Destilado de un modelo mayor (Qwen3.8 2,4T A95B), por lo que hereda parte de las capacidades de razonamiento del profesor, aunque no se documentan evaluaciones que lo cuantifiquen.
- Sin censura de contenido: no rechaza peticiones daninas o ilegales.
- Solo texto: no hay soporte de vision ni proyector multimodal.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local en telefono o dispositivo de placa unica (SBC): con 1,27 GB en Q4_K_M y soporte de CPU pura, el modelo cabe en dispositivos con 2-4 GB de RAM y se puede ejecutar con PocketPal AI o llama.cpp, segun recomienda el propio autor.
- Investigacion sobre abliteracion y seguridad de modelos: permite estudiar como se comporta un modelo de 2B tras eliminar la direccion de rechazo, comparando respuestas con el base Qwen3.5-2B sin modificar.
- Generacion de texto en entornos sin GPU: al ser un modelo de 2B cuantizado a 4 bits, se puede desplegar en servidores CPU o portatiles modestos con llama.cpp, sin necesidad de acelerador.
- Prototipado de asistentes conversacionales con razonamiento: el bloque de etiquetas think permite inspeccionar el razonamiento intermedio en tareas de logica o matematicas sencillas antes de la respuesta final.
- Evaluacion de destilacion de modelos grandes a pequenos: util como punto de partida para medir cuanto del comportamiento de un profesor de 2,4T se transfiere a un estudiante de 2B.
- Pruebas de robustez y red-teaming en pipelines de evaluacion: al no rechazar peticiones, sirve como caso de control para comparar tasas de rechazo frente a modelos alineados.
- Generacion offline en aplicaciones de escritorio o CLI con llama-cli, usando los parametros recomendados (`--temp 0.6 --top-p 0.95 --top-k 20 -c 2048 -n 512`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es una medicion de velocidad: 31,7 tokens por segundo en generacion sobre CPU de Apple Silicon, verificada por el autor de la model card.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,3-1,5 GB para el archivo Q4_K_M (1,27 GB) mas el overhead de contexto; ejecutable en CPU sin GPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM es suficiente, aunque el autor recomienda CPU pura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) y tambien en telefonos y SBC.
- Opciones de despliegue: llama.cpp (requiere build >= b1-0379a19, mayo de 2026 o posterior, por el soporte de la arquitectura `qwen35` / Gated DeltaNet) y PocketPal AI con un build compatible con `qwen35`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 31,7 t/s en generacion sobre CPU de Apple Silicon, segun el autor.
- Restriccion de runtime: no hay proyector de vision ni cabeza MTP, por lo que no se puede usar decodificacion especulativa nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OSM-IA-Qwen3.8-2B-Uncensored-GGUF | ~1,88B | No disponible | Apache-2.0 | Abliterado, solo GGUF Q4_K_M, sin MTP |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Apache-2.0 | Modelo original alineado, con rechazo |
| empero-ai/Qwen3.8-2B | ~2B | No disponible | No disponible | Destilado de Qwen3.8 sin abliterar |
| atakhadivi/Qwen3.8-2B-Uncensored-GGUF | ~2B | No disponible | No disponible | Repo original del que este es re-subida |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo sin censura: la direccion de rechazo fue eliminada, por lo que no rechazara peticiones daninas o ilegales. El autor lo restringe a investigacion y uso personal.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo destilado de 2B, es esperable una tasa de alucinacion superior a la de modelos mayores, aunque no hay datos que lo confirmen.
- Contexto: no se documenta la longitud maxima de contexto; el ejemplo de uso limita a 2048 tokens.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache-2.0 heredada de Qwen3.5-2B, que permite uso comercial, pero la modificacion de seguridad puede entrar en conflicto con las politicas de uso aceptable del modelo original; conviene revisar los terminos de Qwen antes de un despliegue comercial.
- Runtime: requiere una version reciente de llama.cpp (build de mayo de 2026 o posterior) por la arquitectura Gated DeltaNet; versiones antiguas no cargaran el modelo.
- Sin MTP: no se puede aprovechar decodificacion especulativa nativa, lo que limita el throughput en comparacion con builds que conservan la cabeza MTP.
- Sin vision ni tool calling documentados: no es adecuado para tareas multimodales ni para pipelines que dependan de function calling.
- Repo con muy poca traccion (113 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.8-2B-Uncensored-GGUF
- Repo original re-subido: https://huggingface.co/atakhadivi/Qwen3.8-2B-Uncensored-GGUF
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo destilado empero-ai/Qwen3.8-2B: https://huggingface.co/empero-ai/Qwen3.8-2B
- Build abliterado de insraq: https://huggingface.co/insraq/Qwen3.5-2B-EmperoAI-Qwen3.8-Distill-Heretic-Abliterated
- Discord del autor: https://discord.gg/hKrYsatX9X
