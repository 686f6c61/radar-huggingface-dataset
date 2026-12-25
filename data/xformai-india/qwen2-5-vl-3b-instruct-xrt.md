# XformAI-india/Qwen2.5-VL-3B-Instruct-xrt

## Resumen

Qwen2.5-VL-3B-Instruct-xrt es un empaquetado en formato XformAI Runtime (`.xrt`) del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado originalmente por Alibaba Qwen y redistribuido por XformAI-india para su ejecucion en el runtime propietario de XformAI. El paquete se genero el 24 de diciembre de 2026 a partir del checkpoint original y conserva un pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y produce texto como salida.

El objetivo del empaquetado es habilitar inferencia cuantizada de un modelo vision-lenguaje de 3.000 millones de parametros en dispositivos de consumo, incluido un telefono con SoC MediaTek Dimensity 1200. La model card reporta dos variantes cuantizadas (4 bits y 3 bits) con tamanos de 2.607 MB y 2.260 MB respectivamente, y aporta mediciones concretas de latencia y codificacion de imagen en un telefono de prueba. El repositorio ocupa 15,0 GB, lo que indica que contiene mas material del estrictamente necesario para las dos variantes publicadas (posiblemente pesos sin cuantizar o variantes adicionales no subidas).

La relevancia actual radica en que demuestra una via practica de despliegue on-device de un VLM de 3B con cuantizacion agresiva (3 bits) manteniendo, segun el autor, respuestas cualitativamente equivalentes a la variante de 4 bits. No obstante, el modelo hereda la licencia Qwen Research, que prohibe el uso comercial, y presenta un numero de descargas y likes igual a cero, lo que sugiere que es un artefacto recien creado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + language model), heredada de Qwen2.5-VL-3B-Instruct; el encoder de imagen se almacena como bytes en el pack `.xrt` |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (2607 MB) y 3 bits (2260 MB); el autor menciona ademas packs de 16, 8, 6 y 5 bits no subidos |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Qwen Research (`qwen-research`), etiquetada como `other` en Hugging Face; no comercial |
| Formato de pesos | `.xrt` (XformAI Runtime); el repo pesa 15,0 GB |

## Arquitectura y entrenamiento

El modelo es un empaquetado del checkpoint Qwen2.5-VL-3B-Instruct, cuyas arquitectura y datos de entrenamiento originales no se detallan en la model card del pack. Por la informacion disponible, se trata de un modelo vision-lenguaje con un codificador de imagen y un modelo de lenguaje de 3B parametros, ambos procedentes del modelo base. En el pack `.xrt`, los pesos del codificador de imagen se almacenan como bytes y se cargan para inferencia cuantizada.

La model card reporta una validacion del codificador de imagen a 16 bits: los vectores se comparan con los de la implementacion de referencia en cinco tamanos de imagen distintos, con una diferencia maxima de 0,052 respecto a un valor maximo de 26,8. La parte de lenguaje se evaluo comparando las palabras generadas con una referencia mantenida en numeros de 16 bits (el equipo indica que no puede mantener la referencia a precision completa), obteniendo entre 10 y 12 coincidencias de 12 por caso, por lo que el autor advierte explicitamente que no ha demostrado una coincidencia exacta del componente de lenguaje. Los packs de 16, 8, 6 y 5 bits respondieron de forma equivalente en el portatil, pero no estan subidos. No se informa de datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas propias del pack.

## Capacidades

- Generacion de texto condicionada por imagen: el autor verifica que el modelo "responde con palabras y sobre una imagen" tanto en la variante de 4 bits como en la de 3 bits.
- Comprension y descripcion de imagenes mediante el codificador visual incluido en el pack.
- Codificacion de imagenes: con la variante de 3 bits en un Dimensity 1200 (4 hilos) una imagen de 512 x 512 se codifica en 7,1 segundos.
- Generacion de texto multilingue y razonamiento heredados de Qwen2.5-VL-3B-Instruct, aunque la model card no enumera los idiomas soportados.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni vision de video.

## Casos de uso

