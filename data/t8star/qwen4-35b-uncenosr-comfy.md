# t8star/Qwen4-35B-Uncenosr-Comfy

## Resumen

Qwen4-35B-35B-Uncenosr-Comfy es un repositorio de distribución de cuantizaciones GGUF del modelo multimodal Qwen4-35B-A3B, preparado por el usuario t8star para su uso dentro de ComfyUI como motor de mejora de prompts (prompt enhancement) con capacidad de lectura de imágenes. No se trata de un modelo entrenado por t8star: el autor únicamente empaqueta dos variantes GGUF ya existentes (OpenUncensored y AtomicChat AD) junto con sus proyectores visuales en BF16, sin requerir ni modificar los pesos. El modelo base es Qwen4-35B-A3B, un transformer multimodal de tipo Mixture of Experts con 35B parámetros nominales y aproximadamente 3B activos por token (de ahí el sufijo A3B).

El interés del repositorio es práctico: ofrece una vía llana para ejecutar un modelo visión-lenguaje de gran tamaño en local mediante llama.cpp y el plugin T8 Prompt Enhancer, orientado a la generación y refinado de prompts para flujos de difusión en ComfyUI. Los archivos publicados son cuantizaciones Q4_K_M (36,01 GB y 38,58 GB según la variante) acompañadas de proyectores visuales BF16 de 0,90 GB, lo que sitúa el despliegue en el terreno de estaciones de trabajo con GPU de 24 GB o superiores, o bien con offload a CPU/RAM.

La relevancia actual del repo radica en que cubre un nicho concreto —modelos "uncensored" para enriquecimiento de prompts con entrada de imagen— dentro del ecosistema ComfyUI, con licencia Apache 2.0 heredada del modelo base y soporte declarado de chino e inglés. El autor advierte que los pesos upstream están marcados como experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MoE) del modelo base Qwen4-35B-A3B; empaquetado en GGUF para llama.cpp |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); el modelo base se denomina comercialmente 35B-A3B |
| Parametros activos | ~3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el autor recomienda arrancar con 16K en ComfyUI |
| Tipos de cuantizacion | Q4_K_M (principal) y BF16 (proyector visual) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en GGUF BF16 |
| Tamano del repo | 76,4 GB |
| Variantes incluidas | OpenUncensored (Q4_K_M 36,01 GB + mmproj 0,90 GB) y AtomicChat AD (Q4_K_M 38,58 GB + mmproj 0,90 GB) |
| Pipeline | image-text-to-text |
| Descargas | 833 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer multimodal con mezcla de expertos (MoE) en el que cada token activa aproximadamente 3B parámetros de un total nominal de 35B. La rama de visión se materializa en un proyector visual independiente (mmproj) que se carga junto al modelo principal para tareas image-text-to-text. El repositorio no entrena ni ajusta nada: redistribuye las cuantizaciones GGUF publicadas por OpenUncensored y AtomicChat, que a su vez derivan del modelo base Qwen/Qwen4-35B-A3B, y añade los proyectores visuales en BF16 para su uso con llama.cpp.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. Las variantes "Uncensored" y "AD" son ajustes o modificaciones de la comunidad sobre el base, marcadas por sus autores como experimentales; tampoco se documentan aquí sus metodologías de entrenamiento. La innovación técnica destacable del empaquetado es la integración con llama.cpp (build 0.4.10 con interfaz visual nativa en Windows) y la exposición de un nodo específico en ComfyUI para conversaciones multimodales.

## Capacidades

