# prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen
Huihui-Qwen4-35B-A3B-abliterated-GGUF es una conversión a GGUF cuantizado del modelo Huihui-Qwen4-35B-A3B-abliterated, a su vez una derivación "abliterada" (sin filtros de rechazo) de Qwen/Qwen4-35B-A3B de Alibaba, publicada por el usuario prithivMLmods. Es un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture-of-Experts: 35.000 millones de parámetros en el núcleo con 3.000 millones activos por token, más 20.000 millones en embeddings n-gram, una capa MTP (Multi-Token Prediction) de 2.000 millones y una ventana de contexto nativa de 1 millón de tokens. Los metadatos del Hub indican un total de 56.376.690.560 parámetros en los pesos completos.

El problema que resuelve es ofrecer inferencia local eficiente de un modelo MoE multimodal de gran tamaño sobre hardware de consumo y aceleradores NVIDIA, mediante cuantizaciones calibradas con importance-matrix (imatrix) y una variante NVFP4 específica para Blackwell. La relevancia actual radica en que combina contexto de 1M, decodificación especulativa integrada vía cabezal MTP y pesos abiertos Apache 2.0, además de eliminar la dirección de rechazo del modelo original (capas 3 a 31 en índice 0).

El repositorio pesa 831,8 GB e incluye múltiples archivos GGUF desde BF16 (113 GB) hasta cuantizaciones de 3 y 4 bits (26-32 GB) y NVFP4 (46 GB). Sólo declara idioma inglés y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal híbrida qwen4exp (con Qwen Sparse Attention, Gated DeltaNet/SSM y capa MTP); pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 según metadatos del Hub (model card: 35B núcleo + 20B embeddings n-gram + 2B capa MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 de tokens (ventana nativa) |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, NVFP4; overrides por tensor (Q8_0, BF16, Q4_K, IQ4_NL, F16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) y Safetensors BF16 de 33 shards en el modelo base abliterado |

## Arquitectura y entrenamiento
La arquitectura subyacente es un Mixture-of-Experts multimodal con enrutado de expertos, atención dispersa Qwen (QSA) y componentes híbridos tipo Gated DeltaNet (parámetros `ssm_beta_alpha`), además de embeddings n-gram por capa (`per_layer_token_embd`) y un cabezal de Multi-Token Prediction en `blk.40` que habilita decodificación especulativa auto-contenida. Un codificador de visión aporta la capacidad de entender imágenes dentro del pipeline image-text-to-text.

El modelo original (Qwen/Qwen4-35B-A3B) fue entrenado por Alibaba; la variante abliterada de huihui-ai aplica ortogonalización de direcciones de rechazo en las capas 3 a 31 sin usar TransformerLens. Esta conversión GGUF aplica calibración con matriz de importancia y overrides por tipo de tensor para preservar la estabilidad numérica: los pesos de enrutado Hyper-Connection (`output_hc_*`, `hc_*`), expertos compartidos siempre activos (`ffn_*_shexp`) y proyecciones de embedding por capa (`ple_key`, `ple_value`) se mantienen en Q8_0; las puertas de estado `ssm_beta_alpha` en BF16; los embeddings de token en Q4_K; y el cabezal MTP en Q4_K. La model card no detalla volumen de tokens de entrenamiento ni si hubo RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto conversacional multilingüe limitada al inglés declarado.
- Comprensión de imágenes (pipeline image-text-to-text con codificador de visión).
- Razonamiento con niveles controlables de `reasoning_effort` (de `xhigh` a `low`/`off`).
- Decodificación especulativa integrada mediante cabezal Multi-Token Prediction.
- Generación en streaming vía Transformers (`trust_remote_code=True`) y llama.cpp.
- Capacidad MoE con 3B parámetros activos por token para latencia reducida.
- Modo sin censura (refusal-reduced) por abliteración de capas 3-31.
- Compatible con text-generation-inference, vLLM, SGLang y Docker Model Runner según la model card.

## Casos de uso
- Análisis de documentos extensos con imágenes: con contexto de 1M tokens el modelo puede procesar informes técnicos, libros o expedientes completos junto a figuras y diagramas, manteniendo coherencia entre el texto y las imágenes sin trocear el documento.
- Investigación sobre alineación y seguridad: la variante abliterada sirve para estudiar direcciones de rechazo en el espacio de activaciones y comparar el comportamiento con el modelo base original.
- Asistente multimodal local en estación de trabajo: con cuantización IQ4_XS (31,3 GB) o IQ3_M (28,1 GB) funciona en equipos con GPU de 32-48 GB realizando transcripción de capturas, resumen de diagramas y respuestas conversacionales.
- Generación de contenido en inglés con control de profundidad de razonamiento: ajustando `reasoning_effort` entre `low` y `xhigh` se obtiene balance entre coste de tokens y calidad para tareas de redacción o análisis.
- Despliegue en servidores Blackwell con NVFP4: la variante de 46 GB aprovecha los formatos FP4 en B200/B300/RTX Pro 6000 para reducir consumo de memoria en producción.
- Pipeline de visión por computadora acompañado de texto: el pipeline image-text-to-text permite describir escenas, responder preguntas sobre imágenes o etiquetar contenido visual en entornos controlados de investigación.
- Inferencia económica por activación dispersa: al activar sólo 3B parámetros, el modelo sirve para servidores multi-instancia en vLLM o SGLang donde el coste por petición y el throughput importan.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada según formato: BF16 (113 GB) requiere ~120 GB; NVFP4 (46 GB) ~50 GB; IQ4_NL/IQ4_XS (31-32 GB) ~34 GB; IQ3_M/S/XS/XXS (26-28 GB) ~28-30 GB, con headroom adicional para contexto y KV cache si se usa la ventana completa de 1M tokens.
- GPU recomendadas: NVFP4 está pensado para NVIDIA Blackwell (B200, B300, RTX Pro 6000, serie RTX 50). Para IQ4_XS/IQ4_NL encajan GPUs de 48-80 GB (A100 80 GB, H100). Para IQ3, GPUs de 32-48 GB (A6000, RTX 6000 Ada).
- GPU de consumo: en equipos de 24 GB (RTX 4090/3090) sólo funcionaría con descarga parcial a RAM/CPU, dado el tamaño mínimo de 26,3 GB; no obstante, el reparto expertos/activos puede hacer viable inferencia con llama.cpp usando offload parcial, aunque no hay datos medidos publicados.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), vLLM, SGLang, Hugging Face Transformers y Docker Model Runner. El cabezal MTP habilita decodificación especulativa en llama.cpp sin draft model externo.
- Latencia y throughput estimados: no disponibles; la model card menciona la decodificación especulativa MTP como mejora de velocidad, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parm. totales/activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF (esta ficha) | 56,4B / 3B activos | 1M | Sí | Apache 2.0 | GGUF y Safetensors (repo de 831,8 GB) |
| Qwen/Qwen4-35B-A3B | ~57B / 3B activos (según derivación) | 1M | Sí | Apache 2.0 | Safetensors en Hub |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | ~57B / 3B activos | 1M | Sí | Apache 2.0 | Safetensors BF16, 33 shards |

