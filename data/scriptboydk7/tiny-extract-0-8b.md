# ScriptBoyDK7/tiny-extract-0.8b

## Resumen

tiny-extract-0.8b es un modelo multimodal especializado en extracción estructurada de datos (JSON conforme a esquema) a partir de texto, imágenes y audio. Lo desarrolla ScriptBoyDK7 como un fine-tuning de Qwen/Qwen3.5-0.8B, un modelo base de 0,8B parámetros, y se distribuye bajo licencia Apache 2.0. El modelo está diseñado para una tarea muy concreta: dado un esquema JSON y una fuente multimodal, devolver una salida estrictamente parseable y conforme al esquema, algo crítico en pipelines de automatización documental.

La relevancia de este modelo radica en que demuestra que un modelo de menos de 1.000 millones de parámetros, entrenado con SFT de parámetros completos y un GRPO ligero (100 pasos), puede alcanzar el 100% de parseabilidad estricta de JSON en texto y el 98,20% de cumplimiento estricto de esquema en el conjunto de evaluación de 663 registros. Es un ejemplo de "system-1" especializado: no pretende razonamiento general, sino fiabilidad de formato en una tarea acotada, con un coste de entrenamiento de aproximadamente 3 horas y 15 minutos en una única NVIDIA L40S.

El modelo tiene 852.985.920 parámetros de pesos según los metadatos del Hub, un tamaño de repositorio de 1,7 GB y se publica en formato safetensors para la librería transformers, con pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.5-0.8B; codificadores de visión y audio congelados durante el fine-tuning, LM completo descongelado) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se evaluó en bfloat16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal con codificadores de visión y audio. El entrenamiento se realizó en dos etapas. La primera, SFT de parámetros completos durante 2 épocas con schedule de learning rate coseno y seguimiento de validación por modalidad, manteniendo congelados los codificadores de visión y audio y descongelando el modelo de lenguaje completo. La segunda, un GRPO ligero de 100 pasos inicializado desde el mejor checkpoint del SFT, con G = 4 rollouts por prompt generados mediante vLLM en modo colocate, y una recompensa verificable que combina parseabilidad de JSON, cumplimiento estricto de JSON-Schema y precisión de valores hoja.

El entrenamiento completo se ejecutó en una única NVIDIA L40S de 48 GB, con aproximadamente 2 horas de SFT y 75 minutos de GRPO. La innovación técnica destacable es el uso de una recompensa verificable multi-componente (parseo, esquema y exactitud de hojas) para reforzar el cumplimiento de formato sin sacrificar la exactitud de los valores extraídos, aplicada a un modelo de escala muy reducida.

## Capacidades

- Extracción de datos estructurados en JSON estrictamente conforme a un esquema proporcionado, a partir de fuentes de texto, imagen y audio.
- Generación de salida parseable con alta fiabilidad: 100,00% de parseabilidad estricta en texto y 96,08% en el conjunto global de 663 registros.
- Procesamiento multimodal: entrada image-text-to-text, con evaluación separada por modalidad (texto, imagen y audio).
- Cumplimiento de JSON-Schema estricto (98,20% en texto, 93,21% global).
- Capacidad conversacional (etiqueta conversational en los metadatos del Hub).
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso; el modelo está orientado a "system-1" y a la extracción directa.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Extracción de campos de facturas y recibos: dado un esquema con campos como importe, fecha, NIF y proveedor, el modelo procesa la imagen del documento y devuelve JSON conforme al esquema, aprovechando su 91,43% de parseabilidad estricta en imagen.
- Digitalización de formularios escaneados en pipelines de back-office: el modelo convierte formularios en registros estructurados listos para inserción en base de datos, con validación posterior mediante el propio JSON-Schema.
- Extracción de entidades de contratos y documentos legales en texto: con un 100,00% de parseabilidad estricta y un 85,18% de precisión de hojas sensible a mayúsculas en texto, es adecuado para pipelines donde el formato debe ser siempre válido y la revisión humana se centra en los valores.
- Procesamiento de notas de voz o grabaciones de atención al cliente: el modelo extrae campos estructurados de audio (parseabilidad estricta del 70,69% tras GRPO), útil en triaje donde se tolera revisión posterior.
- Enriquecimiento de catálogos y fichas de producto: a partir de texto e imágenes de producto, el modelo rellena esquemas con atributos como nombre, precio y categoría, integrándose en procesos batch.
- Clasificación y extracción en pipelines de CI/CD de datos: al ser un modelo de 0,8B con salida JSON verificable, puede desplegarse como paso de validación de esquemas en procesos automatizados de ingesta documental.
- Extracción de metadatos de publicaciones o anuncios con imagen y texto combinados: el modelo recibe ambos y devuelve un objeto JSON con los campos solicitados.

