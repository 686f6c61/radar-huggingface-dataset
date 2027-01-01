# SLM-Records/veyra-ai__Veyra2-Mango-30M-Base

## Resumen
Veyra2-Mango-30M-Base es un modelo de lenguaje causal de tipo Llama, con 30,7 millones de parámetros, desarrollado por SLM-Records y entrenado desde cero sobre aproximadamente 30.000 millones de tokens. Su propósito es servir como modelo base sin ajuste por instrucciones para investigación, benchmarking, preentrenamiento continuado y experimentación con modelos de lenguaje de pequeño tamaño.

La arquitectura sigue el esquema LlamaForCausalLM con 16 capas, tamaño oculto de 384, 6 cabezas de atención con GQA (2 cabezas KV) y un vocabulario de 8.192 tokens. El contexto utilizado durante el entrenamiento es de 3.072 tokens.

Su relevancia radica en que ata un ciclo completo de entrenamiento (datos, mezcla, tokenizador y evaluación) en un modelo de apenas 30 millones de parámetros, lo que permite ejecutarlo en CPU y GPUs de consumo sin cuantización agresiva, y estudiarlo como caja blanca reproducible para experimentos de escalado y preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder causal) |
| Parametros totales | 30.683.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens (utilizada en entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; compatible con las cuantizaciones estándar de llama.cpp/ONNX (FP16, INT8, INT4) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |

Detalles adicionales declarados por el autor: 16 capas, hidden size 384, 6 cabezas de atención, 2 cabezas KV, head dim 64, intermediate size 1152, vocabulario 8192, activación SwiGLU/SiLU, RMSNorm, GQA, RoPE y pesos de entrada y salida atados (weight tying). Precisión de entrenamiento bfloat16 y optimizador AdamW.

## Arquitectura y entrenamiento
El modelo es un transformer decoder causal de arquitectura equivalente a Llama, sin componentes MoE ni capas recurrentes. Usa normalización RMSNorm, activación SwiGLU, atención por grupos (GQA con 6 cabezas de query y 2 de clave/valor) y codificación posicional rotatoria (RoPE). El vocabulario es reducido (8.192 tokens) y sus embeddings están atados a la cabeza de salida, algo habitual en modelos de tamaño muy pequeño.

El entrenamiento se realizó en tres fases sobre un total de aproximadamente 30.000 millones de tokens:
- Fase 1: 18.000 millones de tokens (180 shards) con mezcla dclm_baseline 50%, finephrase 20%, cosmopedia_v2 10%, finemath_4plus 10%, ultrafineweb_multistyle 5% y ultrafineweb_qa 5%.
- Fase 1.5: 4.000 millones de tokens (40 shards) que transitan linealmente de la mezcla de la fase 1 a la de la fase 2.
- Fase 2: 8.000 millones de tokens (80 shards) con mezcla finephrase 30%, dclm_baseline 30%, cosmopedia_v2 18%, finemath_4plus 10%, ultrafineweb_multistyle 5%, ultrafineweb_qa 5% y ultrachat 2%.

El entrenamiento terminó en el paso 25.432, con 1.179.648 tokens por paso y secuencia de 3.072 tokens. La model card no documenta fases de RLHF, DPO u otros ajustes por preferencias; se trata explícitamente de un modelo base sin instrucciones.

## Capacidades
- Generación de texto autoregresiva con tokenizador propio de 8.192 entradas y tokens especiales (`<|endoftext|>`, `<|im_start|>`, `<|im_end|>`, `<|pad|>`).
- Razonamiento básico y resolución de preguntas de conocimiento general y científica en inglés, medido en benchmarks como SciQ, PIQA o ARC.
- Capacidad matemática elemental, con resultados en tareas de aritmética como ArithMark-2.0 y ArithMark-3.0.
- Base para preentrenamiento continuado: al no estar ajustado por instrucciones, es el punto de partida esperado para fine-tuning supervisado y experimentos de alineación.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del Hub.
- No se declara soporte de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente en la model card.
- No incluye etiquetas think ni modo de razonamiento extendido.

## Casos de uso
- Investigación en escalado: sirve para estudiar la relación entre tokens, tamaño y pérdida en modelos de 30 millones de parámetros, replicando las mezclas de datos declaradas.
- Benchmarking de pipelines: al ser un modelo pequeño, permite validar rápidamente la integración de transformers, ONNX y servidores de inferencia compatibles con text-generation-inference.
- Preentrenamiento continuado sobre dominio específico: su licencia Apache 2.0 y su tamaño facilitan reentrenarlo con un corpus propio en una GPU de consumo.
- Experimentos de tokenización: con un vocabulario de 8.192 tokens y un tokenizador documentado, resulta útil para analizar el efecto del tamaño de vocabulario en tareas de comprensión en inglés.
- Evaluación académica reproducible: la model card publica resultados en lm-evaluation-harness y conjuntos propios, lo que permite comparar configuraciones de evaluación.
- Prototipos educativos en CPU: cabe en memoria en formato FP32 (~123 MB de pesos) y puede ejecutarse en entornos sin GPU para demostrar cómo funciona un transformer generativo.
- Generación de texto corta en aplicaciones embebidas: con 30 millones de parámetros y 3.072 tokens de contexto, puede integrarse en entornos con recursos muy limitados para tareas de continuación de texto.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Dataset | Métrica | Valor |
|---|---|---|
| SciCloze-900 | Accuracy | 42,44 |
| SciQ | Accuracy | 65,10 |
| SciQ | Normalized Accuracy | 58,30 |
| PIQA | Normalized Accuracy | 59,52 |
| ARC-Easy | Normalized Accuracy | 37,88 |
| ARC-Challenge | Normalized Accuracy | 23,29 |
| HellaSwag | Normalized Accuracy | 28,76 |
| Winogrande | Accuracy | 49,33 |
| OpenBookQA | Accuracy | 14,80 |
| OpenBookQA | Normalized Accuracy | 27,20 |
| BoolQ | Accuracy | 42,81 |
| ArithMark-2.0 | Accuracy | 27,96 |
| ArithMark-3.0 | Accuracy | 36,90 |

No se han publicado resultados comparativos con modelos similares en la información disponible. Los valores de HellaSwag (28,76) y ARC-Challenge (23,29) indican un rendimiento moderado-bajo típico de un modelo base de 30 millones de parámetros entrenado sin ajuste fino.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 123 MB en FP32, 61 MB en FP16 y ~31 MB en INT8. En la práctica, el cuello de botella es la caché KV (16 capas, 2 cabezas KV, head dim 64) más que los pesos.
- GPU recomendadas: cualquier GPU moderna; funciona correctamente en RTX 3060, RTX 4090, A100, H100 y también en CPU.
- Cabe ampliamente en cualquier GPU de consumo, incluso en tarjetas integradas y dispositivos móviles con cuantización INT8/INT4.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), ONNX Runtime y llama.cpp si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Por su tamaño, se espera una generación muy rápida, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares
No hay datos públicamente comparables en la información disponible para este modelo concreto (benchmarks de otros modelos de 30M no están en la ficha). Las alternativas habituales de la categoría de modelos de ~30M parámetros serían modelos como SmolLM2-135M o TinyStories-33M, pero no se dispone en esta ficha de sus números de referencia para construir una tabla comparativa fiable. Por tanto, se indica: comparativa no disponible.

