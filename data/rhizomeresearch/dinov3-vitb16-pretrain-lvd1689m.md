# RhizomeResearch/dinov3-vitb16-pretrain-lvd1689m

## Resumen

DINOv3 es una familia de modelos de visión auto-supervisados desarrollados por Meta AI (Facebook Research). El modelo original escala el entrenamiento DINO a un Vision Transformer de 7B de parámetros y lo destila en una familia de backbones ViT y ConvNeXt más pequeños, usando "Gram anchoring" para mantener características densas nítidas a alta resolución. El paper se publicó en 2025 (arXiv:2508.10104).

Esta ficha concreta corresponde a `RhizomeResearch/dinov3-vitb16-pretrain-lvd1689m`, una conversión independiente de los pesos oficiales `facebook/dinov3-vitb16-pretrain-lvd1689m` al formato JAX/Equinox para la librería Meristax. No es un modelo generativo: es un extractor de características de imagen (image-feature-extraction), pensado para producir embeddings visuales densos y globales reutilizables en tareas downstream.

La relevancia de esta conversión es de infraestructura: permite ejecutar los pesos DINOv3 en el ecosistema JAX/Equinox (con `jax.vmap` para batching y carga verificada por SHA-256), algo que no ofrece la versión original en PyTorch. El checkpoint ocupa 342,7 MB y tiene 85.669.632 parámetros (ViT-Base con parche de 16). La variante LVD-1689M está entrenada sobre imágenes web curadas; existen variantes SAT-493M entrenadas con imágenes de satélite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16) |
| Parametros totales | 85.669.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo Base con tamaño de parche 16 (ViT-B/16), derivado del entrenamiento auto-supervisado DINOv3. El pipeline original de Meta entrena un ViT de 7B parámetros con objetivos DINO auto-supervisados y lo destila en backbones más pequeños; la innovación técnica destacada es el "Gram anchoring", que preserva la calidad de las características densas a resoluciones altas. La variante LVD-1689M se entrena sobre un corpus de imágenes web curadas (LVD-1689M); la variante SAT-493M usa imágenes satelitales.

Esta conversión concreta no aporta entrenamiento nuevo: transforma los pesos oficiales al layout de parámetros JAX/Equinox de Meristax y los almacena en safetensors. El proceso partió de un archivo de Equimo 2.0.0-a1 (`poiretclement/equimo`, SHA-256 `af21a7e396329375498c6b40bd7247949d81320265ecfbe73e341651cb6fad67`). La carga construye el modelo sin asignar pesos aleatorios y verifica cada descarga contra su digest SHA-256. No se documentan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO (no aplicables a un modelo auto-supervisado de visión).

## Capacidades

- Extracción de características de imagen (embeddings globales y mapas de características densos).
- Representaciones visuales auto-supervisadas reutilizables para clasificación, segmentación, detección y recuperación (retrieval) por similitud.
- Características densas de alta calidad a alta resolución gracias al Gram anchoring del entrenamiento original.
- Ejecución en JAX/Equinox con `jax.vmap` para procesar lotes; entrada de un único ejemplo sin batchear.
- Carga con selección de `dtype` y `device` para precisión y acelerador.
- Verificación de integridad de pesos por SHA-256 durante la carga.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Búsqueda visual y recuperación por similitud: usar los embeddings globales para indexar un catálogo de imágenes y recuperar las más parecidas mediante distancia coseno, aprovechando que DINOv3 produce representaciones robustas sin fine-tuning.
- Segmentación semántica zero-shot o con cabecera ligera: extraer los mapas de características densas del ViT-B/16 y entrenar un decodificador pequeño encima, útil cuando no se dispone de un dataset grande etiquetado.
- Clasificación de imágenes con pocas etiquetas: congelar el backbone y entrenar un clasificador lineal sobre las características, un patrón habitual en evaluación de modelos auto-supervisados.
- Detección de duplicados y near-duplicates en pipelines de datos: calcular embeddings de un corpus de imágenes y agrupar por similitud para deduplicar datasets de entrenamiento.
- Control de calidad industrial o agrícola: usar las características densas para segmentar defectos o regiones de interés en imágenes de inspección, integrándolo en un pipeline JAX ya existente.
- Preprocesamiento para modelos multimodales: servir como codificador visual congelado en arquitecturas visión-lenguaje que ya operan en JAX/Equinox.
- Investigación en representaciones visuales: reproducir experimentos de probing sobre un backbone DINOv3 dentro del ecosistema JAX sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas (ImageNet k-NN, linear probe, ADE20k, etc.); para resultados del modelo original conviene consultar el paper arXiv:2508.10104 y la model card oficial de `facebook/dinov3-vitb16-pretrain-lvd1689m`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 85,7M parámetros en fp32 el modelo ocupa aproximadamente 0,34 GB de pesos, más activaciones según resolución de imagen y tamaño de lote.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote; A100, H100 o RTX 4090 son holgadas para este tamaño. También es viable en GPUs consumer modestas (por ejemplo, RTX 3060 en adelante) con lotes pequeños.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía documentada en esta conversión; para el modelo original en PyTorch, el repositorio oficial `facebookresearch/dinov3`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos de texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-B/16 LVD-1689M (esta conversión, Meristax/JAX) | 85,7M | no aplica (visión) | Extracción de características | DINOv3 License | Hugging Face (RhizomeResearch) |
| DINOv3 ViT-B/16 LVD-1689M (original, PyTorch) | 85,7M | no aplica (visión) | Extracción de características | DINOv3 License | Hugging Face (facebook) |
| DINOv3 ViT-S/16 o ViT-L/16 (misma familia) | menor / mayor | no aplica (visión) | Extracción de características | DINOv3 License | Hugging Face (facebook) |
| DINOv2 ViT-B/14 | no disponible en esta ficha | no aplica (visión) | Extracción de características | DINOv2 License | Hugging Face (facebook) |

La comparación relevante es entre esta conversión y el checkpoint oficial: misma arquitectura y mismos pesos de origen, distinto runtime (JAX/Equinox frente a PyTorch). Las cifras de rendimiento comparativo entre DINOv3 y DINOv2 no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3 License, no MIT ni Apache-2.0: los términos pueden cambiar upstream; hay que revisar la versión vigente antes de uso comercial. El archivo LICENSE del repo es una instantánea y NOTICE contiene la atribución requerida.
- Es una conversión independiente, no un release oficial de Meta: no implica endorsement de los autores originales.
- Modelo puramente visual: no genera texto, no razona y no soporta instrucciones; no debe presentarse como un LLM.
- No se documentan sesgos específicos en la información disponible, pero al entrenarse sobre imágenes web curadas puede heredar sesgos de representación de ese corpus.
- Riesgo de alucinación no aplicable en el sentido generativo; sí existe riesgo de características poco fiables en dominios muy alejados del corpus de entrenamiento (por ejemplo, imágenes médicas o de satélite si se usa la variante LVD en lugar de SAT).
- Resolución de entrada y política de redimensionado no documentadas en esta ficha; conviene consultar el `config.json` y el repositorio oficial.
- La API de Meristax toma un ejemplo sin batchear; el batching debe hacerse explícitamente con `jax.vmap`.
- Sin métricas publicadas en esta conversión: validar el comportamiento antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-vitb16-pretrain-lvd1689m
- Modelo original: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo de origen Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