- Generación de texto y conversación multi-turno con system prompt y user prompt independientes.
- Comprensión de imágenes (image-text-to-text) mediante el proyector visual: comparación de imágenes de referencia, análisis de fotogramas de vídeo y descripción visual.
- Mejora y reescritura de prompts para flujos de difusión (texto a imagen y edición de imagen), que es el caso de uso principal del repo.
- Modo de razonamiento ("thinking") activable o desactivable desde el nodo de ComfyUI; el autor recomienda desactivarlo al inicio.
- Soporte bilingüe chino-inglés.
- Integración con ComfyUI mediante el nodo Qwen4GGUFChatT8 y el plugin T8 Prompt Enhancer (v1.45.0 o superior).
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama-cpp-python con soporte qwen4exp.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Mejora de prompts en ComfyUI: el nodo recibe una idea breve del usuario y devuelve un prompt detallado y estructurado para un modelo de difusión, aprovechando el modo texto puro sin cargar el proyector visual.
- Refinado de prompts a partir de imágenes de referencia: se conecta una o varias imágenes al proyector visual y el modelo describe estilo, composición e iluminación para generar un prompt de edición coherente.
- Análisis de fotogramas de vídeo para guionizar prompts: el modelo lee muestras de vídeo y produce descripciones que alimentan flujos de generación o edición posteriores.
- Asistente local de escritura técnica y creativa en chino e inglés, ejecutado íntegramente en la máquina del usuario sin depender de APIs externas.
- Preprocesado de datasets de imagen-texto: generación automática de captions y descripciones detalladas para pares imagen-texto antes de un fine-tuning de difusión.
- Experimentación con modelos "uncensored" en entornos de investigación: evaluación de comportamiento y sesgos de variantes sin filtros en tareas controladas, con la advertencia de que los pesos upstream son experimentales.
- Despliegue en pipelines de generación aumentada por recuperación visual: el modelo puede actuar como capa de comprensión de imágenes dentro de un flujo mayor orquestado por ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 36,01 GB (OpenUncensored) o 38,58 GB (AtomicChat AD), más 0,90 GB del proyector visual. No cabe completo en GPUs de consumo de 16 GB; el autor advierte explícitamente de que no se asuma que un equipo de 16 GB puede alojarlo entero en VRAM.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de 24 GB (RTX 3090/4090) solo con offload parcial a CPU/RAM. Con 48 GB o más se puede mantener el modelo completo en memoria de vídeo.
- Opciones de despliegue: llama.cpp (build con interfaz visual nativa, p. ej. 0.4.10 en Windows), llama-cpp-python con soporte qwen4exp, y el nodo Qwen4GGUFChatT8 dentro de ComfyUI. No se documenta soporte de vLLM ni TGI en la información disponible.
- Contexto recomendado en ComfyUI: 16K de contexto y 2K tokens de salida como punto de partida, ajustando según RAM y VRAM disponibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncenosr-Comfy (este repo) | 56,4B totales, ~3B activos | No disponible (recomendado 16K) | Apache 2.0 | HF, GGUF Q4_K_M | Empaquetado para ComfyUI, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Apache 2.0 | HF | Modelo original sin cuantizar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B | No disponible | Apache 2.0 | HF | Fuente de la variante OpenUncensored |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B | No disponible | Apache 2.0 | HF | Fuente de la variante AD, marcada experimental |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las variantes "Uncensored" y "AD" eliminan o relajan los filtros de seguridad del modelo base; pueden generar contenido inapropiado y no son aptas para aplicaciones orientadas al público sin moderación adicional.
- Los pesos upstream están marcados por sus autores como experimentales, sin garantías de estabilidad o calidad.
- Riesgo de alucinación inherente a los modelos generativos; en tareas de descripción visual puede inventar detalles no presentes en la imagen.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- El repositorio no entrena ni cuantiza: el autor no ofrece soporte sobre el comportamiento del modelo, solo sobre la integración con ComfyUI.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de las variantes upstream.
- Los archivos deben descargarse por pares (modelo + proyector de la misma variante); mezclar variantes o renombrar archivos puede romper la autodetección del plugin.
- El requisito de VRAM (más de 36 GB en Q4_K_M) limita el despliegue a estaciones de trabajo o servidores con offload.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t8star/Qwen4-35B-Uncenosr-Comfy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Fuente AtomicChat AD: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Plugin T8 Prompt Enhancer: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8
- Release v1.45.0: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/releases/tag/v1.45.0
- Instrucciones de instalación local de Qwen4: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/blob/v1.45.0/docs/LOCAL_QWEN4.md
- Workflow de ejemplo: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/blob/v1.45.0/example_workflows/qwen4_gguf_chat_example.json
- Checksums: https://huggingface.co/t8star/Qwen4-35B-Uncensor-Comfy/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/t8star/Qwen4-35B-Uncensor-Comfy/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
