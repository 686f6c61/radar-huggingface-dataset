# WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3

## Resumen

Inkling 2 Mini UD-Q3_K_XL-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini, desarrollado por Thinking Machines y publicado por el usuario WaveCut. Se trata de una cuantización de 3 bits (la mayor de esa profundidad en la familia) que conserva los bloques ggml del GGUF de referencia de Unsloth sin recuantizar las matrices, y que va acompañada de la torre de visión en Q8_0 y de dos drafters para decodificación especulativa (DSpark, de la release original, y DFlash2, de incoai).

El modelo base es un transformer con repetición de capas (looped transformer) y mezcla de expertos: 24 capas almacenadas que se ejecutan como 48 visitas, con un núcleo de capas 6-17 repetido tres veces con los mismos pesos. Tiene 26.400 millones de parámetros totales y 3.400 millones activos por token, con atención de 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128 y sin rotación posicional. El pipeline declarado es image-text-to-text: acepta imágenes y texto y produce texto.

Su relevancia práctica es que permite ejecutar un MoE multimodal de 26,4B parámetros en hardware de consumo gracias a la cuantización de 3 bits (15,1 GB de repositorio), manteniendo razonamiento, tool calling, salida estructurada y decodificación especulativa. La contrapartida es que el artefacto solo funciona en el fork NInfer-all de WaveCut, no en NInfer estándar ni en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con repetición de capas (looped transformer) y mezcla de expertos; 24 capas almacenadas ejecutadas como 48 visitas (preludio 0-5, núcleo 6-17 repetido tres veces, coda 18-23) |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.400 millones (3.4B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (3 bits; expertos enrutados mayoritariamente en NVFP4 e i-quants); torre de visión en Q8_0; drafter DFlash2 en Q8_G32 (grupos de 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería ninfer; bloques ggml originales) |

## Arquitectura y entrenamiento

La arquitectura es un transformer poco convencional: 24 capas almacenadas que se recorren como 48 visitas. Las capas 0-5 forman el preludio, las capas 6-17 constituyen el núcleo y se ejecutan tres veces con los mismos pesos, y las capas 18-23 forman la coda. Cada visita mantiene sus propias claves, valores e historiales de convolución, lo que permite que la repetición de pesos no implique reutilizar el mismo estado de atención. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128 y no emplea rotación posicional. Sobre esa columna vertebral se monta una mezcla de expertos con 26,4B parámetros totales y 3,4B activos por token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el material proporcionado. Sí se indica que el modelo incorpora una torre de visión (pipeline image-text-to-text), salida de razonamiento en bloques propios y bloques JSON de llamadas a herramientas. En el plano de la inferencia, el artefacto habilita decodificación especulativa mediante el drafter DSpark de la release (activo por defecto con una sola petición en curso), el drafter DFlash2 de incoai (opción `--spec dflash2`) o búsqueda por contexto, además de reutilización de prefijos de prompt y hasta 64 peticiones concurrentes.

## Capacidades

- Generación de texto y razonamiento, con la salida de razonamiento separada en bloques propios (etiquetas think).
- Procesamiento de imágenes mediante la torre de visión de la release (entrada image-text-to-text).
- Tool calling: los bloques JSON de llamada a herramientas se devuelven como tool calls compatibles con el formato de OpenAI.
- Salida estructurada y argumentos de herramientas estrictos.
- Decisiones tipadas y reranking.
- Decodificación especulativa con DSpark y DFlash2, o por búsqueda en contexto.
- Reutilización de prefijos de prompt y servicio concurrente de 1 a 64 peticiones.
- Ejecución de los expertos enrutados en GPU, en memoria host fijada o leídos directamente del archivo.

## Casos de uso

- Automatización de atención al cliente multimodal: el modelo puede recibir texto e imágenes (capturas, fotos de producto) y mantener conversaciones multi-turno con reutilización de prefijos de prompt, lo que reduce el coste de contexto en sesiones largas.
- Asistentes de agente con tool calling: los bloques JSON de llamada se devuelven como tool calls de OpenAI y admiten argumentos estrictos, por lo que el modelo puede encadenar pasos con APIs externas sin postprocesado frágil.
- Extracción de información estructurada: la salida estructurada y las decisiones tipadas permiten convertir documentos o imágenes en registros con esquema fijo para pipelines de ingestión de datos.
- Reranking en búsqueda y RAG: el modo de reranking tipado permite reordenar candidatos recuperados dentro de un pipeline de recuperación aumentada, con latencia baja gracias a los 3,4B parámetros activos.
- Generación de código asistida con decodificación especulativa: en despliegues de un solo usuario, el uso por defecto de DSpark acelera la generación de tokens, útil en asistentes de programación locales.
- Despliegue en hardware de consumo: con 15,1 GB de pesos en cuantización de 3 bits, es viable en GPU consumer de 16-24 GB para prototipos y uso personal de un modelo multimodal con razonamiento.
- Procesamiento de lotes con concurrencia: hasta 64 peticiones simultáneas con reutilización de prefijos, adecuado para servicios de inferencia moderados con prompts compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es de fidelidad de cuantización medida por Unsloth frente a UD-Q8_K_XL: divergencia KL media de 0,0174 y el mismo token top en el 96,3 % de posiciones (frente a 0,0269 de KLD en UD-IQ3_XXS, con 1,97 GB menos).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 15,1 GB; en inferencia habrá que sumar memoria para la caché KV, imágenes y, si se activa, el contexto. Los autores indican que los expertos enrutados pueden residir en GPU, en memoria host fijada o leerse del propio archivo, lo que permite repartir la carga.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. La imagen Docker referenciada usa CUDA 13.4 (CUDA 12.9 para Pascal y Volta), lo que sugiere soporte de hardware antiguo vía el fork.
- GPU de consumo: con 15,1 GB de pesos, el modelo debería caber en tarjetas de 16 GB o más si el resto del estado se gestiona fuera de la GPU, aunque no hay cifras confirmadas en el material.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master` de iamwavecut/ninfer-all), mediante releases de GitHub o la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9`). NInfer estándar rechaza el archivo; el drafter DSpark requiere la release `2026-11-24.1` o posterior y el drafter DFlash2 la `2026-11-24.7` o posterior. No hay soporte indicado para vLLM, llama.cpp mainline, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini UD-Q3_K_XL (este) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | GGUF, solo NInfer-all |
| Inkling 2 Mini UD-IQ4_XS (NInfer-all) | 26,4B / 3,4B | no disponible | Apache 2.0 | GGUF, 16,0 GiB, solo NInfer-all |
| Inkling 2 Mini UD-Q8_K_XL (NInfer-all) | 26,4B / 3,4B | no disponible | Apache 2.0 | GGUF, 19,1 GiB, referencia de fidelidad |
| Inkling 2 Mini UD-IQ3_XXS (NInfer-all) | 26,4B / 3,4B | no disponible | Apache 2.0 | GGUF, 1,97 GB menos, KLD 0,0269 |

