# PotatoForge/wan-2.2-mini-turbo-loras

## Resumen

Wan 2.2 mini turbo LoRAs es un repositorio de adaptadores LoRA (Low-Rank Adaptation) que trunca el LoRA turbo de 4 pasos de la serie Wan 2.2 Lightning (rank 64) a versiones de rank 1 y rank 4, pensadas para entornos con poco espacio en disco o memoria limitada. Lo publica el usuario PotatoForge el 17 de diciembre de 2026 y su modelo base es Wan-AI/Wan.2.2-T2V-A14B, el modelo de generacion texto-a-video de 14.000 millones de parametros de Wan-AI.

El contenido no es un modelo nuevo: son pesos LoRA derivados por truncamiento SVD de cada modulo del LoRA original, guardados en BF16 con alfa igual al rango. Se distribuyen dos pares de archivos (experto de ruido alto y experto de ruido bajo) para cargarlos en ComfyUI sobre el experto correspondiente, con fuerza 1.0. El objetivo es acelerar la inferencia a 4 pasos (2 de ruido alto + 2 de ruido bajo) con CFG 1 conservando el comportamiento del turbo original a un coste de almacenamiento muy reducido (9,7 MB por archivo en rank 1 y 38,5 MB en rank 4).

Es relevante para desarrolladores e investigadores que despliegan generacion de video texto-a-video en hardware consumer o en pipelines ComfyUI con VRAM o almacenamiento ajustados, porque el LoRA original de rank 64 ocupa considerablemente mas y las versiones mini reducen el peso del adaptador sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B, modelo texto-a-video de tipo Mixture-of-Experts con dos expertos (ruido alto y ruido bajo) |
| Parametros totales | No disponible (el modelo base Wan2.2-T2V-A14B declara ~14.000 M; el LoRA no declara recuento de parametros, solo tamano de archivo: 9,7 MB por archivo en rank 1 y 38,5 MB por archivo en rank 4) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los LoRA se guardan en BF16; el ejemplo de la model card usa expertos del modelo base cuantizados a W4A8 |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 (adaptadores LoRA; no se indica safetensors ni GGUF en la informacion disponible) |

## Arquitectura y entrenamiento

Los LoRA se construyen truncando cada modulo del LoRA turbo de rank 64 procedente de lightx2v/Wan2.2-Lightning (tambien Apache 2.0) a rank 1 y rank 4 mediante SVD simple, y guardando el resultado en BF16 con alfa igual al rango. No hay entrenamiento ni fine-tuning: todo el merito de la destilacion turbo es del equipo de lightx2v. El modelo base Wan2.2-T2V-A14B emplea dos expertos diferenciados por nivel de ruido; el repositorio entrega, para cada rango, un archivo para el experto de ruido alto y otro para el de ruido bajo.

El flujo de uso en ComfyUI consiste en cargar el archivo de ruido alto sobre el experto de ruido alto y el de ruido bajo sobre el experto de ruido bajo, ambos con fuerza 1.0, y generar con 4 pasos (2 de ruido alto + 2 de ruido bajo), CFG 1, muestreador euler, planificador simple y shift 5. La model card aclara que las pruebas son ligeras y que, en los ejemplos publicados, las versiones mini se mantienen cerca del original con diferencias en fondo, ropa y detalles de color.

## Capacidades

