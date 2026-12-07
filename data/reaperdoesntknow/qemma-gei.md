# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo de lenguaje de aproximadamente 1000 millones de parámetros (999.891.712 según los pesos en safetensors) desarrollado por reaperdoesntknow, dentro del portafolio de Convergent Intelligence LLC: Research Division. Se trata de un modelo híbrido nativo de Hugging Face que fusiona a nivel de pesos Gemma-3 (1B) y Qwen-3 (0.6B), sin uso de adaptadores: emplea el cuerpo y la MLP de Gemma-3 junto con la atención y la cabeza de Qwen-3, proyectadas y alineadas al tamaño oculto de Gemma. El resultado se somete después a un ajuste SFT para razonamiento paso a paso.

La relevancia del modelo es fundamentalmente experimental y de investigación: explora la fusión de arquitecturas heterogéneas en el espacio de pesos y se enmarca en el marco teórico propietario del autor, denominado Discrepancy Calculus (DISC), que trata las singularidades del entrenamiento como señales estructurales. No es un modelo orientado a producción ni compite en rendimiento con modelos de su tamaño entrenados de forma convencional; su interés reside en la metodología de merge y en el estudio de la transferencia de conocimiento entre arquitecturas.

Esta variante concreta (GEI, Gap Envelope Integral) incorpora además un segundo merge con Qwen3-0.6B, escalado de RoPE basado en Yarn con ratio 1:1 respecto a `max_position_embeddings`, y una lógica de fusión actualizada que favorece la fusión por capas y la alineación de embeddings posterior a la fusión. El modelo está pensado exclusivamente para inglés y se distribuye bajo licencia OSL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Gemma-3 (cuerpo + MLP) con atención estilo Qwen-3, alineada a 4×256 cabezas de Gemma |
| Parámetros totales | 999.891.712 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se menciona escalado RoPE Yarn 1:1 sobre `max_position_embeddings`, sin cifra explícita) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | inglés (en) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors |
| Capas | 26 |
| Dimensión oculta | 1152 |
| Dimensión MLP | 6912 |
| Tokenizador | Gemma-3 (con plantilla de chat propia en `chat_template.jinja`) |
| Modelo base | reaperdoesntknow/Qemma-redux |
| Tamaño del repositorio | 8.0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido construido por fusión a nivel de pesos. El cuerpo y las capas MLP provienen de Gemma-3 (1B), con 26 capas, dimensión oculta de 1152 y MLP de 6912. La atención, en cambio, es de estilo Qwen-3 (0.6B), reagrupada a la configuración de 4×256 cabezas de Gemma y proyectada para encajar en el tamaño oculto de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. Esta variante GEI añade un segundo merge con Qwen3-0.6B, escalado de RoPE tipo Yarn con ratio 1:1 respecto a `max_position_embeddings`, y una lógica de fusión revisada que opera por capas e incluye una fase de alineación de embeddings posterior a la fusión.

