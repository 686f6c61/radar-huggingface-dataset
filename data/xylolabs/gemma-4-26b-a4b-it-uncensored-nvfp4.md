# Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4 es una version cuantizada en NVFP4 del modelo google/gemma-4-26B-A4B-it, una variante de tipo Mixture of Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos. El modelo base fue desarrollado por Google, y esta deriva ha sido producida por Xylolabs aplicando tecnicas de "uncensoring" o abliteration para eliminar los mecanismos de rechazo de la version instruct original. La cuantizacion NVFP4 (formato de 4 bits con escala de bloque en FP8, disenado para GPU NVIDIA Blackwell) reduce el peso en memoria del checkpoint, que ocupa 16,5 GB en el repositorio.

La relevancia de esta ficha reside en dos ejes: por un lado, combina una arquitectura MoE de ultima generacion con soporte multimodal image-text-to-text y cuantizacion agresiva a 4 bits; por otro, la eliminacion de los filtros de seguridad plantea cuestiones de evaluacion critica para despliegues en produccion. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones heredadas del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, multimodal (image-text-to-text) |
| Parametros totales | 26.000 millones (segun nomenclatura del ID y modelo base) |
| Parametros activos | aproximadamente 4.000 millones (segun nomenclatura del ID y modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas FP8 por bloque), etiqueta 8-bit en metadatos |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura MoE con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que permite una inferencia computacionalmente mas ligera que un modelo denso del mismo tamano. Segun los tags del repositorio, esta orientado a tareas conversacionales y multimodal image-text-to-text (vision y texto). No se dispone de informacion detallada en la ficha proporcionada sobre la composicion del dataset de entrenamiento, el numero de tokens, ni sobre las fases de RLHF, DPO u otras tecnicas de alineacion aplicadas al modelo base.

Sobre esta variante, Xylolabs ha aplicado dos transformaciones documentadas en los metadatos: (1) abliteration/uncensoring, que modifica los pesos para suprimir las respuestas de rechazo, y (2) cuantizacion NVFP4 mediante la libreria compressed-tensors, orientada a formatos de 4 bits para GPU NVIDIA Blackwell. No se especifica la metodologia exacta de abliteration (direcciones de rechazo, capas afectadas) ni el impacto cuantitativo en benchmarks.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes combinadas con texto (pipeline image-text-to-text), lo que permite descripcion, analisis visual y respuesta a preguntas sobre imagenes.
- Razonamiento y generacion de codigo heredados del modelo instruct base (capacidad esperada, no verificada con benchmarks en la informacion disponible).
- Comportamiento sin filtros de rechazo (uncensored), ideal para casos donde la version instruct rechaza peticiones legitimas sobre temas sensibles.
- Arquitectura MoE con activacion dispersa, que reduce coste computacional por token.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo base con esta variante abliterated permite estudiar como se manifiestan los mecanismos de rechazo y cuantificar el efecto de la eliminacion de filtros en distintos dominios.
- Redaccion creativa sin restricciones excesivas: escrito de ficcion, guiones o dialogos donde la version instruct original produce rechazos injustificados. La cuantizacion NVFP4 reduce el coste de despliegue frente al modelo completo en BF16.
- Analisis de imagenes en entornos privados: al ser multimodal image-text-to-text, puede emplearse en pipelines de clasificacion o descripcion de imagenes en investigacion academica y prototipos, con la advertencia de que las salvaguardas han sido eliminadas.
- Evaluacion de formatos de cuantizacion: este repositorio sirve como caso de estudio para medir la perdida de calidad de NVFP4 frente a BF16 en un MoE multimodal, comparando perplejidad y tareas especificas.
- Prototipado en GPU NVIDIA Blackwell: NVFP4 es un formato nativo de las GPU Blackwell, por lo que el modelo es idoneo para validar pipelines de inferencia a 4 bits en esa generacion de hardware.
- Investigacion sobre sesgos y contenido danino: la ausencia de filtros convierte al modelo en herramienta util para estudios de red-teaming en entornos controlados donde el objetivo es documentar riesgos, no desplegarlo publicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 16,5 GB; con formato NVFP4 (4 bits) el peso en memoria deberia ser aproximadamente la mitad del checkpoint en BF16, aunque la cuantizacion de 4 bits con escalas y metadatos aumenta el tamano efectivo. El alcance del recuento de parametros no esta verificado, por lo que las estimaciones de VRAM se basan en el tamano del repositorio, no en el recuento.
- GPU recomendadas: tarjetas NVIDIA Blackwell (arquitectura que soporta NVFP4 de forma nativa). El uso en generaciones anteriores requerira descompresion o conversion a formatos compatibles, con posible perdida de rendimiento y de la ventaja de la cuantizacion.
- GPU de consumo: no disponible una confirmacion de compatibilidad directa con RTX 4090 u otras tarjetas Ampere/Ada; NVFP4 no es nativo en esas arquitecturas.
- Opciones de despliegue: transformers (libreria declarada) y endpoints de Hugging Face compatibles (tag endpoints_compatible). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4 | 26B totales / ~4B activos (no verificado) | no disponible | Apache 2.0 | Gated en Hugging Face | Variante abliterated y cuantizada NVFP4 del modelo base |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | no disponible en la informacion proporcionada | Modelo base en Hugging Face | Version instruct oficial, con salvaguardas de seguridad |
| Otras variantes abliterated de modelos MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de salvaguardas (abliteration) incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no se recomienda su despliegue en aplicaciones publicas sin filtros adicionales.
- La cuantizacion NVFP4 puede degradar la calidad respecto al checkpoint en BF16; no hay benchmarks publicados que cuantifiquen esa perdida en la informacion disponible.
- No se han publicado datos de sesgo, idiomas soportados ni evaluaciones de seguridad para esta variante concreta.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- La licencia declarada es Apache 2.0, pero debe verificarse si las condiciones del modelo base de Google imponen restricciones adicionales de uso comercial o de redistribucion.
- La compatibilidad con GPU que no sean NVIDIA Blackwell no esta documentada; el despliegue en otro hardware puede requerir reconversion.
- El recuento de parametros no esta verificado por la plataforma; no deben inferirse tamano de VRAM ni latencias a partir de el.
- No se dispone de informacion sobre soporte de tool calling, agentes o modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper citado en metadatos: arxiv:2607.02770 (https://arxiv.org/abs/2607.02770)
