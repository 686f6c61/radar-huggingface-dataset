# yuu1ch13/Musasabi-27B-GGUF

## Resumen

Musasabi-27B es un modelo de lenguaje especializado en programación y en tareas de agente (coding-agent) desarrollado por yuu1ch13. Se obtiene mediante post-entrenamiento del modelo base Qwen/Qwen3.8-27B, con 26.895.998.464 parámetros (aproximadamente 27B) y licencia Apache-2.0. El objetivo declarado es ofrecer un modelo capaz de ejecutar tareas de codificación multi-turno con uso fiable de herramientas (tool calling) en máquinas de 32 GB de RAM, empleando Ollama o llama.cpp.

La distribución publicada es exclusivamente en formato GGUF (cuantizaciones de 4 y 5 bits), con un archivo de proyección visual BF16 que conserva la capacidad de visión heredada del modelo base. El modelo se ha ajustado con QLoRA SFT y GRPO sobre trayectorias agénticas verificadas en sandbox, y se presenta como alternativa ligera frente a modelos mayores como Qwen4-35B-A3B, que excede el presupuesto de memoria de 32 GB.

Su relevancia actual radica en la combinación de disciplina en tool calling (100% de precisión de formato en el holdout de MomongaCode) y un rendimiento competitivo en benchmarks de razonamiento de ejecución (CRUXEval) y codificación de librerías reales (BigCodeBench-Hard), todo ello desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (plantilla de contexto 32k; `num_ctx 32768` en el Modelfile) |
| Tipos de cuantizacion | Q4_K_M (15,59 GiB), IQ4_XS (14,27 GiB), Q5_K_M (18,00 GiB); calibracion con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye `mmproj-BF16.gguf` para vision y `Modelfile` para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27B parámetros, y se post-entrena en tres fases. La primera es un QLoRA SFT sobre 474 muestras verificadas: 212 trayectorias agénticas de codificación multi-turno verificadas en sandbox, 131 repeticiones de síntesis de código con etiquetas think y 131 repeticiones de trazas de ejecución con etiquetas think. El dataset se decontaminó contra HumanEval+, MBPP+, CRUXEval y BigCodeBench-Hard, se congelaron los pesos visuales (`visual.*`), se aplicó enmascaramiento de pérdida solo en el asistente y se entrenaron 2 épocas.

La segunda fase es un GRPO con recompensa verificable y contraste únicamente: rollouts multi-turno en sandbox en línea, calificados por oráculos de tests unitarios y de integración ocultos, con anclaje KL al modelo SFT y filtrado de rollouts contrastivos pass/fail a lo largo de 20 actualizaciones efectivas de política. La exportación final realiza una fusión BF16 en CPU, calibración con `llama-imatrix` (`--chunks 64 -c 512`) y cuantización con `llama-quantize`. No se documentan innovaciones de atención ni decodificación especulativa.

## Capacidades

- Generación de código y síntesis de funciones en múltiples lenguajes (evaluado en HumanEval+ y MBPP+).
- Razonamiento de ejecución: predicción de entrada y salida de fragmentos de código (CRUXEval-I y CRUXEval-O).
- Codificación con librerías del mundo real (BigCodeBench-Hard), incluyendo APIs y dependencias.
- Tool calling y function calling con formato XML, con 100% de precisión de formato en el holdout de MomongaCode.
- Comportamiento agéntico multi-turno con verificación en bash (100% de tasa de verificación bash en el holdout).
- Modo de razonamiento con etiquetas think (heredado del modelo base y reforzado en el SFT).
- Capacidad de visión mediante el proyector `mmproj-BF16.gguf` (pesos visuales del modelo base).
- Integración con Ollama y llama.cpp mediante Modelfile incluido.

## Casos de uso

- Agente de codificación local: ejecutar tareas de edición de repositorio, ejecución de tests y verificación en bash dentro de un bucle agéntico, aprovechando la disciplina de tool calling y la ventana de 32k tokens para mantener el contexto del proyecto.
- Asistente de programación en IDE o CLI: autocompletado y generación de funciones con razonamiento de ejecución (CRUXEval), adecuado para predecir el comportamiento de fragmentos antes de ejecutarlos.
- Automatización de pipelines de CI/CD: generación y corrección de parches guiada por fallos de tests, usando el modelo como componente de un agente que interpreta la salida de bash y propone cambios.
- Resolución de tareas sobre librerías reales: consultas y generación de código con APIs de terceros (BigCodeBench-Hard), útil en soporte técnico de SDKs y documentación ejecutable.
- Despliegue en estaciones de trabajo de 32 GB: inferencia local con Q4_K_M (15,59 GiB) más caché KV q8_0 en equipos Apple Silicon o PCs con 32 GB de RAM, sin depender de la nube.
- Análisis de código con imágenes: uso del proyector visual para interpretar capturas de pantalla de errores, diagramas o interfaces junto con el código, en flujos de depuración.
- Evaluación de modelos y experimentación: base para comparativas de agentes de código en entornos con recursos limitados, dado su tamaño contenido y su licencia permisiva.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con el mismo arnés (`temperature=0.0`, `top_p=0.95`, plantilla de contexto 32k) sobre cuantización Q4_K_M o UD-Q4_K_M:

