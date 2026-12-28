# Neurobrix/gemma-4-12B-it-nbx

## Resumen

`Neurobrix/gemma-4-12B-it-nbx` es un ajuste fino (finetune) publicado por Neurobrix sobre el modelo base `google/gemma-4-12B-it` de Google. Se distribuye como un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida, y esta empaquetado en el formato y la libreria propios de Neurobrix (etiquetas `neurobrix` y `nbx`) con soporte declarado para Triton y para inferencia local.

El modelo tiene 12B parametros segun su denominacion, se publica bajo licencia Apache 2.0 y reside en un repositorio de 26,0 GB, coherente con pesos en precision alta para un modelo de ese tamano mas los componentes multimodales. Su relevancia actual es limitada pero concreta: es una de las primeras variantes de la familia Gemma 4 afinadas por terceros y orientadas a ejecucion local optimizada, aunque su adopcion es todavia marginal (10 descargas y 0 likes en el momento de la consulta) y el acceso esta restringido mediante gating en Hugging Face.

La informacion publica disponible es escasa: no se detallan parametros exactos, longitud de contexto, composicion del dataset de ajuste ni resultados de benchmarks, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; detalles de la arquitectura del backbone no publicados en la informacion disponible) |
| Parametros totales | 12B (segun la denominacion del modelo; no se detalla el desglose) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el formato propietario `nbx` no detalla niveles de cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Neurobrix (`nbx`, libreria `neurobrix`); no se indica safetensors ni GGUF |
| Modelo base | google/gemma-4-12B-it |
| Tamano del repositorio | 26,0 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-12B-it`, un modelo instructivo multimodal de Google. Neurobrix lo ha ajustado y empaquetado en su propio formato (`nbx`) con soporte declarado para Triton y para inferencia local. La informacion disponible no especifica si el ajuste consistio en fine-tuning supervisado, RLHF, DPO u otra tecnica, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se congelaron partes del modelo base.

Tampoco se documentan innovaciones tecnicas propias (como decodificacion especulativa, atencion lineal o modos de razonamiento). Las etiquetas del repositorio indican unicamente compatibilidad con el ecosistema Neurobrix, capacidad multimodal de entrada imagen y texto, y origen estadounidense (`region:us`).

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline `image-text-to-text`.
- Capacidad instructiva heredada del modelo base `google/gemma-4-12B-it` (alineacion para seguir instrucciones), aunque no se documentan detalles concretos del ajuste.
- Razonamiento, generacion de codigo y matematicas: esperables por su base Gemma 4, pero no verificados en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo de pensamiento, audio, etc.): no disponible.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, facturas o formularios escaneados junto con una instruccion en texto y devolver una descripcion o extraccion estructurada, aprovechando su naturaleza image-text-to-text.
- Asistentes locales sobre hardware propio: al estar orientado a inferencia local y usar Triton, encaja en despliegues en estaciones de trabajo con GPU donde no se quiere depender de una API externa.
- Prototipado de aplicaciones multimodales: util para validar flujos de preguntas y respuestas sobre imagenes antes de migrar a un modelo mayor o a un servicio gestionado.
- Clasificacion y anotacion asistida de imagenes: se puede usar para generar descripciones o etiquetas preliminares de un lote de imagenes que luego se revisan.
- Integracion en pipelines con la libreria Neurobrix: equipos que ya usan el stack `nbx` pueden incorporar el modelo sin conversiones adicionales.
- Evaluacion comparativa de ajustes finos: sirve como referencia para medir el efecto del ajuste de Neurobrix frente al modelo base de Google en tareas concretas de vision y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, un modelo de 12B parametros en precision de 16 bits requiere aproximadamente 24 GB solo para pesos, mas memoria adicional para el procesador de vision, la cache KV y el overhead de ejecucion; el repositorio ocupa 26,0 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, serian necesarias GPU con al menos 24 GB de VRAM (por ejemplo, A10G, L4 de 24 GB, A100, H100) o configuraciones multi-GPU.
- GPU de consumo: no se confirma compatibilidad con tarjetas de consumo (por ejemplo, RTX 4090 con 24 GB) en precision completa; requeriria cuantizacion, no documentada.
- Opciones de despliegue: la informacion solo menciona la libreria `neurobrix` y Triton; no se confirma soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Neurobrix/gemma-4-12B-it-nbx | 12B | No disponible | Apache 2.0 | Restringido (gated) | Ajuste de terceros en formato `nbx`, inferencia local con Triton |
| google/gemma-4-12B-it | 12B | No disponible en esta informacion | Licencia del modelo base (no confirmada en esta informacion) | No confirmado | Modelo base original de Google |
| Otros ajustes de Gemma 4 de terceros | No disponible | No disponible | Variable | Variable | No se dispone de datos concretos |

No se dispone de informacion suficiente para comparar rendimiento ni cobertura de idiomas con alternativas concretas.

## Limitaciones y advertencias

- Adopcion muy baja: 10 descargas y 0 likes; no hay evidencia publica de validacion comunitaria ni de resultados de calidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la automatizacion en produccion.
- Formato propietario `nbx`: la portabilidad a otros motores de inferencia (vLLM, llama.cpp, Ollama) no esta documentada y puede requerir conversion.
- Datos tecnicos ausentes: se desconocen la longitud de contexto, los idiomas soportados, el esquema de cuantizacion y los requisitos exactos de VRAM, lo que dificulta planificar despliegues.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo generativo de 12B, debe tratarse con cautela en dominios facticos.
- Sesgos conocidos: no documentados; heredables del modelo base y del dataset de ajuste, no publicado.
- Licencia Apache 2.0 declarada en el repositorio, pero conviene verificar que los terminos del modelo base `google/gemma-4-12B-it` no impongan condiciones adicionales al uso comercial del ajuste.
- No se documenta ningun modo de razonamiento ni etiquetas think en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/gemma-4-12B-it-nbx
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
