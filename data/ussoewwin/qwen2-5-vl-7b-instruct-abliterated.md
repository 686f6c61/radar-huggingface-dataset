# ussoewwin/Qwen2.5-VL-7B-Instruct-abliterated

## Resumen

Qwen2.5-VL-7B-Instruct-abliterated es una variante modificada del modelo vision-lenguaje Qwen2.5-VL-7B-Instruct de Qwen Team, en la que se han alterado los mecanismos de rechazo (abliteration) para reducir las negativas del modelo ante determinadas peticiones. El repositorio, publicado por el usuario ussoewwin, no es una nueva arquitectura: empaqueta los pesos abliterados de huihui-ai en un checkpoint unificado FP16/BF16 y añade una copia cuantizada en INT8 mediante la técnica HSWQ ConvRot.

El interés práctico del repositorio está en el empaquetado y la cuantización: fusiona los archivos divididos del release original en un único safetensors de ~15,82 GB y ofrece una versión INT8 de ~9,29 GB (reducción del 41,3 % frente al BF16), con 320 de 360 módulos lineales cuantizados y 40 capas del tower de lenguaje mantenidas en FP16 para preservar calidad. La cuantización está pensada para su uso en ComfyUI como text encoder de Qwen-Image.

Al tratarse de una variante abliterated, el modelo conserva las capacidades multimodales del original (visión, imagen a texto, generación de texto) pero con las salvaguardas de seguridad debilitadas, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model basado en Qwen2.5-VL (transformer multimodal con tower de visión y tower de lenguaje) |
| Parametros totales | 7B (según el nombre del modelo base, Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | FP16/BF16 (checkpoint fusionado) e INT8 (HSWQ ConvRot, `int8_tensorwise`, group size 256, 32 capas con group size 4) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 (pesos); el tooling de cuantización HSWQ se distribuye bajo AGPL-3.0 |
| Formato de pesos | safetensors (checkpoint único fusionado y copia INT8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL del modelo base de Qwen Team: un modelo multimodal con tower de visión y tower de lenguaje. El checkpoint contiene 360 módulos lineales bidimensionales en total (196 en el tower de lenguaje y 162 en el tower de visión, según los datos medidos del autor). No se dispone de información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada.

La modificación respecto al original es la abliteración realizada por huihui-ai, que altera los mecanismos de rechazo del modelo. Sobre esos pesos, ussoewwin aplica un pipeline de cuantización propio, HSWQ (Hybrid Sensitivity Weighted Quantization), que cuantiza 320 de los 360 módulos lineales en ConvRot INT8 y mantiene en FP16 los 40 módulos más sensibles del tower de lenguaje, seleccionados mediante un criterio de contribución agregada. El resultado medido es un checkpoint de 9.289,6 MB frente a los 15.816,1 MB del BF16 original (reducción del 41,3 %), con una puerta de calidad de coseno medio 0,999325 y mínimo 0,997294 sobre un conjunto fijo de 256 elementos (seed 42).

## Capacidades

- Generación de texto e imagen a texto (pipeline declarado: text-generation, tareas vision e image-to-text).
- Procesamiento multimodal: entrada de imágenes y texto, generación de descripciones y respuestas sobre imágenes.
- Conversación multi-turno en inglés.
- Capacidades de instrucción heredadas de Qwen2.5-VL-7B-Instruct (razonamiento, código, matemáticas) según el modelo base, aunque no se detallan en la model card.
- Integración con ComfyUI mediante el tipo de clip `QWEN25_7B` (dispatch de text encoder de Qwen-Image), cargando el tower de lenguaje.
- Ejecución nativa de operaciones INT8 Tensor Core en ComfyUI mediante los metadatos `comfy_quant`, sin descompresión manual.
- Comportamiento abliterated: los mecanismos de rechazo están modificados, por lo que el modelo es más permisivo ante peticiones que el original rechazaría.

## Casos de uso

- Generación de descripciones de imágenes en pipelines de etiquetado o catalogación: el modelo puede recibir una imagen y producir texto descriptivo en inglés, aprovechando la variante INT8 para reducir el espacio en disco y la memoria frente al BF16.
- Text encoder en flujos de generación de imagen con ComfyUI: el checkpoint INT8 se carga como `QWEN25_7B` en el nodo CLIPLoader y alimenta el pipeline de Qwen-Image, con ejecución nativa de operaciones INT8 Tensor Core.
- Investigación sobre seguridad y alineación: al ser una variante abliterated, sirve para estudiar cómo se comporta un modelo multimodal cuando se eliminan los mecanismos de rechazo, comparándolo con el original.
- Prototipado de asistentes visuales en entornos controlados: conversaciones imagen-texto en inglés para experimentación, dado que el modelo no está pensado para despliegues públicos sin filtros adicionales.
- Evaluación de técnicas de cuantización: el repositorio documenta métricas de fidelidad (coseno medio y mínimo) y comparativas entre packs, útil como caso de estudio de cuantización selectiva por sensibilidad.
- Despliegue con requisitos de huella reducida: la copia INT8 de ~9,29 GB permite cargar el modelo en GPUs con menos VRAM que el checkpoint BF16 de ~15,82 GB, manteniendo 40 capas críticas en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización sobre un conjunto fijo de 256 elementos (seed 42):

| Metrica | Pack anterior (360 INT8) | Pack actual (320 INT8 + 40 FP16) |
|---|---|---|
| Coseno medio | 0,998241 | 0,999325 |
| Coseno mínimo | 0,994528 | 0,997294 |
| Tamano | 7.918,6 MB | 9.289,6 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para el checkpoint FP16/BF16 (~15,82 GB de pesos) y aproximadamente 9,3 GB para la copia INT8 (~9,29 GB), más overhead de activaciones y contexto.
- GPU recomendadas: no se especifican en la información; por tamaño, el pack INT8 es apto para GPUs de 12-16 GB y el BF16 para GPUs de 24 GB o superiores (A100, H100, RTX 4090).
- Cabe en GPU de consumo: el pack INT8 de ~9,3 GB es compatible con GPUs de 12 GB o más; el BF16 requiere al menos 16-24 GB.
- Opciones de despliegue: ComfyUI mediante el nodo CLIPLoader con el loader HSWQ (`ComfyUI-HSWQ-Loader-and-Tools`) y detección automática del tipo `qwen25_7b`; la librería declarada es transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ussoewwin/Qwen2.5-VL-7B-Instruct-abliterated (este) | 7B | no disponible | apache-2.0 | Hugging Face, checkpoint FP16 e INT8 |
| huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated | 7B | no disponible | apache-2.0 | Hugging Face, archivos divididos |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible | apache-2.0 | Hugging Face, modelo oficial |

Las principales diferencias entre las tres variantes son el empaquetado (archivo único frente a archivos divididos), la cuantización INT8 opcional con HSWQ ConvRot y la orientación a ComfyUI; el modelo base oficial conserva los mecanismos de rechazo originales.

## Limitaciones y advertencias

- La abliteración modifica los mecanismos de rechazo: el modelo puede generar contenido que el original bloquearía, lo que supone un riesgo relevante para uso público o comercial sin filtros adicionales.
- Riesgo de alucinación: como cualquier modelo de 7B, puede producir información incorrecta; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas: la model card declara únicamente inglés (`en`), por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: los pesos heredan Apache-2.0 del modelo base y del release abliterated, pero el tooling de cuantización HSWQ se distribuye bajo AGPL-3.0, lo que puede afectar a la redistribución del pipeline de cuantización.
- En ComfyUI solo se carga el tower de lenguaje (`Qwen25_7BVLIModel`): el tower de visión se incluye y cuantiza en el checkpoint, pero ninguna ruta de carga de Qwen2.5-VL en ComfyUI lo lee, por lo que las capacidades de visión no son utilizables en ese entorno.
- El pack INT8 sacrifica algo de fidelidad frente al BF16 (coseno mínimo 0,997294): en tareas sensibles conviene validar la calidad antes de sustituir el checkpoint completo.
- La longitud de contexto y los datos de entrenamiento no están documentados en la información disponible, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ussoewwin/Qwen2.5-VL-7B-Instruct-abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Release abliterated upstream: https://huggingface.co/huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated
- Framework de cuantización HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Loader de ComfyUI para ConvRot INT8: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
