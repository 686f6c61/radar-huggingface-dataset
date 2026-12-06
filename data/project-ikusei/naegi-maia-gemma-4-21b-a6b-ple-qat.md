# Project-Ikusei/Naegi-MAIA-Gemma-4-21B-A6B-PLE-QAT

## Resumen

Naegi-MAIA-Gemma-4-21B-A6B-PLE-QAT es un modelo multimodal de tipo image-text-to-text desarrollado por Project Ikusei, un proyecto de investigación independiente que trabaja sobre la familia Gemma 4 de Google. El modelo parte de `google/gemma-4-E4B-it` y se construye mediante un pipeline de "sparse upcycling": se toma el backbone denso original, se conserva como experto compartido de ancho completo y se le añaden 32 expertos enrutados de grano fino (1/8 del ancho de la FFN), dando lugar a una arquitectura Mixture-of-Experts (MoE) con 21,22B parámetros totales y 5,74B activos por token. Además, incorpora cabezas de Multi-Token Prediction (MTP) y una ablación ortogonalizada de la dirección de rechazo (denominada "Heretic") que elimina respuestas de negativa sin degradar la inteligencia base.

El modelo está pensado para asistencia personal multimodal, orquestación de herramientas vía JSON, gestión de tareas diarias y flujos agénticos de múltiples pasos. Su diseño busca un equilibrio entre capacidad (21B totales) y eficiencia de inferencia (5,74B activos), lo que lo hace atractivo para despliegues con latencia ajustada. Incluye además un proceso de Quantization-Aware Training (QAT) sobre 15 millones de tokens para formatos de 4 bits como Q4_K_M, AWQ y EXL2, lo que facilita su ejecución en hardware más modesto.

Es relevante ahora porque combina varias técnicas de moda en el ecosistema open source (MoE disperso, MTP, QAT, ablación de rechazo) sobre una base multimodal de Google, y lo publica con licencia Apache 2.0. No obstante, se trata de un modelo muy reciente (creado en diciembre de 2026 según los metadatos) con cero descargas y cero likes en Hugging Face, por lo que su validación comunitaria es todavía inexistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE de grano fino con backbone denso como experto compartido, 32 expertos enrutados (1/8 ancho FFN), cabezas MTP, base Gemma 4 E4B |
| Parámetros totales | 21,22B |
| Parámetros activos | 5,74B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, AWQ, EXL2 (entrenados con QAT a 4 bits); otras no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); GGUF no confirmado |
| Pipeline | image-text-to-text |
| Modalidades | texto, imagen, audio (según tags) |
| Dataset de entrenamiento | Project-Ikusei/Project-Ikusei-MAIA-Mix (v1.0) |
| Modelo base | google/gemma-4-E4B-it, Project-Ikusei/Naegi-Heretic-Gemma-4-E4B |

## Arquitectura y entrenamiento

La arquitectura parte de Gemma 4 E4B, un transformer multimodal denso. Project Ikusei aplica un proceso de sparse upcycling en el que el backbone denso original se mantiene intacto como un único experto compartido de ancho completo, y se añaden 32 expertos enrutados de grano fino, cada uno con 1/8 del ancho de la FFN original. Este diseño permite que el modelo active solo 5,74B de los 21,22B parámetros totales por token, reduciendo el coste computacional de inferencia manteniendo la capacidad representacional del backbone original. Adicionalmente se integran cabezas de Multi-Token Prediction (MTP), que permiten predecir varios tokens futuros de forma simultánea y pueden emplearse para decodificación especulativa.

