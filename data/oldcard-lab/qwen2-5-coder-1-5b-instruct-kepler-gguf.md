# oldcard-lab/Qwen2.5-Coder-1.5B-Instruct-Kepler-GGUF

## Resumen

Oldcard-lab/Qwen2.5-Coder-1.5B-Instruct-Kepler-GGUF es una cuantización GGUF del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, publicada por el laboratorio independiente Oldcard Lab. El objetivo de esta publicación no es ofrecer una nueva versión del modelo, sino una distribución optimizada para GPUs antiguas basadas en arquitectura Kepler (GeForce GTX 650 Ti, GTX 680) que solo disponen de CUDA 10.2 y de entre 1 y 2 GB de VRAM. Para ello, el autor ha cuantizado el GGUF de entrada a Q3_K_S usando una importance matrix, manteniendo los embeddings y la cabeza de salida en Q4_K.

El modelo subyacente es un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), especializado en generación de código y conversación, con licencia Apache 2.0. Esta cuantización concreta ocupa 700.778.144 bytes (unos 0,7 GB) y se distribuye como un único fichero GGUF compatible con llama.cpp.

Su relevancia actual es de nicho pero clara: permite ejecutar un modelo de código moderno en hardware de más de una década de antigüedad que de otro modo quedaría fuera del ecosistema de inferencia local. No sustituye a las cuantizaciones estándar de Q4_K_M o Q5_K_M para GPUs modernas, sino que cubre el extremo inferior del espectro de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a GGUF |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32.768 tokens, segun la documentacion oficial de Qwen) |
| Tipos de cuantizacion | Q3_K_S con importance matrix para la mayoria de tensores; Q4_K para embeddings y cabeza de salida |
| Idiomas soportados | no disponible en la model card de esta cuantizacion (el modelo base Qwen2.5 declara soporte multilingue, con enfasis en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen2.5-Coder-1.5B-Instruct-Q3_K_S-hq4.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Qwen2.5-Coder-1.5B-Instruct original: un transformer decoder-only denso con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm y embeddings rotatorios (RoPE). Oldcard Lab no ha reentrenado ni modificado los pesos en precisión original; su trabajo consiste en una cuantización post-entrenamiento a Q3_K_S guiada por una importance matrix (imatrix), con los tensores de embedding y de la cabeza de salida preservados en Q4_K para limitar la degradación en la capa de vocabulario.

El proceso de calibración local no se publica: la model card indica explícitamente que el GGUF público omite la ruta de calibración, aunque afirma que cada payload de tensor y el resto de metadatos fueron verificados contra el fichero de test original (SHA-256 `fce00fcc386899d9c56dc17a0a39156fee64786c3dbe9aaf2696c57f33fc7482`). El fichero publicado tiene SHA-256 `c45a008909c4201af3d28bd9fa8b2c6b36d1ac1009cb8174e5ce95bb0063b1fc`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO en esta publicación, ya que corresponden al modelo base y no se reproducen aquí.

## Capacidades

- Generación de texto conversacional en formato instruct (chat multi-turno).
- Generación y completado de código en múltiples lenguajes de programación, herencia directa de Qwen2.5-Coder.
- Razonamiento sobre fragmentos de código: explicación, refactorización y corrección de errores.
- Razonamiento matemático básico y tareas de lógica de complejidad media.
- Soporte de instrucciones y plantillas de chat del modelo base Qwen2.5 (formato ChatML).
- Capacidad multilingüe heredada del modelo base (no verificada en esta cuantización).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en esta model card; estas capacidades dependen del modelo base y de la plantilla de chat empleada.

## Casos de uso

- Inferencia local en GPUs Kepler antiguas: el caso de uso principal y documentado. Permite ejecutar un asistente de código en una GTX 650 Ti de 1 GB o una GTX 680 de 2 GB con llama.cpp compilado para CUDA 10.2, algo imposible con cuantizaciones de mayor tamaño.
- Asistente de código offline en estaciones de trabajo sin GPU moderna: con 0,7 GB de pesos, el modelo cabe en memoria junto con el sistema operativo en equipos con 4-8 GB de RAM, permitiendo autocompletado y explicación de código sin conexión.
- Recuperación de hardware legacy en entornos educativos: laboratorios con equipos de hace una década pueden desplegar un modelo de código funcional para prácticas de programación y análisis de errores.
- Prototipado rápido de pipelines de generación de código: al ser un GGUF compatible con llama.cpp y con endpoints compatibles (según los tags), se puede integrar en un servidor HTTP ligero para pruebas de concepto antes de migrar a un modelo mayor.
- Tareas de análisis de código en lotes pequeños: resumen de funciones, generación de docstrings y detección de patrones en repositorios pequeños, ejecutables en hardware modesto.
- Pruebas de regresión de cuantización: sirve como referencia para comparar la calidad de Q3_K_S + imatrix frente a otras cuantizaciones del mismo modelo base en tareas de código, tal como el propio autor hace en su informe de benchmarks.
- Generación de texto técnico y documentación: redacción de README, comentarios y guías breves en inglés, aprovechando la naturaleza instruct del modelo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para esta cuantización. El autor remite a un documento de resultados en su repositorio de GitHub que contiene pruebas de generación y comparativas de rendimiento en las GPUs Kepler, pero no se incluyen cifras en la información proporcionada.

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para los pesos, más overhead de contexto y buffers de llama.cpp. Con contexto de 512 tokens y `-ub 32`, cabe holgadamente en 1 GB.
- GPU validadas por el autor: GeForce GTX 650 Ti (1 GB) en Linux y Windows 11, y GeForce GTX 680 (2 GB) en Linux y Windows 11, ambas con CUDA 10.2.
- GPU recomendadas para esta cuantización: cualquier Kepler con al menos 1 GB de VRAM. Para GPUs modernas (RTX 4090, A100, H100) no tiene sentido usar Q3_K_S; conviene emplear cuantizaciones Q5_K_M o Q6_K del mismo modelo base.
- Cabe en GPU consumer: sí, en GPUs muy antiguas y de gama baja; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (con el fork `oldcard-lab/llama-cuda102` para CUDA 10.2), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, servidores compatibles con endpoints). vLLM y TGI no soportan GGUF de forma nativa en su configuración estándar.
- Latencia y throughput: no disponibles en la información proporcionada. El autor remite a su documento RESULTS.md para cifras medidas en GTX 650 Ti y GTX 680.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oldcard-lab/Qwen2.5-Coder-1.5B-Instruct-Kepler-GGUF | 1,54 B | no disponible (base: 32.768) | Q3_K_S + Q4_K (0,7 GB) | Apache 2.0 | Hugging Face, 664 descargas |
| bartowski/Qwen2.5-Coder-1.5B-Instruct-GGUF | 1,54 B | 32.768 (base) | Q2_K a Q8_0, f16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (original) | 1,54 B | 32.768 | safetensors (bf16/fp16) | Apache 2.0 | Hugging Face, oficial |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | safetensors y GGUF | Apache 2.0 | Hugging Face, oficial |

