# pewdsiepie/Ajax-9B-MLX-8bit

## Resumen

Ajax 9B MLX 8-bit es una cuantizacion en 8 bits del modelo Ajax-9B, un modelo derivado de Qwen/Qwen3.5-9B, orientada a Macs con Apple silicon y distribuida por el usuario pewdsiepie bajo licencia Apache 2.0. El artefacto se empaqueta en formato MLX safetensors y se acompania de un adaptador separado (`ajax-adapter`, 0,35 GB) que, segun la model card, es siempre necesario para el funcionamiento completo.

La ficha tecnica del modelo base es escasa: la model card original y la informacion indexada se centran en el procedimiento de arranque (servidor local con `mlx-vlm` mediante `serve_ajax.py`, decodificacion especulativa con borrador de tipo MTP y bloque de tamano 3). No se publican datos de arquitectura interna, longitud de contexto, idiomas ni resultados de benchmarks.

Su relevancia inmediata es limitada pero clara: es un punto de entrada para ejecutar localmente un modelo de ~9B enfocado en uso agente y tool calling sobre Apple silicon, con un factor de reduccion de peso respecto a safetensors en precision completa, aunque el repositorio ocupa 11,4 GB, incluyendo el adaptador y probablemente el modelo borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base: Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible (el ID y el nombre indican 9B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); model card: "8-bit, not scored" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX; `model.safetensors` 10,4 GB) + adaptador `ajax-adapter` 0,35 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de Ajax-9B. El modelo se presenta como una variante cuantizada del checkpoint Qwen/Qwen3.5-9B, con el tag `qwen3_5` y relacion `base_model_relation: quantized`. La cuantizacion es de 8 bits y esta realizada para el runtime MLX de Apple, por lo que el formato de pesos es safetensors compatible con `mlx-vlm`.

La model card menciona una innovacion operativa: decodificacion especulativa con modelo borrador de tipo MTP (`--draft-kind mtp --draft-block-size 3`), usando el propio modelo como borrador (`--draft-model .`). No se informan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; tampoco se documenta el proceso de cuantizacion mas alla de la nota "not scored". El adaptador `ajax-adapter` se describe como necesario en todos los casos, sin explicar su funcion (posiblemente LoRA o modulos de draft/servidor), lo que impide confirmar su papel.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas del modelo base Qwen3.5-9B; no detalladas en la informacion disponible.
- Uso de herramientas / function calling: etiquetado explicitamente con los tags `tool-use` y `agent`.
- Flujos agenticos y razonamiento multi-paso: soportados por diseno segun los tags; sin niveles de exito publicados.
- Capacidades multilingues: no disponible.
- Generacion de codigo y matematicas: no documentado en esta ficha.
- Vision: `mlx-vlm` se usa como libreria de ejecucion, pero no se confirma que el modelo tenga torre de vision.
- Decodificacion especulativa local mediante MTP con tamano de bloque 3, pensada para acelerar la generacion en Apple silicon.
- Etiquetas think: no mencionadas en la informacion disponible.

## Casos de uso

- Asistente local con tool calling en Mac: desplegar `serve_ajax.py` en un portatil o Mac Studio con Apple silicon y consumir endpoints HTTP locales para tareas de funcion calling, aprovechando el peso reducido de la cuantizacion 8-bit.
- Automatizacion de agentes en entorno de desarrollo: usar el servidor local como backend de un agente que ejecute herramientas (lectura de ficheros, busquedas, llamadas a APIs) sin depender de servicios en la nube.
- Prototipado offline con privacidad de datos: ejecutar el modelo en el propio equipo para escenarios donde no se pueden enviar prompts a terceros, aprovechando la distribucion Apache 2.0.
- Integracion con Odysseus / Ajax Router: la model card enlaza con el Cookbook de Odysseus y con Ajax-Router, lo que sugiere su uso como componente de un pipeline de enrutamiento o servidor de modelos local.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint como referencia 8-bit frente al Ajax-9B sin cuantizar para medir perdida de calidad y throughput en Apple silicon.
- Servidor de pruebas para aplicaciones de escritorio en macOS: encajar `mlx-vlm` con decodificacion especulativa (borrador MTP, bloque 3) en entornos donde el hardware es limitado y el consumo de memoria es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM y memoria unificada: el `model.safetensors` ocupa 10,4 GB y el adaptador 0,35 GB; el repositorio completo pesa 11,4 GB. Se recomienda al menos 16 GB de memoria unificada en Apple silicon para cargar pesos y contexto; 24 GB o mas da margen para contexto largo y borrador MTP.
- GPU recomendadas: hardware Apple silicon con soporte MLX (series M1 a M4). No esta disenado para CUDA; la ejecucion en A100, H100 o RTX 4090 requeriria otro formato (por ejemplo GGUF o safetensors estandar) y otra libreria.
- Encaje en GPU de consumo: en Mac con 16 GB o mas es viable; en GPUs consumer NVIDIA no se puede usar tal cual por el formato MLX.
- Opciones de despliegue: `mlx-vlm==0.8.6` con `serve_ajax.py` (servidor local en `127.0.0.1:8080`) y el modelo nombrado como `.` en las peticiones. Tambien la integracion mediante Odysseus Cookbook. No se documenta vLLM, TGI, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles; solo se documenta la aceleracion potencial mediante decodificacion especulativa MTP con bloque de 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ajax-9B-MLX-8bit | 9B (segun ID) | no disponible | Apache 2.0 | MLX safetensors (8-bit) + adaptador | Cuantizacion 8-bit para Apple silicon; tags agent y tool-use |
| Ajax-9B (base) | 9B (segun ID) | no disponible | Apache 2.0 | safetensors | Referenciado como base en la model card; sin cuantizar |
| Qwen/Qwen3.5-9B | 9B (segun ID) | no disponible | no disponible en esta ficha | safetensors | Modelo base del que deriva Ajax-9B |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta idiomas soportados, contexto ni arquitectura; no se puede confirmar el comportamiento multilingue ni la ventana real.
- La nota "8-bit, not scored" indica que no hay evaluacion publicada del impacto de la cuantizacion en la calidad.
- El adaptador `ajax-adapter` es obligatorio segun el autor, pero no se explica su funcion ni se detalla que ocurre si se omite.
- El modelo es especifico de MLX y Apple silicon: no es directamente desplegable en entornos CUDA o Linux sin conversion.
- Repositorio de reciente creacion (29 de diciembre de 2026) con 0 descargas y 0 likes; no hay validacion de la comunidad.
- No hay resultados de benchmarks ni evaluaciones de seguridad o sesgo.
- Riesgo habitual de alucinacion en modelos generativos; no cuantificado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el proceso de cuantizacion y del adaptador dificulta la trazabilidad en produccion.
- El parametro de tamano del modelo no aparece verificado en los metadatos; no se debe inferir memoria o rendimiento solo a partir de "9B".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-8bit
- Ajax-9B (modelo base y creditos): https://huggingface.co/pewdsiepie/Ajax-9B
- Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Odysseus (referenciado en la model card): https://github.com/odysseus-dev/odysseus
- Qwen/Qwen3.5-9B (base declarada): https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria MLX-VLM: no se aporta URL en la informacion disponible; el comando usa el paquete `mlx-vlm==0.8.6`.
