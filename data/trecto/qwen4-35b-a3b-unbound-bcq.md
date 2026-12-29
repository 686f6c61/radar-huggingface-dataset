# Trecto/Qwen4-35B-A3B-Unbound-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-BCQ es una cuantización en formato BCQ v3.0 del modelo Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura ("uncensored") de Qwen4-35B-A3B desarrollado por nokeepai (nokeep.ai) y empaquetado por el usuario Trecto. Se trata de un modelo de mezcla de expertos (MoE) con capacidad de procesamiento imagen-texto (pipeline `image-text-to-text`), orientado a tareas conversacionales, de razonamiento, código y matemáticas, con soporte multilingüe en ocho idiomas declarados más `multilingual`.

Su relevancia radica en dos factores: por un lado, es una variante que elimina las capas de seguridad del modelo base, lo que lo hace útil para investigación sobre alineamiento y evaluación de modelos sin censura; por otro, introduce un formato de pesos nativo propietario (BCQ v3.0) diseñado específicamente para ejecutarse en GPUs AMD BC-250 a través del runtime PreonStar (`p36`). Según la model card, el modelo ocupa 11,80 GiB de VRAM residente y alcanza entre 96,5 y 96,8 tokens por segundo en decodificación sin MTP, y entre 146,5 y 148,4 tokens por segundo con decodificación especulativa (MTP).

