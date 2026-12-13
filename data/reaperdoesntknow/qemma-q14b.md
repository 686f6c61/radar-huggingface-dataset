# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo experimental de generación de texto publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) en Hugging Face. Se presenta como un modelo híbrido "HuggingFace-native" que fusiona a nivel de pesos dos arquitecturas distintas: el cuerpo y las capas MLP de Gemma-3 (1B) y el mecanismo de atención de Qwen3-14B, proyectados y alineados a la dimensión oculta de Gemma. Posteriormente el resultado se ajusta con SFT para razonamiento paso a paso.

El modelo es relevante como ejercicio de investigación en fusión cross-arquitectura, no como modelo de producción. La model card lo vincula a una formulación matemática propia del autor ("Gap Envelope Integral", dentro de un marco llamado "Discrepancy Calculus") que pretende medir las discontinuidades introducidas al proyectar geometrías de pesos distintas en un espacio compartido. A pesar del nombre "Q14B", el recuento real de parámetros en los ficheros safetensors es de aproximadamente 1.009 millones, coherente con una base Gemma-3 de 1B.

El contexto declarado es muy grande (max_position_embeddings de 524288 con RoPE scaling de tipo YaRN), aunque no hay evidencia publicada de que el modelo mantenga calidad a esas longitudes. La licencia es OSL-3.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida por fusión de pesos: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen (head_dim 128, 40 cabezas de atención, 8 cabezas KV) |
| Parametros totales | 1.009.478.016 (~1,01 mil millones, según safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | max_position_embeddings = 524288 (con RoPE scaling YaRN); calidad efectiva no verificada |
| Tipos de cuantizacion | no disponible (no se publican versiones GGUF/AWQ/GPTQ en la información) |
| Idiomas soportados | en (inglés) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido construido por fusión a nivel de pesos, sin adaptadores. El cuerpo y las capas MLP provienen de Gemma-3 (1B), con 26 capas, dimensión oculta 1152 y MLP de 6912. La atención se toma de Qwen3-14B y se reagrupa a las 4×256 cabezas de Gemma, con head_dim de 128, 40 cabezas de atención y 8 cabezas KV. El tokenizador y la plantilla de chat son los de Gemma-3. La fusión se complementa con una ronda de alineamiento de embeddings posterior a la fusión y con RoPE scaling de tipo YaRN.

El entrenamiento consiste en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, una pequeña ronda de post-fusión de 8 pasos para realinear embeddings y unos 256 pasos de SFT sobre TIGER-Lab/MathInstruct y ultrachat_200k. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0 y Datasets 4.4.1. No se documentan volúmenes de tokens, composición detallada del dataset ni etapas de RLHF/DPO. La innovación declarada es la propia metodología de fusión (GEI/DISC), no una técnica de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional e instrucciones, según el ajuste SFT realizado.
- Razonamiento paso a paso, con plantilla de chat que emplea etiquetas think para el bloque de razonamiento.
- Resolución de problemas matemáticos básicos, por el uso de MathInstruct en el SFT.
- Ayuda con código y análisis, según la sección de uso previsto de la model card.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible (no se documenta más allá del razonamiento paso a paso).
- Capacidades multilingües: limitadas al inglés declarado.
- Capacidades especiales: contexto declarado muy largo mediante YaRN; no se documentan visión ni audio.

## Casos de uso

- Investigación en fusión de arquitecturas: el modelo sirve como banco de pruebas para estudiar cómo se comportan representaciones de dos arquitecturas distintas al proyectarse en un espacio común, evaluando la metodología GEI/DISC del autor.
- Experimentos académicos de merging de pesos: útil para comparar técnicas de fusión cross-arquitectura frente a merge convencional de modelos de la misma familia.
- Generación de texto conversacional en inglés para prototipos: puede emplearse en demos de chatbot de un solo idioma, aceptando que la calidad no está validada por benchmarks.
- Ajuste fino posterior (SFT/RLHF): la model card lo señala explícitamente como base para seguir entrenando en tareas de instrucciones o razonamiento.
- Pruebas de razonamiento matemático elemental: el SFT con MathInstruct permite experimentar con problemas de dificultad baja en entornos de investigación.
- Evaluación de plantillas de chat y etiquetas think: útil para estudiar cómo responde un modelo híbrido a la plantilla de Gemma-3 con bloques de razonamiento explícitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2 GB para los pesos (~1,01 mil millones de parámetros), más overhead de activaciones y caché KV.
- La caché KV a contexto completo de 524288 tokens sería prohibitiva en cualquier GPU consumer; en la práctica el contexto utilizable está limitado por memoria.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 en contextos moderados; A100/H100 solo serían necesarias para contextos muy largos o lotes grandes.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con holgura para bfloat16 y contextos normales.
- Opciones de despliegue: transformers (soporte nativo según la model card), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles. No se publican pesos GGUF, por lo que llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q14B | ~1,01 B | 524288 declarado (YaRN) | OSL-3.0 | Hugging Face, transformers | Fusión híbrida Gemma-3 + Qwen3, sin benchmarks |
| google/gemma-3-1b-it | ~1 B | 32k (modelo base de referencia) | Gemma Terms | Hugging Face, amplio ecosistema | Modelo base instructivo, ampliamente evaluado |
| Qwen/Qwen3-14B | ~14 B | 32k nativo, extensible | Apache 2.0 | Hugging Face, vLLM, GGUF | Modelo denso de referencia con benchmarks publicados |
| Modelos pequeños tipo Llama 3.2 1B / Qwen3-1.7B | 1-1,7 B | 128k / 32k | Llama / Apache 2.0 | Hugging Face, GGUF, Ollama | Alternativas consolidadas para despliegue en consumer |

La comparación directa es difícil porque Qemma-Q14B no publica evaluaciones y su naturaleza experimental lo aleja de los modelos de referencia de su tamaño.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente por el autor; no apto para decisiones críticas de seguridad, médicas, legales o financieras.
- El nombre "Q14B" puede inducir a error: el modelo real tiene ~1,01 mil millones de parámetros, no 14 mil millones.
- Solo se declara inglés; el rendimiento en otros idiomas no está documentado.
- El contexto declarado de 524288 tokens no está respaldado por evaluaciones de calidad a larga distancia; el uso práctico estará limitado por memoria y por degradación esperable.
- La fusión cross-arquitectura es una técnica experimental sin validación independiente; los resultados pueden ser inestables o incoherentes en tareas exigentes.
- Licencia OSL-3.0: conviene revisar sus condiciones antes de uso comercial, ya que impone obligaciones de apertura sobre obras derivadas.
- Depende de las licencias de los modelos base (Gemma Terms y licencia de Qwen3-14B), que pueden añadir restricciones adicionales.
- No se publican pesos cuantizados ni resultados de benchmarks, lo que dificulta evaluar su idoneidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
