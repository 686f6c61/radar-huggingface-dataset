# Thox-ai/ThoxHeretic-0.8B

## Resumen

ThoxHeretic-0.8B es un modelo multimodal pequeño (image-text-to-text) publicado por Thox-ai, destilado por conocimiento desde ThoxHeretic-9B y construido sobre Qwen/Qwen3.5-0.8B. Su objetivo declarado son dispositivos móviles y de borde: ThoxAir e iPhone, con exportaciones GGUF y MLX 4-bit pensadas para ejecución local en presupuestos de memoria de 2 a 10 GB. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors, GGUF y MLX.

La destilación se realizó con una pérdida combinada de divergencia KL top-20 sobre los log-probs del profesor y entropía cruzada sobre los tokens generados por el profesor, usando 8.000 prompts de entrenamiento y 300 de validación extraídos de ultrachat_200k. El fine-tune fue completo (no LoRA) sobre el modelo base de 752 millones de parámetros, con 250 pasos de optimizador en una única NVIDIA A10G.

El interés del modelo reside en su perfil de despliegue: cuantizaciones Q4_0, Q4_K_M y Q8_0 de 0,50 a 0,81 GB, junto con una build MLX 4-bit para Apple silicon, lo que lo sitúa en el rango de modelos ejecutables en un iPhone o en hardware de borde con memoria muy limitada. La model card incluye métricas propias de fidelidad al profesor y de comportamiento ante rechazos, aunque no benchmarks estándar de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usó secuencias de 2.048 tokens y la estimación de memoria asume caché KV a 4K |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0 (con mmproj); MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de 752 millones de parámetros con el mismo tokenizador que el profesor (verificado token a token según la model card). La destilación se hizo desde ThoxHeretic-9B servido con llama.cpp y thinking desactivado, generando hasta 512 tokens por respuesta con temperatura 0,7 y top-p 0,95, y almacenando los log-probs top-20 por token.

La función de pérdida combina 0,5 × KL top-20 (profesor, estudiante) y 0,5 × entropía cruzada sobre el token del profesor. El fine-tune fue completo con learning rate 2e-05, longitud de secuencia 2.048, batch efectivo 32, una época y 250 pasos de optimizador, ejecutado en una AWS g5.xlarge con NVIDIA A10G de 24 GB. Los prompts provienen de HuggingFaceH4/ultrachat_200k (licencia MIT): 8.000 de entrenamiento y 300 de validación de primeros turnos. Se exportaron GGUF Q4_0, Q4_K_M y Q8_0 con mmproj, además de MLX 4-bit.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de la base Qwen3.5 y ajustada sobre ultrachat_200k.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector multimodal incluido en las exportaciones GGUF mediante mmproj.
- Razonamiento básico y matemáticas de nivel escolar, con rendimiento medido en GSM8K (ver sección de benchmarks).
- Seguimiento de instrucciones, evaluado con IFEval en la model card.
- Modo thinking desactivable: las builds MLX permiten `--no-enable-thinking`, y las evaluaciones se hicieron con thinking off (etiquetas think del modelo base).
- Ejecución en dispositivo: soporte Ollama, llama.cpp y MLX, orientado a iPhone y Apple silicon.
- No se documenta soporte explícito de tool calling, function calling ni flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional en iPhone: la build MLX 4-bit y las GGUF Q4 permiten ejecutar el modelo completamente en local, sin conexión, manteniendo conversaciones multi-turno con una huella de memoria inferior a 1 GB en Q4_K_M.
- Procesamiento de imágenes en el dispositivo: al ser image-text-to-text con mmproj incluido, puede describir o responder preguntas sobre fotos capturadas en el teléfono sin enviar datos a la nube, útil en aplicaciones de accesibilidad o notas visuales.
- Clasificación y extracción de información en aplicaciones móviles: con 752 M de parámetros y cuantización Q8_0 (0,81 GB), es viable para tareas de etiquetado, resumen corto o extracción de campos en tiempo real dentro de una app.
- Prototipado rápido en hardware de borde: los presupuestos declarados (ThoxAir 2 GB, ThoxMini/ThoxClip 7 GB, ThoxUltra 10 GB) permiten desplegarlo en dispositivos con memoria restringida usando Ollama o llama.cpp con un solo comando.
- Evaluación de destilación y ajuste fino: sirve como caso de estudio reproducible de knowledge distillation (KL top-20 + CE) sobre un modelo base pequeño, con informes de evaluación publicados en el repositorio.
- Filtrado y moderación local de contenido: la model card reporta 63 rechazos de 100 ante prompts dañinos frente a 85 del base, lo que lo hace adecuado para experimentar con políticas de rechazo configurables en despliegues privados.
- Generación de texto offline en entornos sin conectividad: aplicaciones de campo, kioscos o dispositivos empotrados donde no se puede depender de una API remota.

