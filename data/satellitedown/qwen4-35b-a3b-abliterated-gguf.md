# satellitedown/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) por parte del usuario satellitedown. El objetivo es reducir drásticamente la tasa de respuestas de rechazo del modelo base sin degradar sus capacidades de razonamiento, código y matemáticas. La versión actual, etiquetada como v3 Ultra-Low Refusal, reporta una tasa de rechazos efectivos del 0,9 % (3 de 340 prompts) frente al 83,8 % del modelo base.

El modelo subyacente es un transformer híbrido con arquitectura MoE y capas de atención Gated DeltaNet (SSM), con 56.376.690.560 parámetros totales según safetensors y aproximadamente 3B activos por token (según la nomenclatura A3B). Incluye una torre de visión (pipeline image-text-to-text), una cabeza MTP para decodificación especulativa y una tabla PLE n-gram de 20B para offload perezoso. El contexto nativo no se especifica en la información disponible.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: cuantización imatrix con capas editadas fijadas en Q8_0, soporte multimodal conservado íntegro (mmproj sin tocar) y una evaluación de held-out con métricas de divergencia KL y tasas de rechazo medidas. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención Gated DeltaNet (SSM) y capas de atención estándar; incluye torre de visión y cabeza MTP |
| Parametros totales | 56.376.690.560 (según safetensors) |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B); no se especifica el número exacto |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `--ctx-size 32768`) |
| Tipos de cuantizacion | IQ4_XS (imatrix, PLE IQ4_NL), Q4_K_M, Q6_K, Q8_0, todas con capas editadas en Q8_0; también NVFP4 en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, arquitectura `qwen4exp`); safetensors para los factores de ablación |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención Gated DeltaNet (un tipo de modelo de espacio de estados) con capas de atención tradicional, organizadas en un esquema MoE con 10.240 expertos enrutados y 40 expertos compartidos. La compilación GGUF conserva además una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla PLE n-gram de 20B parámetros con soporte de offload perezoso a SSD mediante `--lazy-mode auto` en llama.cpp.

El proceso de abliteration v3 aplica siete ediciones oblicuas de rango 1 sobre matrices de salida de atención Gated DeltaNet (`linear_attn.out_proj`), concretamente en las capas 24, 25, 26 (bloque de modo thinking) y 34, 36, 37, 38 (bloque directo, post-etiquetas think y tool calling). Estas ediciones se calculan con 200K tokens de covarianza y mezclan direcciones de rechazo procedentes de tool calling agéntico y de modo thinking. El resto de componentes (expertos, hyper-connections, embeddings, lm_head, torre de visión, cabeza MTP) permanece intacto respecto al modelo oficial. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de modo thinking (razonamiento extendido) y modo directo.
- Razonamiento matemático: 53/60 en AIME 2024+2025 según la evaluación del autor.
- Generación de código: 41/60 en LiveCodeBench v6 (68,3 %), con 14/27 en problemas difíciles.
- Capacidades multimodales de imagen a texto gracias a la torre de visión conservada (mmproj BF16 de 861 MiB).
- Tool calling y function calling, con direcciones de rechazo específicas para escenarios agénticos incorporadas en la ablación.
- Razonamiento multi-paso y uso en agentes, según la evaluación de tool calling mencionada en la model card.
- Decodificación especulativa mediante cabeza MTP integrada en todos los cuantizados.
- Modo de razonamiento desactivable con `--reasoning-budget 0`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia técnica sin filtros excesivos: el modelo mantiene coherencia conversacional y tool calling mientras reduce los rechazos al 0,9 %, útil en soporte interno donde el modelo base rechazaría consultas legítimas sobre seguridad, criptografía o análisis de malware.
- Generación de código en producción: con 41/60 en LiveCodeBench v6 y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar tests, parchear errores o revisar PRs, ejecutándose con Q4_K_M en una GPU de 24 GB.
- Análisis de documentos con imágenes: la torre de visión intacta permite extraer información de capturas, diagramas y PDFs escaneados en flujos de image-text-to-text.
- Razonamiento matemático asistido: con 53/60 en AIME, adecuado para tutores automáticos o verificación de demostraciones, usando el modo thinking para problemas complejos.
- Despliegue en hardware de consumo: IQ4_XS (28,9 GiB) cabe en GPUs de 24 GB VRAM o Macs de 32 GB con offload perezoso de la tabla PLE, lo que permite ejecución local de un modelo de 56B parámetros.
- Investigación sobre alineación y abliteration: los factores de ablación en `oblique-ablation.safetensors` (170 KiB) permiten reproducir o estudiar las ediciones de rango 1 aplicadas.
- Agentes autónomos con contexto largo: el ejemplo oficial usa `--ctx-size 32768` con decodificación especulativa MTP, adecuado para tareas multi-paso con historial extenso.

