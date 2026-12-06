# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores NPU Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base resuelve tareas de comprensión de imagen y texto (image-text-to-text) con 4.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens, ampliable hasta 1.000.000 en variantes extendidas de la familia Qwen3-VL.

La aportación de esta ficha no es un modelo nuevo, sino un artefacto de despliegue: los pesos originales en BF16 se han recomprimido con la técnica BFP (block floating point) de Xylolabs, dejando las capas MLP en bfloat4_b, la atención en bfloat8_b y el resto en bf16. El resultado ocupa 3,294 GB empaquetados frente a los aproximadamente 8 GB del checkpoint original, con una divergencia media de KL de 0,0284 respecto a BF16.

Es relevante para quienes trabajan con hardware no-GPU: permite ejecutar un VLM de 4B en silicio Tenstorrent sin reentrenar ni reescribir el modelo, manteniendo la licencia Apache 2.0 del original. La ficha se centra en las características heredadas del modelo base y en las particularidades del proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + LLM decoder), familia Qwen3-VL |
| Parametros totales | 4.000 millones (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; no se documenta en esta ficha la extensión a 1M |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atención en bfloat8_b, resto en bf16 |
| Idiomas soportados | en, ko (según model card); el modelo base soporta más idiomas, no detallados aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`) |
| Tamano empaquetado | 3,294 GB |
| Divergencia KL media vs BF16 | 0,0284 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que combina un codificador visual con un decoder de lenguaje de la familia Qwen3. Procesa imágenes y texto de forma conjunta y genera respuestas en lenguaje natural. La model card de esta ficha no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a los informes técnicos del modelo original (Qwen3 Technical Report y Qwen2.5-VL Technical Report), que se citan pero no se reproducen aquí.

La innovación técnica de este artefacto es la cuantización BFP (block floating point) aplicada por Xylolabs mediante su herramienta `tensix-bfp-gptq` v0.1.0. Se asigna precisión distinta por tipo de capa: las MLP usan bfloat4_b (bloques de 4 bits con exponente compartido), la atención usa bfloat8_b y el resto permanece en bf16. Según el historial de la model card, una revisión del 27 de noviembre de 2026 cambió la mezcla de capas y redujo la KL de 0,0423 a 0,0284 a costa de crecer de 2,82 GB a 3,29 GB. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar los pesos para el grid Tensix.

## Capacidades

- Generación de texto e imagen-a-texto: descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Razonamiento sobre contenido visual y textual combinado (el modelo base Qwen3-VL incorpora capacidades de razonamiento de la familia Qwen3).
- Comprensión de documentos e imágenes con texto, heredada del linaje Qwen-VL.
- Soporte multilingüe limitado según la model card a inglés y coreano; el modelo base cubre más idiomas, pero esta ficha no los enumera.
- Ejecución sobre NPU Tenstorrent Tensix mediante empaquetado específico (`pack_tensix.py`).
- No se documenta en esta ficha soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades especiales; deben consultarse en la model card del modelo base.

## Casos de uso

- Inspección visual en el borde: desplegar el modelo en un servidor con NPU Tenstorrent Wormhole o Blackhole para clasificar y describir imágenes en entornos donde no hay GPU disponible, aprovechando el formato BFP4 de 3,29 GB.
- Moderación de contenido visual: analizar imágenes subidas por usuarios y generar descripciones o etiquetas para revisión humana, con la ventaja de que el modelo cabe en memoria de un acelerador Tensix de gama media.
- Accesibilidad: generar descripciones textuales de imágenes para lectores de pantalla en aplicaciones, usando la ventana de contexto del modelo base para procesar varias imágenes en una misma sesión.
- Procesamiento de documentos escaneados: extraer y resumir información de capturas y páginas con texto, apoyándose en las capacidades de lectura de la familia Qwen-VL.
- Prototipado en investigación de hardware: evaluar el impacto de la cuantización BFP4 frente a BF16 en tareas multimodales, usando la métrica de KL publicada (0,0284) como referencia de fidelidad.
- Docencia y demostraciones: ejecutar un VLM de 4B en un entorno Tensix de bajo consumo para mostrar pipelines image-text-to-text sin depender de GPUs NVIDIA.
- Integración en pipelines de datos: preprocesar lotes de imágenes para generar metadatos o descripciones que alimenten un índice de búsqueda, siempre que el throughput del acelerador objetivo sea suficiente.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media respecto a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,0284 |
| Tamano empaquetado | 3,294 GB |
| Precision MLP | bfloat4_b |
| Precision atencion | bfloat8_b |

## Requisitos de hardware

- VRAM/NPU: el artefacto está pensado para NPUs Tenstorrent Tensix (Wormhole, Blackhole); el tamaño empaquetado es de 3,294 GB, por lo que se necesita al menos esa capacidad en el acelerador más el espacio de activaciones y del codificador visual.
- GPU: la model card muestra un ejemplo con `transformers` y `device_map="auto"` en `dtype="bfloat16"`, lo que sugiere que puede cargarse en GPU convencional, pero no se garantiza que los pesos BFP4 se ejecuten de forma óptima fuera de Tensix.
- GPU de consumo: no se documenta compatibilidad explícita con RTX 4090 u otras GPU de consumo; el modelo base de 4B en BF16 requeriría del orden de 8-9 GB, pero esta ficha no confirma el comportamiento de los pesos BFP4 en CUDA.
- Despliegue: `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) para carga; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (este) | 4B | 262.144 (heredado) | Apache 2.0 | safetensors BFP4, Tensix | Cuantizado, KL 0,0284 |
| Qwen3-VL-4B-Instruct (base) | 4B | 262.144 | Apache 2.0 | safetensors BF16 | Referencia de fidelidad |
| Qwen2.5-VL-7B-Instruct | 7B | 128.000 | Apache 2.0 | safetensors | Generación anterior, más parámetros |
| Qwen2-VL-2B-Instruct | 2B | 32.768 | Apache 2.0 | safetensors | Alternativa más pequeña de la misma familia |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas opciones.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible respecto a BF16 (KL 0,0284); en tareas sensibles a precisión (OCR fino, razonamiento numérico) puede degradar la calidad frente al modelo base.
- La model card solo declara inglés y coreano; el comportamiento en castellano no está verificado y podría ser inferior al del modelo base.
- No se documentan sesgos específicos de esta versión; al heredar el modelo base, arrastra los sesgos de Qwen3-VL, que deben evaluarse por caso de uso.
- Riesgo de alucinación inherente a los VLM: puede describir objetos o texto inexistentes en la imagen, especialmente con cuantización agresiva.
- El artefacto está optimizado para Tensix; fuera de ese hardware el rendimiento y la corrección de los pesos BFP4 no están garantizados.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución del modelo base y de los scripts incluidos (`NOTICE`, `CODE_LICENSE`).
- El repositorio es reciente (creado en noviembre de 2026) y con pocas descargas (100) y ningún like; la madurez y el soporte comunitario son limitados.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin verificar en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
