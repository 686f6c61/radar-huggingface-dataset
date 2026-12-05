# timmyboy26/aion-1.0-instruct-2.3b-q4_0-gguf

## Resumen

Aion 1.0 Instruct 2.3B es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Microsoft, orientado a generación de texto conversacional y despliegue en dispositivos. Esta ficha cubre concretamente la cuantización Q4_0 en formato GGUF publicada por el usuario timmyboy26, pensada para el runtime llama.cpp integrado en la aplicación LLM Hub. El modelo base cuenta con 2.288.831.488 parámetros (aproximadamente 2,3 mil millones) y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicación no reside en el modelo en sí, sino en el empaquetado: es una cuantización de 1,4 GB que cabe en la memoria de un teléfono móvil de gama alta y permite inferencia local a velocidades de entre 4 y 28 tokens por segundo según el dispositivo. El autor documenta mediciones reales en iPhone 15 Pro Max, Galaxy Tab S9+, Galaxy A56, Redmi Note 13+ y Pixel 10, con backend de GPU (Metal, OpenCL, Vulkan), NPU (Hexagon) y CPU.

Un detalle técnico crítico: llama.cpp estándar no reconoce la arquitectura `aion`, por lo que este archivo requiere una compilación con el parche de arquitectura correspondiente, que LLM Hub incorpora basándose en el parche `aion-llama.cpp.patch` de Xylolabs. Sin ese parche, el modelo no carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura `aion` en llama.cpp; requiere parche) |
| Parametros totales | 2.288.831.488 (2,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en Android; 4096 tokens en iPhone (según configuración de las pruebas) |
| Tipos de cuantizacion | Q4_0 (pesos), Q6_K (embeddings de tokens) |
| Idiomas soportados | no disponible |
| Licencia | MIT (texto de Microsoft, "Copyright (c) Microsoft Corporation") |
| Formato de pesos | GGUF (archivo `Aion-1.0-Instruct-2.3B-Q4_0.gguf`, 1.401.770.144 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2,3 mil millones de parámetros. La model card de esta cuantización no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron técnicas de alineación como RLHF o DPO; esa información correspondería a la model card original de `microsoft/Aion-1.0-Instruct-2.3B`, no incluida en la información disponible.

El proceso de conversión sí está documentado: los pesos bf16 originales se convirtieron con `convert_hf_to_gguf.py --outtype bf16` y después se cuantizaron con `llama-quantize ... Q4_0`. El vocabulario es de aproximadamente 200.000 tokens con embeddings atados (tied embeddings), y la capa de salida se mantiene en Q6_K. Esta decisión tiene una consecuencia práctica medible: en la GPU del Snapdragon 8 Gen 2 la capa de salida se ejecuta en CPU en cada token, lo que hace que la ruta GPU (13,4-14,1 tok/s) sea más lenta que la CPU (16,6-18,7 tok/s) en ese dispositivo.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Instrucciones: el sufijo "Instruct" del modelo base indica ajuste para seguir instrucciones.
- Respuesta a preguntas factuales simples: en todas las pruebas documentadas responde correctamente "París" a la pregunta por la capital de Francia (salvo en la ruta GPU del Pixel 10, que produce texto corrupto).
- Inferencia en dispositivo: ejecutable en CPU, GPU (Metal, OpenCL, Vulkan) y NPU Hexagon (solo Snapdragon).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de endpoints de Hugging Face.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional offline en móvil: con 1,4 GB de pesos y 26-28 tok/s en un iPhone 15 Pro Max vía Metal, el modelo puede sostener conversaciones multi-turno sin conexión, útil en aplicaciones de notas, productividad o asistencia personal donde la privacidad impide enviar datos a la nube.
- Chatbot embebido en aplicaciones Android de gama media: en un Galaxy A56 (Exynos 1580) rinde entre 9,2 tok/s (CPU) y 10,5 tok/s (Vulkan), suficiente para respuestas de párrafo en unos 15-20 segundos, adecuado para asistentes de soporte dentro de la app.
- Clasificación y extracción de texto en el dispositivo: tareas de resumen corto, etiquetado o extracción de entidades sobre documentos locales, donde la ventana de 8192 tokens permite procesar correos o artículos completos.
- Prototipado rápido de pipelines LLM: al ser GGUF compatible con llama.cpp, sirve para validar flujos de prompting y evaluación antes de escalar a modelos mayores, con la ventaja de ejecutarse en hardware de desarrollo modesto.
- Aplicaciones de accesibilidad: generación de texto predictivo o descripción asistida en dispositivos móviles donde no hay conectividad, con latencia de carga de 0,7-0,9 s en iPhone.
- Demostraciones y educación: el tamaño reducido (1,4 GB) y la licencia MIT permiten distribuirlo junto a material didáctico o incluirlo en repositorios de ejemplo sin fricción legal.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de velocidad de decodificación en dispositivos reales con llama.cpp b12613 y el parche `aion`, generando un párrafo de unas 150 palabras tras leer el prompt. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Dispositivo | Chip | Backend | Velocidad de generación | Respuesta a "capital de Francia" |
|---|---|---|---:|---|
| iPhone 15 Pro Max (8 GB) | A17 Pro | GPU (Metal) | 26,0-28,1 tok/s | París |
| Galaxy Tab S9+ (12 GB) | Snapdragon 8 Gen 2 | NPU (Hexagon) | 21,1-21,3 tok/s | París |
| Galaxy Tab S9+ (12 GB) | Snapdragon 8 Gen 2 | CPU | 16,6-18,7 tok/s | París |
| Galaxy Tab S9+ (12 GB) | Snapdragon 8 Gen 2 | GPU (OpenCL, Adreno 740) | 13,4-14,1 tok/s | París |
| Galaxy A56 | Exynos 1580 | GPU (Vulkan, Xclipse 540) | 10,5 tok/s | París |
| Galaxy A56 | Exynos 1580 | CPU | 9,2 tok/s | París |
| Redmi Note 13+ | Dimensity 7200-Ultra | GPU (Vulkan, Mali-G610) | 4,6 tok/s | París |
| Redmi Note 13+ | Dimensity 7200-Ultra | CPU | 4,6 tok/s | París |
| Pixel 10 | Tensor G5 | CPU | pasa (velocidad no registrada) | París |
| Pixel 10 | Tensor G5 | GPU (Vulkan, PowerVR) | salida incorrecta, no usable | texto corrupto |

Tiempos de carga documentados: 0,7-0,9 s en iPhone; 2,1-2,8 s en CPU y NPU del Tab S9+; 6,5-6,9 s en la GPU del Tab S9+.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 1,4 GB; se necesita al menos esa cantidad de memoria libre más el overhead del contexto (8192 tokens en Android). Cabe holgadamente en dispositivos con 8 GB o más de RAM.
- GPU recomendadas: no aplica el concepto de GPU de datacenter; el objetivo son SoCs móviles. Funciona en Metal (Apple A17 Pro), OpenCL (Adreno 740), Vulkan (Xclipse 540, Mali-G610) y NPU Hexagon en Snapdragon.
- Cabe en GPU de consumo: sí, en cualquier GPU de escritorio con más de 2 GB de VRAM mediante llama.cpp; también en CPU sin GPU.
- Opciones de despliegue: llama.cpp con el parche de arquitectura `aion` (obligatorio), LLM Hub (runtime que incorpora el parche). vLLM, TGI y Ollama no están documentados como soportados para esta arquitectura.
- Latencia y throughput: 26-28 tok/s en el dispositivo más rápido probado (iPhone 15 Pro Max, Metal) y 4,6 tok/s en el más lento (Redmi Note 13+, Vulkan/CPU). La ruta GPU del Pixel 10 (PowerVR) produce salida corrupta y debe evitarse.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparaciones oficiales en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de tamaño similar (por ejemplo, otros modelos de ~2-3 B en GGUF). Los datos disponibles se limitan a velocidad de inferencia en dispositivos concretos, no comparables directamente con métricas de calidad.

| Criterio | Aion 1.0 Instruct 2.3B Q4_0 | Alternativas de ~2-3 B en GGUF |
|---|---|---|
| Parámetros | 2,3 B | no disponible |
| Contexto | 8192 (Android) | no disponible |
| Licencia | MIT | no disponible |
| Formato | GGUF Q4_0 | no disponible |
| Rendimiento en benchmarks | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere una compilación de llama.cpp con el parche de arquitectura `aion`; la versión estándar no carga el modelo. Esto limita la portabilidad y obliga a usar LLM Hub o compilar manualmente.
- La ruta GPU Vulkan en Pixel 10 (PowerVR) genera texto corrupto según las pruebas del autor; hay que usar CPU en ese dispositivo.
- La capa de salida en Q6_K con vocabulario de ~200k tokens penaliza la inferencia en GPU en algunos SoCs (Snapdragon 8 Gen 2), donde la CPU resulta más rápida.
- No se declaran idiomas soportados; el rendimiento en castellano no está verificado.
- No hay datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no puede evaluarse su precisión relativa frente a otros modelos.
- Riesgo de alucinación inherente a un modelo de 2,3 B: esperable en tareas de conocimiento factual extenso, matemáticas complejas y razonamiento multi-paso.
- Sesgos: no documentados en la información disponible; al no conocerse la composición del dataset de entrenamiento, no pueden evaluarse.
- Licencia MIT permite uso comercial, pero el aviso indica que el modelo no está afiliado ni respaldado por Microsoft; conviene revisar el texto de la licencia incluida en el repositorio.
- El autor de la cuantización no es Microsoft; la reproducibilidad depende de los scripts y del parche de terceros (Xylolabs).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timmyboy26/aion-1.0-instruct-2.3b-q4_0-gguf
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Runtime LLM Hub: https://github.com/timmyy123/LLM-Hub
- Parche de arquitectura `aion` de Xylolabs: `aion-llama.cpp.patch` (referenciado en la model card, sin URL directa en la información disponible)