## Limitaciones y advertencias
- Es un modelo base, no un asistente: no está ajustado por instrucciones, por lo que no responde correctamente a formatos de pregunta-respuesta ni a instrucciones directas sin fine-tuning previo.
- Riesgo alto de alucinación: al ser un modelo de 30 millones de parámetros entrenado sobre 30.000 millones de tokens, su conocimiento factual es muy limitado y tenderá a inventar contenido en preguntas abiertas.
- Idiomas: soporte declarado únicamente en inglés; el rendimiento en castellano u otros idiomas será previsiblemente degenerado.
- Ventana de contexto: 3.072 tokens, sin extrapolación documentada; entradas más largas pueden degradar la coerción.
- Calidad esperada baja en razonamiento: los propios resultados de benchmark (HellaSwag 28,76, ARC-Challenge 23,29) muestran un rendimiento cercano o por debajo del azar en tareas de sentido común.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero la model card declara que el modelo está orientado a investigación y experimentación.
- Ausencia de datos de evaluación independiente: los resultados publicados son del autor e indican "verified": false.
- No se documenta el contenido completo del corpus de entrenamiento ni la procedencia de los shards (más allá de los nombres de mezcla), por lo que los sesgos derivados de los datasets no están caracterizados.
- El tamaño del repositorio (0,4 GB) y la reciente creación (31/12/2026) indican un modelo muy nuevo y sin validación externa; descargas y likes son 0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/veyra-ai__Veyra2-Mango-30M-Base
- Repositorio referenciado en las fuentes del autor: https://huggingface.co/veyra-ai/Veyra2-Mango-30M-Base
- Dataset SciCloze-900: https://huggingface.co/datasets/veyra-ai/SciCloze-900
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
