# promc/MAGI-2-preview-quantized

## Resumen

MAGI-2-preview-quantized es un repositorio de artefactos cuantizados derivados de MAGI-2 Preview, un modelo de generación de vídeo desarrollado por Sand AI. La ficha corresponde al usuario promc, que publica versiones comprimidas de los expertos enrutados (routed experts) del modelo base en tres formatos: NF4, NVFP4 y MXFP4, junto con un codificador de texto Qwen3.5 cuantizado en NF4 y un extracto compacto opcional de los tensores no-expertos.

El objetivo del repositorio es reducir el consumo de memoria del modelo para facilitar su despliegue en hardware con VRAM limitada. El paquete completo ocupa 200,80 GB repartidos en shards de Safetensors, e incluye 36 shards por variante de expertos más 8 shards para el text encoder. No se trata de un checkpoint autónomo: requiere el runtime Mirai y los componentes no-expertos originales del modelo base para funcionar.

Es relevante ahora porque los formatos de cuantización de baja precisión (FP4) aplicados a arquitecturas de mezcla de expertos permiten ejecutar modelos de generación de vídeo en GPUs de gama alta para consumidor o en nodos como NVIDIA DGX Spark, algo impracticable con los pesos en BF16/FP32 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con expertos enrutados y tensores no-expertos, más codificador de texto Qwen3.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4, NVFP4 (E2M1 con escalas E4M3), MXFP4; BF16/FP32 para tensores no-expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards; 36 por variante de expertos, 8 para el text encoder) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 Preview es un generador de vídeo con arquitectura de mezcla de expertos. Los pesos publicados en este repositorio separan los expertos enrutados de los tensores no-expertos: los expertos se cuantizan a 4 bits en tres esquemas distintos y los tensores no-expertos permanecen en BF16/FP32 sin pérdida. El codificador de texto es Qwen3.5, una arquitectura solo de texto cuantizada con bitsandbytes NF4 y doble cuantización, con cómputo en BF16.

Los detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de este repositorio es la implementación de formatos empaquetados FP4 para expertos enrutados: NF4 con tamaño de bloque 64 y bloque anidado 256 (schema v2), NVFP4 con pesos E2M1 y escalas E4M3 de bloque 16 (schema v9), y MXFP4 (schema v4). Se incluye un extracto compacto de 1.263 tensores no-expertos que excluye 108 tensores de expertos enrutados y no es un modelo autónomo.

## Capacidades

- Generación de vídeo a partir de texto, con refinamiento de alta definición en BF16.
- Codificación de texto mediante Qwen3.5 (arquitectura solo de texto).
- Ejecución de expertos enrutados en precisión de 4 bits (NF4, NVFP4, MXFP4).
- Inferencia nativa W4A8 con MXFP4 en NVIDIA DGX Spark (GB10, SM121) con FlashInfer 0.7.7 y runtime Mirai modificado localmente.
- Inferencia nativa W4A4 con NVFP4 validada en DGX Spark con FlashInfer 0.6.8.post1.
- Compatibilidad con el codec Mirai para los formatos serializados v2, v4 y v9.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de vídeo en estaciones de trabajo con VRAM limitada: los expertos enrutados en NF4 (56,08 GB) o MXFP4 (57,76 GB) reducen el peso total frente a BF16, permitiendo cargar el modelo en GPUs de 80 GB o en configuraciones multi-GPU con menos memoria por dispositivo.
- Despliegue en NVIDIA DGX Spark: la variante MXFP4 está cualificada para inferencia W4A8 en GB10 (SM121) con FlashInfer 0.7.7, lo que permite ejecutar generación de vídeo en un nodo de escritorio de NVIDIA.
- Investigación en cuantización FP4: el repositorio incluye scripts de cuantización y recetas portables que permiten reproducir y validar los formatos NF4, NVFP4 y MXFP4 sobre los 36 shards de cada variante.
- Integración en pipelines de generación de vídeo con runtime Mirai: los componentes se descargan de forma independiente (expertos, text encoder y preview compacto) y se combinan con los tensores no-expertos originales del modelo base.
- Evaluación comparativa de esquemas de cuantización: al publicar tres formatos FP4 del mismo modelo y revisión, se pueden comparar calidad visual, tamaño y compatibilidad de runtime entre NF4, NVFP4 y MXFP4.
- Prototipado con el preview compacto: el archivo `non_expert.safetensors` (10,68 GB) permite iterar en CPU con PyTorch y Safetensors sobre los tensores no-expertos antes de combinar con los expertos empaquetados.
- Refinamiento HD en BF16: el flujo de generación base y refinamiento BF16 se completó localmente con la variante MXFP4, lo que permite usar el modelo para tareas de superresolución de vídeo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 200,80 GB en disco. La variante de expertos NF4 pesa 56,08 GB, NVFP4 61,15 GB y MXFP4 57,76 GB; el text encoder NF4 pesa 15,13 GB y el preview compacto 10,68 GB. La VRAM necesaria para inferencia no está cuantificada en la información disponible.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121) está validada para MXFP4 (W4A8) y NVFP4 (W4A4). No se especifican otras GPU en la información proporcionada.
- Compatibilidad con GPU de consumidor: no disponible.
- Opciones de despliegue: runtime Mirai (con codec para los formatos v2, v4 y v9) y FlashInfer (0.7.7 para MXFP4, 0.6.8.post1 para NVFP4). El extractor compacto puede ejecutarse con PyTorch en CPU y Safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base de referencia es sand-ai/MAGI-2-preview, del que este repositorio es una derivación cuantizada; no se han encontrado alternativas de la misma categoría con datos verificables en la información disponible.

## Limitaciones y advertencias

- No es un checkpoint autónomo: requiere el runtime Mirai y los componentes no-expertos originales del modelo base (tensores BF16 del denoiser).
- La compatibilidad de NF4 y NVFP4 con el preview compacto no está cualificada.
- El runtime nativo completo probado para NVFP4 y MXFP4 incluye cambios locales no publicados; la revisión cualificada del runtime no está liberada públicamente.
- La calidad visual y la cualificación del refinador están pendientes según la model card.
- Las recetas portables de cuantización no garantizan reproducción byte a byte; no se ha verificado una re-exportación completa con los scripts públicos.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline definido y sin idiomas declarados, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- Licencia Apache 2.0 con atribución a Sand AI MAGI-2 Preview y al codificador Qwen3.5 (Copyright 2026 Alibaba Cloud); deben revisarse LICENSE y NOTICE para el uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/promc/MAGI-2-preview-quantized
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Revisión del modelo base utilizada: https://huggingface.co/sand-ai/MAGI-2-preview/tree/2dea51b64db47ee5b4402d36fd90829a0c58913b
- Repositorio Mirai: https://github.com/seruva19/mirai
- Revisión de Mirai para la receta MXFP4: https://github.com/seruva19/mirai/tree/89a1b8fc81bc144ab8938faea911a8d0a389cd8b
- Scripts de cuantización: scripts/README.md (dentro del repositorio)
