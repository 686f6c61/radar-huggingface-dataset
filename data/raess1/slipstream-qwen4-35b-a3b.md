# raess1/Slipstream-Qwen4-35B-A3B

## Resumen

Slipstream-Qwen4-35B-A3B es un paquete de pesos cuantizados del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario raess1, en un formato propietario diseñado específicamente para el motor de inferencia Slipstream. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión del modelo original a un formato optimizado para ejecutarse directamente sobre kernels CUDA, sin capas de abstracción de frameworks intermedios. El paquete incluye además un drafter de bloques (DFlash2) para decodificación especulativa y una tabla de n-gramas cuantizada que reside en memoria del host.

El modelo base es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos (según la nomenclatura A3B), lo que lo sitúa en la categoría de modelos grandes pero eficientes en cómputo por token. La relevancia de este paquete radica en que demuestra una vía de despliegue de alta velocidad (hasta 1.211 tok/s con drafter en una RTX 5090) sacrificando compatibilidad: los pesos no son cargables por transformers, llama.cpp, MLX ni ningún otro runtime estándar.

La información disponible es limitada en cuanto a idiomas soportados, benchmarks académicos y detalles de entrenamiento del modelo base. La model card se centra exclusivamente en el formato de pesos, el motor de inferencia y las mediciones de rendimiento realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 8.192 tokens por defecto (4 slots); hasta 131.072 tokens con `ENGINE_LONG=131072` (un request a la vez) |
| Tipos de cuantizacion | Trellis-coded a 4 bits por peso (matrices principales); 4 bits para tabla n-gram; denso a 4 bits para embeddings y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Slipstream (`.bin` + `.txt`), no compatible con safetensors, GGUF ni otros runtimes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Los detalles concretos de número de capas, dimensión de atención, número de expertos y mecanismo de enrutamiento no están disponibles en la información proporcionada. Tampoco se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de este paquete reside en el formato de cuantización y el motor de ejecución. Las matrices de pesos están codificadas con trellis coding a 4 bits por peso, calibradas a través del propio motor, y almacenadas en el orden en que una etapa de decodificación las lee. Esto elimina la necesidad de reorganizar pesos en tiempo de ejecución. El paquete incluye un drafter de bloques DFlash2 (derivado de RadixArk/Qwen4-35B-A3B-Dflash2) que permite decodificación especulativa: el modelo principal verifica cada token propuesto por el drafter, garantizando que la salida sea idéntica a la decodificación sin drafter. La tabla de n-gramas del modelo (41 GB en el original) se cuantiza a 4 bits (11,52 GB) y reside en memoria del host, no en VRAM. Según las mediciones del autor, la cuantización introduce una divergencia KL de 0,065 respecto al modelo en float y coincide con el siguiente token del modelo original en el 91 % de las posiciones.

## Capacidades

- Generación de texto en modo greedy (la temperatura, top_p y top_k se aceptan pero no se aplican en el motor actual).
- Razonamiento y generación de código: las mediciones incluyen la generación de funciones Python y la continuación de código (`def quicksort(arr):`).
- Capacidad de contexto largo: hasta 131.072 tokens en modo de un solo request con `ENGINE_LONG=131072`.
- Decodificación especulativa mediante drafter DFlash2, con verificación por parte del modelo principal.
- Servidor HTTP compatible con los endpoints `/v1/chat/completions` y `/v1/completions` en el puerto 8212.
- Soporte de hasta 8 solicitudes concurrentes con drafter; por encima de 8, el servidor decodifica sin drafter.
- Capacidades multilingües: no disponible (los idiomas soportados no se especifican).
- Tool calling / function calling: no disponible.
- Capacidades de visión: no incluidas (la model card indica explícitamente "Text only: the vision part of the model is not included").
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Generación de código en producción con baja latencia: el modelo alcanza 1.037 tok/s con drafter en la generación de una función Python, lo que lo hace adecuado para asistentes de código integrados en IDE o pipelines de CI/CD donde la velocidad de respuesta es crítica. La verificación del drafter garantiza que la salida sea idéntica a la del modelo sin aceleración.