- Asistente visual on-device en telefonos Android de gama media: el pack de 3 bits ocupa 2.260 MB y, segun la medicion del autor en un Dimensity 1200 con 4 hilos, genera a 11,5 tokens por segundo y codifica una imagen 512 x 512 en 7,1 s, lo que permite describir fotos o responder preguntas sobre ellas sin salir del dispositivo.
- Clasificacion y filtrado de imagenes en el borde: el modelo puede recibir una imagen y un prompt de texto para etiquetarla, resumirla o marcarla, ejecutandose en portatiles o moviles con el runtime XformAI.
- Prototipado de aplicaciones vision-lenguaje en entornos sin GPU dedicada: la variante de 4 bits (2.607 MB) fue validada en un portatil con respuestas en palabras sobre imagen, sirviendo como entorno de prueba rapido antes de desplegar.
- Accesibilidad: descripcion de imagenes para usuarios con discapacidad visual en aplicaciones moviles, aprovechando la inferencia local con el pack de 3 bits.
- Analisis de documentos con imagen en escenarios de baja conectividad: al ejecutarse localmente, permite procesar capturas o fotos de documentos sin enviar datos a un servicio en la nube.
- Investigacion y evaluacion comparativa de cuantizacion: el pack publica mediciones de similitud del codificador visual (0,052 sobre un maximo de 26,8) y de coincidencia de texto (10-12 de 12), util como referencia para estudiar el impacto de la cuantizacion a 3 y 4 bits en VLM.

## Benchmarks y rendimiento

La model card del pack no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si reporta mediciones propias de rendimiento y fidelidad, resumidas a continuacion:

| Metrica | Valor |
|---|---|
| Tamano del pack de 4 bits | 2607 MB; en portatil responde con palabras y sobre imagen |
| Tamano del pack de 3 bits | 2260 MB; responde igual que el de 4 bits |
| Velocidad en Dimensity 1200 (4 hilos) | 11,5 tokens/s (pack de 3 bits) |
| Codificacion de imagen 512 x 512 | 7,1 s en Dimensity 1200 (pack de 3 bits) |
| Fidelidad del codificador de imagen a 16 bits | Diferencia maxima 0,052 sobre un maximo de 26,8 en cinco tamanos de imagen |
| Coincidencia de texto frente a referencia 16 bits | 10 a 12 de 12 palabras por caso; no se demuestra coincidencia exacta |

## Requisitos de hardware

- El pack de 3 bits ocupa 2.260 MB y fue ejecutado en un Movil con MediaTek Dimensity 1200 (4 hilos); el autor indica que el pack de 4 bits (2.607 MB) no se probo en ese telefono por falta de espacio.
- El pack de 4 bits (2.607 MB) fue validado en un portatil, con respuestas en palabras sobre imagen.
- El repositorio completo ocupa 15,0 GB, por lo que el espacio de almacenamiento durante la descarga debe contemplar ese tamano.
- VRAM especifica, GPUs recomendadas (A100, H100, RTX 4090) y si cabe en tarjetas de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: exclusivamente el runtime XformAI (formato `.xrt`); no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 11,5 tokens/s y 7,1 s para codificar una imagen de 512 x 512 en Dimensity 1200 con el pack de 3 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XformAI-india/Qwen2.5-VL-3B-Instruct-xrt | 3B | No disponible | 11,5 tokens/s en Dimensity 1200 (3 bits); coincidencia de texto 10-12/12 frente a 16 bits | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | No disponible | Modelo base; sin datos de cuantizacion | Qwen Research (no comercial) | Hugging Face |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, etc.) | 3B | No disponible | No disponible | Qwen Research (no comercial) | No disponible en la informacion proporcionada |

No se proporcionan en la informacion disponible las metricas necesarias para una comparativa cuantitativa frente a modelos de 3B de la misma categoria; la unica ventaja documentada del pack es la ejecucion on-device con cuantizacion a 3 bits y el runtime XformAI.

## Limitaciones y advertencias

- Licencia Qwen Research: el autor indica explicitamente "not for commercial use"; el uso comercial queda prohibido salvo licencia adicional de Qwen.
- El autor no ha demostrado coincidencia exacta de la parte de lenguaje: la comparacion se hace contra una referencia de 16 bits que el equipo no puede mantener a precision completa, y solo coincide en 10-12 de 12 palabras por caso.
- La fidelidad del codificador de imagen presenta una diferencia de hasta 0,052 sobre un maximo de 26,8, lo que implica pequenas desviaciones en la representacion visual.
- El pack de 4 bits no se pudo probar en el telefono de referencia por falta de espacio, y los packs de 16, 8, 6 y 5 bits no estan publicados.
- No se documentan idiomas soportados, longitud de contexto ni resultados de benchmarks en la informacion disponible.
- El formato `.xrt` es propietario del runtime XformAI, lo que limita la portabilidad a otras herramientas de inferencia.
- Repositorio recien creado con 0 descargas y 0 likes: no hay validacion independiente ni reportes de la comunidad.
- Riesgo de alucinacion y sesgos propios del modelo base Qwen2.5-VL-3B-Instruct: no se detallan en la model card del pack.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Qwen2.5-VL-3B-Instruct-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Papers, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada.