Nota: la variante GGUF mantiene arquitectura, contexto y licencia del base, y añade cuantizaciones (IQ, NVFP4, imatrix) y overrides por tensor para estabilidad numérica. Benchmarks comparativos no disponibles.

## Limitaciones y advertencias
- Modelo abliterado: se ha eliminado la dirección de rechazo en capas 3-31, por lo que puede producir contenido sensible o inapropiado sin filtro estándar; la model card lo restringe a entornos controlados de investigación.
- Sólo declara inglés como idioma; no hay soporte multilingüe verificado en los metadatos.
- Riesgo de alucinación presente como en cualquier LLM, agravado al no haber seguridad de referencia.
- Contexto de 1M tokens requiere memoria KV considerable; el coste real depende del motor de inferencia y no hay cifras publicadas.
- Algunos formatos exigen hardware Blackwell (NVFP4) y otros motores (vLLM/SGLang) no soportan todavía todos los overrides específicos por tensor del GGUF, por lo que la preservación de calidad depende de usar llama.cpp.
- El repositorio pesa 831,8 GB; descargar sólo el archivo GGUF que se necesite, no el repositorio completo.
- La licencia Apache 2.0 permite uso comercial del modelo, pero la derivación abliterada puede no cumplir políticas de seguridad de producto y conviene revisar el modelo base Qwen y sus términos (la model card no incluye cláusulas adicionales).
- La capa MTP debe preservarse en Q4_K; cuantizaciones más agresivas personalizadas podrían degradar la decodificación especulativa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Derivado abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Repositorio GGUF del derivado abliterado (según model card): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Archivo BF16 (113 GB): https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/Huihui-Qwen4-35B-A3B-abliterated.BF16.gguf
- Archivo IQ4_XS (31,3 GB): https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/IQ-GGUF/Huihui-Qwen4-35B-A3B-abliterated.IQ4_XS.gguf
- Archivo NVFP4 (46 GB): https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/NVFP4-46GB/Huihui-Qwen4-35B-A3B-abliterated.NVFP4.gguf