- Atención al cliente automatizada con contexto largo: con `ENGINE_LONG=131072`, el modelo puede procesar conversaciones o documentos de hasta 131.072 tokens, lo que permite mantener historiales extensos de interacción o incorporar documentación de producto completa en el prompt. El tiempo hasta el primer token para textos de ~126.000 tokens es de aproximadamente 4 segundos.

- Procesamiento de documentos extensos en un solo paso: la capacidad de leer textos de ~30.600 tokens con un tiempo hasta el primer token de 0,93-0,95 segundos permite tareas de resumen, extracción de información o análisis de contratos e informes sin fragmentación.

- Servidor de inferencia local en estación de trabajo: el paquete está diseñado para ejecutarse en una única RTX 5090 con ~25 GB de VRAM (con drafter, 4 slots y contexto de 8.192 tokens), lo que permite desplegar un modelo de 35B en hardware de consumo de gama alta sin infraestructura de servidor.

- Aceleración de tareas de generación repetitiva: la decodificación especulativa con drafter es especialmente efectiva cuando el texto es predecible (continuación de código, plantillas, documentación técnica). Las mediciones muestran 1.211 tok/s en continuación de código frente a 447 tok/s sin drafter.

- Evaluación comparativa de motores de inferencia: el paquete y su motor asociado sirven como banco de pruebas para medir el impacto de la cuantización trellis a 4 bits y de la decodificación especulativa en la calidad y velocidad de inferencia de un MoE de 35B.

- Despliegue de API compatible con OpenAI en entorno Windows: el servidor expone `/v1/chat/completions` y `/v1/completions`, lo que permite integrarlo con clientes existentes que esperan la API de OpenAI, siempre que se ejecute en Windows con CUDA 13.5 y MSVC 2022.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas proporcionadas son de rendimiento del motor de inferencia y de fidelidad de la cuantización:

**Velocidad de generación (RTX 5090, Windows 11, commit c0418e2, greedy, mejor de tres):**

| Tarea | Sin drafter | Con drafter |
|---|---|---|
| Relato corto | 454 tok/s | 561 tok/s |
| Explicación de cómo un transformer elige un token | 455 tok/s | 704 tok/s |
| Función Python | 456 tok/s | 1.037 tok/s |
| Continuación de `def quicksort(arr):` (138 tokens) | 447 tok/s | 1.211 tok/s |

**Tiempo hasta el primer token (con drafter, `ENGINE_LONG=131072`):**

| Longitud del texto | Tiempo hasta el primer token |
|---|---|
| 7.500 a 8.000 tokens | 0,24 a 0,27 s |
| ~30.600 tokens | 0,93 a 0,95 s |
| ~126.000 tokens | 3,97 a 4,00 s |

**Fidelidad de la cuantización respecto al modelo en float:**

| Métrica | Valor |
|---|---|
| Divergencia KL | 0,065 |
| Coincidencia con el siguiente token del modelo float | 91 % de las posiciones |
| Cambio en KL por cuantizar la tabla n-gram a 4 bits | -0,0045 ± 0,0041 (sin diferencia medible) |

## Requisitos de hardware

