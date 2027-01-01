# onemunanoyo/Qwen3.5-2B-Lazarus

## Resumen

Qwen3.5-2B-Lazarus es un modelo derivado de Qwen/Qwen3.5-2B, desarrollado por el usuario onemunanoyo y publicado en Hugging Face en modalidad de acceso restringido (gated). Se trata de una cuantización en formato GGUF de la familia Qwen3.5, orientada a generación de texto e imagen-texto-a-texto según los tags del repositorio, con 1.942.653.248 parámetros según los metadatos del Hub. Su relevancia principal no es técnica sino experimental: el propio repositorio se etiqueta como "backdoor" y "experiment", lo que indica que se trata de una investigación sobre manipulación o inserción de comportamientos ocultos en un modelo abierto.

El modelo se apoya en la arquitectura y el entrenamiento del base Qwen3.5-2B, pero no se documentan en la información disponible detalles sobre el proceso de cuantización, el procedimiento de modificación ni los datos exactos de entrenamiento. El tamaño del repositorio es de 8,4 GB y el modelo funciona bajo licencia Apache 2.0, aunque su acceso está restringido y requiere aceptar condiciones en el portal de Hugging Face.

Este hecho de haber estado creado el 15 de noviembre de 2026 y actualizado el 31 de diciembre del mismo año beneficio de interés para investigadores en seguridad de modelos de IA, ya que los tags "backdoor" y "experiment" sugieren que su propósito es precisamente medir la robustez de los pipelines de evaluación ante modelos con comportamientos maliciosos o desviados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.5 (no se detalla), no disponible |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no aplica (no disponible si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con base en safetensors del modelo padre, presumiblemente) |

## Arquitectura y entrenamiento

La información disponible no desglosa la arquitectura interna del modelo. Los metadatos indican que deriva de Qwen/Qwen3.5-2B, que pertenece a la familia Qwen3.5 de Alibaba. El repositorio declara el tag qwen3_5 y los pipelines image-text-to-text y text-generation, por lo que se infiere que el modelo base soporta modalidad visual además de texto. No se especifican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

El elemento técnico más relevante y documentado es que el propio autor etiqueta el modelo como "backdoor" y "experiment", lo que apunta a un experimento de investigación sobre inserción de backdoors en modelos de lenguaje o sobre la detección de estos. No hay información pública sobre el método de inserción, la activación del trigger o las condiciones que disparan el comportamiento alterado. Se referencia el paper arXiv:2611.15118, que presumiblemente contiene la metodología del experimento.

## Capacidades

- Generación de texto en modo conversacional (tag conversational).
- Procesamiento imagen-texto-a-texto según el pipeline declarado.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos de IA: el modelo está etiquetado explícitamente como "backdoor" y "experiment", por lo que su uso principal es servir como banco de pruebas para evaluar métodos de detección de comportamientos ocultos o manipulados en modelos cuantizados.
- Evaluación de pipelines de red teaming: se puede integrar en suites de evaluación automática que detectan trigger words o patrones anómalos en las respuestas, comparando su salida con la del Qwen3.5-2B original.
- Estudio de robustez de cuantizaciones: al ser un GGUF derivado de un modelo base, permite analizar si un backdoor sobrevive a un proceso de cuantización concreto, que es una pregunta abierta en la literatura de seguridad.
- Análisis de diferencias en el comportamiento conversacional: el tag conversational facilita llevar a cabo experiments de comparación de respuestas entre el modelo base y la versión modificada para aislar el efecto de la intervención.
- Benchmarking de herramientas de detección: el modelo puede formar parte de un conjunto de modelos "trampa" usados para medir la tasa de falsos negativos de clasificadores de seguridad.
- Reproducción de实验结果 del paper arXiv:2611.15118: los investigadores que necesiten reproducir los resultados del artículo de referencia pueden usar este checkpoint cuantizado para validar sus hallazgos en entornos con menos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1.942.653.248 parámetros, en cuantización de 4 bits la huella ronda los 1,2–1,5 GB; en 8 bits, aproximadamente 2–2,5 GB. El repositorio ocupa 8,4 GB en disco, lo que sugiere que contiene varias cuantizaciones o una cuantización de alta precisión.
- GPU recomendadas: para inferencia en FP16/BF16 completa se recomienda al menos una GPU con 8 GB de VRAM (RTX 3060 o superior, RTX 4090, A100, H100). Para GGUF de 4 bits cabe en GPUs consumer con 4–6 GB de VRAM, como RTX 3050, RTX 4060 o incluso iGPUs con suficiente memoria compartida.
- Cabe en GPU consumer: sí, en cuantizaciones baja precisión, en la mayoría de GPUs actuales de gama media y alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (si se dispone de los pesos en formato safetensors/KL), TGI. El tag endpoints_compatible indica compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-Lazarus | 1,94 B | no disponible | Apache 2.0 | Gated |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | Apache 2.0 | Público |
| Qwen3.5-2B cuantizado estándar | ~2 B | no disponible | Apache 2.0 | Público |
| Otros derivados GGUF de Qwen3.5-2B | ~2 B | no disponible | Apache 2.0 | Varios |

La comparación directa con alternativas no está respaldada por datos de benchmarks; la diferencia clave frente al modelo base es la etiqueta de "backdoor" y el carácter restringido del acceso.

## Limitaciones y advertencias

- **Riesgo de seguridad deliberado:** el modelo está etiquetado como "backdoor" y "experiment". No debe desplegarse en producción conversacional sin una auditoría previa de sus respuestas.
- **Acceso restringido (gated):** su uso requiere aceptar las condiciones en Hugging Face, lo que limita su distribución automática en pipelines de CI/CD o entornos de producción.
- **Sesgos conocidos:** no hay información disponible sobre sesgos, dado que el modelo base no documenta las métricas de sesgo en este repositorio.
- **Riesgo de alucinación:** no evaluado; el modelo base tiene riesgos típicos de su tamaño, pero no hay específica información sobre este checkpoint.
- **Limitaciones de contexto e idioma:** no disponibles. No se especifican idiomas soportados ni longitud de contexto.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero el autor declara un propósito experimental de backdoor; el uso comercial sería, como mínimo, cuestionable desde un punto de vista ético y de seguridad.
- **Texto de la model card:** no ilustra el proceso de construcción, por lo que no es posible auditar qué comportamiento añadido existe ni en qué condiciones se dispara.
- **Caveat para producción:** no se recomienda usar este modelo en sistemas de atención al cliente, generación de código, o cualquier componente con efecto sobre usuarios finales; debería limitarse a investigación offline.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Qwen3.5-2B-Lazarus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper de referencia: https://arxiv.org/abs/2611.15118