Es importante señalar que, aunque el ID del repositorio indica "35B-A3B", los metadatos del Hub reportan 20.480.458.752 parámetros totales en los pesos, y el repositorio ocupa 47,4 GB. El modelo está bajo licencia Apache 2.0, manteniendo la atribución de nokeep.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4, con atención, GatedDeltaNet, expertos enrutados y cabeza MTP para decodificación especulativa |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); el nombre del repositorio indica 35B-A3B |
| Parametros activos | No disponible de forma explícita; el sufijo "A3B" sugiere ~3B activos |
| Longitud de contexto | ~128K seguros con cuantización Q8/Q4 y ~180K con Q4/Q4 (MTP desactivado) en una BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ v3.0 (q8r para filas calientes de la cabeza, nf4b para filas frías); PLE opcional en Q8_0; visión en q6r o q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y `multilingual` |
| Licencia | Apache 2.0 (con atribución a nokeep) |
| Formato de pesos | BCQ v3.0 nativo (no GGUF): `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, directorios `experts/` y `ple/`; visión en safetensors (mmproj) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con 256 expertos enrutados distribuidos en 40 capas. La arquitectura incorpora capas de atención estándar (q/k/v/o), proyecciones GatedDeltaNet de entrada y salida, un experto compartido y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa. El fine-tune "Unbound" de nokeep modificó todos estos componentes respecto al Qwen4-35B-A3B original: los expertos enrutados (gate_up con diferencia relativa máxima del 0,7 %, down con 3,8 %), la atención y GatedDeltaNet (hasta 3,9 %), la `lm_head` (22,5 %, correspondiente al arreglo multilingüe de nokeep), la cabeza MTP (hasta 34 %) y también `embed_tokens`, routers y PLE.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el fine-tune. La model card indica que el modelo "sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida". La cuantización BCQ v3.0 aplica una cabeza "bucketizada": 58.969 filas calientes se mantienen en q8r (21.446 filas que concentran el 99,5 % de la masa eval6 de Unbound más 37.523 filas para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas) y 189.351 filas frías pasan a nf4b. Existe además una tabla PLE (Positional Language Embedding) opcional en Q8_0 con mmap de host de 20,27 GiB.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (evaluado en el dominio `math` de eval6).
- Generación de código en contexto agéntico (dominio `agentic_code` de eval6).
- Uso de herramientas / function calling (dominio `tools` de eval6).
- Capacidades de visión: procesamiento imagen-texto mediante un mmproj opcional en safetensors (q6r o q8r), con caché de visión activable mediante `P36_VISION_KEEP_CACHE=1`.
- Capacidad de decodificación especulativa mediante cabeza MTP, con parámetros `--mtp-draft` y `--mtp-margin`.
- Soporte multilingüe en inglés, chino, portugués, español, japonés, coreano, ruso y árabe, más etiqueta `multilingual`.
- Capacidad "uncensored": el modelo responde a instrucciones que el modelo base rechaza, sin capa de seguridad añadida.

## Casos de uso

- **Investigación sobre alineamiento y seguridad**: el modelo permite estudiar el comportamiento de un MoE sin capas de seguridad, comparando sus respuestas con el Qwen4-35B-A3B original en tareas de evaluación de riesgos y sesgos. Es adecuado porque elimina explícitamente los filtros del base, lo que facilita análisis controlados en entornos de laboratorio.
- **Despliegue en hardware AMD BC-250**: el formato BCQ v3.0 y el runtime PreonStar están optimizados para esta GPU con 16 GB de VRAM, donde el modelo cabe en 11,80 GiB residentes y alcanza ~96,7 t/s de decodificación. Es adecuado para entornos con hardware AMD de bajo coste y Vulkan.
- **Asistente de código con tool calling**: el dominio `agentic_code` obtiene un KL de 0,0400 y un Top-1 del 93,75 % frente al profesor BF16, lo que indica que la cuantización preserva bien el comportamiento de generación de código y llamadas a herramientas. Puede integrarse en pipelines que requieran function calling.
- **Procesamiento de imágenes con texto**: gracias al mmproj q6r (338 MiB, ~2x más rápido en codificación de imagen que el GGUF de 586 MiB), el modelo puede describir imágenes, responder preguntas visuales o extraer información de capturas y documentos escaneados.
- **Generación multilingüe con contexto largo**: con ~128K tokens de contexto seguro en Q8/Q4, es adecuado para resumir documentos largos en español, portugués, chino o árabe, aunque la cabeza bucketizada pierde algo más de precisión en chino y coreano (KL de 0,0049 y 0,0078 respectivamente).
- **Evaluación comparativa de cuantizaciones**: el paquete incluye métricas eval6 (PPL, KL, Top-1, Top-5) frente al profesor BF16, lo que lo convierte en un caso de estudio para validar recetas de cuantización BCQ en modelos MoE.
- **Chatbot conversacional interno**: el dominio `chat` mantiene un KL de 0,0714 y un Top-1 del 91,25 %, suficiente para asistentes internos con moderación propia, dado que el modelo no incluye capa de seguridad.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno de asistente, profesor BF16 Unbound, top-4096) mediante evaluador Torch `bcq_eval6.py`, sin cuantización KV en runtime:

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,425 | 1,438 | 0,0200 | 97,44 % | 99,98 % |
| agentic_code | 10.013 | 2,375 | 2,367 | 0,0400 | 93,75 % | 99,71 % |
| math | 14.916 | 1,804 | 1,808 | 0,0470 | 95,66 % | 99,89 % |
| chat | 17.080 | 3,165 | 3,179 | 0,0714 | 91,25 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,279 | 2,285 | 0,0513 | 93,87 % | 99,84 % |

Como referencia, la misma receta sobre el Qwen4-35B-A3B base mide 0,0671 de KL y 92,79 % de Top-1 frente a su propio profesor.

Impacto de la cabeza bucketizada frente a una cabeza q8r completa (p36, Wikipedia reservada):

| pt | es | zh | ja | ru | ar | ko | all |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0019 | 0,0016 | 0,0049 | 0,0025 | 0,0023 | 0,0017 | 0,0078 | 0,0032 |

Con una concordancia Top-1 global del 98,87 %. El chino y el coreano son los idiomas más penalizados.

Rendimiento en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 2026-12-11), tres repeticiones intercaladas frente al Qwen4-35B-A3B-BCQ v3.0 base en el mismo binario:

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | Unbound BCQ |
|---|---:|---:|
| MTP desactivado | 96,4–96,8 t/s | 96,5–96,8 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 153,3–155,3 t/s | 146,5–148,4 t/s |

La cabeza MTP de Unbound se reentrenó junto con el cuerpo, por lo que la decodificación especulativa conserva casi toda su ganancia (−5 % frente al base).

## Requisitos de hardware

- VRAM residente estimada: 11,80 GiB según la model card, en formato BCQ v3.0.
- GPU objetivo: AMD BC-250 con 16 GB de VRAM (placa con Vulkan), donde el modelo cabe con margen para ~128K de contexto en Q8/Q4 o ~180K en Q4/Q4 con MTP desactivado.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo tipo RTX 4090; el runtime PreonStar se presenta con backend Vulkan, orientado a BC-250. No disponible para otras consumer GPUs.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`) con soporte BCQ v3.0 (commit mínimo `4882b3d`+ para cabeza bucketizada y `9c7d94e`+ para PLE Q8_0). No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que el formato nativo no es GGUF.
- Visión: requiere un build de PreonStar con soporte de visión BCQ; el mmproj q6r ocupa 338 MiB (vs 586 MiB del GGUF, ~2x más rápido en codificación de imagen) y el q8r ocupa 444 MiB.
- PLE: opcional, 20,27 GiB en mmap de host para la tabla `ple_ngram_q8_0.gguf`.
- Latencia y throughput estimados: 96,5–96,8 t/s de decodificación con MTP desactivado y 146,5–148,4 t/s con MTP `d5/m1` en BC-250 a contexto 2K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-BCQ | 20,48B en pesos (nombre indica 35B-A3B, ~3B activos) | ~128K (Q8/Q4) / ~180K (Q4/Q4, MTP off) | KL 0,0513 y Top-1 93,87 % frente a profesor BF16 en eval6 | Apache 2.0 | BCQ v3.0, solo PreonStar (p36) |
| Qwen4-35B-A3B-BCQ v3.0 (base cuantizado) | Mismo tamaño que el anterior | Similar | KL 0,0671 y Top-1 92,79 % frente a profesor BF16 | Apache 2.0 | BCQ v3.0, solo PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | ~35B totales / ~3B activos | No disponible | Profesor de referencia (PPL 2,279 en eval6) | Apache 2.0 | Safetensors BF16, requiere runtime original |

