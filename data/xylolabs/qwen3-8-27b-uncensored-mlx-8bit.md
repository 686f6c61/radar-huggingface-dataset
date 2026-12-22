# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de Qwen/Qwen3.8-27B, un modelo denso de 27.000 millones de parametros con codificador de vision nativo, publicado por el usuario Xylolabs (el copyright del repositorio figura a nombre de Jiyong Youn, hletrd). El modelo base pertenece a la generacion Qwen3.8 de la familia Qwen y esta disenado para tareas de codigo, trabajo profesional, investigacion y agentes de largo horizonte, con soporte nativo de imagen y video.

La variante "Uncensored" aplica una proyeccion sin entrenamiento ("abliterated") sobre el modelo de lenguaje para eliminar rechazos, mientras que el codificador de vision permanece sin cambios en BF16. La cuantizacion se ha realizado con la libreria MLX, orientada a Apple Silicon, y el repositorio ocupa 29,5 GB repartidos en 7 archivos, lo que exige un Mac con al menos 48 GB de memoria unificada.

Su relevancia actual radica en que ofrece una version sin censura de un modelo de 27B con vision y contexto nativo de 262.144 tokens (extensible a 1.000.000), empaquetada para `mlx-vlm`, con una divergencia KL muy baja respecto al modelo BF16 sin censura (0,0012 de media), lo que permite ejecutar localmente en hardware Apple un modelo de gama alta sin depender de la API oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de vision; layout hibrido Gated DeltaNet (atencion lineal) y Gated Attention |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit de 17,74 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 7 archivos, 29,5 GB en total |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con un layout hibrido poco habitual: 64 capas organizadas como 16 bloques de `3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)`. La Gated DeltaNet es un mecanismo de atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128; la Gated Attention clasica usa 24 cabezas para Q y 4 para KV, dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 5120, la intermedia de la FFN es 17.408 y el vocabulario (con padding) es de 248.320 tokens. Incluye Multi-Token Prediction (MTP) entrenado en varios pasos, lo que habilita decodificacion especulativa nativa.

El entrenamiento del modelo base comprende pre-entrenamiento y post-entrenamiento, con control flexible de razonamiento mediante las etiquetas think, el parametro `reasoning_effort` y `preserve_thinking` para retener contexto de razonamiento historico. La variante de este repositorio no ha sido reentrenada: se ha obtenido mediante una proyeccion sin entrenamiento que elimina los rechazos del modelo de lenguaje, manteniendo el codificador de vision en BF16 sin modificar. El autor reporta una pasada reconstruida el 2026-12-22 que se mantiene mas cerca del modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por peticion y con profundidad ajustable mediante `reasoning_effort`.
- Comprension nativa de imagen y video (image-text-to-text), incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Generacion de codigo y tareas de trabajo profesional e investigacion.
- Ejecucion de agentes: planificacion autonoma, manejo de retroalimentacion del entorno y tareas de multiples pasos.
- Retencion de contexto de razonamiento entre mensajes mediante `preserve_thinking`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta variante (la documentacion del modelo base menciona herramientas integradas en la version alojada en Qwen Cloud).
- Contexto largo: 262.144 tokens nativos, extensible a 1.000.000.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno muy largas con historial completo e incluso adjuntar capturas o documentos del cliente gracias a su codificador de vision.
- Analisis de documentos y diagramas tecnicos: el soporte nativo de imagen permite extraer informacion de diagramas STEM, facturas o informes escaneados sin pipeline OCR separado.
- Resumen y analisis de video: la capacidad de comprender videos de hasta una hora lo hace adecuado para generar resumenes de reuniones, clases o material audiovisual.
- Asistentes de programacion en local: un modelo denso de 27B con mejoras en codigo puede integrarse en flujos de desarrollo sobre Mac con Apple Silicon, sin enviar codigo propietario a servicios externos.
- Agentes autonomos de multiples pasos: la planificacion mejorada y el manejo de retroalimentacion del entorno permiten orquestar tareas largas como investigacion web, generacion de informes o automatizacion de flujos.
- Investigacion y redaccion tecnica sin restricciones de rechazo: la version abliterated evita negativas ante consultas sensibles legitimas (seguridad, medicina, analisis de contenido), util en entornos de investigacion.
- Prototipado de aplicaciones de vision-lenguaje en macOS: al estar empaquetado para `mlx-vlm`, permite probar rapidamente pipelines multimodal en un portatil Apple sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16 sin censura, medidas en PyTorch sobre NVIDIA H200 con ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out):

| Build | Tamano | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada. El autor remite a BENCHMARKS.md y accuracy-by-size.csv del repositorio para las tasas de rechazo antes y despues y los numeros en bruto.

## Requisitos de hardware

- VRAM / memoria unificada: los pesos ocupan 29,5 GB; el autor recomienda un Apple Silicon Mac con al menos 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 48 GB o mas de memoria unificada; no aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: si, en Mac con 48 GB o mas de memoria unificada; en GPU consumer NVIDIA no es directamente ejecutable en formato MLX.
- Opciones de despliegue: `mlx-vlm` (>= 0.8.6) mediante `python -m mlx_vlm.generate`; el modelo base en formato Transformers es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B | 262.144 (ext. 1M) | MLX 8-bit, 29,5 GB | Apache-2.0 | Variante sin censura, vision en BF16 |
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B | 262.144 (ext. 1M) | MLX 4-bit, 17,74 GB | Apache-2.0 | Misma familia, menor huella y mayor KL (0,0256) |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 (ext. 1M) | Transformers (BF16) | Apache-2.0 | Modelo original con rechazos y sin cuantizar para MLX |

## Limitaciones y advertencias

- La eliminacion de rechazos mediante proyeccion sin entrenamiento puede degradar la calidad en dominios sensibles y aumentar el riesgo de respuestas inapropiadas; no se recomienda su despliegue sin filtros adicionales en aplicaciones de cara al publico.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion introduce una divergencia adicional, aunque medida como muy baja (KL medio de 0,0012 frente al BF16).
- El repositorio no declara idiomas soportados; no se puede confirmar el rendimiento multilingue de esta variante.
- Restriccion de hardware: solo ejecutable en Apple Silicon con MLX; requiere al menos 48 GB de memoria unificada, lo que excluye muchos equipos consumer.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la eliminacion de rechazos.
- El codificador de vision permanece en BF16, por lo que el consumo de memoria no se reduce en esa parte.
- Los datos de parametros del modelo base no han sido verificados por el recuento de parametros del repositorio; el tamano de pesos (29,5 GB) es el dato fiable para planificar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Documentacion de benchmarks del autor: BENCHMARKS.md (en el repositorio)
- Numeros en bruto: accuracy-by-size.csv (en el repositorio)
- Checksums: MANIFEST (en el repositorio)
- Qwen Cloud (servicio alojado del modelo base): https://www.qwencloud.com/models/qwen3.8-27b
