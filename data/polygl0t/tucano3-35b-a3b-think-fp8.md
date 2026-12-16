# Polygl0t/Tucano3-35B-A3B-Think-FP8

## Resumen
Tucano3-35B-A3B-Think-FP8 es la versión cuantizada a FP8 (E4M3) del checkpoint de razonamiento Tucano3-35B-A3B-Think, desarrollado por Polyglot (Universidad de Bonn). Se trata de un modelo MoE decoder-only híbrido (atención lineal en 30 capas y atención completa en 10) con 33.856.156.288 parámetros totales y aproximadamente 2,65B activos por token, optimizado para portugués como idioma principal y con soporte de inglés y código. La cuantización reduce el almacenamiento a unos 34,1 GB, aproximadamente la mitad que el checkpoint BF16, y está pensada para GPUs con soporte nativo de FP8.

El modelo se construye a partir de Tucano3-35B-A3B-Base mediante SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento y posterior optimización de preferencias con APO sobre unas 339.000 parejas. Genera por defecto una traza de razonamiento en portugués entre etiquetas think antes de la respuesta final, sin interruptor para desactivarla. Su contexto alcanza 131.072 tokens y emplea un tokenizador diseñado específicamente para portugués, con 51.440 tokens de vocabulario.

La relevancia de esta versión FP8 reside en que permite desplegar un modelo de razonamiento de 33,9B parámetros con coste de inferencia de un modelo MoE de ~2,65B activos en infraestructura con FP8 nativo (H100, H200, B200, L40S, etc.), manteniendo arquitectura, tokenizador y datos de entrenamiento sin cambios respecto al BF16 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida Transformer con mixture-of-experts (`Qwen3_5MoeForCausalLM`); atención lineal en 30 capas y atención completa en 10 (cada cuarta) |
| Parámetros totales | 33.856.156.288 (metadatos Hub); 33.854.190.208 según model card |
| Parámetros activos | ~2,65B por token |
| Longitud de contexto | 131.072 tokens (RoPE lineal con factor 8, `rope_theta` = 10.000.000, factor rotatorio parcial 0,25) |
| Tipos de cuantización | FP8 (E4M3) con escalas de peso por bloques 128×128 y escalas de activación dinámicas; `lm_head`, `linear_attn.in_proj_a`/`in_proj_b` y `mlp.shared_expert_gate` en BF16. Existe versión GGUF (BF16, Q8_0, Q4_K_M) en repositorio separado |
| Idiomas soportados | Portugués (principal), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento
El modelo es un Transformer decoder-only híbrido con 40 capas y tamaño oculto de 2.048. La atención combina 30 capas de atención lineal con 10 capas de atención completa (una de cada cuatro), con 16 cabezas de consulta, 2 cabezas KV (GQA) y dimensión de cabeza 256. El bloque MoE emplea 256 expertos enrutados por capa con enrutamiento top-8 por token, tamaño de experto 512, más un experto compartido de tamaño 512. El vocabulario es de 51.440 tokens con embeddings de entrada y salida no atados, y el tokenizador Tucano está optimizado para portugués.

El entrenamiento parte de Tucano3-35B-A3B-Base y aplica SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento (dataset `Polygl0t/gigaverbo-v3-sft`), seguido de optimización de preferencias con APO sobre unas 339.000 parejas (`Polygl0t/gigaverbo-v3-preferences`). La cuantización FP8 se realizó cargando el checkpoint BF16 con la receta fine-grained de Transformers (`FineGrainedFP8Config`, `transformers==5.24.1`), manteniendo en BF16 `lm_head`, las proyecciones `linear_attn.in_proj_a`/`in_proj_b` y `mlp.shared_expert_gate`. Se publican registros de entrenamiento y validación por paso en el repositorio original.

