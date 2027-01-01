# Xylolabs/FLUX.2-klein-4B-CoreML

## Resumen

FLUX.2-klein-4B-CoreML es la conversión a Core ML del modelo de generación de imágenes a partir de texto FLUX.2-klein-4B de Black Forest Labs, publicada por Xylolabs. El paquete está optimizado para ejecutarse en la Apple Neural Engine (ANE) de los chips Apple silicon, con pesos cuantizados a 8 bits y un tamaño total de 7,3 GB incluyendo el codificador de texto y el decodificador.

El modelo base es un text-to-image de 4B de parámetros publicado bajo licencia Apache-2.0. Esta versión Core ML permite generar imágenes localmente en un Mac sin GPU dedicada: en un Mac mini con M4 produce una imagen de 1.024 x 1.024 en 36,2 segundos (294 J) y una de 512 x 512 en 8,4 segundos (69 J), usando 4 pasos de inferencia.

Su relevancia radica en que traslada un modelo de difusión de última generación a hardware de consumo Apple con aceleración dedicada en la Neural Engine, lo que facilita el despliegue local y privado de generación de imágenes sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (base: FLUX.2-klein-4B), empaquetado en Core ML para Apple Neural Engine |
| Parametros totales | 4B (modelo base FLUX.2-klein-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de 8 bits (8-bit weights) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete .mlpackage), 7,2 GB en el repositorio |

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversión y cuantización del modelo base FLUX.2-klein-4B de Black Forest Labs a Core ML, orientada a la Apple Neural Engine. El paquete incluye codificador de texto, decodificador y pesos cuantizados a 8 bits, con un tamaño total de 7,3 GB. No se especifica en la información disponible la arquitectura interna del modelo base (tipo de backbone de difusión, número de bloques o composición del dataset de entrenamiento), ni detalles sobre RLHF o DPO.

Como innovación técnica destacable, la conversión a Core ML con cuantización a 8 bits mantiene una precisión comparable a los pesos BF16 originales: según la model card, tras el primer paso el resultado es aproximadamente tan cercano al original en FP32 como con los pesos BF16 propios del modelo base, tanto por paso como en imágenes completas. Los números y condiciones detallados están en el archivo BENCHMARKS.md del repositorio.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resoluciones de múltiplo de 16 hasta 1.024 x 1.024.
- Generación con 4 pasos de inferencia (destilado o con paso reducido, según la model card).
- Control de la semilla mediante el parámetro `--seed` para reproducir o variar imágenes.
- Ejecución local en Apple silicon con macOS 15 o posterior, aprovechando la Apple Neural Engine.
- Tamaño flexible de imagen: cualquier ancho y alto múltiplo de 16 hasta 1.024 píxeles.
- No disponible: tool calling, agentes, razonamiento multi-paso, capacidades multilingües declaradas o modalidades de audio/visión.

## Casos de uso

- Generación de imágenes en local para prototipado creativo: un desarrollador puede lanzar el paquete con `generate.py "prompt" --size 1024x1024` y obtener una imagen en 36 segundos en un Mac mini M4, sin GPU externa ni conexión a la nube.
- Aplicaciones de escritorio para macOS con privacidad total: al ejecutarse en la Neural Engine con inferencia local, las peticiones y las imágenes no salen del dispositivo, útil para aplicaciones con datos sensibles o sin conexión.
- Pruebas de pipelines de generación en CI/CD para macOS: el paquete puede descargarse con `hf download` y ejecutarse con dependencias de Python (coremltools, numpy, pillow, tokenizers, huggingface_hub), lo que facilita tests automáticos de imágenes generadas.
- Generación de miniaturas y assets de interfaz a 512 x 512: con 8,4 segundos y 69 J por imagen en M4, es viable generar lotes de recursos visuales con bajo consumo energético.
- Investigación de cuantización y despliegue en ANE: el paquete sirve como caso de estudio de cuantización a 8 bits con degradación mínima respecto a FP32/BF16, útil para quienes investigan despliegue de modelos difusión en hardware Apple.
- Integración en herramientas de agentes de código: la model card propone un flujo "Quickstart with agents" para que un agente ejecute el modelo siguiendo las instrucciones de instalación, útil en entornos de desarrollo automatizados con Mac.
- Generación de imágenes en equipos con almacenamiento limitado: requiere unos 16 GB de disco libre, la mitad reservada a la copia que prepara macOS para la Neural Engine, y no necesita GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP Score u otros) en la información disponible. La model card sí ofrece datos de velocidad y energía en un Mac mini con M4, a 4 pasos:

