# sebekblessing/moss-base-gpu

## Resumen

MOSS-Image Base para GPU móvil es un paquete de archivos GGUF cuantizados a 8 bits que permite ejecutar el modelo de difusión texto-a-imagen MOSS-Image Base (desarrollado por OpenMOSS-Team) directamente sobre la GPU de un teléfono Android mediante Vulkan u OpenCL. Lo publica el usuario sebekblessing como distribución de pesos optimizada para la aplicación Anima Android, que descarga estos archivos para generar imágenes de 768x768 píxeles en 30 pasos con guidance y prompt negativo.

El modelo base tiene aproximadamente 5.100 millones de parámetros según los metadatos del Hub, y esta variante ocupa 5,2 GB en el repositorio. La cuantización a 8 bits con bloques de 256 elementos (q8_g256) permite leer un bloque cada vez durante la generación, de modo que el modelo no necesita caber completo en la memoria del dispositivo. No es un modelo de lenguaje sino un modelo de difusión para generación de imágenes, por lo que las métricas habituales de LLM (MMLU, HumanEval) no aplican.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de difusión de escala media en hardware móvil de consumo, sin depender de la nube, con soporte tanto para motores gráficos estándar (Vulkan, OpenCL) como para la NPU de Qualcomm en los Snapdragon 8 Elite y 8 Elite Gen 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 5.102.219.776 (~5,1 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | 8 bits con bloques de 256 elementos (q8_g256) en formato GGUF |
| Idiomas soportados | No disponible (el prompt se procesa con un lector Qwen 3.5 9B en 4 bits) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout propio del motor de la app Anima Android) |

## Arquitectura y entrenamiento

El paquete contiene los pesos de MOSS-Image Base en un layout GGUF propio del motor de la aplicación Anima Android, cuantizados a 8 bits con bloques de 256 elementos. El modelo base es un modelo de difusión texto-a-imagen entrenado por OpenMOSS-Team; la información disponible no detalla la arquitectura interna (tipo de UNet o transformer de difusión), el número de tokens de entrenamiento ni el proceso de alineación.

El flujo de generación utiliza 30 niveles de ruido definidos en `sigmas.txt`, un sampler ER-SDE (`sampler.txt`) y ajustes de guidance (`guide.txt`). El prompt de texto se procesa con Qwen 3.5 9B en cuantización de 4 bits, y la decodificación de la imagen latente a píxeles se realiza con taef2. Los archivos se leen bloque a bloque durante la generación, lo que evita requerir que el modelo completo resida en memoria. El autor indica que se ha verificado en un Snapdragon 8 Elite Gen 5, con y sin guidance, sobre los dos motores gráficos de la app (Vulkan y OpenCL).

## Capacidades

- Generacion de imagenes texto-a-imagen a 768x768 pixeles en 30 pasos.
- Soporte de guidance y prompt negativo.
- Ejecucion en GPU movil mediante Vulkan y OpenCL.
- Compatibilidad con aceleracion por NPU en Snapdragon 8 Elite y 8 Elite Gen 5 (variantes `moss-base-qnn-8elite` y `moss-base-qnn-8elite-gen5`).
- Carga por bloques que no exige que el modelo completo quepa en memoria.
- Procesamiento de prompts mediante Qwen 3.5 9B en 4 bits y decodificacion con taef2.
- Verificacion de integridad mediante `manifest2.json` (nombre, tamano y SHA-256 de cada archivo).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Generacion de imagenes en el dispositivo sin conexion a la nube: la app Anima Android descarga los archivos y produce imagenes de 768x768 en 30 pasos localmente, lo que elimina la dependencia de servicios externos y protege la privacidad del prompt.
- Edicion creativa movil con prompt negativo: el soporte de guidance y prompt negativo permite refinar resultados descartando elementos no deseados directamente en el telefono.
- Prototipado de interfaces de generacion de imagenes: desarrolladores que quieran integrar texto-a-imagen en apps Android pueden reutilizar el formato GGUF y el layout de bloques documentado en el repositorio.
- Aplicaciones de privacidad estricta: al ejecutarse en la GPU del telefono, las imagenes y los prompts no salen del dispositivo, lo que resulta adecuado para entornos sanitarios, juridicos o corporativos con requisitos de confidencialidad.
- Investigacion sobre inferencia de difusion en hardware movil: el paquete sirve como referencia reproducible para medir rendimiento en Vulkan y OpenCL sobre Snapdragon 8 Elite Gen 5.
- Distribucion ligera en entornos con ancho de banda limitado: al reutilizar el lector de prompts (Qwen 3.5 9B, 4 bits) y el decodificador (taef2) ya presentes en `moss-gpu`, los dispositivos que ya tienen MOSS-Image solo descargan los pesos cuantizados, reduciendo el consumo de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 5,2 GB; la carga por bloques permite ejecutar sin que los 5,2 GB residan simultaneamente en memoria.
- GPU moviles verificadas: Snapdragon 8 Elite Gen 5, con Vulkan y OpenCL, con y sin guidance.
- Aceleracion NPU: disponible en Snapdragon 8 Elite y 8 Elite Gen 5 mediante las variantes `moss-base-qnn-8elite` y `moss-base-qnn-8elite-gen5`.
- GPU de escritorio: no disponible en la informacion proporcionada.
- Opciones de despliegue: aplicacion Anima Android (repositorio `adiirfan/anima-android`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de difusion y no de lenguaje.
- Latencia y throughput: no disponibles; el autor solo indica la resolucion (768x768) y el numero de pasos (30).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Es un modelo de difusion texto-a-imagen, no un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- La arquitectura interna, los datos de entrenamiento y el proceso de alineacion no estan documentados en la informacion disponible.
- El layout GGUF es propio del motor de la app Anima Android, por lo que no es directamente interoperable con otros runners sin adaptacion.
- La generacion se limita a 768x768 pixeles y 30 pasos segun la configuracion incluida; no se documentan otras resoluciones.
- El soporte de idiomas del lector de prompts (Qwen 3.5 9B) no se detalla en la informacion disponible.
- Licencia Apache 2.0 para MOSS-Image Base, pero el lector de prompts Qwen 3.5 es Apache 2.0 y taef2 es MIT; conviene verificar el cumplimiento de las tres licencias en uso comercial.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusion: no se documentan evaluaciones de sesgo ni de fidelidad al prompt.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebekblessing/moss-base-gpu
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Aplicacion Anima Android: https://github.com/adiirfan/anima-android
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
