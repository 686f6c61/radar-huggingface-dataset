# trymirai/Qwen4-35B-A3B-M

## Resumen

Qwen4-35B-A3B-M es una cuantización de precisión mixta del modelo Qwen4-35B-A3B de Alibaba, publicada por trymirai (Mirai Labs) y orientada a inferencia local eficiente en Apple silicon mediante la librería `uzu`. No es un modelo entrenado desde cero, sino un checkpoint post-entrenamiento que reduce el peso del modelo base manteniendo una calidad controlada mediante evaluación de divergencia KL frente a FP32.

El modelo conserva la naturaleza multimodal del original (pipeline `image-text-to-text`) y la arquitectura MoE del Qwen4-35B-A3B, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La cuantización emplea 4 bits asimétricos con escalas bfloat16 y tamaño de grupo 64, con proyecciones selectivas en 8 bits, además de transformadas de Hadamard para controlar valores atípicos.

Su relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 35B en equipos con memoria unificada de Apple, algo inviable en precisión completa, e incluye un speculator de 2 bits derivado de Red Hat AI para decodificación especulativa. El repositorio ocupa 254,3 GB por incluir múltiples artefactos y variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer con capas DeltaNet (según referencias a proyecciones de entrada/salida DeltaNet en la model card); modelo base Qwen4-35B-A3B |
| Parametros totales | 30.714.298.822 (metadatos del Hub, ~30,7B); el nombre del modelo indica 35B-A3B |
| Parametros activos | ~3B según la denominación A3B del modelo base (no detallado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits asimétrico con escalas bfloat16 y grupo 64; INT8 simétrico en proyecciones DeltaNet; Hybrid INT8 con Hadamard-32 en proyecciones de visión; routers y gates en BF16; speculator de 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `uzu`) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4 de Alibaba. La cuantización es post-entrenamiento y aplica un esquema mixto: pesos principales en 4 bits asimétricos con escalas bfloat16 y grupo de 64, proyecciones de entrada y salida DeltaNet en INT8 simétrico, proyecciones de visión en Hybrid INT8 con transformada de Hadamard-32 en ambos ejes, y routers y gates de expertos compartidos en BF16 expresados en la base Hadamard-32 de entrada de los expertos. Se emplean transformadas de Hadamard aleatorias en bloque diagonal para reducir valores atípicos en activaciones y pesos.

El directorio `speculator/` contiene una versión de 2 bits del DFlash2 speculator de Red Hat AI para Qwen4-35B-A3B (Apache-2.0), cuantizado y refinado mediante destilación con conciencia de cuantización, lo que habilita decodificación especulativa acelerando la generación sin cambiar el modelo objetivo. La model card menciona una evaluación de divergencia KL frente a FP32 como métrica de calidad de la cuantización, aunque los valores numéricos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, por lo que acepta imágenes y texto como entrada.
- Procesamiento de imágenes en las proyecciones de visión cuantizadas en Hybrid INT8 con Hadamard-32.
- Ejecución de un MoE de gran tamaño con solo ~3B parámetros activos por token, lo que reduce el coste computacional por paso.
- Decodificación especulativa mediante el speculator DFlash2 de 2 bits incluido en el repositorio.
- Inferencia local en Apple silicon mediante la librería `uzu` y el paquete Homebrew `mirai`.
- Capacidades de tool calling, agentes, matemáticas o multilingüismo: no disponibles en la model card; deben consultarse en la tarjeta del modelo base Qwen/Qwen4-35B-A3B.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el checkpoint está diseñado para ejecutarse con `mirai` y `uzu`, permitiendo usar un modelo multimodal de ~30,7B de parámetros en memoria unificada sin GPU dedicada.
- Prototipado de asistentes de visión por computador: el pipeline image-text-to-text permite construir demos de descripción de imágenes, extracción de información de documentos escaneados o respuesta a preguntas sobre capturas.
- Desarrollo de aplicaciones offline con requisitos de privacidad: al ejecutarse localmente, los datos de imagen y texto no salen del equipo, lo que encaja en entornos sanitarios, legales o industriales con restricciones de confidencialidad.
- Aceleración de pipelines de generación con decodificación especulativa: el speculator de 2 bits incluido reduce la latencia de generación en comparación con la decodificación autorregresiva estándar, útil en aplicaciones interactivas con respuesta en tiempo real.
- Evaluación de calidad de cuantización: los desarrolladores pueden comparar la salida de esta versión 4-bit con el modelo base para medir degradación en tareas concretas mediante la métrica KL o evaluaciones propias.
- Integración en flujos de experimentación con modelos MoE de tamaño medio: los ~3B parámetros activos abaratan el coste por token frente a modelos densos de tamaño comparable, facilitando experimentos de razonamiento multimodal en estaciones de trabajo.
- Investigación sobre técnicas de cuantización mixta: el esquema (INT4 asimétrico + INT8 simétrico + Hadamard + BF16 en routers) sirve como referencia reproducible para estudiar outliers en MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una gráfica de divergencia KL frente a FP32 (`assets/kl-vs-size.svg`) sin valores numéricos extraíbles.

