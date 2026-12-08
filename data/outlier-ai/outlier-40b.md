# Outlier-Ai/Outlier-40B

## Resumen

Outlier-40B es un checkpoint de investigación publicado por Outlier-Ai sobre la base de Qwen2.5-14B-Instruct, mediante un adaptador (relación `adapter` con el modelo base). A pesar del nombre comercial "40B", el recuento real de parámetros en safetensors es de 14.770.033.664 (aproximadamente 14,8 mil millones), por lo que la denominación no refleja el tamaño efectivo del modelo. El autor lo etiqueta como un modelo de mezcla de expertos (MoE) con cuantización ternaria y orientación a inferencia local en Apple Silicon, aunque no se detallan en la información disponible la configuración de expertos ni el número de parámetros activos.

El modelo se presenta explícitamente como un artefacto de investigación superado ("superseded"): la propia model card indica que precede a la línea Outlier v1.8, que no se distribuye en la aplicación Outlier y que se conserva únicamente por reproducibilidad e interés histórico. Las cifras publicadas provienen de experimentos internos y no de las pruebas de release del autor.

Su relevancia actual es, por tanto, limitada: sirve como referencia de una línea de trabajo sobre cuantización ternaria y despliegue en el borde, pero no como opción de producción. Para nuevos desarrollos, el propio autor redirige a sus tiers vigentes (Nano 4B, Core 27B, Vision 35B-A3B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) con adaptador sobre Qwen2.5-14B-Instruct; etiquetado como mixture-of-experts (MoE) por el autor |
| Parametros totales | 14.770.033.664 (≈14,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria (ternary) según etiquetas del autor; variantes MLX-4bit en la familia, no confirmadas para este checkpoint |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un adaptador sobre Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2, con etiquetas que lo describen como MoE, ternario, cuantizado, disperso ("sparse") y con "overlay". No se especifican en la documentación proporcionada el número de expertos, el enrutador, la proporción de parámetros activos ni el esquema exacto de cuantización ternaria aplicado.

Tampoco se detallan el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO más allá de las heredadas del modelo base Qwen2.5-14B-Instruct. El autor advierte que el checkpoint puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final, y que cualquier afirmación técnica de revisiones anteriores de la model card debe considerarse provisional.

## Capacidades

- Generación de texto conversacional en 15 idiomas declarados (incluido el español).
- Razonamiento multi-paso: los ejemplos de la model card incluyen problemas de matemáticas tipo "widgets", lógica de cuadrícula y problemas de trenes.
- Resolución de problemas aritméticos y de lógica deductiva sencilla.
- Hereda las capacidades del modelo base Qwen2.5-14B-Instruct (comprensión lectora, resumen, extracción de información), aunque el autor no las verifica para este checkpoint.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este adaptador.
- Capacidades de agente y razonamiento multi-paso autónomo: no confirmadas.
- Capacidades multimodales (visión, audio): no disponibles en este checkpoint.
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Reproducción de experimentos: usar el checkpoint para replicar los resultados internos del autor sobre cuantización ternaria y adaptadores sobre Qwen2.5-14B-Instruct, dado que el repositorio se conserva por reproducibilidad.
- Investigación sobre eficiencia energética: estudiar el comportamiento de un modelo etiquetado como "energy-efficient" y "on-device" en entornos Apple Silicon, comparándolo con el modelo base sin adaptador.
- Evaluación de técnicas de cuantización: analizar el impacto de la cuantización ternaria en la calidad de respuesta frente a safetensors en precisión completa, usando MMLU 5-shot como referencia declarada (77,8).
- Prototipado de asistentes conversacionales multilingües: aprovechar los 15 idiomas declarados para pruebas de conversación en español, francés, alemán, etc., siempre en entorno de laboratorio.
- Docencia y formación: ilustrar en cursos de IA las diferencias entre el nombre comercial de un modelo y su recuento real de parámetros, así como las relaciones adaptador-modelo base.
- Pruebas de razonamiento guiado: emplear los ejemplos de la model card (matemáticas, lógica, problemas de movimiento) como conjunto de validación cualitativa de la capacidad de razonamiento paso a paso.
- No se recomienda su uso en producción, atención al cliente real, generación de código en CI/CD ni pipelines críticos, según la propia advertencia del autor.

## Benchmarks y rendimiento

| Benchmark | Métrica | Outlier-40B | Verificado |
|---|---|---|---|
| MMLU | Accuracy 5-shot | 77,8 | No (declarado por el autor) |

El autor indica que las cifras proceden de experimentos internos y no de las pruebas de release. No se han publicado en la información disponible resultados de HumanEval, GSM8K, MATH ni otras evaluaciones, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ≈14,8 B parámetros): en torno a 30 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 40-48 GB para comodidad.
- GPU recomendadas para precisión completa: A100 40/80 GB, H100 80 GB, L40S 48 GB.
- En cuantización de 8 bits: aproximadamente 15-16 GB de pesos, viable en RTX 4090 (24 GB) y A6000 (48 GB).
- En cuantización de 4 bits: aproximadamente 8-9 GB de pesos, viable en RTX 3090/4090, RTX 4080 y GPUs consumer de 12 GB o más.
- El autor orienta la familia a Apple Silicon (etiquetas "apple-silicon", "mac"), con variantes MLX-4bit en los modelos sucesores; no se confirma una variante MLX específica para este checkpoint.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta "text-generation-inference"), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-40B | 14,8 B (adaptador sobre Qwen2.5-14B-Instruct) | no disponible | 77,8 (5-shot, no verificado) | Apache 2.0 | Checkpoint de investigación superado |
| Qwen2.5-14B-Instruct | 14,8 B | 32.768 tokens (según especificaciones públicas de Qwen2.5) | no disponible en esta ficha | Apache 2.0 | Modelo base, disponible |
| Outlier Core 27B | no disponible | no disponible | no disponible | no disponible | Tier vigente del autor (v1.8+) |
| Outlier Nano 4B | ≈4 B | no disponible | no disponible | no disponible | Tier de entrada vigente del autor |