## Capacidades
- Generación de texto en portugués e inglés, con foco en portugués como idioma principal.
- Razonamiento multi-paso con traza de pensamiento en portugués entre etiquetas think, activada por defecto y sin interruptor para desactivarla.
- Seguimiento de instrucciones y conversación multi-turno con plantilla ChatML (`<|im_start|>role` ... `<|im_end|>`).
- Generación de código (el modelo declara soporte de código en la lista de idiomas).
- Contexto extendido de hasta 131.072 tokens, adecuado para documentos largos y conversaciones extensas.
- Tokenizador optimizado para portugués, con mayor eficiencia de tokenización que tokenizadores genéricos.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso
- Atención al cliente en portugués: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historial extenso y documentos de soporte en la misma ventana; la traza de razonamiento en portugués facilita auditar decisiones en ese idioma.
- Asistente de razonamiento en portugués para análisis y resolución de problemas: el modo think por defecto produce cadenas de razonamiento explícitas en portugués, útil en dominios donde se requiere justificación paso a paso antes de la respuesta.
- Generación y revisión de código en proyectos con documentación en portugués: el soporte de código y de inglés permite integrarlo en pipelines de desarrollo con comentarios y especificaciones en portugués.
- Procesamiento de documentos largos en portugués: con 131.072 tokens de contexto puede resumir, extraer información o responder preguntas sobre contratos, informes o normativa extensa sin trocear agresivamente.
- Despliegue en infraestructura con FP8 nativo: al ocupar ~34,1 GB en FP8 y activar solo ~2,65B parámetros por token, es adecuado para servir en GPUs H100/H200/L40S con vLLM (>=0.28.0) reduciendo el coste frente a un modelo denso de 33,9B.
- Evaluación e investigación en PLN para portugués: el tokenizador específico y los registros de entrenamiento publicados permiten reproducir y comparar experimentos sobre benchmarks en portugués.
- Chat conversacional con plantilla ChatML: la plantilla estándar facilita la integración en frameworks que ya soportan ese formato de turnos.

## Benchmarks y rendimiento
La model card indica que el modelo se compara con 6 modelos open-weight de otros laboratorios (con razonamiento activado), todos evaluados en BF16 sobre nueve benchmarks en portugués con la misma configuración de harness, con puntuaciones en porcentaje y una media aritmética de los nueve resultados. Sin embargo, los valores concretos de esa tabla no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP8: aproximadamente 34,1 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 40-48 GB de VRAM para contexto moderado y más para contextos cercanos a 131.072 tokens.
- GPU recomendadas: GPUs con soporte nativo de FP8, como H100, H200, B200 y L40S; el repositorio indica compatibilidad con `vllm>=0.28.0` en GPUs con FP8 nativo.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en FP8; para esos entornos la model card remite a la versión GGUF (Q4_K_M, Q8_0) en `Tucano3-35B-A3B-Think-GGUF` para llama.cpp.
- Opciones de despliegue: vLLM (>=0.28.0) para FP8; llama.cpp y aplicaciones compatibles para GGUF; Transformers para carga y cuantización.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano3-35B-A3B-Think-FP8 | 33,9B | ~2,65B | 131.072 | Apache 2.0 | HF (FP8, BF16 y GGUF) |
| Tucano3-35B-A3B-Think (BF16) | 33,9B | ~2,65B | 131.072 | Apache 2.0 | HF |
| Tucano3-35B-A3B-Base | no disponible | no disponible | no disponible | no disponible | HF |
| Alternativas de otros laboratorios | no disponible | no disponible | no disponible | no disponible | la model card menciona 6 modelos open-weight comparados, sin identificar ni detallar |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de otros laboratorios (la model card solo indica que se comparó con 6 modelos open-weight sin nombrarlos en el extracto disponible).

## Limitaciones y advertencias
- El razonamiento está activado por defecto y no hay interruptor para desactivarlo; la traza think siempre se genera antes de la respuesta, lo que incrementa el coste de tokens de salida.
- La traza de razonamiento se escribe en portugués, lo que puede ser subóptimo en tareas íntegramente en inglés.
- El modelo está orientado a portugués; su rendimiento en otros idiomas distintos del inglés y el portugués no está documentado.
- Los resultados de evaluación publicados corresponden al checkpoint BF16 original, no al FP8; la cuantización puede introducir degradación no cuantificada en la información disponible.
- Riesgo de alucinación: no se documentan tasas de alucinación ni mecanismos de mitigación en la información proporcionada.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.
- Requiere GPUs con soporte nativo de FP8 para el despliegue con vLLM; en hardware sin FP8 nativo debe usarse la versión GGUF o BF16.
- El repositorio FP8 tiene pocas descargas y likes (21 descargas, 0 likes en el momento de la consulta), lo que sugiere poca validación comunitaria todavía.

## Enlaces
- Repositorio FP8: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think-FP8
- Modelo base BF16: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think
- Modelo base original: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base
- Versión GGUF: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think-GGUF
- Registros de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Paper referenciado (arXiv:2603.03543): https://arxiv.org/abs/2603.03543