- Generacion de video texto-a-video sobre el modelo base Wan2.2-T2V-A14B a partir de prompts descriptivos detallados.
- Muestreo acelerado a 4 pasos con CFG 1 gracias al LoRA turbo destilado, reduciendo el coste de inferencia frente a un muestreo estandar.
- Compatibilidad con ComfyUI y con el flujo de dos expertos (ruido alto y ruido bajo) del modelo base.
- Adaptadores de muy bajo peso (desde 9,7 MB) para entornos con restricciones de disco o memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Creacion de video corto en ComfyUI con VRAM ajustada: cargando los LoRA de rank 1 sobre el modelo base cuantizado a W4A8 se genera texto-a-video en 4 pasos, lo que encaja en equipos con memoria limitada como el ejemplo publicado (448x768, 3 segundos a 16 fps).
- Prototipado rapido de prompts: el bajo coste de los LoRA y los 4 pasos permiten iterar sobre descripciones textuales y reajustar la generacion sin esperar muestreos largos.
- Despliegue en entornos con poco almacenamiento: los archivos de 9,7 MB (rank 1) o 38,5 MB (rank 4) son adecuados para contenedores, imagenes de disco pequenas o pipelines CI que empaquetan modelos.
- Generacion de clips fotorealistas para pruebas de concepto: los prompts de ejemplo del autor (retrato en yukata, macro de taza con ballena) muestran escenas cinematograficas fijas con profundidad de campo, utiles para validar calidad visual.
- Evaluacion comparativa de adaptadores: investigadores pueden contrastar el comportamiento de rank 1, rank 4 y rank 64 sobre el mismo prompt y semilla para estudiar el efecto del truncamiento SVD en la fidelidad del video.
- Integracion en pipelines de storytelling o anuncios breves: con clips de unos segundos a 16 fps el LoRA sirve para generar planos individuales que luego se montan externamente.
- Experimentos educativos sobre LoRA y SVD: el repositorio es un ejemplo minimo y reproducible de como truncar un adaptador a rango muy bajo sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye dos comparaciones cualitativas de video (yukata y ballena) con el original de rank 64, rank 4 y rank 1, indicando diferencias en fondo, ropa y color.

## Requisitos de hardware

- El LoRA en si ocupa entre 9,7 MB y 38,5 MB por archivo, pero la VRAM necesaria la determina el modelo base Wan2.2-T2V-A14B (14.000 millones de parametros), que no declara requisitos en la informacion disponible.
- El ejemplo publicado usa expertos del modelo base cuantizados a W4A8 y atencion dispersa por bloques con un 20 % de bloques conservados en el experto de ruido alto, lo que indica una configuracion pensada para reducir memoria.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si cabe en GPU consumer.
- Opciones de despliegue mencionadas: ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput.
- Perfil de generacion de ejemplo: 448x768, 3 segundos a 16 fps, semilla 42, 4 pasos (2 de ruido alto + 2 de ruido bajo), CFG 1, euler, simple, shift 5.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PotatoForge/wan-2.2-mini-turbo-loras | LoRA turbo sobre Wan2.2-T2V-A14B | rank 1 y 4 (9,7 MB / 38,5 MB por archivo) | No disponible; 4 pasos de inferencia con CFG 1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| lightx2v/Wan2.2-Lightning | LoRA turbo original sobre Wan2.2-T2V-A14B | rank 64 | No disponible; 4 pasos | Apache 2.0 | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video | No es adaptador; ~14.000 M | No disponible | No declarada en la informacion de este repositorio | Hugging Face |

## Limitaciones y advertencias

- Pruebas muy ligeras: la model card reconoce que el truncamiento introduce diferencias en fondo, ropa y detalles de color frente al LoRA original de rank 64.
- Los LoRA no son un modelo autonomo: requieren cargar el modelo base Wan-AI/Wan2.2-T2V-A14B y respetar el emparejamiento experto de ruido alto / ruido bajo.
- El truncamiento por SVD puede degradar la calidad de generacion, especialmente en rank 1; el autor solo valida dos casos de prueba.
- No se documentan idiomas soportados, contexto ni rendimiento cuantitativo mas alla del ejemplo cualitativo.
- Licencia Apache 2.0 del adaptador, pero el uso comercial del modelo base depende de los terminos de Wan2.2-T2V-A14B, no declarados en esta informacion.
- Riesgo de alucinacion visual: como todo modelo texto-a-video, puede generar movimientos, objetos o escenas inconsistentes con el prompt, y el LoRA de bajo rango puede acentuar esas desviaciones.
- El repositorio tiene 0 descargas y 0 likes, sin avales de terceros ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PotatoForge/wan-2.2-mini-turbo-loras
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- LoRA turbo original (lightx2v): https://huggingface.co/lightx2v/Wan2.2-Lightning
- Muestra yukata (rank 64 vs rank 4 vs rank 1): https://huggingface.co/PotatoForge/wan-2.2-mini-turbo-loras/resolve/main/samples/yukata_gun_original_vs_rank4_vs_rank1.mp4
- Muestra ballena (rank 64 vs rank 4 vs rank 1): https://huggingface.co/PotatoForge/wan-2.2-mini-turbo-loras/resolve/main/samples/whale_original_vs_rank4_vs_rank1.mp4