| Imagen | Tiempo | Energía |
|---|---:|---:|
| 512 x 512 | 8,4 s | 69 J |
| 1.024 x 1.024 | 36,2 s | 294 J |

Además, la model card indica que la fidelidad respecto al original en FP32 tras el primer paso es comparable a la de los pesos BF16 del modelo original, con los datos detallados en BENCHMARKS.md.

## Requisitos de hardware

- Almacenamiento: aproximadamente 16 GB de disco libre, la mitad de los cuales se destina a la copia que macOS prepara para la Neural Engine.
- Sistema: Apple silicon con macOS 15 o posterior.
- VRAM/GPU: no requiere GPU dedicada; usa la Apple Neural Engine integrada en el chip.
- Hardware probado: Mac mini con M4 (36,2 s para 1.024 x 1.024 y 8,4 s para 512 x 512, con 4 pasos).
- Primer arranque: la primera imagen tarda aproximadamente un minuto y medio más mientras macOS prepara la copia para la Neural Engine.
- Despliegue: paquete Core ML (librería coremltools); dependencias de Python: coremltools, numpy, pillow, tokenizers y huggingface_hub. No se mencionan opciones de despliegue como vLLM, llama.cpp u Ollama para este paquete (no disponible).
- Latencia y throughput: los tiempos anteriores son de extremo a extremo, del prompt a la imagen; no se publican más datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/FLUX.2-klein-4B-CoreML | 4B (base) | 8 bits | Apple Neural Engine (macOS 15+) | Apache-2.0 | Hugging Face (117 descargas) |
| black-forest-labs/FLUX.2-klein-4B | 4B | BF16 original | GPU/dispositivos compatibles con el formato original | Apache-2.0 | Hugging Face |
| Otras conversiones a Core ML de FLUX | no disponible | no disponible | Apple silicon | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables del mismo tamaño con conversión específica a Core ML y Neural Engine; los datos de rendimiento del modelo base en su formato original no se han incluido en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo text-to-image, hereda los sesgos del modelo base y del dataset de entrenamiento original, que no se detalla.
- Riesgo de alucinación visual: no hay documentación sobre fiabilidad en composición de textos en la imagen, conteo de objetos o adherencia fina al prompt.
- Resolución máxima limitada a 1.024 x 1.024 y a múltiplos de 16; no se documentan modos de mayor resolución.
- El paquete requiere macOS 15 o superior y Apple silicon; no es portable a Linux o Windows ni ejecutable en GPUs NVIDIA.
- El primer uso paga un coste extra de aproximadamente un minuto y medio por la preparación de la copia para la Neural Engine.
- No se describen los idiomas soportados por el codificador de texto; la model card solo muestra prompts en inglés.
- El tamaño total de 7,3 GB con codificador de texto y decodificador implica requisitos de disco y memoria significativos para un equipo de consumo.
- Licencia Apache-2.0, como el modelo original, según la model card; deben consultarse los archivos LICENSE y NOTICE incluidos en el repositorio para los términos completos y avisos de terceros.
- Uso comercial: la licencia Apache-2.0 lo permite, pero las condiciones del modelo base deben verificarse en su propia model card.
- No se documentan resultados de benchmarks de calidad de imagen, por lo que la calidad percibida frente al original BF16 solo está respaldada por la afirmación cualitativa de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-CoreML
- Modelo base FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/flux.2-klein-4b-coreml/
- Documento de benchmarks: ./BENCHMARKS.md (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
- Avisos: ./NOTICE (en el repositorio)
- Organización Xylolabs (repositorio de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
