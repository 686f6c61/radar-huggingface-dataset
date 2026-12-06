# plantwaterer/dormice

## Resumen

dormice es un adaptador de tipo LoRA (rango 16) más una cabeza lineal de 26 salidas, construido sobre el modelo multimodal Qwen/Qwen3.8-27B y publicado por el usuario plantwaterer. No es un modelo generativo al uso: su única función es responder preguntas de elección múltiple sobre imágenes devolviendo una distribución de probabilidad sobre las letras de las opciones (A hasta L en el formato del kit, con 26 salidas en la cabeza). El repositorio no contiene los pesos base, sino únicamente la actualización de bajo rango (1,4 GB) y la cabeza, que se combinan con el modelo base descargado desde el Hub de Qwen en una revisión fijada.

La propuesta técnica es interesante: sustituye la decodificación autoregresiva por una única pasada forward en la que la cabeza lee el estado oculto del último token del prompt y aplica softmax sobre las opciones. Además, el modelo requiere una atención no causal en las capas de atención completa del transformer (todos los tokens del prompt se atienden entre sí), mientras que las capas recurrentes Gated DeltaNet permanecen causales. Esa combinación híbrida atención completa no causal más estado recurrente es lo que da al modelo su comportamiento característico y lo que exige un motor propio (Decision Index) para reproducir los resultados.