La comparación con Qwen2.5-14B-Instruct es la más directa, al ser su modelo base; el autor no publica una comparación lado a lado de MMLU entre ambos en la información disponible. Frente a los tiers vigentes del propio autor, este checkpoint queda explícitamente desaconsejado.

## Limitaciones y advertencias

- Checkpoint superado: el autor lo declara obsoleto y no recomendado para descarga ni producción; redirige a sus tiers actuales.
- No se distribuye en la aplicación Outlier y puede contener adaptadores u overlays experimentales que no llegaron al producto.
- Los benchmarks son internos y no verificados; no deben usarse como garantía de calidad.
- El nombre "40B" no coincide con el recuento real de parámetros (≈14,8 B), lo que puede inducir a error en la planificación de hardware.
- No se detallan la configuración MoE ni los parámetros activos, lo que impide estimar con precisión el coste de inferencia.
- Riesgo de alucinación inherente a los modelos generativos de esta escala; no se documentan evaluaciones específicas de fidelidad.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Qwen2.5-14B-Instruct.
- Idiomas: aunque se declaran 15, no se aportan evaluaciones por idioma; el rendimiento en español no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin validación de release, su uso en producción queda bajo responsabilidad del integrador.
- No se confirma soporte de tool calling ni de modo agente, lo que limita su uso en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-40B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Tier de entrada vigente (Nano 4B): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier por defecto vigente (Core 27B): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal vigente (Vision 35B-A3B): https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Modelo de razonamiento popular (DeepSeek-R1-Distill-Qwen-7B): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Modelo de código popular (Qwen3-Coder-30B-A3B): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
- Nota: los resultados de búsqueda web sobre "outlier.ai" y "app.outlier.ai" corresponden a una red de expertos para entrenamiento de IA y no guardan relación con el autor de este modelo.
