# terry-ai/SocialDecider-Auto-0.8B-v1.0

## Resumen

SocialDecider-Auto-0.8B-v1.0 es un modelo de clasificación de texto especializado en decisiones condicionadas por políticas para el dominio automovilístico, desarrollado por terry-ai. Se trata de un fine-tuning del backbone Qwen3.5-0.8B (873.438.784 parámetros reales) al que se le añade una cabeza de decisión entrenada en FP32 que devuelve elecciones categóricas (`choice`), juicios booleanos (`noul`) y puntuaciones ordenadas (`score`) con distribuciones de probabilidad asociadas. No es un modelo de chat: requiere un endpoint propio (`/v1/systemone`) sobre vLLM 0.34.0 con un overlay de compatibilidad incluido en el repositorio.

Su relevancia radica en que empaqueta una tarea clásica de análisis de opinión y moderación (relevancia, sentimiento hacia un objetivo, categorización de contenido y selección de vehículo) como un problema de decisión estructurada con probabilidades calibradas por tipo, en lugar de generación libre de texto. El objetivo declarado son textos automovilísticos en chino, con evaluación secundaria sobre traducciones pareadas al inglés.

La versión v1.0 se publica con licencia Apache-2.0 para los pesos, aunque los componentes del runtime tienen licencias distintas. El checkpoint seleccionado es el paso 4000 y el artefacto es un backbone fusionado en BF16 con tokenizador exacto y calibración por tipo de pregunta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con cabeza de decisión conjunta entrenada en FP32 |
| Parámetros totales | 873.438.784 (backbone 0.8B; la cabeza añade parámetros adicionales) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens con evidencia de calidad; 16.384 tokens solo como capacidad de serving |
| Tipos de cuantización | no disponible (se publica en BF16; el ejemplo de serving usa `--dtype bfloat16`) |
| Idiomas soportados | zh, en (inglés evaluado solo sobre traducciones pareadas de posts chinos) |
| Licencia | Apache-2.0 para los pesos; los componentes del runtime tienen licencias distintas |
| Formato de pesos | safetensors (artefacto fusionado standalone en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only, y le superpone una cabeza de decisión de esquema conjunto entrenada en FP32 que produce tres tipos de salida: elección categórica, juicio booleano y puntuación ordenada, cada una con su distribución de probabilidad y calibración específica por tipo. El artefacto publicado es un backbone fusionado en BF16 con el tokenizador exacto, de modo que no requiere descargar el modelo base ni fusionar adaptadores. El checkpoint seleccionado es el 4000, documentado en `export_provenance.json`.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El conjunto de evaluación declarado es `terry-ai/SocialDecider-Auto-Holdout-EN-v1.0`, con 1.817 decisiones por idioma (3.634 en total). La innovación técnica principal es el modo de ejecución: el modelo corre en el motor de pooling nativo de vLLM mediante el endpoint `/v1/systemone`, sin servidor de inferencia separado ni proceso externo para la cabeza de decisión, aunque exige vLLM 0.34.0 más un overlay de compatibilidad y no está cualificado sobre vLLM estándar sin parchear.

## Capacidades

- Clasificación de texto con salida estructurada: elección categórica, sí/no booleano y puntuación ordenada, cada una con distribución de probabilidad.
- Decisiones condicionadas por políticas: el usuario aporta preguntas e instrucciones/criterios en la petición, y el modelo devuelve la decisión junto con su probabilidad.
- Análisis de sentimiento hacia un objetivo concreto (por ejemplo, valorar a la vez el producto y el servicio del concesionario, con categoría "mixed" cuando coexisten elogio y crítica).
- Evaluación de relevancia de contenido automovilístico.
- Categorización de contenido de posts sociales del sector.
- Selección de vehículo a partir de texto.
- Procesamiento de entrada como texto plano o como estado JSON.
- Capacidades multilingües limitadas a chino e inglés (el inglés solo validado sobre traducciones pareadas del chino).
- No soporta tool calling ni function calling, ni razonamiento multi-paso tipo agente: es un modelo de pooling para clasificación, no de chat.
- Solo texto: la inferencia de imagen, audio y vídeo no está cualificada (el serving desactiva multimodal con `--limit-mm-per-prompt '{"image":0,"video":0}'`).

## Casos de uso

- Monitorización de reputación de marca en redes sociales: enviar posts automovilísticos en chino con preguntas de sentimiento y relevancia, y obtener decisiones con probabilidad para priorizar alertas cuando la confianza cae por debajo de un umbral.
- Moderación y categorización de contenido en foros o comunidades de coches: clasificar cada mensaje por temática (relevancia, tipo de contenido) usando preguntas de elección categórica definidas por el equipo de comunidad.
- Análisis de voz del cliente en concesionarios: procesar reseñas y comentarios que mezclan opinión sobre el vehículo y sobre el servicio postventa, aprovechando la categoría "mixed" para separar señales de producto y de atención al cliente.
- Asistencia a la selección de vehículo en asistentes de compra: dado un texto de preferencias del usuario, devolver una elección de vehículo con puntuación ordenada y distribución de probabilidad para ordenar recomendaciones.
- Enriquecimiento de datasets para pipelines de analítica: usar el endpoint `/v1/systemone` en lote para etiquetar corpus automovilísticos con esquemas de decisión personalizados y calibrar posteriormente con las probabilidades devueltas.
- Investigación en evaluación de modelos de decisión: el playground en ZeroGPU y los scripts de benchmark del repositorio permiten comparar los tres modelos de la familia con criterios editables y gráficos de probabilidad.
- Clasificación con contexto largo en documentos o hilos: hasta 8.192 tokens con evidencia de calidad permite procesar hilos completos de foro o fichas técnicas extensas en una sola petición de decisión.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precisión en chino (1.817 decisiones) | 90,26 % |
| Precisión en inglés (1.817 decisiones pareadas) | 84,31 % |
| Precisión combinada (3.634 decisiones) | 87,29 % |

Las puntuaciones miden concordancia con referencias adjudicadas por IA, y el conjunto inglés incluye traducciones marcadas para revisión. No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 873 millones de parámetros en BF16 los pesos ocupan aproximadamente 1,75 GB, a lo que hay que sumar la cabeza de decisión y la caché KV. El ejemplo de serving reserva 2.147.483.648 bytes (2 GiB) para caché KV.
- GPU validadas: NVIDIA A800 según la model card; se requiere una GPU NVIDIA compatible con el driver correspondiente.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo en la información disponible; el playground usa ZeroGPU de Hugging Face con Transformers y límite de 4.096 tokens.
- Despliegue: exclusivamente vLLM 0.34.0 con el overlay de compatibilidad incluido (`install_compat.py`), runner `pooling`, endpoint `/v1/systemone`. No se documenta soporte para llama.cpp, Ollama o TGI.
- Entorno: Python 3.12, compilador C/C++, variables `UNSLOTH_CLEF_FAST=1` y `VLLM_WORKER_MULTIPROC_METHOD=spawn`, flags `--enforce-eager`, `--max-num-seqs 1`, `--no-enable-prefix-caching` y `--no-enable-chunked-prefill`.
- Latencia y throughput: no disponibles; la configuración de referencia limita a una secuencia por lote (`--max-num-seqs 1`), lo que sugiere baja concurrencia en el despliegue validado.
- El paquete no incluye binarios de GPU ni librerías de compatibilidad de driver; el instalador verifica hashes de fuentes upstream y del overlay y crea una copia aislada del paquete, sin editar la instalación de vLLM.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables de la misma categoría (clasificadores de decisión condicionados por políticas sobre backbone de 0.8B). La familia SocialDecider-Auto incluye otros dos modelos según la colección del autor, pero no se detallan sus especificaciones. Como referencia estructural, el modelo se apoya en Qwen3.5-0.8B, cuyo rendimiento base no se incluye en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SocialDecider-Auto-0.8B-v1.0 | 873.438.784 | 8K calidad / 16K serving | Apache-2.0 (pesos) | Hugging Face, runtime vLLM parcheado |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | no disponible | Hugging Face |
| Otros modelos de la familia SocialDecider-Auto | no disponible | no disponible | no disponible | Colección del autor |

## Limitaciones y advertencias

- El modelo solo está validado para texto automovilístico en chino; la calidad en inglés nativo o en otros dominios no está establecida, y el conjunto inglés procede de traducciones pareadas con marcas de revisión.
- Es un modelo de clasificación, no de chat: no admite conversación libre, tool calling ni razonamiento multi-paso.
- Requiere vLLM 0.34.0 más el overlay incluido; vLLM estándar sin parchear no está cualificado y no se garantiza compatibilidad con otras versiones.
- El contexto de 16.384 tokens es solo capacidad de serving; la evidencia de calidad se limita a 8.192 tokens.
- Las métricas de benchmark miden concordancia con referencias adjudicadas por IA, no con anotación humana, lo que puede introducir sesgos del adjudicador.
- Riesgo de alucinación en las decisiones: al devolver distribuciones de probabilidad, conviene aplicar umbrales de confianza y revisión humana en decisiones sensibles.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad en la información disponible.
- La licencia Apache-2.0 cubre los pesos, pero los componentes del runtime tienen licencias distintas que deben revisarse antes de un uso comercial.
- El despliegue de referencia usa `--max-num-seqs 1` y `--enforce-eager`, lo que limita el throughput; para producción hay que dimensionar concurrencia y autenticación de red (el servidor se enlaza a localhost por defecto).
- No se incluyen binarios de GPU ni librerías de compatibilidad de driver; para despliegues reproducibles hay que fijar el commit de la release además de las dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terry-ai/SocialDecider-Auto-0.8B-v1.0
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluación: https://huggingface.co/datasets/terry-ai/SocialDecider-Auto-Holdout-EN-v1.0
- Playground en ZeroGPU: https://huggingface.co/spaces/terry-ai/SocialDecider-Auto-Playground
- Colección de la familia: https://huggingface.co/collections/terry-ai/socialdecider-auto-v10-6b0ec9ca770e58a601f7eba9
- Repositorio con scripts de uso, serving y benchmark: https://github.com/terry-code-lab/SocialDecider-Auto
- Detalles del benchmark: https://github.com/terry-code-lab/SocialDecider-Auto/blob/main/docs/benchmark.md