## Benchmarks y rendimiento

Evaluación sobre 663 registros held-out (500 texto, 105 imagen, 58 audio) con vLLM en bfloat16, decodificación greedy y max_new_tokens=3072.

| Etapa | Strict Parse | Strict Schema | Leaf Acc (CS) | Exact Match (CS) | Leaf Acc (CI) | Hit Max Tok |
|---|---:|---:|---:|---:|---:|---:|
| SFT (2 épocas) | 95,32% | 92,16% | 51,94% | 37,86% | 52,52% | 24 |
| SFT + GRPO (100 pasos) | 96,08% | 93,21% | 52,29% | 38,16% | 52,89% | 18 |

Desglose por modalidad (SFT + GRPO):

| Modalidad | N | Strict Parse | Strict Schema | Leaf Acc (CS) | Exact Match (CS) | Hit Max Tok |
|---|---:|---:|---:|---:|---:|---:|
| texto | 500 | 100,00% | 98,20% | 85,18% | 49,60% | 0 |
| imagen | 105 | 91,43% | 83,81% | 48,49% | 4,76% | 2 |
| audio | 58 | 70,69% | 67,24% | 10,15% | 0,00% | 16 |

El GRPO mejora todas las métricas globales y reduce las truncaciones por max_new_tokens de 24 a 18. La mayor ganancia se da en audio: strict parse pasa del 60,34% al 70,69% y strict schema del 56,90% al 67,24%, reduciendo los bucles descontrolados de 23 a 16.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,7 GB de pesos más overhead de activaciones y codificadores multimodales; cabe holgadamente en GPUs consumer con 4-8 GB de VRAM.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para despliegues de mayor concurrencia; en consumer, cualquier RTX con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers (documentado en la model card con AutoProcessor y AutoModelForImageTextToText), vLLM (usado en la evaluación), y presumiblemente llama.cpp/Ollama/TGI aunque no se documentan explícitamente.
- Latencia y throughput: no disponible; el entrenamiento se realizó con vLLM colocate en una L40S, pero no se publican cifras de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| tiny-extract-0.8b | 852.985.920 | no disponible | Apache 2.0 | Extracción JSON multimodal especializada | Hugging Face (22 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8B (base) | no disponible | Apache 2.0 / Qwen | Modelo base multimodal general | Hugging Face |
| Otros extractores JSON especializados de escala similar | no disponible | no disponible | no disponible | Extracción estructurada | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El rendimiento en audio es bajo: 10,15% de precisión de hojas sensible a mayúsculas y 0,00% de exact match, con 16 truncaciones por max_new_tokens; no es fiable para extracción exacta en audio sin revisión humana.
- El rendimiento en imagen es moderado: 48,49% de precisión de hojas y 4,76% de exact match; el formato es mayoritariamente válido pero los valores extraídos requieren verificación.
- El modelo está especializado en extracción JSON; no es adecuado para razonamiento general, generación de código, matemáticas complejas ni conversación abierta.
- Riesgo de alucinación en los valores extraídos, especialmente en imagen y audio, donde la precisión de hojas es baja.
- No se documentan sesgos conocidos ni cobertura de idiomas; los idiomas soportados figuran como no disponibles.
- El modelo tiene solo 22 descargas y 0 likes en el Hub, con fecha de creación en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B puede tener condiciones adicionales de la licencia Qwen que conviene revisar.
- El contexto máximo no está documentado, lo que limita la planificación de despliegues con entradas largas.
- La evaluación se realizó con decodificación greedy y max_new_tokens=3072; el comportamiento con muestreo o con esquemas más complejos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ScriptBoyDK7/tiny-extract-0.8b
- Repositorio GitHub (código, scripts de entrenamiento y logs): https://github.com/Sid00867/tiny-extract-0.8b
- Leaderboard SOB: https://huggingface.co/spaces/JigsawStack/sob
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
