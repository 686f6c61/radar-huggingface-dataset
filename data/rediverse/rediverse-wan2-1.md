# ReDiverse/ReDiverse-Wan2.1

## Resumen

ReDiverse-Wan2.1 es un adaptador LoRA de destilación y diversidad publicado por el equipo ReDiverse sobre el modelo base Wan2.1-T2V-14B-StepDistill-CfgDistill-Lightx2v, un modelo de generación de vídeo texto-a-vídeo (text-to-video) desarrollado en el ecosistema Wan 2.1. El adaptador tiene como objetivo introducir diversidad en las muestras generadas y aplicar destilación, según indican las etiquetas del repositorio (lora, diversity, distillation, text-to-video). El modelo base pertenece a la familia Wan 2.1, con 14.000 millones de parámetros en su variante T2V-14B, y la variante sobre la que se aplica ya incorpora técnicas de StepDistill y CfgDistill de LightX2V para reducir pasos de inferencia y eliminar la necesidad de classifier-free guidance.

La relevancia de este adaptador radica en el contexto de los modelos de difusión para vídeo: los LoRA permiten modificar propiedades concretas del modelo base (en este caso, diversidad de salidas) sin necesidad de entrenar desde cero un modelo de 14B, lo que reduce drásticamente el coste computacional de adaptación. El repositorio ocupa solo 0,4 GB en disco, coherente con un adaptador LoRA y no con pesos completos. La ficha se basa únicamente en los metadatos disponibles del repositorio: no se dispone de información detallada sobre datos de entrenamiento, benchmarks ni configuración de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión de vídeo (text-to-video), base Wan 2.1 T2V-14B con StepDistill y CfgDistill |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Wan.2.1-T2V-14B tiene 14 000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,4 GB, típico de LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `lightx2v/Wan2.1-T2V-14B-StepDistill-CfgDistill-Lightx2v`, un modelo de difusión texto-a-vídeo de 14B parámetros de la familia Wan 2.1 al que LightX2V aplica destilación de pasos (StepDistill) y destilación de classifier-free guidance (CfgDistill). Estas técnicas permiten reducir el número de pasos de denoising y eliminar el doble forward pass que exige CFG, lo que reduce el coste de inferencia. El adaptador ReDiverse incorpora, según sus etiquetas, un enfoque de diversidad y destilación adicional sobre este base.

No se dispone de información detallada sobre el dataset de entrenamiento del adaptador, el número de tokens, la composición de datos, la técnica de alineamiento (RLHF, DPO o preferencias), ni los hiperparámetros de entrenamiento del LoRA (rank, alpha, módulos objetivos). Tampoco se especifica si el adaptador se entrenó exclusivamente con datos de vídeo o con datos adicionales de diversidad. No se ha encontrado información sobre innovaciones arquitectónicas específicas del adaptador más allá de las indicadas en las etiquetas.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante el modelo base Wan 2.1 T2V-14B.
- Aplicación de diversidad a las salidas generadas (según la descripción del repositorio).
- Destilación de pasos y de CFG heredada del modelo base LightX2V, que reduce el número de pasos de inferencia.
- Uso como adaptador LoRA sobre el base, lo que permite cargarlo sin reemplazar los pesos completos.
- Capacidades de tool calling, agentes, razonamiento multilingüe o visión: no disponibles (no es un modelo de lenguaje, sino de difusión de vídeo).
- Idiomas soportados: no disponibles.

## Casos de uso

- Generación de vídeo publicitario o de producto: el modelo base T2V-14B puede generar clips de vídeo a partir de prompts descriptivos, y el adaptador LoRA de diversidad permite obtener varias propuestas distintas para el mismo prompt sin cambiar de pipeline.
- Prototipado creativo en preproducción: guionistas y realizadores pueden generar múltiples variantes visuales de una escena para explorar opciones de forma rápida, aprovechando la diversidad inducida por el LoRA.
- Data augmentation para entrenamiento de vídeo: el adaptador puede usarse para aumentar la diversidad de clips sintéticos en datasets de entrenamiento de otros modelos, reduciendo el sesgo de repetición que suele aparecer con destilación de pasos.
- Integración en herramientas de edición asistida: con el modelo base StepDistill/CfgDistill el coste de inferencia es menor (menos pasos y sin CFG), lo que permite ofrecer generación de clips dentro de aplicaciones interactivas con presupuesto de cómputo ajustado.
- Investigación en modelos de difusión de vídeo: permite estudiar el efecto de adaptadores LoRA sobre modelos destilados y comparar el equilibrio entre calidad, velocidad y diversidad.
- Demo y evaluación interna: el repo es de solo 0,4 GB, por lo que resulta ligero de distribuir para pruebas internas, siempre que se cumpla el acceso restringido del repositorio (gated).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 0,4 GB en disco, pero requiere cargar el modelo base Wan.2.1-T2V-14B-StepDistill-CfgDistill-Lightx2v para inferencia.
- VRAM estimada del base 14B en precisión completa (FP16/BF16): del orden de 28 GB para los pesos, más memoria para activaciones y para el decodificador VAE; no disponible como cifra oficial en la información proporcionada.
- GPU recomendadas: A100, H100 y GPUs de gama profesional con 24-80 GB; el base 14B no cabe de forma cómoda en GPUs de consumo de 16 GB sin cuantización/offload.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantización u offloading; no confirmado por el repositorio.
- Opciones de despliegue: no disponibles en la información proporcionada; el ecosistema LightX2V y las herramientas de difusión de vídeo compatibles con Wan 2.1 son los candidatos usuales, pero el repositorio no detalla ninguno.
- Latencia y throughput: no disponibles; el base incorpora destilación de pasos y de CFG para reducir el coste, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReDiverse-Wan2.1 | LoRA sobre Wan 2.1 T2V-14B | Base 14B (LoRA 0,4 GB) | No disponible | No disponible | Apache 2.0 | Gated en HF |
| lightx2v/Wan2.1-T2V-14B-StepDistill-CfgDistill-Lightx2v | Modelo base T2V | 14B | No disponible | No disponible | No disponible | En HF |
| Wan 2.1 T2V-14B (original) | Modelo T2V | 14B | No disponible | No disponible | No disponible | En HF |

No se dispone de modelos comparables adicionales con datos verificables en la información proporcionada; la comparativa se limita al propio base de LightX2V y al Wan 2.1 T2V-14B original.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base sobre el que se aplica y sus condiciones de uso deben verificarse por separado (la información del base no está en esta ficha).
- El adaptador no es un modelo autónomo: requiere cargar el modelo base Wan.2.1-T2V-14B-StepDistill-CfgDistill-Lightx2v, con los requisitos de hardware y licencia que ello conlleve.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión de vídeo: no se han publicado evaluaciones de calidad perceptual, consistencia temporal ni fidelidad al prompt.
- Idiomas soportados no declarados: la calidad de los prompts en castellano frente a inglés no está documentada.
- El repositorio tiene muy poca tracción (5 descargas, 0 likes) y no se dispone de evaluación de terceros; conviene validar en producción antes de adoptarlo.
- No hay información sobre sesgos conocidos ni sobre restricciones específicas más allá de la licencia Apache 2.0 y el acceso gated.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ReDiverse/ReDiverse-Wan2.1
- Modelo base: https://huggingface.co/lightx2v/Wan2.1-T2V-14B-StepDistill-CfgDistill-Lightx2v
- Artículo arXiv (referenciado en tags): arxiv:2611.18550
