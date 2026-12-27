# Neurobrix/CogVideoX-2b-nbx

## Resumen

CogVideoX-2b-nbx es una adaptación del modelo de generación de vídeo a partir de texto CogVideoX-2b, desarrollado originalmente por Zhipu AI (zai-org) y redistribuido por Neurobrix con un runtime propio orientado a inferencia local sobre Triton. El modelo resuelve la tarea de text-to-video: dado un prompt en lenguaje natural, sintetiza una secuencia de vídeo coherente temporalmente. Se publica bajo licencia Apache 2.0 y con acceso restringido (gated), lo que exige aceptar las condiciones en Hugging Face antes de la descarga.

La relevancia de esta variante radica en su empaquetado: la librería `neurobrix` y los tags `nbx`, `triton` y `local-inference` indican que el objetivo es ejecutar el modelo en hardware propio con kernels Triton, en lugar de depender exclusivamente de los pipelines estándar de difusión. El repositorio ocupa 15,7 GB, coherente con pesos en precisión completa de un modelo de difusión de aproximadamente 2.000 millones de parámetros.

La información disponible en la ficha de Hugging Face es limitada: no se publican detalles de arquitectura, contexto, cuantizaciones soportadas ni idiomas. Esta ficha refleja únicamente lo verificable en los metadatos y en el modelo base declarado, marcando como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la ficha; el modelo base CogVideoX-2b es un transformer de difusión (DiT) para vídeo |
| Parametros totales | Aproximadamente 2.000 millones (derivado del nombre del modelo base; no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 15,7 GB; la librería declarada es `neurobrix`) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna ni el proceso de entrenamiento de esta variante. El modelo base declarado, `zai-org/CogVideoX-2b`, es un modelo de difusión para generación de vídeo a partir de texto; la variante `-nbx` de Neurobrix se presenta como un fine-tune de ese base (tags `base_model:finetune:zai-org/CogVideoX-2b`), empaquetado para ejecución local con Triton.

No se dispone de información sobre el número de tokens o clips de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de esta adaptación. Cualquier afirmación adicional sobre el entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de vídeo a partir de texto (pipeline declarado: `text-to-video`).
- Inferencia local mediante la librería `neurobrix`, con soporte declarado de Triton para kernels acelerados.
- No consta soporte de tool calling, function calling ni modo agente.
- No consta soporte multilingüe explícito ni lista de idiomas.
- No consta soporte de imagen a vídeo, vídeo a vídeo, audio ni otras modalidades.
- No consta modo de razonamiento ni etiquetas think.

## Casos de uso

- Prototipado de vídeo generativo en local: un equipo puede generar clips cortos a partir de prompts sin enviar datos a servicios externos, usando el runtime `neurobrix` sobre GPU propia.
- Creación de material de previsualización para producción audiovisual: generar storyboards animados o planos de referencia para validar guiones antes del rodaje.
- Generación de contenido para redes sociales: clips breves a partir de descripciones textuales, ejecutados en un servidor con GPU dedicada.
- Investigación en modelos de difusión de vídeo: servir como punto de partida para experimentos de fine-tuning o comparación de kernels Triton frente a implementaciones estándar.
- Automatización de catálogos de producto: generar vídeos demostrativos a partir de descripciones textuales de productos en un pipeline por lotes.
- Evaluación de despliegue local frente a API: medir latencia, throughput y consumo de VRAM en hardware propio para decidir si conviene migrar cargas de generación de vídeo a infraestructura interna.
- Docencia y formación: demostraciones reproducibles de generación de vídeo en aulas o talleres con hardware controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. El tamaño del repo (15,7 GB) sugiere pesos en precisión completa o mixta de un modelo de ~2.000 millones de parámetros; en la práctica, la generación de vídeo con modelos de difusión suele requerir VRAM adicional para latentes y búferes de atención, por lo que no se puede garantizar el encaje en GPU de consumo sin datos del autor.
- GPU recomendadas: no disponibles. La ficha no especifica hardware objetivo.
- Encaje en GPU de consumo: no confirmado. No hay datos que permitan afirmar compatibilidad con RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: la librería declarada es `neurobrix` (con Triton); no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son runtimes habituales para modelos de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CogVideoX-2b-nbx (este) | ~2.000 M (derivado del nombre) | No disponible | Apache 2.0 | Gated en Hugging Face | Fine-tune con runtime `neurobrix`/Triton |
| zai-org/CogVideoX-2b | ~2.000 M | No disponible | Apache 2.0 | Público en Hugging Face | Modelo base original de Zhipu AI |
| Otras variantes de CogVideoX | No disponible | No disponible | No disponible | No disponible | No constan datos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre esta variante y su modelo base, por lo que la comparativa se limita a parámetros de publicación.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear pipelines automatizados.
- Información técnica incompleta: la ficha no documenta arquitectura, cuantizaciones, idiomas ni requisitos de hardware; cualquier integración en producción exige validación empírica propia.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar contenido incoherente o artefactos, especialmente en secuencias largas o prompts ambiguos.
- Sesgos: no se documentan sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de género, raza o cultura.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base `zai-org/CogVideoX-2b` y las del acceso gated.
- Dependencia de la librería `neurobrix`: el despliegue está atado a un runtime específico con soporte Triton; la portabilidad a otros ecosistemas no está garantizada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/CogVideoX-2b-nbx
- Modelo base: https://huggingface.co/zai-org/CogVideoX-2b