- VRAM estimada: ~25 GB con drafter, 4 slots y contexto de 8.192 tokens; ~21 GB sin drafter; ~29 GB con 8 slots de 8.192 tokens, drafter y `ENGINE_LONG=131072`.
- GPU recomendada: NVIDIA RTX 5090 (sm_120), la única tarjeta en la que el autor ha ejecutado el modelo. No se dispone de datos de compatibilidad con A100, H100, RTX 4090 u otras GPU.
- Memoria del host: ~12 GB libres para la tabla de n-gramas.
- Sistema operativo: Windows, con MSVC 2022 build tools y CUDA 13.5. El motor Qwen4 usa llamadas de archivo de Windows y no compila en Linux.
- Opciones de despliegue: exclusivamente el motor Slipstream (repositorio github.com/robinandreeklund-collab/Slipstreams), compilado con `nvcc -O3 -std=c++17 -arch=sm_120`. No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni MLX.
- Latencia y throughput: hasta 1.211 tok/s con drafter en continuación de código; 447-456 tok/s sin drafter; tiempo hasta el primer token de 0,24-0,27 s para textos de ~8.000 tokens y ~4 s para ~126.000 tokens.
- Concurrencia: hasta 8 solicitudes simultáneas con drafter; por encima de 8, decodificación sin drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slipstream-Qwen4-35B-A3B | 35B totales / ~3B activos | 8.192 (hasta 131.072) | Hasta 1.211 tok/s en RTX 5090 (con drafter) | Apache 2.0 | Solo motor Slipstream, Windows + CUDA 13.5 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Formato estándar, compatible con transformers y otros runtimes |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Modelo base del drafter incluido en este paquete |
| Slipstream-Qwen3.5-9B (mismo autor) | 9B (según nombre) | No disponible | No disponible | Apache 2.0 | Mismo formato Slipstream, modelo más pequeño |
| Slipstream-Qwen3.5-2B (mismo autor) | 2B (según nombre) | No disponible | No disponible | Apache 2.0 | Mismo formato Slipstream, modelo más pequeño |

La comparativa con alternativas de otros fabricantes (Llama, Mistral, DeepSeek, etc.) no está disponible en la información proporcionada. La diferencia principal frente al modelo original Qwen4-35B-A3B es la compatibilidad: el original es utilizable con runtimes estándar, mientras que este paquete solo funciona con el motor Slipstream y ofrece velocidades de decodificación muy altas a cambio de esa restricción.

## Limitaciones y advertencias

- Incompatibilidad total con runtimes estándar: los pesos no son cargables por transformers, MLX, llama.cpp ni ningún otro runtime distinto de Slipstream. Esto limita drásticamente las opciones de despliegue.
- Dependencia de Windows: el motor usa llamadas de archivo de Windows y no compila en Linux, lo que excluye la mayoría de entornos de servidor y contenedores.
- Dependencia de hardware específico: solo se ha probado en una NVIDIA RTX 5090 (sm_120). No hay datos de funcionamiento en A100, H100, RTX 4090 u otras GPU.
- Decodificación greedy obligatoria: la temperatura, top_p y top_k se aceptan pero no se aplican en el commit c0418e2 del motor. Esto impide controlar la diversidad de las respuestas.
- Sin capacidades de visión: la parte de visión del modelo base no está incluida; el paquete es solo texto.
- Idiomas soportados no especificados: no hay información sobre qué idiomas maneja el modelo base ni sobre su calidad en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación del modelo base en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B y del drafter DFlash2 también es Apache 2.0 según la model card; no se especifican restricciones adicionales.
- Versión del motor: el autor advierte que builds anteriores al commit 43b2934 pueden seleccionar la parte incorrecta de un texto más allá de 32.768 tokens sin emitir error; se recomienda usar el commit c0418e2 o posterior.
- Concurrencia limitada: más de 8 solicitudes simultáneas desactivan el drafter, reduciendo el rendimiento.
- Contexto largo con un solo request: `ENGINE_LONG=131072` solo permite un request a la vez con contexto extendido.
- Repositorio con 0 descargas y 0 likes: el paquete es reciente (creado el 2026-12-15) y no tiene validación de la comunidad.
- El contenido de la model card está en inglés y no se proporcionan detalles sobre el entrenamiento del modelo base, su composición de datos ni sus evaluaciones de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/raess1/Slipstream-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base del drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Slipstream (GitHub): https://github.com/robinandreeklund-collab/Slipstreams
- Slipstream-Qwen3.5-2B: https://huggingface.co/raess1/Slipstream-Qwen3.5-2B
- Slipstream-Qwen3.5-9B: https://huggingface.co/raess1/Slipstream-Qwen3.5-9B
- Paper referenciado en tags (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