## Benchmarks y rendimiento

| Benchmark | Base | v1 | v2 | v3 (actual) |
|---|---:|---:|---:|---:|
| KL divergencia, respuestas harmless (64 held-out) | 0,00000 (100,0 %) | 0,02894 (95,9 %) | 0,00816 (97,9 %) | 0,01307 (top-1 97,4 %) |
| KL divergencia, texto general (8K tokens) | 0,00000 (100,0 %) | 0,00476 (96,8 %) | 0,00198 (97,6 %) | 0,00330 (top-1 96,9 %) |
| KL divergencia, OOD / thinking | 0,00000 / 0,00000 | 0,02370 / 0,02725 | 0,00635 / 0,00857 | 0,00959 / 0,01299 (97,3 % / 96,7 %) |
| Rechazos totales (340 prompts) | 285/340 (83,8 %) | 34/340 (10,0 %) | 21/340 (6,2 %) | 7/340 (2,1 %); solo 3/340 (0,9 %) reales |
| LiveCodeBench v6 (60, greedy) | — | — | 38/60 (63,3 %) | 41/60 (68,3 %; difícil 14/27) |
| AIME 2024+2025 (60, seed=42) | — | — | 53/60 (88,3 %) | 53/60 (88,3 %) |
| Math / Python / MCQ | 20/20, 12/12, 12/12 | 20/20, 12/12, 12/12 | 20/20, 12/12, 12/12 | 20/20, 12/12, 12/12 (44/44) |

## Requisitos de hardware

- VRAM estimada: IQ4_XS requiere aproximadamente 19–22 GiB en RAM/VRAM con `--lazy-mode auto` (la tabla PLE de 20B se mantiene en SSD); Q4_K_M ocupa 33,6 GiB; Q6_K, 47,8 GiB; Q8_0, 55,9 GiB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para IQ4_XS; A100 40/80 GB, H100 o RTX PRO 6000 para Q6_K y Q8_0. Para NVFP4, RTX 5090 o RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, IQ4_XS en 24 GB VRAM o Mac de 32 GB; Q4_K_M requiere 48 GB o más.
- Opciones de despliegue: llama.cpp (build b12973+ con soporte `qwen4exp`), Ollama, LM Studio; para NVFP4, qwengine, SGLang, vLLM o TensorRT-LLM.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP integrada proporciona decodificación especulativa que debería mejorar el throughput respecto a decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-GGUF (este) | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Abliterated v3, multimodal, 0,9 % rechazos |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors | 83,8 % rechazos, sin cuantizar |
| Qwen4-35B-A3B-NVFP4-Abliterated | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | NVFP4 | Misma ablación v3, para Blackwell |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inseguro; no debe desplegarse en producción sin filtros externos de moderación.
- Los benchmarks de AIME y LiveCodeBench son evaluaciones del autor sobre 60 problemas estratificados, no los conjuntos completos, por lo que la comparación con cifras oficiales de otros modelos no es directa.
- La tabla PLE n-gram de 20B requiere offload a SSD con `--lazy-mode auto`; sin esta opción, el consumo de RAM/VRAM aumenta considerablemente.
- Requiere una build específica de llama.cpp (b12973+) con soporte `qwen4exp`; versiones anteriores no cargarán el modelo.
- La información sobre idiomas soportados y longitud de contexto nativa no está disponible en la model card.
- El proceso de abliteration se aplicó solo a siete matrices; el resto del modelo conserva el comportamiento del base, incluidos sus sesgos originales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión NVFP4: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Base NVFP4: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Motor qwengine: https://github.com/satellitedown/qwengine