El modelo es relevante como ejemplo de especialización extrema: en lugar de un asistente general, es un clasificador visual de elección múltiple entrenado mediante la media ponderada de tres fine-tunes. Su licencia Apache-2.0 y su tamaño de adaptador lo hacen fácil de distribuir, aunque su uso está atado a un pipeline concreto y a un hardware de gama alta (54 GB en bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + capas recurrentes Gated DeltaNet) con cabeza lineal de clasificación |
| Parametros totales | no disponible (el adaptador ocupa 1,4 GB; los pesos base no se detallan en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens con warm-up previo; prompts más largos funcionan pero con penalización inicial (el prompt más largo del suite público tiene 3.405 tokens) |
| Tipos de cuantizacion | no disponible (la inferencia se ejecuta en bf16; la cabeza en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dormice_update.safetensors y dormice_head.safetensors) |

## Arquitectura y entrenamiento

dormice no es un modelo independiente sino un adaptador de bajo rango (rank-16 LoRA sobre las capas lineales del modelo de lenguaje, con la torre de visión congelada) más una cabeza lineal de 26 salidas. La actualización se guarda de forma separada para cada uno de los tres fine-tunes que la componen, y en tiempo de inferencia se combinan con pesos 0,5, 0,25 y 0,25. La cabeza también se promedia con los mismos pesos. El modelo base es Qwen/Qwen3.8-27B, que aporta tanto el transformer de lenguaje como la torre de visión.

El entrenamiento se realizó sobre preguntas de elección múltiple acerca de imágenes, construidas a partir de fuentes públicas, en actualizaciones de 64 preguntas: el primer fine-tune durante 3.000 actualizaciones sobre 192.000 preguntas, y los otros dos durante 1.000 actualizaciones cada uno sobre mezclas distintas. La innovación clave es el mecanismo de lectura: no hay generación de texto ni uso de los logits de letras del modelo base; la respuesta es la salida de la cabeza sobre el estado oculto del último token del prompt. Además, las capas de atención completa del base se ejecutan con atención bidireccional (no causal), mientras que las capas Gated DeltaNet permanecen causales, y el motor registra esa función de atención en la interfaz de transformers usando PyTorch SDPA. El warm-up compila y ajusta los kernels de Triton y flash-linear-attention para rangos de longitud de prompt, con un coste de unos 35 s en la primera petición y unos 9 s por cada nuevo rango de 1.365 tokens.

## Capacidades

- Respuesta a preguntas de elección múltiple sobre imágenes: devuelve una probabilidad por cada opción (hasta 12 opciones etiquetadas de A a L en el formato del kit, con 26 salidas en la cabeza).
- Procesamiento de imágenes a resolución nativa de hasta 1.638.400 píxeles por imagen; las imágenes mayores se reescalan.
- Razonamiento visual de un solo paso: una única pasada forward en bf16, sin decodificación autoregresiva.
- Modo de pensamiento desactivado explícitamente (`enable_thinking=False`); no se usa generación de texto.
- Soporte de preguntas cuyas opciones están dibujadas en la propia imagen (se omiten las líneas de opciones en el prompt).
- Soporte de prefijo de lectura (read-out prefix) añadido tras la cabecera del asistente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: el diseño es de clasificación cerrada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación automática de modelos de visión: el motor puede ejecutar un suite público de preguntas visuales de elección múltiple y producir probabilidades calibradas por opción, lo que permite comparar modelos sin depender de la generación libre.
- Anotación asistida de datasets visuales: dado un conjunto de imágenes con opciones predefinidas, el modelo asigna probabilidades que pueden usarse para preetiquetar o priorizar la revisión humana.
- Control de calidad en pipelines de percepción: para preguntas cerradas sobre una imagen (por ejemplo, qué objeto está más cerca de la cámara), el modelo devuelve una distribución que permite fijar umbrales de confianza y derivar casos dudosos a revisión.
- Clasificación visual cerrada en producción: cuando el espacio de respuestas está acotado a un conjunto de opciones, la lectura por cabeza evita la variabilidad de la generación libre y reduce la latencia a una sola pasada forward.
- Investigación sobre atención no causal en modelos híbridos: el adaptador sirve como banco de pruebas para estudiar cómo afecta la atención bidireccional en las capas completas al rendimiento en tareas visuales de elección múltiple.
- Benchmarking de hardware: con requisitos de 54 GB en bf16 y warm-up de kernels Triton, el modelo es útil para medir rendimiento y latencia de transformers 5.12.1 con flash-linear-attention en GPUs de gama alta.
- Filtrado previo en sistemas de búsqueda visual: el modelo puede puntuar opciones candidatas sobre una imagen y descartar las de baja probabilidad antes de un análisis más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 54 GB para los pesos en bf16; el suite público se ejecutó con unos 58 GB según nvidia-smi.
- GPU probadas: 1 x RTX PRO 6000 (96 GB) y 1 x H200, con torch 2.14.1 (CUDA 13.0), transformers 5.12.1 y flash-linear-attention 0.5.2.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) por el tamaño de los pesos base en bf16.
- Despliegue: motor propio Decision Index (`decision_index vision pipeline`), no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia: una única pasada forward en bf16; el warm-up añade unos 35 s en la primera petición de una máquina nueva y unos 9 s por cada nuevo rango de 1.365 tokens, cacheado en `~/.triton`.
- Los resultados en bf16 difieren ligeramente entre tipos de GPU.
- Opciones del motor: `--option base=/path/to/snapshot` para cargar el base desde disco y `--option device=cuda:1` para elegir GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dormice | Adaptador LoRA r16 + cabeza 26 vías sobre Qwen3.8-27B | 8.192 tokens (con warm-up) | Elección múltiple sobre imágenes | Apache-2.0 | Hugging Face (repo de 1,4 GB + base externo) |
| Qwen/Qwen3.8-27B | no disponible en la información | no disponible | Multimodal generativo general | no disponible en la información | Hugging Face |
| Alternativas de clasificación visual de elección múltiple | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo responde preguntas de elección múltiple con opciones predefinidas; no genera texto libre ni mantiene conversaciones.
- Requiere obligatoriamente la atención no causal en las capas de atención completa; usar atención causal estándar produce respuestas distintas a las del entrenamiento.
- Requiere el motor Decision Index y la revisión fijada del modelo base (`1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`); no es un checkpoint autónomo.
- Una pregunta por petición y un máximo de 12 opciones en el formato del kit, aunque la cabeza tenga 26 salidas.
- Los prompts superiores a 8.192 tokens funcionan pero sufren una penalización de latencia en la primera petición de cada rango.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; al ser una clasificación cerrada, el riesgo de alucinación se traslada a la calibración de las probabilidades.
- La licencia Apache-2.0 cubre los pesos y el código del repositorio, pero el modelo base Qwen3.8-27B se descarga por separado y puede tener condiciones propias que deben verificarse antes de uso comercial.
- El adaptador se distribuye como media ponderada de tres fine-tunes, lo que dificulta atribuir comportamientos concretos a uno de ellos.
- El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/dormice
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Kit Decision Index: https://github.com/apolinario/decision-index