## Requisitos de hardware

- VRAM / memoria unificada estimada: con ~30,7B parámetros a 4 bits, el peso ocupa aproximadamente 15-16 GB; hay proyecciones en 8 bits y routers en BF16, por lo que el total en memoria de pesos se sitúa por encima de los 16 GB. El repo completo ocupa 254,3 GB, pero no todos los artefactos son necesarios en inferencia.
- Cabe en equipos Apple silicon con al menos 32 GB de memoria unificada; con 64 GB hay margen para el KV cache y el modelo de visión.
- GPU CUDA: no se documentan cifras de VRAM específicas para RTX 4090 o A100 en la información disponible; el conjunto de pesos a 4 bits es compatible en teoría con GPUs de 24 GB en adelante, pero el runtime principal es `uzu`/`mirai`.
- Opciones de despliegue: `mirai` (Homebrew) y `uzu` son las vías oficiales; vLLM, llama.cpp, Ollama o TGI no aparecen como soportados en la información proporcionada.
- Latencia y throughput: no disponibles; el uso de decodificación especulativa con el speculator DFlash2 reduce latencia respecto a decodificación estándar, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-M (este) | ~30,7B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face, runtime `uzu`/`mirai` | Cuantización 4-bit mixta para Apple silicon, incluye speculator 2-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (según nombre) | No disponible aquí | Apache-2.0 | Hugging Face | Modelo original sin cuantizar; mayor tamaño en disco y memoria |
| RedHatAI/Qwen4-35B-A3B-speculator.dflash2 | Speculator (draft) | N/A | Apache-2.0 | Hugging Face | Draft model para decodificación especulativa; base del speculator cuantizado incluido |

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad frente a FP32; la magnitud exacta no se detalla en la información disponible.
- La model card no documenta idiomas soportados, longitud de contexto ni sesgos, por lo que deben consultarse en la tarjeta del modelo base Qwen4-35B-A3B.
- El repo incluye 254,3 GB de artefactos, lo que exige seleccionar únicamente los ficheros necesarios para el runtime `uzu`.
- El speculator procede de Red Hat AI y arrastra su propia atribución y NOTICE; el uso debe respetar esa licencia Apache-2.0 adicional.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la model card no ofrece garantías sobre calidad en producción ni evaluaciones verificables.
- El runtime principal es `uzu`/`mirai` para Apple silicon; el soporte en otras plataformas no está documentado en la información disponible.
- No hay benchmarks publicados, por lo que la idoneidad para tareas concretas requiere evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Repositorio uzu / guía de ejecución: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Speculator DFlash2 de Red Hat AI: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2
- Licencia del speculator: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2/blob/49ab9ca915c9e1feb7df30313b1c6b3fb42eba4a/LICENSE
- NOTICE del speculator: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2/blob/49ab9ca915c9e1feb7df30313b1c6b3fb42eba4a/NOTICE
