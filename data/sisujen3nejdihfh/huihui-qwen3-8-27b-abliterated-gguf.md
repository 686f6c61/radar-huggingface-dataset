# sisujen3nejdihfh/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una version "abliterated" (sin rechazos) del modelo multimodal Qwen3.8-27B de Alibaba Qwen, publicada por el usuario sisujen3nejdihfh en formato GGUF. La abliteracion es una tecnica que elimina la direccion de rechazo en el espacio de activaciones del transformer, de modo que el modelo deja de negarse a responder a ciertas peticiones. El autor original de la tecnica es huihui-ai, y esta publicacion redistribuye y amplia el trabajo con multiples variantes de cuantizacion.

El modelo base tiene 27.320.697.856 parametros (unos 27,3 mil millones) y pipeline image-text-to-text, lo que indica capacidad multimodal de entrada de imagen y texto. El repositorio es inusualmente grande (865,3 GB) porque contiene decenas de variantes GGUF, incluidas versiones de 2 bits ternarias, parches y series derivadas de otros modelos afinados.

Es relevante para desarrolladores que necesitan ejecutar un modelo de ~27B en hardware local o en la nube con llama.cpp, y que requieren un comportamiento sin filtros de rechazo para investigacion, generacion creativa o evaluacion de sesgos. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (hybrid-attention) y componentes MTP; detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens con rope-scaling yarn (configuracion documentada); contexto nativo no disponible |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, ternario 2-bit (PTQ1/Q2_K/Q3_K), GSQ-RCO, UD-DW, Swift, Underdog-Saluki, Ternary |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors como base del modelo original) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida (etiqueta hybrid-attention) y componentes MTP (multi-token prediction), segun los tags y las referencias del repositorio. La model card menciona explicitamente que "MTP and visual has not been modified", lo que confirma la presencia de un cabezal de prediccion multi-token y de un modulo visual para el pipeline image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion principal de esta publicacion es el proceso de abliteracion: se identifican y eliminan las direcciones de activacion asociadas al rechazo, usando la implementacion de referencia remove-refusals-with-transformers. El autor aplica la abliteracion de forma selectiva: en la serie UD solo se abliteran las capas 17 a 52 (indexacion 0-based), y en las series Swift, Underdog-Saluki, Ternary y GSQ-RCO solo las capas 22 a 52, dejando el resto intacto para preservar rendimiento. Ademas, las variantes de cuantizacion por debajo de Q8_0 convierten ciertos tensores criticos (token_embd, output, ffn_down, ssm_out, attn_output) a Q8_0 para mejorar la calidad, lo que explica que Q2_K_L pueda ser mayor que Q3_K o Q4_K.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entrada de imagen y texto (pipeline image-text-to-text), con modulo visual no modificado por la abliteracion.
- Razonamiento de multiples pasos y cadenas de pensamiento (el modelo base Qwen3 soporta modo thinking; la model card no detalla etiquetas especificas).
- Capacidad de prediccion multi-token (MTP) heredada del modelo base.
- Ejecucion en llama.cpp con soporte CUDA y Metal, orientada a on-device.
- Soporte de contexto largo mediante rope-scaling yarn hasta 1.048.576 tokens.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y sesgos: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazos y a la calidad de las respuestas, comparando contra el modelo base sin abliterar.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros de rechazo del modelo base resultan un obstaculo.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede usarse para extraer informacion de capturas, diagramas o formularios escaneados en local.
- Despliegue en hardware de consumo: las variantes ternarias de 2 bits y UD-IQ1_S permiten ejecutar un modelo de 27B en GPUs con poca VRAM o incluso en dispositivos on-device, usando llama.cpp con CUDA o Metal.
- Analisis de contexto masivo: con la configuracion yarn documentada hasta 1M de tokens, es adecuado para resumir o consultar corpus extensos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye series derivadas (GSQ-RCO, Swift, Underdog-Saluki, UD-DW) que permiten medir el impacto de distintas tecnicas de cuantizacion sobre la calidad.
- Red teaming y pruebas de seguridad: util para generar respuestas que un modelo alineado bloquearia y evaluar la robustez de clasificadores de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. BF16 requiere aproximadamente 55 GB solo para pesos (2 bytes por parametro), mas cache KV; las variantes Q4_K_L rondan los 16-18 GB, y las ternarias de 2 bits o UD-IQ1_S pueden situarse por debajo de 8 GB, aunque el tamano exacto no esta disponible.
- GPU recomendadas: el autor documenta una configuracion de 2x RTX 6000 Pro para BF16 con contexto de 1M. Para cuantizaciones bajas, una RTX 4090 (24 GB) o RTX 3090 deberian ser suficientes; para ternario, GPUs de 8-12 GB.
- Cabe en GPU de consumo: si, en las variantes cuantizadas (Q4_K_L o inferiores) y especialmente en las ternarias de 2 bits.
- Opciones de despliegue: llama.cpp (llama-server), con soporte CUDA y Metal; el fork PrismML-Eng/llama.cpp es obligatorio para las variantes ternarias, ya que llama.cpp estandar no las ejecuta. Tambien se referencia compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | hasta 1M (yarn) | apache-2.0 | GGUF | Sin rechazos, multimodal, multiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | apache-2.0 | safetensors | Modelo original alineado, con filtros de rechazo |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | no disponible | apache-2.0 | GGUF | Cuantizaciones estandar UD, sin abliterar |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27,3B | no disponible | no disponible | GGUF | Cuantizacion GSQ-RCO del mismo base |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de forma deliberada: el modelo puede producir contenido danino, ilegal o eticamente cuestionable. No es apto para aplicaciones orientadas al publico sin moderacion adicional.
- La propia model card califica la implementacion como "crude, proof-of-concept", lo que sugiere que la calidad puede degradarse respecto al modelo base.
- La abliteracion selectiva por capas (solo capas 17-52 o 22-52) deja parte del comportamiento original intacto, por lo que el grado de "descensura" varia entre series.
- Las variantes ternarias requieren un fork especifico de llama.cpp (PrismML-Eng); llama.cpp estandar fallara al cargarlas.
- Las cuantizaciones no estandar (K_L, Q8_0_L) alteran el esquema habitual y pueden confundir a herramientas que esperan nombres y tamanos convencionales.
- Riesgo de alucinacion inherente a modelos de 27B, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y chino es incierto.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base Qwen y de los modelos derivados (Swift, Underdog-Saluki, Ternary) cuyas licencias no se detallan.
- El repositorio tiene 865,3 GB; descargar el conjunto completo es inviable para la mayoria de entornos, por lo que hay que seleccionar archivos concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sisujen3nejdihfh/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Tecnica de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Ternary-Bonsai-2: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp para ternario: https://github.com/PrismML-Eng/llama.cpp
