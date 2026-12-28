# rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-Comfy es un derivado del modelo multimodal Muse-Glimmer 1.5 30B, publicado por el usuario rzgar como encoder de texto en un unico archivo para ComfyUI. Se trata de una version "abliterated" y sin censura del modelo base de meta-models, reempaquetada para aprovechar el soporte nativo de Muse-Glimmer en ComfyUI.

El paquete esta pensado para flujos de generacion de imagen y video en ComfyUI, donde el modelo actua como encoder de texto. Cada archivo incluye los pesos del modelo, el tokenizador, la configuracion y el modelo borrador DFlash2 (decodificacion especulativa). El repositorio ocupa 70,4 GB y ofrece tres cuantizaciones orientadas a distintos tipos de GPU.

Su relevancia es acotada: es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, publicado el 28 de diciembre de 2026. La funcionalidad multimodal completa (vision) aun no esta disponible en la integracion de ComfyUI, por lo que este artefacto solo cubre texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (ficha orientada a ComfyUI; el modelo base incluye decoder de imagen/video y encoder de vision) |
| Parametros totales | 30B (segun nombre e ID del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8, NVFP4 (Blackwell), INT8 convrot |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors de archivo unico (difusion single-file) para ComfyUI |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de que pertenece a la familia Muse-Glimmer 1.5 y que se distribuye como un modelo multimodal (image-text-to-text) con decoder de generacion y encoder de vision. El artefacto aqui publicado es una conversion "abliterated" (eliminacion de componentes de rechazo mediante intervenciones en los pesos) y sin censura, empaquetada para ComfyUI, e incluye un modelo borrador DFlash2 para decodificacion especulativa.

No consta informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas del modelo base. La unica informacion disponible sobre el pipeline es que el archivo incorpora pesos, tokenizador, configuracion y el borrador especulativo en un unico safetensors.

## Capacidades
- Generacion de texto orientada a la creacion de prompts y descripciones para flujos de imagen/video en ComfyUI.
- Codificacion de texto para el decoder multimodal de Muse-Glimmer 1.5 dentro de ComfyUI.
- Decodificacion especulativa con DFlash2 incluida en el archivo.
- Variante "uncensored/abliterated": reduce las restricciones de rechazo del modelo base.
- Workflows de ejemplo para modos instruct y chat incluidos en el repositorio.
- No soporta vision en ComfyUI actualmente: las entradas de imagen o video se ignoran silenciosamente.
- No se declara soporte de tool calling, agentes ni thinking mode.

## Casos de uso
- Generacion de prompts cinematicos en ComfyUI: el modelo actua como encoder de texto y se combina con un modelo de difusion para producir imagenes a partir de descripciones largas y sin restricciones de contenido.
- Workflows instruct/chat dentro de ComfyUI: los workflows incluidos permiten usar el modelo en nodos conversacionales para refinar prompts o iterar sobre ideas de composicion antes de renderizar.
- Investigacion sobre tecnicas de abliteration: permite evaluar el efecto de la eliminacion de pesos de rechazo en un modelo 30B multimodal comparandolo con el original de meta-models.
- Aceleracion de inferencia con decodificacion especulativa: al incluir el borrador DFlash2 en un archivo unico, se puede medir el numero de tokens aceptados por paso en generaciones de texto largas.
- Benchmark de cuantizaciones (W4A8 frente a NVFP4 e INT8 convrot): el repositorio ofrece tres variantes para comparar calidad de reconstruccion y consumo de VPU en distintos entornos de ComfyUI.
- Prototipado en entornos con GPUs Blackwell con NVFP4: permite evaluar un encoder 30B en formato de 4 bits nativo de NVIDIA para reducir huella en memoria en flujos de difusion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Los tres archivos vienen cuantizados; tamaños exactos por archivo no disponibles. El paquete completo ocupa 70,4 GB en el repositorio.
- Variante W4A8 indicada como opcion "para la mayoria de usuarios" (pesos de 4 bits, activaciones de 8 bits).
- Variante NVFP4 indicada para GPUs Blackwell.
- Variante INT8 convrot indicada como "mayor precision" (mayor consumo de memoria).
- No se especifican GPUs concretas recomendadas ni si cabe en GPU de consumo; no obstante, la variante W4A8 sugiere que el objetivo es reducir la huella para ser viable en GPUs de consumo de gama alta (24 GB), dato no confirmado.
- Opciones de despliegue: ComfyUI (soporte nativo de Muse-Glimmer); para multimodal completo, HF Transformers; para vision, llama.cpp con el projector de vision; vLLM y Ollama no esta confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas | Datos de rendimiento |
|---|---|---|---|---|---|
| rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy | 30B | No disponible | Apache 2.0 | Single-file para ComfyUI, texto solo, unico archivo | No disponible |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | No disponible | Apache 2.0 | Modelo multimodal completo original | No disponible |
| rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored | 30B | No disponible | Apache 2.0 | Variante NVFP4/Unsloth de la misma serie | No disponible |

Comparativa de benchmarks frente a modelos similares no disponible.

## Limitaciones y advertencias
- La abliteration reduce el rechazo del modelo, lo que aumenta el riesgo de contenido inapropiado o inseguro en produccion; es responsabilidad del usuario filtrar salidas.
- La variante es experimental; riesgo de alucinacion y de degradacion de calidad tras la eliminacion de pesos de rechazo.
- Soporte de vision no disponible en ComfyUI: entradas de imagen y video se ignoran sin aviso.
- No hay informacion sobre contexto, idiomas ni datos de entrenamiento; no se recomienda su uso en produccion sin evaluacion interna.
- Repositorio con 0 descargas y 0 likes: sin evidencia comunitaria de fiabilidad.
- Licencia Apache 2.0 permite uso comercial del artefacto publicado, pero el modelo base podria tener condiciones adicionales no verificadas en esta ficha; conviene revisar la tarjeta de meta-models/Muse-Glimmer-1.5-30B.
- Los tres archivos comparten nombre de modelo pero difieren en cuantizacion; usar el equivocado degrada calidad o falla en GPUs no Blackwell (NVFP4).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy
- Archivo W4A8: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_w4a8.safetensors
- Archivo NVFP4: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_nvfp4.safetensors
- Archivo INT8 convrot: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/resolve/main/muse_glimmer_1.5_30b_uncensored_comfy_int8_convrot.safetensors
- Workflows instruct y chat: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-Uncensored-Comfy/tree/main/workflow
- Variante NVFP4 Unsloth uncensored: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
