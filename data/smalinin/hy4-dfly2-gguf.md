# smalinin/Hy4-DFly2-GGUF

## Resumen

Hy4-DFly2-GGUF es una cuantización en formato GGUF del modelo multimodal tencent/Hy4, publicada por el usuario smalinin. El modelo base es un sistema image-text-to-text de aproximadamente 3.290 millones de parámetros (3,29 B), orientado a tareas que combinan entrada visual y texto. Esta ficha describe la variante cuantizada, no el modelo original de Tencent, y por tanto las características de arquitectura y entrenamiento se heredan del modelo base, mientras que el trabajo del autor se centra en la conversión a GGUF y en la integración con un runtime propio.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de tamaño contenido en entornos con recursos limitados, gracias a las cuantizaciones de baja precisión (IQ2, IQ3_S) y a un formato mixto Q5_K. El autor indica que el mejor rendimiento se obtiene con el archivo `Hy4-DFly2-Q5_K-Mixed.gguf` al combinarse con los modelos `AngelSlim/Hy4/IQ2` y `Xylolabs/Hy4/IQ3_S`, lo que sugiere un uso como componente dentro de un pipeline multimodal más amplio.

El modelo está pensado para su uso con un runtime denominado Maya (build propio del autor), lo que implica que la inferencia estándar con llama.cpp u otros motores puede no estar soportada de forma directa. La licencia es la tencent-hy-license, distinta de las licencias permisivas habituales, y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy4, multimodal image-text-to-text) |
| Parametros totales | 3.291.466.561 (aprox. 3,29 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2, IQ3_S, Q5_K-Mixed (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base tencent/Hy4 en la documentación proporcionada. Por la etiqueta de pipeline (image-text-to-text) y el tamaño de parámetros, se trata de un modelo multimodal que procesa imágenes y texto, presumiblemente con un codificador visual acoplado a un decodificador de lenguaje, pero no se confirma el tipo de transformer, el mecanismo de atención ni la composición exacta.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas. Lo que sí documenta el autor es el proceso de cuantización: se generaron variantes IQ2 e IQ3_S y una versión mixta Q5_K, y se reporta que la combinación Q5_K-Mixed con los modelos IQ2 e IQ3_S ofrece el mejor rendimiento en su entorno de pruebas. El modelo se ejecuta con un runtime Maya parcheado, lo que constituye la principal particularidad técnica de esta publicación.

## Capacidades

- Generación de texto e imágenes descritas en formato image-text-to-text: el modelo acepta entradas visuales y textuales.
- Generación de código en el contexto de renderizado gráfico: el autor demuestra la creación de una escena Three.js (locomotora WDP-4D) a partir de un prompt textual.
- Procesamiento multimodal: adecuado para tareas que requieren interpretar una imagen y producir texto asociado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (thinking mode, visión, audio): visión confirmada por el pipeline; audio y thinking mode no disponibles.

## Casos de uso

- Generación de escenas 3D a partir de descripciones textuales: el modelo puede producir código Three.js para construir geometrías y materiales, como demuestra el ejemplo de la locomotora WDP-4D; es adecuado por su capacidad de generar código estructurado a partir de prompts descriptivos.
- Prototipado rápido de visualizaciones web: integrado en el runtime Maya, permite convertir bocetos o descripciones en HTML/JS ejecutable, útil para equipos que iteran sobre interfaces gráficas.
- Descripción automática de imágenes en inglés: al ser image-text-to-text, puede emplearse para generar pies de foto o alt-text en pipelines de accesibilidad, con la limitación de que solo cubre inglés.
- Asistencia en documentación técnica visual: dado un diagrama o captura, el modelo puede redactar explicaciones textuales, aprovechando su naturaleza multimodal.
- Experimentación en entornos con VRAM limitada: las cuantizaciones IQ2 e IQ3_S permiten desplegar un modelo de 3,29 B en GPUs de gama media, lo que lo hace útil para laboratorios con hardware modesto.
- Investigación sobre runtimes alternativos: al requerir el runtime Maya parcheado, sirve como banco de pruebas para estudiar el comportamiento de modelos multimodales en motores no convencionales.
- Generación de código en contextos creativos: el ejemplo de Three.js sugiere su uso para crear contenido interactivo o demos gráficas a partir de lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una observación cualitativa: el mejor rendimiento se obtuvo con `Hy4-DFly2-Q5_K-Mixed.gguf` combinado con los modelos `AngelSlim/Hy4/IQ2` y `Xylolabs/Hy4/IQ3_S`. No se proporcionan métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3,29 B, las cuantizaciones IQ2 e IQ3_S deberían ocupar del orden de 1 a 2 GB, y Q5_K en torno a 2,5-3,5 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no disponibles; por el tamaño, cabría esperar compatibilidad con GPUs consumer de gama media (por ejemplo, RTX 3060, RTX 4060), pero no se confirma.
- ¿Cabe en GPU consumer? Probablemente sí con las cuantizaciones bajas, aunque no hay confirmación oficial.
- Opciones de despliegue: el autor indica que se usa con un runtime Maya parcheado (build propio en GitHub); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento. El modelo base tencent/Hy4 podría compararse con otros modelos multimodales de tamaño similar, pero no se dispone de datos objetivos en esta documentación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado con datos no especificados, pueden existir sesgos no declarados.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: el idioma declarado es únicamente inglés, lo que restringe su uso en castellano u otros idiomas.
- Restricciones de licencia: la tencent-hy-license es una licencia "other" que puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en producción.
- Dependencia de un runtime no estándar: requiere el runtime Maya parcheado del autor, lo que limita la portabilidad y el soporte de la comunidad.
- Ausencia de benchmarks: no hay métricas publicadas que permitan evaluar su calidad frente a alternativas.
- Modelo derivado: esta ficha describe una cuantización, no el modelo original; los cambios de precisión pueden degradar la calidad respecto a tencent/Hy4.

## Enlaces

- Hugging Face: https://huggingface.co/smalinin/Hy4-DFly2-GGUF
- Repositorio del runtime Maya: https://github.com/smalinin/project-maya
- Modelo base: https://huggingface.co/tencent/Hy4
- Modelos relacionados mencionados: AngelSlim/Hy4/IQ2 y Xylolabs/Hy4/IQ3_S (referenciados por el autor, sin URL directa en la información disponible)
