# nihui-szyl/h3-image-ncnn

## Resumen

MiniMax-H3-Image es un modelo de generación de imágenes a partir de texto (text-to-image) y de edición con imagen de referencia (image-to-image), empaquetado por nihui-szyl en formato ncnn para su ejecución con backend Vulkan y precisión BF16. El repositorio no contiene el modelo original en su formato nativo, sino una conversión optimizada del transformer DiT (Diffusion Transformer) de MiniMax-H3-Image, dividida en un núcleo dependiente de imagen y texto y unos bancos de condicionamiento fijos precalculados. Está pensado para desarrolladores que quieran ejecutar generación de imágenes en hardware variado (CPU o GPU con Vulkan) sin depender de los frameworks de inferencia habituales.

La conversión aplica una estrategia de despliegue dividido: el núcleo del transformer (40,14 GB en BF16) se separa de los bancos de modulación fija, disponibles para 4, 5 y 6 pasos de muestreo, y de un productor de condicionamiento en línea opcional (26,11 GB). Esto permite reproducir presets validados sin recalcular el condicionamiento en cada arranque, a costa de un consumo de almacenamiento y memoria considerable. El repositorio completo ocupa 119,6 GB, aunque la descarga mínima recomendada para el despliegue preparado ronda los 93,46 GB.

El modelo resulta relevante por su enfoque de portabilidad: al usar ncnn y Vulkan, ofrece una vía de ejecución fuera del ecosistema CUDA/PyTorch, con streaming de pesos cuando la VRAM o la RAM son insuficientes. No obstante, la información pública disponible es escasa: no se detallan parámetros totales, longitud de contexto textual, licencia ni idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para generacion de imagenes, empaquetado en ncnn |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos ncnn en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ncnn (`.bin` + `.param`), BF16; sidecars SHA256 y manifiesto JSON |

## Arquitectura y entrenamiento

