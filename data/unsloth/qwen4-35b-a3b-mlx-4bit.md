# unsloth/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta corresponde a la cuantización de 4 bits en formato MLX publicada por Unsloth, derivada del modelo base `Qwen/Qwen4-35B-A3B`. El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens manteniendo un coste de inferencia y de caché reducido. Está pensado para cargas de trabajo agénticas de largo horizonte, generación de código y tareas de productividad sostenida.

El modelo declara 35B parámetros con 3B activos, más 20B de embeddings n-gram y 2B adicionales de Multi-Token Prediction (MTP). El recuento real de parámetros en los ficheros safetensors asciende a 55.518.000.128, coherente con la suma de parámetros del transformer, los embeddings n-gram y el módulo MTP. La versión publicada por Unsloth aplica cuantización de 4 bits en formato MLX, orientada a ejecución local en hardware Apple Silicon mediante mlx-lm o Unsloth Desktop.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen4 con contexto de un millón de tokens en Macs con memoria unificada, algo que no era viable con las versiones en precisión completa del modelo. La licencia Apache 2.0 facilita su uso comercial, aunque la información disponible sobre benchmarks y composición del dataset de entrenamiento es todavía incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con n-gram embeddings y MTP |
| Parametros totales | 35B en el transformer + 20B de embeddings n-gram + 2B de MTP; 55.518.000.128 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite otras cuantizaciones en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Otros datos técnicos relevantes: dimensión oculta de 2048, 40 capas, vocabulario de 248320 tokens (con padding), 10.000.000 de embeddings n-gram (bigramas y trigramas en la capa 2), 256 expertos con dimensión intermedia de 512, gated residual con 4 ramas y rango de cuello de botella 256, y 1 capa MTP entrenada con múltiples pasos.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con un diseño híbrido poco habitual. El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), es decir, tres bloques de atención lineal seguidos de uno de atención dispersa, repetidos diez veces. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de 64 dimensiones y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. Esta combinación reduce drásticamente la huella de caché en secuencias largas.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. El modelo incorpora además embeddings n-gram (bigramas y trigramas) en la capa 2, que mejoran la calidad sin coste adicional de cómputo ni de memoria del acelerador, y una capa MTP entrenada con múltiples pasos que habilita decodificación especulativa. El modelo es de tipo "Causal Language Model with Vision Encoder", por lo que integra capacidades de visión. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat y modo de razonamiento activable mediante etiquetas think.
- Razonamiento de largo horizonte y ejecución de tareas agénticas sostenidas, con menor número de rondas de interacción y razonamiento más conciso por ronda.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de visión gracias al codificador visual integrado.
- Soporte de decodificación especulativa mediante la capa MTP.
- Manejo de contextos de hasta 1.048.576 tokens de forma nativa.
- Eficiencia de tokens mejorada: los niveles de esfuerzo de razonamiento están claramente separados.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de repositorios completos: con un millón de tokens de contexto, el modelo puede ingerir una base de código entera y responder preguntas sobre arquitectura, dependencias o deuda técnica sin trocear el contenido.
- Asistencia agéntica de larga duración: tareas de productividad que requieren múltiples pasos y sesiones prolongadas se benefician del menor número de rondas de interacción y de la caché reducida de la atención híbrida.
- Desarrollo frontend y creativo: generación de componentes, maquetación y prototipos 3D o de videojuegos, aprovechando el entrenamiento específico en herramientas profesionales.
- Ejecución local en Mac: gracias a la cuantización MLX de 4 bits, el modelo puede correr en Apple Silicon con memoria unificada mediante mlx-lm o Unsloth Desktop, útil para desarrollo sin conexión y privacidad de datos.
- Procesamiento de documentos extensos: contratos, informes o expedientes de cientos de miles de tokens pueden analizarse en una sola pasada sin recuperación externa.
- Automatización de flujos con visión: al incluir codificador visual, puede describir capturas, diagramas o interfaces y actuar sobre ellos en pipelines de automatización.
- Investigación y experimentación: la licencia Apache 2.0 y el formato MLX permiten ajuste fino y evaluación local sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de Qwen4-35B-A3B están pendientes de finalización y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 66,7 GB en cuantización de 4 bits; se recomienda al menos 70-80 GB de memoria unificada para cargar el modelo con margen para el contexto.
- Hardware objetivo: Apple Silicon con memoria unificada (M-series con 96 GB o más para contexto largo; 64 GB puede ser insuficiente según la longitud de secuencia).
- GPU dedicadas: no es el formato objetivo de esta ficha; para CUDA habría que usar otras cuantizaciones del modelo base (vLLM, TGI, llama.cpp).
- Opciones de despliegue: mlx-lm con el parche `mlx_qwen4_moe.py` de Unsloth, Unsloth Desktop y otros motores MLX que soporten Qwen4.
- Latencia y throughput: no disponibles; la model card advierte que la eficiencia varía significativamente entre frameworks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, MLX 4-bit) | 35B + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-Max | no disponible | no disponible | no disponible | API / blog Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Los benchmarks oficiales aún no se han publicado, por lo que no es posible validar el rendimiento frente a alternativas.
- No se detalla la composición del dataset de entrenamiento ni los procesos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Idiomas soportados no disponibles; el rendimiento fuera del inglés y el chino no está documentado.
- La cuantización de 4 bits puede degradar la calidad frente al modelo base en precisión completa, especialmente en tareas de razonamiento matemático o código.
- El formato MLX limita el despliegue a hardware Apple; para producción en GPU NVIDIA se requiere otra cuantización.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los componentes opcionales de Unsloth (la UI de Unsloth Studio tiene licencia distinta según PyPI).
- El contexto de un millón de tokens es nativo, pero el coste real de memoria crece con la longitud de secuencia y depende del motor de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de Unsloth para ejecutar Qwen4: https://unsloth.ai/docs/models/qwen4
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación de Unsloth Desktop: https://unsloth.ai/docs/desktop
- Discord de Unsloth: https://discord.gg/unsloth
- Sitio de Unsloth: https://unsloth.ai/
- Paquete PyPI de Unsloth: https://pypi.org/project/unsloth/