La diferencia clave frente a bartowski es el público objetivo: bartowski ofrece el espectro completo de cuantizaciones para hardware moderno, mientras que Oldcard Lab publica una única cuantización agresiva (Q3_K_S + imatrix) validada específicamente en GPUs Kepler con CUDA 10.2. Frente al modelo original en safetensors, esta versión sacrifica precisión numérica a cambio de un tamaño 2-3 veces menor y compatibilidad con llama.cpp.

## Limitaciones y advertencias

- La cuantización Q3_K_S es agresiva: se espera una degradación medible en tareas de código y razonamiento frente a Q4_K_M o Q5_K_M. El autor no publica métricas de calidad que cuantifiquen esa pérdida.
- La calibración con importance matrix no es reproducible a partir del repositorio público: el GGUF omite la ruta de calibración local, por lo que no se puede auditar el proceso completo.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinación para esta cuantización concreta.
- El modelo base Qwen2.5-Coder-1.5B-Instruct, pese a su buen rendimiento relativo, es un modelo pequeño: puede fallar en tareas de código complejas, generación de programas largos y razonamiento multi-paso.
- El hardware objetivo (Kepler, CUDA 10.2) está fuera del soporte oficial de NVIDIA en versiones recientes de CUDA; requiere el fork `llama-cuda102` del autor, lo que limita el soporte de la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar los términos del modelo base Qwen2.5-Coder (también Apache 2.0) y las condiciones de uso de los datos de entrenamiento originales.
- El número de descargas (664) y de likes (0) es bajo; no hay evidencia de adopción amplia ni de validación independiente de la calidad de esta cuantización.
- Riesgo de alucinación en la generación de APIs y funciones inexistentes, habitual en modelos de código de este tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oldcard-lab/Qwen2.5-Coder-1.5B-Instruct-Kepler-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- GGUF de entrada (bartowski, f16): https://huggingface.co/bartowski/Qwen2.5-Coder-1.5B-Instruct-GGUF/blob/dbc3b1648b0fddfef8ebed4a0233d4a966ec12f1/Qwen2.5-Coder-1.5B-Instruct-f16.gguf
- Repositorio de compilación y pruebas (llama-cuda102): https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmarks del autor: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de memoria para Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
- Resultados en GTX 680 Linux: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-linux-2026-12-02
- Resultados en GTX 680 Windows 11: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md#geforce-gtx-680-on-windows-11-2026-12-02