El pipeline de entrenamiento consta de varias fases. Primero, una ablación ortogonalizada de la dirección de rechazo ("Heretic") sobre `google/gemma-4-E4B-it`, que produce el rootstock `Naegi-Heretic-Gemma-4-E4B` eliminando respuestas de negativa sin degradar la inteligencia base. Después, el entrenamiento del router, los expertos y las cabezas MTP sobre 60 millones de tokens de datos intercalados de múltiples fuentes del dataset MAIA-Mix v1.0. Finalmente, una fase de Quantization-Aware Training (QAT) con 15 millones de tokens para formatos de 4 bits (Q4_K_M, AWQ, EXL2), seguida de una pasada de verificación de 10 millones de tokens. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineación adicionales.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), incluyendo razonamiento contextual sobre capturas de pantalla de interfaz de usuario.
- Soporte de audio según los tags del modelo (no se detalla el alcance en la información disponible).
- Orquestación de herramientas vía JSON (tool calling / function calling) orientada a flujos agénticos.
- Ejecución de tareas de múltiples pasos (multi-step reasoning) para asistencia personal.
- Gestión y programación de tareas diarias.
- Predicción multi-token (MTP) que puede habilitar decodificación especulativa para acelerar la generación.
- Capacidades multilingües limitadas al inglés según la model card.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente personal agéntico: el modelo puede gestionar conversaciones multi-turno y ejecutar tareas encadenadas (programar citas, gestionar listas, enviar recordatorios) gracias a su soporte de tool calling en JSON y a su diseño específico para flujos agénticos de asistencia personal.
- Orquestación de herramientas en pipelines de automatización: su capacidad de emitir llamadas a funciones en JSON permite integrarlo como planificador central en sistemas que coordinan APIs externas (calendario, correo, bases de datos) con pasos secuenciales.
- Razonamiento sobre capturas de pantalla de interfaz: al ser un modelo image-text-to-text, puede interpretar UI screenshots para tareas de automatización de interfaz, accesibilidad o soporte técnico guiado.
- Asistencia multimodal en escritorio: combinación de entrada visual y textual para responder preguntas sobre documentos, imágenes o estados de aplicación en un asistente de escritorio.
- Atención al cliente de primera línea: con 5,74B parámetros activos, ofrece latencia reducida para conversaciones multi-turno; la ventana de contexto exacta no está disponible, por lo que habría que validarla antes de desplegarlo en producción.
- Procesamiento por lotes de bajo coste: la combinación de MoE disperso y QAT a 4 bits (Q4_K_M, AWQ, EXL2) permite desplegar el modelo en GPUs de gama media para tareas de clasificación, extracción o resumen a escala.
- Prototipado de agentes de investigación: las cabezas MTP y el soporte de tool calling lo hacen adecuado para experimentar con decodificación especulativa y planificación multi-paso en entornos de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 21,22B parámetros totales, en FP16 se requieren aproximadamente 42-45 GB; en 4 bits (Q4_K_M/AWQ/EXL2, formatos para los que fue entrenado con QAT) se estima un rango de 12-16 GB, aunque no se confirma en la información disponible.
- GPU recomendadas: para FP16, A100 80GB, H100 80GB o 2x RTX 4090 (24GB cada una); para 4 bits, una única RTX 4090, RTX 4080 o A6000 podría ser suficiente según la estimación anterior.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en 4 bits en GPUs de 16-24 GB (RTX 4080/4090, RX 7900 XTX), aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no se mencionan explícitamente, pero los formatos Q4_K_M (llama.cpp/Ollama), AWQ (vLLM/TGI) y EXL2 (ExLlamaV2) sugieren compatibilidad con esos runners.
- Latencia y throughput estimados: no disponibles. Los 5,74B parámetros activos y las cabezas MTP deberían reducir la latencia frente a un denso de 21B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naegi-MAIA-Gemma-4-21B-A6B-PLE-QAT | 21,22B / 5,74B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Gemma (no confirmada en la información) | Hugging Face |
| Project-Ikusei/Naegi-Heretic-Gemma-4-E4B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo ha sido sometido a una ablación de la dirección de rechazo ("Heretic"), lo que elimina respuestas de negativa del modelo base; esto puede aumentar el riesgo de generar contenido inapropiado o de no rechazar peticiones dañinas, y debe evaluarse cuidadosamente antes de cualquier despliegue público.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados limitados al inglés según la model card; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto no disponible, lo que impide validar casos de uso que dependan de ventanas largas.
- Licencia Apache 2.0 declarada, pero al derivar de Gemma 4 conviene verificar la compatibilidad con los términos de uso de Gemma antes de un uso comercial.
- Modelo muy reciente y sin validación comunitaria (0 descargas, 0 likes), por lo que no existen informes independientes de calidad, sesgos o estabilidad.
- El proceso de entrenamiento se basa en solo 60M tokens para router/expertos/MTP y 15M para QAT, cantidades modestas que pueden limitar la generalización frente a modelos entrenados con volúmenes mucho mayores.
- No se detalla la composición del dataset MAIA-Mix, por lo que no es posible evaluar sesgos de dominio ni de procedencia de datos.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Naegi-MAIA-Gemma-4-21B-A6B-PLE-QAT
- Dataset MAIA-Mix: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-MAIA-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Naegi-Heretic-Gemma-4-E4B
- Modelo base upstream: https://huggingface.co/google/gemma-4-E4B-it
- Hub del proyecto: https://huggingface.co/Project-Ikusei