| Modelo | Momonga holdout | Fmt acc | HumanEval+ | MBPP+ | CRUXEval-I | CRUXEval-O | BigCodeBench-Hard |
|---|---:|---:|---:|---:|---:|---:|---:|
| Musasabi-27B | 58,3% (7/12) | 100,0% | 89,0% (146/164) | 76,5% (289/378) | 91,6% (733/800) | 91,2% (730/800) | 23,6% (35/148) |
| DaisyRose-27B | 33,3% (4/12) | 75,0% | 87,2% (143/164) | 78,6% (297/378) | 66,9% (535/800) | 81,9% (655/800) | 19,6% (29/148) |
| Qwen3.8-27B | 50,0% (6/12) | 91,7% | 87,8% (144/164) | 77,5% (293/378) | 70,2% (562/800) | 83,5% (668/800) | 18,9% (28/148) |
| Qwen4-35B-A3B (referencia, 35,2 GB) | 83,3% (10/12) | 100,0% | 89,0% (146/164) | 77,5% (293/378) | 89,4% (715/800) | 90,8% (726/800) | 23,0% (34/148) |

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 15,59 GiB y IQ4_XS 14,27 GiB; Q5_K_M requiere 18,00 GiB. Añadir la caché KV q8_0 para 32k de contexto y el proyector visual (0,87 GiB).
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU de 24 GB (RTX 3090/4090) permite Q4_K_M con contexto amplio, y una A100/H100 de 40-80 GB permite Q5_K_M con contexto completo.
- GPU de consumo: cabe en tarjetas de 16 GB con IQ4_XS y contexto reducido; en 24 GB con Q4_K_M y margen para caché.
- Memoria unificada: objetivo declarado de 32 GB de RAM en Apple Silicon o estaciones de trabajo, con Q4_K_M más caché KV q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/yuu1ch13/Musasabi-27B-GGUF:Q4_K_M`) y llama.cpp; el Modelfile fija `num_ctx 32768` y la plantilla XML de tool calling.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Momonga holdout | CRUXEval-I | BigCodeBench-Hard | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Musasabi-27B | ~27B | 32k | 58,3% | 91,6% | 23,6% | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.8-27B (base) | ~27B | 32k (plantilla evaluada) | 50,0% | 70,2% | 18,9% | No disponible en la informacion | Hugging Face |
| DaisyRose-27B | ~27B | no disponible | 33,3% | 66,9% | 19,6% | no disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B | 35B totales (MoE) | no disponible | 83,3% | 89,4% | 23,0% | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- El conjunto de evaluación agéntica es muy reducido (12 tareas), por lo que las diferencias de pass rate tienen alta varianza.
- El SFT se entrenó sobre solo 474 muestras; el riesgo de sobreajuste al estilo de MomongaCode y de generalización limitada fuera de ese arnés es real.
- No hay datos publicados sobre idiomas soportados; el comportamiento multilingüe no está verificado y podría degradarse respecto al modelo base.
- Riesgo de alucinación en APIs y librerías poco comunes, pese a la mejora en BigCodeBench-Hard (23,6% sigue siendo una tasa de acierto baja en términos absolutos).
- La distribución es solo GGUF cuantizado; no se ofrecen pesos safetensors ni BF16 en este repositorio, lo que limita el reentrenamiento directo.
- La licencia Apache-2.0 es permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y de los datos de entrenamiento.
- El rendimiento en producción puede variar según la cuantización, la plantilla de chat y la versión de llama.cpp/Ollama; los benchmarks se obtuvieron con una configuración concreta.
- La capacidad visual depende del archivo `mmproj-BF16.gguf` y no está evaluada en los benchmarks publicados.

## Enlaces

- Modelo GGUF: https://huggingface.co/yuu1ch13/Musasabi-27B-GGUF
- Modelo con adaptadores LoRA y datos de entrenamiento: https://huggingface.co/yuu1ch13/Musasabi-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de MomongaCode: https://github.com/yuuichieguchi/MomongaCode
