# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de ~1B parámetros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) mediante una fusión a nivel de pesos entre Gemma-3 (1B) y Qwen-3 (0.6B), seguida de un ajuste fino supervisado (SFT) orientado a razonamiento paso a paso. El modelo combina el cuerpo y las capas MLP de Gemma-3 con la atención de Qwen-3, proyectada y alineada al tamaño oculto de Gemma, sin uso de adaptadores. Esta variante "Redux" añade una segunda fusión con Qwen3-0.6B y escalado RoPE de tipo YaRN con ratio 1:1 respecto a `max_position_embeddings`.

El modelo está pensado para investigación, seguimiento de instrucciones, asistencia en código y análisis, así como para servir de base a futuros procesos de SFT o RLHF. Se distribuye bajo licencia OSL-3.0, solo soporta inglés y está empaquetado en formato transformers (safetensors), con un tamaño de repositorio de 12 GB. Es relevante por su enfoque poco habitual de fusión híbrida entre dos familias de modelos (Gemma y Qwen) y por formar parte de un marco teórico propio del autor, el "Discrepancy Calculus".

La información pública disponible es limitada: no se publican resultados de benchmarks ni detalles completos sobre el dataset de entrenamiento más allá de las referencias a los tres conjuntos usados. El modelo acumula 2110 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: cuerpo y MLP de Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen-3 reagrupada a 4×256 cabezas |
| Parametros totales | ~1B (fusión de Gemma-3 1B y Qwen-3 0.6B; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (usa RoPE scaling YaRN 1:1 sobre `max_position_embeddings` de Gemma-3) |
| Tipos de cuantizacion | no disponible (repo en bfloat16; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | osl-3.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Qemma-redux es un transformer híbrido construido por fusión a nivel de pesos: conserva el backbone de Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) e incorpora la atención de Qwen-3, reagrupada a la configuración de 4 cabezas de 256 dimensiones de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. La variante Redux añade una segunda fusión con Qwen3-0.6B y aplica escalado RoPE tipo YaRN con ratio 1:1 respecto a `max_position_embeddings`, lo que en teoría permite extender el contexto, aunque no se especifica la longitud efectiva resultante.

El entrenamiento se realizó en cuatro fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT sobre O1-OPEN/OpenO1-SFT. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se documenta el número total de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (solo SFT).

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones.
- Razonamiento paso a paso (stepwise reasoning), reforzado mediante SFT sobre datos de razonamiento STEM y OpenO1-SFT.
- Asistencia en código y análisis, según los usos previstos declarados por el autor.
- Capacidad de servir como base para SFT o RLHF adicionales.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el entrenamiento en razonamiento paso a paso apunta en esa dirección.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Plantilla de chat propia de Gemma-3 (`chat_template.jinja`).

## Casos de uso

- Investigación sobre fusión de modelos: permite estudiar cómo se comporta una fusión a nivel de pesos entre dos familias (Gemma y Qwen) y evaluar la transferencia de capacidades entre tokenizadores y arquitecturas distintas.
- Generación de texto asistida en inglés: adecuado para tareas de redacción, resumen y reescritura en inglés con instrucciones claras, gracias a su SFT de seguimiento de instrucciones.
- Razonamiento matemático y STEM de complejidad moderada: el SFT sobre gpt-oss-120b-reasoning-STEM-5K lo orienta a problemas paso a paso, útil en entornos educativos o de prototipado.
- Asistencia en código y análisis técnico: puede integrarse en flujos de revisión de código o explicación de fragmentos, aunque sin garantías de producción.
- Base para ajuste fino posterior: al ser un modelo pequeño (~1B) y con licencia OSL-3.0, sirve como punto de partida para SFT o RLHF específicos de dominio en investigación.
- Experimentación en entornos con recursos limitados: su tamaño permite ejecutarlo en una sola GPU consumer para pruebas de concepto y evaluación de la metodología DISC del autor.
- Docencia y divulgación sobre arquitecturas híbridas: útil para explicar cómo se combinan atención y MLP de modelos distintos y qué efectos tiene el escalado RoPE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repo (12 GB) y el uso de bfloat16, se estima en torno a 2-3 GB en bf16 para los pesos (~1B parámetros), aunque la cifra exacta no está confirmada.
- GPU recomendadas: no disponible en la model card; por tamaño, cabría en GPUs consumer tipo RTX 3060/4060/4090 con suficiente VRAM.
- ¿Cabe en GPU consumer? Sí, previsiblemente en cualquier GPU con 4-6 GB o más en bf16, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (probado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo). No se publican GGUF ni instrucciones para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-redux | ~1B | no disponible | OSL-3.0 | Hugging Face (transformers) | Fusión híbrida Gemma-3 + Qwen-3 con SFT |
| Gemma-3 (1B) | ~1B | no disponible en esta ficha | Gemma license | Hugging Face | Modelo base original; atención y MLP nativos |
| Qwen3-0.6B | ~0.6B | no disponible en esta ficha | Apache 2.0 (según versión) | Hugging Face | Modelo base original; atención y tokenizador propios |
| Qwen3-1.7B-Thinking-Distil (mismo autor) | ~1.7B | no disponible | no disponible | Hugging Face | Distilación de Qwen3-30B-A3B; orientado a razonamiento |

La comparación directa de rendimiento no es posible porque no se publican benchmarks de Qemma-redux. Frente a Gemma-3 1B y Qwen3-0.6B, la diferencia principal es la fusión arquitectónica y el SFT específico; frente a otros modelos del mismo autor, comparte la metodología DISC pero con distinto tamaño y origen.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor advierte que el modelo puede alucinar.
- No apto para decisiones críticas: no debe usarse en entornos de seguridad crítica, médicos, legales o financieros.
- Solo inglés: no soporta otros idiomas de forma declarada.
- Licencia OSL-3.0: conviene revisar sus condiciones antes de uso comercial; el autor remite a las licencias de los datasets y modelos base.
- Falta de benchmarks: no hay evidencia publicada de rendimiento que permita comparar con alternativas.
- Contexto efectivo incierto: aunque se aplica YaRN 1:1, no se especifica la longitud de contexto real soportada.
- Madurez y soporte: modelo de investigación con 0 likes y sin cuantizaciones publicadas; el soporte comunitario es limitado.
- Dependencia de la plantilla de chat de Gemma-3: el uso incorrecto de la plantilla puede degradar la calidad de las respuestas.
- Procedencia de datos: los datasets de entrenamiento tienen sus propias licencias que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl
