# Xylolabs/FLUX.2-klein-4B-CoreML

## Resumen

FLUX.2-klein-4B-CoreML es una conversión al formato Core ML del modelo de generación de imágenes FLUX.2-klein-4B, desarrollado originalmente por Black Forest Labs y adaptado por Xylolabs para su ejecución en el Neural Engine de Apple. El paquete incluye codificador de texto y decodificador, con pesos cuantizados a 8 bits, y ocupa 7,3 GB (7,2 GB de tamaño de repositorio).

El objetivo es permitir la inferencia local de un modelo de texto a imagen de 4.000 millones de parámetros en hardware Apple Silicon sin GPU dedicada, aprovechando la aceleración del Neural Engine mediante Core ML. Según el autor, un Mac mini con M4 genera una imagen de 512 x 512 píxeles en 8,4 segundos y una de 1.024 x 1.024 en 36,2 segundos con 4 pasos de muestreo.

Su relevancia radica en que traslada un pipeline de difusión de última generación a un formato nativo de macOS con requisitos modestos (macOS 15 o superior y unos 16 GB de disco libre), manteniendo una precisión declarada cercana a los pesos BF16 del modelo original tras el primer paso de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto a imagen (pipeline FLUX.2-klein-4B) convertido a Core ML para Neural Engine |
| Parametros totales | 4.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de 8 bits (8-bit weights) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (librería coreml), con codificador de texto y decodificador incluidos |

## Arquitectura y entrenamiento

El repositorio distribuye una conversión cuantizada a Core ML del modelo base black-forest-labs/FLUX.2-klein-4B. Se trata de un modelo de difusión para generación de imágenes a partir de texto, con 4.000 millones de parámetros según la nomenclatura del modelo original. La model card no detalla la arquitectura interna del modelo base (tipo de bloque de atención, backbone o diseño del codificador de texto), ni los datos de entrenamiento, el número de tokens, la composición del dataset o el uso de técnicas de alineación como RLHF o DPO; toda esa información debe consultarse en la ficha del modelo original.

La innovación principal de esta versión es la conversión a Core ML con pesos de 8 bits orientada al Neural Engine de Apple. El paquete incluye el codificador de texto y el decodificador, con un total de 7,3 GB. El autor afirma que, tras el primer paso de difusión, los resultados son tan cercanos al modelo original en FP32 como los propios pesos BF16 originales, tanto en pasos individuales como en imágenes completas; los números y condiciones detallados se remiten a BENCHMARKS.md del repositorio, no incluido en la información disponible.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Resoluciones configurables: ancho y alto múltiplos de 16 hasta 1.024 píxeles.
- Muestreo con 4 pasos de difusión en los tiempos reportados por el autor.
- Semilla configurable (`--seed`) para reproducir o variar resultados.
- Ejecución local en Apple Silicon mediante el Neural Engine.
- Soporte de instalación asistida por agentes de código mediante el prompt de inicio rápido incluido en la model card.
- No se documentan capacidades de edición de imagen, control por imagen, tool calling ni funciones de agente más allá de la instalación automatizada.

## Casos de uso

- Generación de imágenes en local en equipos de desarrollo con Mac: un desarrollador con un Mac mini M4 puede generar ilustraciones o prototipos visuales sin depender de servicios en la nube, con 36 segundos por imagen a 1.024 x 1.024.
- Creación rápida de miniaturas y borradores: las imágenes de 512 x 512 en 8,4 segundos permiten iterar sobre ideas visuales en entornos de diseño con latencia baja.
- Pipelines de contenido automatizados en macOS: el formato Core ML y el script `generate.py` permiten invocar el modelo desde scripts o agentes de código para producir lotes de imágenes con semilla controlada.
- Prototipado de producto sin conectividad: al ejecutarse en el dispositivo, sirve para demos y pruebas de concepto en entornos aislados o con restricciones de conectividad.
- Aplicaciones de escritorio para macOS: la conversión nativa a Core ML con Neural Engine facilita integrar la generación de imágenes en apps de Apple Silicon compatibles con macOS 15 o superior.
- Investigación comparativa de cuantización: el paquete permite evaluar el impacto de la cuantización a 8 bits frente a los pesos BF16 y FP32 del original, con las métricas de precisión referidas a BENCHMARKS.md.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen en la información disponible; los números de precisión se remiten a BENCHMARKS.md, no incluido. Los únicos datos de rendimiento proporcionados son los tiempos y energía de generación en un Mac mini M4 con 4 pasos:

| Imagen | Tiempo | Energía |
|---|---:|---:|
| 512 x 512 | 8,4 s | 69 J |
| 1.024 x 1.024 | 36,2 s | 294 J |

La primera generación añade aproximadamente un minuto y medio adicional mientras macOS prepara la copia para el Neural Engine. No hay datos comparativos con otros modelos publicados en la información disponible.

## Requisitos de hardware

- Hardware: Apple Silicon con macOS 15 o superior; los tiempos declarados corresponden a un Mac mini con M4.
- Espacio en disco: unos 16 GB libres, la mitad de ellos para la copia que macOS prepara para el Neural Engine.
- Memoria: no se indica un requisito de memoria unificada; el modelo ocupa 7,3 GB en disco con pesos de 8 bits.
- GPU recomendadas: no aplica GPU dedicada; utiliza el Neural Engine de Apple Silicon.
- Cabe en consumer: sí, en equipos Apple Silicon como el Mac mini M4; no aplica a GPU de consumidor tipo RTX 4090, A100 o H100, al ser un formato Core ML.
- Opciones de despliegue: Core ML con `coremltools`, `numpy`, `pillow`, `tokenizers` y `huggingface_hub`; script `generate.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 8,4 s para 512 x 512 y 36,2 s para 1.024 x 1.024 en Mac mini M4, más un tiempo de preparación inicial de aproximadamente 90 s. El throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-CoreML (Xylolabs) | 4.000 M | Core ML, 8 bits | Apple Silicon, Neural Engine | Apache 2.0 | Hugging Face (coreml) |
| FLUX.2-klein-4B (Black Forest Labs) | 4.000 M | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos de texto a imagen de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base y de esta conversión; no se han publicado comparativas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ámbito limitado a hardware Apple Silicon con macOS 15 o superior; no funciona en GPUs NVIDIA ni en otros sistemas operativos en formato Core ML.
- Requiere unos 16 GB de disco libre y añade un minuto y medio de preparación en la primera generación.
- Los idiomas de los prompts no están documentados; no se especifican coberturas multilingües.
- No se documentan sesgos, tasas de alucinación de imagen ni límites de contenido; deben revisarse en la ficha del modelo base.
- Los datos de precisión frente a FP32 y BF16 se remiten a BENCHMARKS.md, no incluido en la información disponible, y no se han podido verificar aquí.
- Licencia Apache 2.0, igual que el original; conviene revisar LICENSE y NOTICE del repositorio antes de uso comercial.
- Resoluciones limitadas a múltiplos de 16 hasta 1.024 píxeles; no se soportan tamaños superiores según la model card.
- Repositorio recién publicado (0 descargas y 0 likes en el momento de la consulta), sin validación comunitaria registrada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-CoreML
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio de referencia del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/FLUX.2-klein-4B-CoreML/blob/main/BENCHMARKS.md
- Imagen de muestra: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-CoreML/resolve/main/pictures.png