El modelo original es un Diffusion Transformer (DiT) para text-to-image y edición con imagen de referencia. La conversión a ncnn divide el transformer en dos grafos: un núcleo dependiente de imagen y texto (`transformer-core.ncnn.bin` + `.param`, 40,14 GB) y un productor de condicionamiento en línea (`fixed-build/modulations.ncnn.bin` + `.param`, 26,11 GB). Los bancos de modulación fija (`fixed-modulations-bf16.bin` y sus variantes de 4 y 5 pasos) contienen los tensores de condicionamiento precalculados para los presets validados de 6, 4 y 5 pasos respectivamente. Según la model card, el núcleo copia los pesos del checkpoint retenido byte a byte y los bancos preservan las cargas tensoriales de los presets validados, con solo metadatos actualizados para hacer las identidades independientes de las marcas de descarga.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. La model card tampoco documenta innovaciones de arquitectura más allá del esquema de despliegue dividido y los formatos de banco `H3FIXED` (versiones 3 y 4). El runtime requiere soporte para el layout unificado de DiT dividido y las identidades portables `H3-fixed-model-v2`. El condicionamiento en línea se ejecuta antes del muestreo, respeta los presupuestos de RAM/VRAM configurados y libera los pesos del productor antes de cargar el núcleo; el banco BF16 temporal se elimina al destruir la instancia del modelo. Recalcular el condicionamiento en un backend distinto puede redondear los valores de forma diferente, por lo que para reproducir un preset validado conviene mantener los mismos bancos.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline declarado.
- Edición de imágenes con imagen de referencia (image-to-image / reference-image editing).
- Muestreo configurable en 6 pasos (preset por defecto validado) y en 4 o 5 pasos (experimentales).
- Condicionamiento en línea opcional para cualquier número de pasos mediante el productor dividido.
- Ejecución en CPU y en GPU con backend Vulkan, con streaming de pesos cuando la memoria es insuficiente.
- Verificación de integridad mediante sidecars SHA256 y manifiesto (`dit-manifest.json`, `dit-SHA256SUMS`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Generación de ilustraciones y concept art en estaciones de trabajo sin GPU NVIDIA: al ejecutarse sobre Vulkan y CPU, el modelo permite producir imágenes en equipos con GPUs integradas o de otros fabricantes, usando streaming de pesos para ajustarse a la memoria disponible.
- Edición de imágenes con referencia en flujos de diseño: la capacidad image-to-image permite partir de una imagen existente y aplicar transformaciones guiadas por texto, útil para iterar variantes de un diseño manteniendo la composición de referencia.
- Prototipado rápido en entornos de escritorio: con el preset de 6 pasos precalculado, el desarrollador puede generar imágenes sin necesidad de recalcular el condicionamiento en cada arranque, reduciendo el tiempo de puesta en marcha.
- Despliegue en entornos con recursos limitados: el streaming de pesos del runtime nativo permite ejecutar el modelo aunque la VRAM no aloje los 40 GB del núcleo, a cambio de mayor latencia dependiente de RAM y almacenamiento.
- Reproducibilidad de resultados en investigación: los bancos fijos y las identidades `H3-fixed-model-v2` permiten fijar un preset y comparar salidas entre ejecuciones, aunque el backend puede alterar la imagen final.
- Integración en pipelines de conversión de modelos: el repositorio sirve como referencia para empaquetar modelos DiT en ncnn con despliegue dividido, verificación de checksums y formatos de banco versionados.
- Experimentación con schedules de muestreo: los bancos de 4 y 5 pasos permiten evaluar compromisos entre calidad y número de pasos, aunque siguen marcados como experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de FID, CLIP score ni comparaciones cuantitativas con otros modelos, y tampoco documenta latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el núcleo del transformer ocupa 40,14 GB en BF16; no cabe completo en GPUs de consumo. El runtime nativo hace streaming de pesos cuando es necesario, por lo que la VRAM mínima real depende de la configuración de presupuesto.
- Almacenamiento: la descarga mínima del despliegue preparado es de aproximadamente 93,46 GB (87,04 GiB); el repositorio completo ocupa 119,6 GB. Con el productor de condicionamiento en línea se añaden unos 26,11 GB.
- RAM: no se documenta un mínimo; el streaming de pesos implica que la RAM y el almacenamiento condicionan la velocidad.
- GPU recomendadas: no se especifican modelos concretos. Al usar Vulkan, el modelo puede ejecutarse en GPUs AMD, Intel y NVIDIA compatibles con Vulkan, además de CPU.
- ¿Cabe en GPU de consumo? El núcleo no cabe entero en GPUs de consumo; solo es viable mediante streaming de pesos, con la penalización de velocidad correspondiente.
- Opciones de despliegue: runtime ncnn con backend Vulkan o CPU, mediante la opción `-m` apuntando a `models/h3image`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo original que permitan una comparación rigurosa con otros modelos de text-to-image. Como referencia estructural, otros modelos de difusión de gran tamaño suelen distribuirse en formatos safetensors o GGUF para frameworks como diffusers o ComfyUI, mientras que este repositorio es una conversión específica a ncnn con despliegue dividido; no se dispone de cifras para contrastar parámetros, contexto o calidad.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; no se puede confirmar si el uso comercial está permitido. Conviene verificar la licencia del modelo original MiniMax-H3-Image antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados para los prompts de texto.
- No se dispone de parámetros totales, contexto textual ni detalles del entrenamiento, lo que dificulta evaluar sesgos y cobertura.
- Los schedules de 4 y 5 pasos son experimentales y alteran el schedule de 6 pasos publicado; su calidad no está garantizada.
- Distintos backends de ejecución (CPU frente a Vulkan) pueden producir imágenes finales diferentes; para reproducir un preset hay que mantener los mismos bancos validados.
- Recalcular el condicionamiento en un backend distinto puede redondear los valores de forma diferente.
- El tamaño del repositorio (119,6 GB) y del núcleo (40,14 GB) imponen requisitos elevados de almacenamiento y memoria; el streaming de pesos reduce el rendimiento.
- Los ficheros del modelo deben permanecer inmutables durante su uso; el runtime confía en los sidecars de checksum verificados en lugar de recalcular los pesos grandes en cada arranque.
- No se documentan medidas de mitigación de sesgos ni evaluaciones de seguridad.
- Riesgo de alucinación visual y de artefactos inherente a los modelos de difusión; no se aportan métricas de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nihui-szyl/h3-image-ncnn
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
