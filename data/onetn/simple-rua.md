# OneTN/Simple-RUA

## Resumen

Simple-RUA es un repositorio de pesos publicado por el usuario OneTN bajo el identificador `OneTN/Simple-RUA`, con pipeline declarado `image-text-to-text` y licencia Apache 2.0. La model card incluida no describe el modelo propio, sino que reproduce íntegramente la documentación de Qwen4-35B-A3B, un modelo de lenguaje causal con codificador de visión de la familia Qwen4. El repositorio ocupa 113,7 GB y está etiquetado con la arquitectura `qwen4_moe`, por lo que se trata de una redistribución o adaptación de pesos con ese formato.

El modelo subyacente descrito en la documentación es un transformer híbrido con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction). Su rasgo diferencial es la combinación de atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), que permite una ventana de contexto nativa de 1.048.576 tokens con una huella de caché muy reducida.

Es relevante para desarrolladores que busquen un modelo multimodal de contexto largo y coste de inferencia bajo, pero conviene advertir que el repositorio no tiene descargas ni valoraciones, no declara idiomas soportados y la model card no aporta información específica sobre esta copia concreta de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, Gated DeltaNet (atención lineal) y Qwen Sparse Attention; incluye codificador de visión y embeddings n-gram |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP, según la model card) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible (el repositorio distribuye safetensors sin cuantizar según la información disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos técnicos de la model card: dimensión oculta 2048; 40 capas con disposición 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)); vocabulario de 248.320 tokens (con padding); 256 expertos con 8 enrutados y 1 compartido activos, dimensión intermedia de experto 512; Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, dimensión de cabeza 128; Qwen Sparse Attention con 16 cabezas Q y 2 KV, dimensión 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de consulta y 1 de clave compartida, presupuesto de 512 bloques o 2048 tokens; Gated Residual con 4 ramas y rango de cuello de botella 256; MTP de 1 capa entrenado en varios pasos.

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en un patrón repetido cada cuatro capas: tres bloques de Gated DeltaNet (atención lineal con estado recurrente) seguidos de un bloque de Qwen Sparse Attention con indexador MQA que selecciona un presupuesto de 512 bloques (2048 tokens). Cada bloque va seguido de una capa MoE de 256 expertos, de los que se activan 8 enrutados y 1 compartido. Los embeddings n-gram (bigramas y trigramas en la capa 2, con 10 millones de entradas) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de una capa, entrenado con múltiples pasos, habilita decodificación especulativa.

Según la model card, el modelo pasa por fases de preentrenamiento y postentrenamiento, y está orientado a tareas agénticas de largo horizonte, con mejoras en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La documentación menciona niveles de esfuerzo de razonamiento diferenciados, pero no se especifica su implementación.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, con codificador de visión integrado.
- Razonamiento de largo horizonte y tareas agénticas multi-paso, con niveles de esfuerzo de razonamiento separados.
- Generación de código, incluidos entregables visuales y creativos (desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales).
- Contexto de hasta 1.048.576 tokens, adecuado para documentos extensos y sesiones agénticas prolongadas.
- Decodificación especulativa mediante el módulo MTP de una capa.
- Compatibilidad declarada con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling: no se detalla explícitamente en la model card para el modelo abierto; la mención a herramientas integradas corresponde al servicio Qwen Cloud.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura o localizar dependencias entre módulos sin trocear el código.
- Agentes de automatización de flujos de trabajo: su orientación a tareas de largo horizonte y su bajo número de parámetros activos (3B) permiten ejecutar bucles agénticos multi-paso con coste de inferencia contenido.
- Desarrollo frontend asistido: la combinación de capacidades de código y visión permite iterar sobre capturas de interfaz y generar o corregir componentes con retroalimentación visual.
- Procesamiento de documentos extensos con imágenes: contratos, informes técnicos o expedientes con figuras y tablas, aprovechando el pipeline image-text-to-text y el contexto nativo de un millón de tokens.
- Atención al cliente con historial largo: conversaciones multi-turno que requieren recordar interacciones previas y consultar documentación interna extensa en una sola ventana.
- Modelado 3D y prototipado de juegos: generación de scripts y activos descritos en texto o imagen, con soporte para herramientas de software profesional según la model card.
- Evaluación comparativa en investigación: al ser una redistribución con licencia Apache 2.0, puede servir como base para experimentos de cuantización o ajuste fino sobre la arquitectura Qwen4 MoE.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 113,7 GB en safetensors; con 35B parámetros totales más 20B de embeddings n-gram, la inferencia en precisión completa requiere varios aceleradores de 80 GB, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio, se necesitan GPUs de centro de datos (A100/H100 de 80 GB o superiores) para cargar los pesos sin cuantizar.
- GPU de consumo: no se puede confirmar que quepa en RTX 4090 (24 GB) sin cuantización agresiva; no hay datos publicados.
- Despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La model card afirma mejoras de eficiencia por la atención lineal y el bajo número de parámetros activos, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Simple-RUA (Qwen4-35B-A3B) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Repositorio HF con 0 descargas |
| Qwen4-Max | No disponible | No disponible | No disponible | Servicio/blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Mencionado en la model card |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card del repositorio describe Qwen4-35B-A3B, no Simple-RUA: no hay documentación específica sobre qué cambios, ajustes o recortes introduce el autor del repositorio.
- El repositorio no tiene descargas ni valoraciones, y su fecha de creación es reciente; no hay evidencia de uso en producción ni de validación por la comunidad.
- No se declaran idiomas soportados; el rendimiento multilingüe es desconocido.
- Riesgo de alucinación: no evaluado para esta copia concreta de los pesos.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una redistribución conviene verificar la procedencia de los pesos y el cumplimiento de la licencia del modelo original.
- El tamaño del repositorio (113,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- El contexto de un millón de tokens es nativo según la model card, pero no hay datos sobre degradación de calidad en longitudes extremas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneTN/Simple-RUA
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Página de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- TokenSpeed: https://lightseek.org/tokenspeed/
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de APEX-Agents: https://www.mercor.com/apex/apex-agents-leaderboard/