La comparativa detallada con otros modelos de la misma categoría (por ejemplo, otras variantes Qwen4 o MoE de tamaño similar fuera del ecosistema BCQ) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Sin capa de seguridad**: la model card advierte explícitamente de que el modelo sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin moderación añadida. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- **Compatibilidad muy restringida**: el formato BCQ v3.0 solo se ejecuta en PreonStar (`p36`) con backend Vulkan; no hay soporte GGUF, vLLM, TGI, Ollama ni llama.cpp. Esto limita la portabilidad y los entornos de producción.
- **Complejidad de despliegue**: requiere compilar PreonStar, descargar el paquete correcto (`v3.0`, excluyendo PLE si ya se dispone de él) y configurar rutas de visión y PLE con scripts concretos.
- **Pérdida de precisión multilingüe**: la cabeza bucketizada degrada más el chino (KL 0,0049) y el coreano (KL 0,0078) que los idiomas europeos (KL 0,0016–0,0019). Existe una alternativa con corte al 99,9 % que añade ~26 MiB y unas 26K filas en 8 bits, pero requiere reconstruir la cabeza con `bcq_pack_head_bucket.py`.
- **Riesgo de alucinación**: no se han publicado tasas de alucinación específicas; al ser un fine-tune uncensored, la probabilidad de generar contenido falso o dañino aumenta cuando falta moderación externa.
- **Datos de entrenamiento opacos**: no se conocen composición del dataset, número de tokens ni método de alineamiento del fine-tune Unbound. Las evaluaciones eval6 se realizaron con Torch y no se ejecutaron en el runtime p36 para este paquete (se espera un margen de ±6 % según los paquetes base y ThinkingCap).
- **Repositorio con pocas señales de comunidad**: 363 descargas y 0 likes en el momento de la consulta, con actualización reciente. No hay evidencia de validación independiente.
- **Licencia Apache 2.0 con atribución a nokeep**: es necesario respetar el `NOTICE` de nokeep y sus términos de atribución al redistribuir derivados.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Repositorio del runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Archivo de visión q6r: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ/blob/main/vision/mmproj-Qwen4-35B-A3B-q6r.safetensors
- Archivo de visión q8r: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ/blob/main/vision/mmproj-Qwen4-35B-A3B-q8r.safetensors
- Documentación de la cabeza bucketizada: `gguf-tools/bcq_pack_head_bucket.py` dentro del repositorio PreonStar
