# tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-lora

## Resumen

El repositorio `tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-lora` contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`, un modelo vision-lenguaje (VLM) de la familia Qwen 3.5. El adaptador está especializado en extracción estructurada de documentos vietnamitas, concretamente en la generación de JSON guiado por esquema (Part 1 Schema-Guided JSON) y en la inducción de esquemas (Part 2 Schema Induction). Lo publica el usuario independiente tanphongsudo, no el equipo de Qwen/Alibaba.

Se trata de un adaptador de bajo rango (r=16 aplicado a las capas del LLM) entrenado durante una sola época sobre el conjunto `VI_DocJSON_V2 train_full_1200` con un prompt unificado S0. El autor reporta puntuaciones de 93,69 en el conjunto de desarrollo (100 ejemplos) y 93,51 en el conjunto "Golden6". El repositorio pesa aproximadamente 0,1 GB, lo que corresponde únicamente a los pesos del adaptador, no al modelo base completo.

Su relevancia es acotada: es un artefacto de fine-tuning muy específico para OCR y extracción de documentos en vietnamita, con cero descargas y cero likes en el momento de la consulta, y sin licencia declarada. Resulta útil como referencia técnica para pipelines de document AI en vietnamita sobre una base Qwen 3.5 de 2B parámetros, pero no es un modelo generalista ni un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer vision-lenguaje Qwen3.5-2B |
| Parametros totales | No disponible (el adaptador LoRA es de bajo rango; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA, export type `lora`) |
| Rango LoRA | 16 (capas del LLM) |
| Epocas de entrenamiento | 1 |
| Revision del modelo base | `15852e8c16360a2fea060d615a32b45270f8a8fc` |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un modelo vision-lenguaje de la familia Qwen 3.5 que combina un codificador visual con un transformer de lenguaje. El adaptador LoRA modifica únicamente las capas del LLM (no se especifica si también las proyecciones del codificador visual), con rango r=16. No se detalla en la información disponible el número de módulos objetivo, el alpha, el dropout ni la tasa de aprendizaje empleados.

El entrenamiento consistió en una única época sobre el conjunto `VI_DocJSON_V2 train_full_1200`, con un prompt unificado denominado S0, orientado a dos tareas: generación de JSON guiado por esquema y inducción de esquema a partir de documentos. El autor reporta métricas de 93,69 sobre el split de desarrollo de 100 ejemplos y 93,51 sobre el conjunto "Golden6". No se especifica la composición del dataset, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO; al ser un fine-tuning supervisado de extracción estructurada, lo habitual sería entrenamiento supervisado sobre pares documento-JSON.

## Capacidades

- Extracción de información estructurada de documentos vietnamitas en formato JSON guiado por un esquema proporcionado.
- Inducción de esquema: generación de un esquema JSON a partir de un documento sin esquema previo.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), es decir, entrada visual con instrucciones textuales.
- Conversación multi-turno según el tag `conversational`.
- Soporte de vietnamita e inglés.
- No se documenta soporte de tool calling, function calling, agentes, matemáticas avanzadas ni audio en la información disponible.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el adaptador convierte la imagen de un documento en un JSON con campos definidos (fechas, importes, proveedor), lo que permite alimentar sistemas contables sin transcripción manual.
- Extracción de datos de formularios administrativos: dado un esquema de campos, el modelo rellena el JSON correspondiente a partir de la imagen escaneada, útil en gestorías y trámites.
- Inducción de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo propone una estructura JSON a partir del contenido visual, lo que sirve como paso previo a la definición de plantillas de extracción.
- Procesamiento por lotes de archivos históricos: al ser un adaptador de 0,1 GB sobre una base de 2B, puede desplegarse en GPUs modestas para procesar grandes volúmenes de escaneos vietnamitas.
- Enriquecimiento de bases de datos documentales: conversión de PDFs e imágenes a registros JSON estructurados para su indexación y búsqueda.
- Prototipado rápido de pipelines de document AI en vietnamita: al estar basado en un modelo pequeño, permite iterar con coste de cómputo bajo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas internas de su conjunto de evaluación, no benchmarks estándar:

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (100 ejemplos) | Puntuacion reportada por el autor | 93,69 |
| Golden6 | Puntuacion reportada por el autor | 93,51 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la información disponible, ni se especifica la métrica exacta empleada en las puntuaciones anteriores.

## Requisitos de hardware

- El adaptador en sí ocupa ~0,1 GB; los requisitos reales vienen determinados por el modelo base Qwen3.5-2B.
- VRAM estimada para el modelo base en precisión completa (BF16): en torno a 4-5 GB, más el coste del codificador visual y de las activaciones.
- VRAM estimada con cuantización de 8 bits: aproximadamente 2-3 GB; con 4 bits, en torno a 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; también en GPUs profesionales A100/H100 para despliegues por lotes.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base en Transformers; para servir en producción puede combinarse con vLLM o TGI si soportan el modelo base, o con llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-s1200-ep1-lora (este) | Adaptador sobre base 2B | No disponible | OCR y extraccion JSON en vietnamita | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | VLM generalista | No disponible | Hugging Face |
| Donut (base) | ~0,2B | No disponible | Document understanding OCR-free | MIT | Hugging Face |
| LayoutLMv3 | ~0,13B | 512 tokens | Document understanding | CC BY-NC-SA 4.0 (no comercial) | Hugging Face |

La comparación con Donut y LayoutLMv3 es orientativa por categoría de tarea (document AI), no por rendimiento medido en el mismo benchmark. No se dispone de datos que permitan comparar directamente las puntuaciones del adaptador con estos modelos.

## Limitaciones y advertencias

- Modelo muy especializado: fuera de la extracción de documentos vietnamitas su rendimiento no está evaluado y probablemente sea inferior al del modelo base sin adaptar.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor o consultar la licencia del modelo base Qwen3.5-2B.
- Artefacto con cero descargas y cero likes: no hay validación externa de las métricas reportadas.
- Las puntuaciones (93,69 y 93,51) proceden de conjuntos internos del autor; no son comparables con benchmarks públicos y la métrica exacta no se especifica.
- Riesgo de alucinación en campos JSON: en extracción estructurada, el modelo puede inventar valores ausentes en el documento; se recomienda validación posterior contra el esquema.
- Cobertura lingüística limitada a vietnamita e inglés; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada; documentos largos o imágenes de alta resolución pueden degradar la extracción.
- Al ser un adaptador LoRA, requiere cargar el modelo base fijado en la revisión indicada para reproducir los resultados; cambios en el base pueden alterar el comportamiento.
- No se documentan sesgos específicos; al entrenarse sobre un dataset vietnamita concreto, puede heredar sesgos de ese corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este adaptador.
