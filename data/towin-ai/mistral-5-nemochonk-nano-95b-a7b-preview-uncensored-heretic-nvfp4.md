# TOWIN-AI/Mistral-5-NemoChonk-Nano-95B-A7B-Preview-Uncensored-heretic-NVFP4

## Resumen

Mistral-5-NemoChonk-Nano-95B-A7B-Preview-Uncensored-heretic-NVFP4 es una cuantización en formato NVFP4 publicada por TOWIN-AI el 28 de diciembre de 2026, derivada del modelo de razonamiento y generación de texto `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El nombre indica una arquitectura de mezcla de expertos (MoE) con 95 000 millones de parámetros totales y aproximadamente 7 000 millones activos por token, y la variante se presenta como "uncensored" y "heretic", es decir, con los mecanismos de rechazo del modelo base atenuados o eliminados.

La propuesta del repositorio es ofrecer un despliegue soberano u on-premise con vLLM, exponiendo la API compatible con OpenAI a través de proxies como LiteLLM o interfaces como LibreChat. El modelo separa el contenido de razonamiento (`reasoning_content`) de la respuesta final (`content`) y admite los valores `low`, `high` y `max` en el parámetro `reasoning_effort`; cualquier otro valor devuelve HTTP 400.

Es relevante para desarrolladores que necesitan evaluar modelos de razonamiento con pesos cuantizados a 4 bits y que quieren integrarlos en stacks existentes de LiteLLM/LibreChat, pero conviene tener presente que el repositorio es un derivado no oficial, no está afiliado a Mistral AI, no tiene descargas ni likes registrados y su model card no documenta benchmarks, composición del entrenamiento ni detalles de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según el nombre del modelo; no se detalla en la model card |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | ~7B (según el nombre del modelo, sufijo A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits nativo de GPU NVIDIA); no se indican otros formatos |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en NVFP4 |
| Motor de inferencia | vLLM (con soporte NVFP4 y reasoning parser) |
| Tamano del repositorio | 66,2 GB |
| Compatibilidad API | OpenAI-compatible vía vLLM (`/v1/chat/completions`) |
| Modo de razonamiento | `reasoning_content` separado de `content`; `reasoning_effort` admite `low`, `high`, `max` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el proceso de entrenamiento ni los datos utilizados. La única información disponible procede del nombre del repositorio, que apunta a un modelo base de Mistral AI identificado como NemoChonk-Nano con arquitectura MoE de 95B parámetros totales y unos 7B activos, y a una cuantización posterior en NVFP4 realizada por TOWIN-AI.

Tampoco se documenta si el modelo base fue entrenado con RLHF, DPO u otros métodos de alineación, ni qué innovaciones técnicas incorpora (por ejemplo, decodificación especulativa): la propia model card menciona que los parámetros de speculative decoding deben ajustarse al entorno del usuario, pero no aporta valores concretos. No se han publicado detalles sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en inglés y español con salida estructurada en dos bloques: razonamiento (`reasoning_content`) y respuesta final (`content`).
- Modo de razonamiento configurable mediante `reasoning_effort` con tres niveles válidos: `low`, `high` y `max`.
- Compatibilidad con la API de chat completions de OpenAI a través de vLLM (`/v1/chat/completions`).
- Integración con proxies LiteLLM (claves virtuales, timeouts, normalización de parámetros con `drop_params`) y con LibreChat mediante endpoints personalizados.
- Comportamiento "uncensored": el autor indica que se han atenuado o eliminado los mecanismos de rechazo, orientado a entornos controlados de investigación y desarrollo.
- Soporte de *tool calling* / *function calling*: no se documenta explícitamente en la model card.
- Capacidades de visión o audio: no disponibles.
- Capacidad de agentes multi-paso: no se documenta explícitamente, aunque el modo de razonamiento y la compatibilidad OpenAI facilitan su uso en pipelines.

## Casos de uso

- Despliegue soberano u on-premise de un asistente de razonamiento: el modelo se sirve con vLLM sobre GPU con soporte NVFP4 y se expone en la red interna mediante el proxy de LiteLLM, evitando la dependencia de APIs externas.
- Integración en LibreChat como backend de chat: el endpoint personalizado apuntando a LiteLLM permite definir dos perfiles (`nemochonk` para razonamiento controlado por el cliente y `nano-fast` como alias con `reasoning_effort: low` y `max_tokens: 4000`), útil para separar generación de títulos y respuestas conversacionales.
- Generación en español e inglés en flujos de contenido bilingüe: los idiomas declarados (en, es) permiten alternar entre ambos en una misma aplicación sin modelos adicionales.
- Tareas de análisis y razonamiento que requieren trazas intermedias: el campo `reasoning_content` separado permite registrar, auditar o filtrar el razonamiento antes de mostrar la respuesta final a un usuario.
- Experimentación en investigación sobre seguridad y comportamiento de modelos: al tratarse de una variante uncensored, es útil para estudiar respuestas sin filtros y comparar con el modelo base en entornos aislados.
- Evaluación de cuantización 4 bits en infraestructura NVIDIA: el uso de NVFP4 permite medir degradación de calidad frente al modelo sin cuantizar en tareas de razonamiento con los tres niveles de `reasoning_effort`.
- Pipelines internos con LiteLLM y claves virtuales: la configuración documentada (por ejemplo, `request_timeout: 900`, `store_model_in_db: false`) facilita el control de acceso y de tiempo de ejecución en servicios compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye datos de MMLU, HumanEval, GSM8K ni similares, ni comparativas frente al modelo base sin cuantizar. Tampoco se aportan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 66,2 GB en safetensors NVFP4 (pesos cuantizados). La VRAM necesaria incluye esos pesos más la caché KV, cuyo tamaño depende de la longitud de contexto y del número de peticiones concurrentes; no se especifica en la model card.
- GPU: requiere GPU con soporte nativo para NVFP4. No se indica lista de modelos concretos, aunque el formato NVFP4 es propio de GPU NVIDIA recientes; la model card solo señala "GPU con soporte nativo para NVFP4 y VRAM suficiente".
- ¿Cabe en GPU de consumo? No se confirma. Con 66,2 GB de pesos, no cabe en GPU de 24 GB ni 48 GB sin hardware adicional; sería necesaria una GPU de al menos 80 GB de VRAM para pesos y caché. Esta afirmación es una inferencia basada en el tamaño del repositorio, no un dato del autor.
- Despliegue: vLLM en Docker (`vllm/vllm-openai:latest`) con montaje del directorio de pesos; Docker Compose como orquestación; LiteLLM Proxy opcional; LibreChat como cliente.
- Latencia y throughput: no disponibles. La model card solo advierte de que el razonamiento puede consumir el presupuesto de salida y recomienda subir `max_tokens` o bajar `reasoning_effort`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-NemoChonk-Nano-95B-A7B-Preview-Uncensored-heretic-NVFP4 (TOWIN-AI) | 95B totales / ~7B activos (según nombre) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base citado) | 95B totales / ~7B activos (según nombre) | no disponible | no disponible | no disponible en la información | citado como atribución en la model card |
| Otras cuantizaciones NVFP4 de modelos MoE de Mistral | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de información suficiente para establecer comparativas numéricas con modelos alternativos; los datos de rendimiento, contexto y disponibilidad de los modelos de referencia no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Variante "uncensored" y "heretic": los mecanismos de rechazo del modelo base están atenuados o eliminados, lo que puede producir respuestas inapropiadas o peligrosas. El autor exige que el operador aplique controles de acceso, filtrado y políticas de uso en producción.
- Derivado no oficial: el repositorio no está afiliado ni respaldado por Mistral AI; la atribución corresponde al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Sin benchmarks ni documentación de entrenamiento: no se puede estimar la calidad del modelo ni el impacto de la cuantización NVFP4 frente al modelo base.
- Riesgo de alucinación: no se documenta ni se han publicado evaluaciones al respecto.
- Idiomas limitados a inglés y español: no hay indicación de soporte para otros idiomas.
- Restricción de parámetros: `reasoning_effort` solo acepta `low`, `high` y `max`; valores como `medium`, `none` o vacío devuelven HTTP 400. Se recomienda `drop_params: true` en LiteLLM.
- Presupuesto de salida: el razonamiento (`reasoning_content`) consume tokens del límite de generación; es necesario ajustar `max_tokens`.
- Dependencia de hardware específico: requiere GPU con soporte NVFP4 y un reasoning parser compatible en vLLM; sin este último, no aparece `reasoning_content`.
- Advertencia de configuración de LiteLLM: `litellm_settings:` debe declararse en el nivel raíz del YAML; con `store_model_in_db: true`, los cambios de `config.yaml` pueden no aplicarse tras reiniciar.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor circunscribe el modelo a entornos controlados de investigación, desarrollo y despliegue soberano; la responsabilidad del uso recae sobre el operador.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TOWIN-AI/Mistral-5-NemoChonk-Nano-95B-A7B-Preview-Uncensored-heretic-NVFP4
- Modelo base citado (atribución): mistralai/NemoChonk-Nano-95B-A7B-Preview (sin URL directa en la información proporcionada)
- vLLM: no se incluye URL en la model card; se menciona `vllm/vllm-openai:latest`
- LiteLLM Proxy: no se incluye URL en la model card
- LibreChat: no se incluye URL en la model card
- Papers, blogs y demos: no disponibles en la información proporcionada