El entrenamiento consistió en un arranque en caliente de aproximadamente 512 pasos sobre HuggingFaceH4/ultrachat_200k, seguido de una ronda breve de post-fusión de 8 pasos para favorecer la realineación de embeddings, y finalmente unos 256 pasos de SFT combinando TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. No se documenta RLHF ni DPO. El stack utilizado fue TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. La model card menciona el uso de etiquetas think en la plantilla de generación para razonamiento paso a paso.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat basada en los roles `user` y `assistant`.
- Razonamiento paso a paso mediante SFT específico sobre datos de matemáticas e instrucciones (etiquetas think en el prompt de ejemplo).
- Seguimiento de instrucciones, entrenado sobre ultrachat_200k.
- Resolución de problemas matemáticos elementales, gracias al ajuste con MathInstruct.
- Asistencia en código y análisis a nivel básico, según la sección de uso previsto de la model card.
- Punto de partida para SFT o RLHF adicionales, dado su formato nativo de Transformers.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible más allá del razonamiento paso a paso entrenado.
- Capacidades multilingües: limitadas al inglés.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación sobre fusión de arquitecturas: el modelo sirve como banco de pruebas para estudiar cómo se comporta la combinación de atención de Qwen con el cuerpo de Gemma a nivel de pesos, y para validar la metodología DISC descrita por el autor.
- Experimentos de alineación de embeddings post-fusión: útil para replicar la ronda de post-fusión de 8 pasos y medir su efecto sobre la coherencia de las representaciones internas.
- Generación de texto conversacional en inglés de baja exigencia: para prototipos de chatbots o demos donde el coste computacional sea prioritario y la calidad no sea crítica.
- Ajuste fino posterior (SFT/RLHF): al ser un modelo nativo de Transformers con plantilla de chat propia, se puede reentrenar con TRL para tareas específicas de instrucciones o matemáticas.
- Estudio de escalado de contexto con RoPE Yarn: la configuración 1:1 permite experimentar con extensiones de ventana y medir su impacto en tareas de contexto largo.
- Docencia y divulgación sobre modelos híbridos: ejemplo didáctico de merge de pesos entre dos familias de modelos abiertos con tokenizadores y dimensiones distintas.
- Evaluación comparativa de marcos teóricos: material para contrastar las afirmaciones del marco DISC con métricas estándar de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los ~1000 millones de parámetros ocupan aproximadamente 2 GB de pesos; con overhead de activaciones y caché KV, un despliegue realista ronda los 3-4 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o RTX 4090 funcionan sin problema. Para lotes grandes, A100 o H100 aportan margen, aunque el modelo es pequeño para esas tarjetas.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 8 GB o más.
- Opciones de despliegue: Transformers (probado por el autor con PyTorch 2.8.0+cpu), text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM si la arquitectura híbrida es compatible; llama.cpp y Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-GEI | ~1.0B | no disponible | OSL-3.0 | Hugging Face | Fusión híbrida Gemma-3 + Qwen-3, solo inglés, SFT ligero |
| Gemma-3 (1B) | ~1.0B | no disponible en la información | Términos de Gemma | Hugging Face | Modelo original de Google; base del cuerpo y tokenizador |
| Qwen-3 (0.6B) | ~0.6B | no disponible en la información | no disponible en la información | Hugging Face | Modelo original de Alibaba; base de la atención |
| Qwen3-1.7B-Thinking-Distil | ~1.7B | no disponible | no disponible | Hugging Face (mismo autor) | Alternativa del mismo portafolio, destilada de Qwen3-30B-A3B |

La comparación de rendimiento con estos modelos no es posible con los datos disponibles, ya que no se han publicado benchmarks para Qemma-GEI.

## Limitaciones y advertencias

- Riesgo de alucinación: la propia model card advierte de que el modelo puede alucinar y no debe usarse para decisiones críticas de seguridad, médicas, legales o financieras.
- Sesgos conocidos: no documentados, pero al entrenarse sobre ultrachat_200k y MathInstruct en inglés, hereda los sesgos de esos corpus y del tokenizador de Gemma-3.
- Limitación de idioma: solo inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Limitación de contexto: la longitud de contexto efectiva no está documentada; el escalado Yarn 1:1 sugiere que no se extiende más allá del máximo original, pero no se especifica la cifra.
- Licencia OSL-3.0: es una licencia de código abierto con cláusulas de copyleft; conviene revisar sus términos antes de uso comercial, ya que puede exigir la publicación de modificaciones.
- Naturaleza experimental: el modelo es resultado de merges de pesos y un SFT muy breve (256 pasos), por lo que su calidad y estabilidad están por debajo de modelos entrenados de forma convencional del mismo tamaño.
- Marco teórico no validado de forma independiente: las afirmaciones sobre Discrepancy Calculus y Gap Envelope Integral provienen del propio autor y no cuentan con revisión por pares en la información disponible.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas oficiales, lo que limita su uso en CPU o en entornos con poca VRAM sin trabajo adicional de conversión.
- Compatibilidad de despliegue: al ser una arquitectura híbrida no estándar, algunas herramientas de inferencia (vLLM, llama.cpp) pueden no soportarla sin adaptaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base Qemma-redux: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI: 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