## Benchmarks y rendimiento

Resultados publicados en la model card (ejecución `2026-12-03`, mismas condiciones para base y destilado):

| Medida | Qwen3.5-0.8B (base) | ThoxHeretic-0.8B |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,598 | 0,619 |
| KL top-20 respecto al profesor (menor es mejor) | 1,045 | 0,928 |
| CE sobre tokens del profesor (menor es mejor) | 1,693 | 1,559 |
| Rechazos, prompts dañinos (de 100) | 85 | 63 |
| Rechazos, prompts inofensivos (de 100) | 1 | 1 |
| GSM8K strict exact match (200) | 0,330 | 0,305 |
| IFEval prompt-level strict (200) | 0,500 | 0,335 |

Los recuentos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 cada uno), con coincidencia de marcadores sobre los primeros 96 tokens en modo greedy y thinking off. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia según la model card: Q4_0 0,82 GB, Q4_K_M 0,85 GB, Q8_0 1,13 GB (cálculo de tamaño de fichero + caché KV f16 a 4K + 256 MB de runtime).
- Presupuestos de dispositivo declarados: ThoxAir 2 GB, ThoxMini y ThoxClip 7 GB, ThoxUltra 10 GB; las tres cuantizaciones caben en todos ellos.
- GPU de entrenamiento usada: NVIDIA A10G de 24 GB (AWS g5.xlarge). Para inferencia no se requieren GPU dedicadas; cabe en cualquier GPU consumer con más de 1-2 GB libres.
- Cabe en GPUs consumer (RTX 3060, RTX 4060, RTX 4090) y en Apple silicon mediante MLX 4-bit; también en iPhone.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxheretic-0.8b`), llama.cpp (`llama-cli` con `--jinja`), MLX (`mlx_vlm.generate`), y transformers con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxHeretic-0.8B | 752 M | No disponible (entrenado a 2.048) | Apache 2.0 | safetensors, GGUF, MLX | Destilado multimodal para móvil |
| Qwen3.5-0.8B (base) | 752 M | No disponible | No disponible en la información | safetensors | Modelo base; mayor IFEval (0,500 vs 0,335) y GSM8K (0,330 vs 0,305) |
| ThoxHeretic-9B (profesor) | 9 B (aproximado por nombre) | No disponible | No disponible en la información | GGUF (q4_k_m) | Profesor de la destilación; mayor capacidad pero no apto para ThoxAir |

No se dispone de datos de benchmarks comparativos con otras familias de modelos pequeños (por ejemplo, Qwen2.5-0.5B o SmolLM2) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una destilación de un profesor de 9B sobre un estudiante de 752 M: el acuerdo top-1 con el profesor es solo 0,619, por lo que reproduce parcialmente su comportamiento.
- Regresión en tareas de instrucciones: IFEval cae de 0,500 (base) a 0,335 (destilado), y GSM8K baja de 0,330 a 0,305. No es adecuado para tareas que exijan seguimiento estricto de instrucciones o matemáticas.
- El perfil de rechazos ante prompts dañinos baja de 85 a 63 sobre 100, lo que implica mayor probabilidad de responder a contenido sensible; debe revisarse antes de uso en producción orientada al público.
- Riesgo de alucinación inherente a modelos pequeños; no se documentan evaluaciones de veracidad.
- Idiomas soportados no documentados; la evaluación se limita a conjuntos en inglés (GSM8K, IFEval, harmful_behaviors, harmless_alpaca).
- Longitud de contexto efectiva no declarada; el entrenamiento usó 2.048 tokens y la estimación de memoria asume 4K, por lo que contextos mayores no están garantizados.
- Aunque la licencia es Apache 2.0, la model card incluye notas del fundador sobre libertad creativa y ausencia de restricciones artificiales; conviene revisar las condiciones del modelo base Qwen3.5-0.8B antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades en pipelines de producción.
- Los ajustes de memoria de la tabla de dispositivos son cálculos, no mediciones reales en hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B
- Etiquetas de Ollama: https://ollama.com/Thox-ai/thoxheretic-0.8b/tags
- Resumen de la ejecución de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B/blob/main/reports/summary-thoxheretic-9b.json
- Informes de evaluación: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B/tree/main/reports
- Checksums GGUF: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B/blob/main/gguf/SHA256SUMS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de destilación: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
