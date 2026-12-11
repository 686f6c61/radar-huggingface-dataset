# nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL

## Resumen

Bonsai-Image-Ternary-4B-OpenCL es un port optimizado para Android del modelo de generación de imágenes a partir de texto Bonsai Image Ternary 4B, desarrollado originalmente por Prism ML. El repositorio, publicado por nnopt-dev, incluye un runtime propio en C++ y OpenCL junto con los pesos del modelo convertidos a un formato específico, todo ello verificado en un Samsung Galaxy S26+ con GPU Adreno 840. El objetivo es ejecutar un modelo de difusión de 4.000 millones de parámetros íntegramente en la GPU de un teléfono de gama alta, sin depender de la nube.

La relevancia de este port reside en sus cifras de rendimiento: genera una imagen de 512x512 en 4 pasos en 25,8 segundos (frente a los 57,3 segundos del primer port), con un pico de memoria de 4,5 GB y un tiempo de carga de 1,39 segundos. Emplea una combinación de precisión ternaria en los pesos del transformer de difusión (DiT) e INT8 en las activaciones, lo que reduce drásticamente los requisitos de memoria y cómputo respecto a una implementación en punto flotante.

El modelo base es Bonsai Image Ternary 4B, un text-to-image de Prism ML con pesos ternarios. Este repositorio no es un modelo nuevo, sino una implementación de inferencia optimizada para hardware móvil concreto, con licencia Apache 2.0 y validación frente al código de referencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (transformer DiT + VAE + codificador de texto); runtime propio C++/OpenCL |
| Parametros totales | 4B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios (2 bits + escala bf16 cada 128) en lineales del DiT; INT8 en activaciones y convoluciones del VAE; bf16 en codificador de texto; matemáticas fp16 con acumulación fp32 |
| Idiomas soportados | No disponible (modelo text-to-image; el prompt se procesa mediante codificador de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` propietario con ficheros `.idx` (te.bin, dit.bin, vae.bin), más tokenizer.json; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un text-to-image de difusión con arquitectura compuesta por un codificador de texto, un transformer de difusión (DiT) y un VAE. El port de nnopt mantiene los lineales del DiT en precisión ternaria (2 bits con escala bf16 por cada 128 pesos), mientras que el codificador de texto y el VAE se mantienen en bf16. Las activaciones del DiT se cuantizan a INT8 y los productos punto se realizan con operaciones de 8 bits; las convoluciones grandes del VAE también usan INT8, y el resto de operaciones emplean matemáticas fp16 con acumulación fp32.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si se aplicaron técnicas de RLHF o DPO, ya que la model card del port no detalla el proceso de entrenamiento del modelo base. La innovación técnica destacable es la conversión determinista de pesos (re-ejecutar las herramientas de conversión sobre los pesos originales produce ficheros byte-idénticos, con los mismos hashes SHA-256) y la implementación de un runtime OpenCL específico para la GPU Adreno 840, sin depender de motores de inferencia genéricos.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) en resolución 512x512 con 4 pasos de difusión.
- Ejecución íntegra en GPU móvil (Adreno 840) mediante OpenCL, sin conexión a red.
- Control de semilla para reproducibilidad (`--seed`), con salida en PNG y fichero de métricas JSON.
- Procesamiento de prompts en inglés (el ejemplo de la model card usa inglés; no se documentan otros idiomas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Generación de imágenes offline en dispositivos Android: el modelo se ejecuta localmente en la GPU del teléfono, útil para aplicaciones que requieren privacidad o funcionamiento sin conectividad, con un tiempo de 25,8 segundos por imagen.
- Prototipado rápido de ilustraciones en movilidad: un desarrollador puede generar imágenes de prueba directamente desde un Galaxy S26+ mediante adb, sin depender de servicios en la nube.
- Integración en aplicaciones de edición fotográfica móvil: el VAE y el DiT en precisión ternaria permiten incorporar generación de imágenes en apps que deben mantenerse por debajo de 5 GB de memoria RAM.
- Evaluación de técnicas de cuantización extrema: investigadores pueden estudiar el impacto de pesos ternarios e INT8 en la calidad de salida (error relativo máximo del 2,0% y coseno mínimo de 0,9998 frente a la referencia).
- Despliegue en entornos con recursos limitados: el runtime propio en C++/OpenCL sirve como base para portar otros modelos de difusión a GPUs Adreno, con un consumo de almacenamiento de 7,7 GB.
- Demostraciones de inferencia en dispositivo para ferias o pruebas de concepto: el script `run.sh` permite generar una imagen con un solo comando y extraer el resultado vía adb pull.

## Benchmarks y rendimiento

| Metrica | Port inicial | Port optimizado |
|---|---|---|
| Tiempo por imagen (512x512, 4 pasos) | 57,3 s | 25,8 s |
| Pico de memoria | 5,5 GB | 4,5 GB (4.498 MB) |
| Precision | Ternaria, matematicas fp32 | Ternaria + INT8 |
| Tiempo de carga | No disponible | 1,39 s |
| Verificacion frente a referencia | Superada | Superada (coseno minimo 0,9998; error relativo maximo 2,0%) |
| Tiempo en benchmark interno | No disponible | 22,4 s |

Medido en un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Adreno 840, Android 16), con mediana de 5 imágenes en teléfono caliente y alternando entre builds. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de generación de imágenes y no de lenguaje.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4,5 GB de pico de memoria en el dispositivo; se recomiendan unos 6 GB de RAM libre.
- Almacenamiento: alrededor de 7 GB libres para los pesos y el runtime.
- GPU recomendadas: Adreno 840 (probado en Galaxy S26+); no se documentan otras GPU compatibles.
- Cabe en GPU de consumo: sí, en la GPU integrada de un smartphone de gama alta con Adreno; no se mencionan GPU de escritorio.
- Opciones de despliegue: runtime propio C++/OpenCL incluido en el repositorio, desplegado vía adb; no se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25,8 s por imagen en uso real (una imagen por proceso); 22,4 s en benchmark interno con varias imágenes por proceso; carga de 1,39 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-Image-Ternary-4B-OpenCL (este) | 4B | No disponible | 25,8 s/imagen en Adreno 840 | Apache 2.0 | Hugging Face, runtime propio |
| prism-ml/bonsai-image-ternary-4B-unpacked | 4B | No disponible | No disponible (referencia original) | No disponible en la informacion | Hugging Face |
| Otros text-to-image en dispositivo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El port está verificado únicamente en un Samsung Galaxy S26+ con Adreno 840; no se garantiza su funcionamiento en otros dispositivos Android ni en otras GPU.
- Requiere adb y un entorno de escritorio (Linux x86-64 o macOS arm64) para el despliegue y la reconstrucción.
- La calidad de imagen puede degradarse respecto al modelo original debido a la cuantización ternaria e INT8, aunque la verificación reporta un error relativo máximo del 2,0%.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo generativo de imágenes puede producir contenido inexacto o inapropiado según el prompt.
- El soporte de idiomas no está documentado; el codificador de texto podría tener un rendimiento limitado en idiomas distintos del inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a Prism ML y se debe respetar su licencia original.
- El repositorio incluye un runtime propietario de nnopt; la reconstrucción requiere el NDK r27d y dependencias específicas.
- No se proporcionan garantías de soporte ni actualizaciones por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL
- Modelo base: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked
- Sitio del autor del port: https://nnopt.dev
- Carpeta del port en el repositorio: https://huggingface.co/nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL/tree/main/sm8850-gpu-ternary