Todos los artefactos comparables son variantes de cuantización del mismo modelo base. No se dispone de datos para comparar frente a modelos de otras familias.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: NInfer estándar no soporta este archivo y la familia Inkling 2 solo existe en esa línea; no funcionará en llama.cpp, Ollama, vLLM ni TGI.
- Restricción de versión del motor: el drafter DSpark exige la release `2026-11-24.1` o posterior y DFlash2 la `2026-11-24.7` o posterior; el autor advierte que no probó releases anteriores. La release `2026-11-24.6` solo se probó con otro archivo (UD-IQ4_XS) y con DSpark y `--spec none`.
- Cuantización de 3 bits: aunque la fidelidad es buena (KLD 0,0174 y 96,3 % de coincidencia en token top), es una cuantización agresiva y puede degradar el rendimiento en tareas sensibles a precisión; para máxima fidelidad existen UD-IQ4_XS y UD-Q8_K_XL.
- Riesgo de alucinación: no hay evaluados ni cautelas específicas publicados en la información disponible para este modelo; aplican las precauciones habituales en modelos de razonamiento multimodal.
- Sesgos e idiomas: no disponible; la ficha de Hugging Face no declara idiomas soportados, por lo que no se puede garantizar calidad multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas sin verificación previa.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso habituales; el autor no añade restricciones propias en la model card.
- Mantenimiento del proyecto: el autor indica que financia las instancias de GPU del fork con fondos propios y busca patrocinadores, lo que es un riesgo de continuidad para producción.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer (original): https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Variantes cuantizadas del mismo modelo publicadas por WaveCut:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
