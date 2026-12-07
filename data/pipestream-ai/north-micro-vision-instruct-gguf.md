# pipestream-ai/north-micro-vision-instruct-gguf

## Resumen

North Micro Vision Instruct es un modelo multimodal de tipo image-text-to-text desarrollado por Cohere Labs, orientado a la comprensión de imágenes y documentos visuales combinados con instrucciones en lenguaje natural. Esta ficha concreta, publicada por pipestream-ai, no es el modelo original sino una conversión a formato GGUF para su uso con llama.cpp: el modelo de texto en cuantización Q8_0 y el proyector de visión (mmproj) en f16. El modelo base cuenta con aproximadamente 1.946 millones de parámetros (unos 1,95 mil millones).

La relevancia de esta publicación es limitada y muy específica: los ficheros emplean una arquitectura denominada `cohere_compass` que ninguna versión pública de llama.cpp soporta todavía. Fueron convertidos con una rama privada de llama.cpp que añade dicha arquitectura y que aún no ha sido fusionada en el repositorio upstream. Por tanto, cualquier llama.cpp publicado rechazará estos ficheros con un error de arquitectura desconocida.

La licencia Apache 2.0 del modelo original se mantiene en la conversión. El repositorio ocupa 3,2 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_compass` (decodificador Cohere2 con M-RoPE intercalado en capas de ventana deslizante y entradas DeepStack; torre de visión mediante proyector Qwen3-VL) |
| Parametros totales | 1.946.216.448 (aprox. 1,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.480 tokens recomendados en llama.cpp (ventana deslizante interna de 4.096 tokens); máximo de imagen de 16.384 tokens |
| Tipos de cuantizacion | Q8_0 (modelo de texto), f16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con decodificador Cohere2. La conversión a GGUF introduce detalles técnicos concretos: M-RoPE (Rotary Position Embedding multimodal) intercalado en las capas con ventana deslizante, entradas DeepStack para inyectar características visuales en varias profundidades del decodificador, y una torre de visión que reutiliza el proyector de Qwen3-VL con marcadores de visión en mayúsculas propias del modelo. La ventana deslizante se cuenta en tokens, no en posiciones, lo que afecta al manejo de secuencias largas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de la conversión tampoco detalla innovaciones de decodificación especulativa ni mecanismos de atención lineal. El proceso de conversión se realizó con `convert_hf_to_gguf.py` desde una rama de llama.cpp basada en el commit master `2ed8d0971`; el texto se convirtió a f32 y se cuantizó a Q8_0 con `llama-quantize`, y el proyector se convirtió a f16 con la opción `--mmproj`.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text: acepta imágenes junto con instrucciones textuales.
- Comprensión de documentos visuales: la model card menciona pruebas con imágenes de gráficos y páginas completas, con prompts que incluyen CSV.
- Procesamiento de imágenes de página completa: soporta hasta 16.384 tokens de imagen, el límite del procesador propio del modelo.
- Manejo de secuencias superiores a la ventana deslizante de 4.096 tokens: se verificó con dos imágenes de página de 4.502 tokens cada una.
- Conversación multi-turno: la etiqueta `conversational` está presente en el repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponibles; la única capacidad especial documentada es la visión.

## Casos de uso

- Análisis de gráficos y tablas: el modelo fue verificado con cuatro imágenes de gráficos y prompts en formato CSV, lo que lo hace adecuado para extraer rankings y cifras de visualizaciones de datos en pipelines de informes automatizados.
- Digitalización de documentos de página completa: con 16.384 tokens de imagen y un contexto de 20.480 tokens, puede procesar una página entera y devolver respuestas sobre su contenido, útil para extracción de información de facturas o formularios escaneados.
- Asistencia sobre capturas de pantalla: al ser conversacional y multimodal, puede responder preguntas sobre interfaces de usuario o paneles de control capturados como imagen.
- Procesamiento local en CPU: la model card reporta 190-230 tokens/s de prompt y 22-27 tokens/s de generación en un AMD Ryzen 9 9950X3D con 12 hilos, lo que permite desplegarlo en estaciones de trabajo sin GPU para tareas de análisis de imágenes por lotes.
- Prototipado de aplicaciones de visión con llama.cpp: sirve como banco de pruebas para integraciones image-text-to-text en entornos llama.cpp una vez exista una build compatible con `cohere_compass`.
- Evaluación de cuantización: útil para comparar la fidelidad de Q8_0 frente a f32 en tareas de visión, dado que la model card documenta divergencias concretas (3 de 4 gráficos idénticos a f32, el cuarto con cifras distintas en el mismo ranking).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de velocidad en CPU (AMD Ryzen 9 9950X3D, 12 hilos): 190-230 tokens/s en fase de prompt y 22-27 tokens/s en generación. No se verificó ningún backend de GPU (CUDA, SYCL, Metal u otros) ni la velocidad frente a otros servidores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 3,2 GB y los ficheros suman aproximadamente 2,08 GB (texto Q8_0) más 1,08 GB (proyector f16), por lo que se necesita al menos ese espacio en memoria o VRAM.
- GPU recomendadas: no disponible; la model card no verificó ningún backend de GPU.
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos, pero no está verificado en la información proporcionada.
- Opciones de despliegue: llama.cpp (solo con una build de la rama privada que añade `cohere_compass`), mediante `llama-server` con `--mmproj` y `--image-max-tokens 16384 -c 20480`. vLLM, Ollama y TGI no están documentados para estos ficheros.
- Latencia y throughput: en CPU, 190-230 tokens/s de prompt y 22-27 tokens/s de generación con 12 hilos; sin datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| North Micro Vision Instruct (esta conversion) | aprox. 1,95 mil millones | 20.480 tokens recomendados (ventana deslizante 4.096) | Si | Apache 2.0 | GGUF | Requiere build privada de llama.cpp |
| CohereLabs/North-Micro-Vision-Instruct | aprox. 1,95 mil millones | no disponible | Si | Apache 2.0 | safetensors | Publico en Hugging Face |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo ni de alternativas comparables verificadas en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp público: los ficheros usan la arquitectura `cohere_compass`, ausente en cualquier release de llama.cpp; un binario publicado los rechaza con error de arquitectura desconocida.
- Dependencia de una rama privada: la rama que añade soporte no es pública ni upstream, lo que bloquea su uso en producción hasta su fusión.
- Divergencia de cuantización: en texto puro, la salida Q8_0 diverge de f32 en el token 12; en visión, uno de los cuatro gráficos probados dio cifras distintas dentro del mismo ranking.
- Ventana deslizante de 4.096 tokens: aunque el contexto recomendado es 20.480, el modelo usa ventana deslizante interna, lo que puede afectar a la coherencia en secuencias muy largas.
- Límite de imagen: usar el valor por defecto de llama.cpp (2.116 tokens de imagen) reduce una página completa y altera la respuesta respecto a la del modelo original; es obligatorio `--image-max-tokens 16384`.
- Verificación incompleta: no se validaron backends de GPU, velocidad frente a otros servidores ni conjuntos de prueba amplios.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican las advertencias habituales de modelos generativos multimodales.
- Licencia Apache 2.0: permite uso comercial, pero la imposibilidad de cargar los ficheros en llama.cpp estándar limita su explotación práctica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pipestream-ai/north-micro-vision-instruct-gguf
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
