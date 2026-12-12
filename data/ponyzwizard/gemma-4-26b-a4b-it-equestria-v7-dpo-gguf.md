# ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF

## Resumen

`gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF` es una compilación GGUF cuantizada de un ajuste fino del modelo `google/gemma-4-26B-A4B-it`, publicado por el usuario `ponyzwizard`. El modelo está especializado en diálogo de personajes en tiempo real, conversaciones entre múltiples personajes y etiquetas estructuradas de acción y estado para el videojuego Home: Equestria (versión 0.3.3 Ponyville Overhaul). No es un modelo de propósito general, sino un artefacto de inferencia local orientado a un dominio muy concreto.

El ajuste se realizó en dos etapas: un SFT con QLoRA de 4 bits (denominado v6) seguido de un DPO con QLoRA (v7), ambos con el modo de razonamiento desactivado (`enable_thinking=False`) para minimizar la latencia en inferencia local. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos, con 128 expertos y 8 activos por token.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de ajuste fino de dominio muy específico sobre un modelo base reciente; por otro, ilustra técnicas de cuantización mixta con matriz de importancia (imatrix) y decodificación especulativa con cabezas MTP, aplicables a otros modelos MoE de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 128 expertos, 8 activos |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (según model card del modelo base) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo (`--ctx-size 16384`); máximo de entrenamiento 6.144 (SFT) y 8.192 (DPO) |
| Tipos de cuantizacion | imatrix IQ4_XS con atención Q8_0 (`iIQ4_XS_Q8attn`); expertos MoE en IQ4_XS e IQ4_NL; proyecciones densas Q8_0; embeddings Q6_K; normas y routers en F32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (14,79 GB; 13,77 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 128 expertos y 8 activos por token, lo que da 26B parámetros totales y aproximadamente 4B activos. El ajuste fino se realizó con Unsloth y TRL. La etapa SFT (v6) empleó QLoRA de 4 bits con rango 16, alpha 16 y enmascaramiento de pérdida solo en la respuesta, sobre 590 ejemplos de entrenamiento y 67 de validación que combinan registros de juego limpiados y datos de movimiento. La etapa DPO (v7) se aplicó sobre el resultado de la SFT con una longitud máxima de secuencia de 8.192 tokens. En ambas etapas se desactivó el modo de razonamiento.

La cuantización es destacable técnicamente: se generó con una matriz de importancia específica del dominio (`equestria-v4.imatrix.gguf`, 120 fragmentos de calibración, 295 entradas) y precisión mixta. Las proyecciones de atención se mantienen en Q8_0 (115 tensores) con normas en F32 (90 tensores), los expertos MoE en IQ4_XS (30 tensores) e IQ4_NL (30 tensores), las proyecciones FFN densas en Q8_0 (90 tensores) y los embeddings en Q6_K. El router MoE se mantuvo congelado durante el DPO, lo que preserva la compatibilidad con la cabeza de borrador MTP del modelo base para decodificación especulativa.

## Capacidades

- Generación de texto conversacional orientada a diálogo de personajes en tiempo real.
- Conversaciones multi-personaje con alternancia de turnos y etiquetas de acción/estado estructuradas para Home: Equestria.
- Modo de razonamiento desactivado de forma nativa (`enable_thinking=False`), lo que reduce latencia.
- Compatibilidad con decodificación especulativa mediante la cabeza MTP `mtp-gemma-4-26B-A4B-it.gguf` (mediana de 154,5 tok/s en la suite de cumplimiento de 60 casos).
- Soporte de guiado de diálogo opcional mediante vector de control ReLU y penalización DRY en un servidor llama.cpp parcheado.
- Capacidades multilingües: solo inglés declarado.
- No incluye proyector de visión (`mmproj`); el GGUF contiene únicamente los pesos del modelo de lenguaje.

## Casos de uso

- Diálogo de personajes en videojuegos: el modelo genera respuestas de personaje con etiquetas de acción y estado integradas en el bucle de juego de Home: Equestria, aprovechando el ajuste específico sobre registros de juego reales.
- Conversaciones entre múltiples personajes: la ventana de 16.384 tokens permite mantener el estado de varios interlocutores y sus etiquetas de acción en un mismo contexto.
- Inferencia local de baja latencia: con el modo de razonamiento desactivado y cuantización IQ4_XS, cabe en GPUs de consumo y responde en tiempo real para aplicaciones interactivas.
- Aceleración con decodificación especulativa: la compatibilidad con la cabeza MTP permite alcanzar medianas de 154,5 tok/s en llama.cpp, adecuado para streaming de diálogo.
- Reducción de muletillas en diálogo: el paquete de steering con vector de control ReLU en capas 12–24 y penalización DRY disminuye frases repetidas sin modificar los pesos.
- Prototipado de sistemas de rol conversacional: sirve como referencia para evaluar técnicas de SFT + DPO + cuantización mixta sobre un MoE de 26B en un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la mediana de 154,5 tok/s en la suite de cumplimiento de 60 casos con decodificación especulativa MTP, sin comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 14,79 GB, por lo que se necesita al menos ~16 GB de VRAM para cargar todas las capas en GPU con `--n-gpu-layers 99`; con contexto de 16.384 tokens la caché KV añade VRAM adicional.
- GPU recomendadas: RTX 4090 (24 GB) o superior para carga completa; A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, 4090, etc.), aunque el contexto largo puede requerir ajustes.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte opcional de servidor parcheado para vectores de control y DRY; compatible con endpoints.
- Latencia y throughput: mediana de 154,5 tok/s con decodificación especulativa MTP en la suite de 60 casos; sin datos de latencia sin MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-26B-A4B-it-equestria-v7-dpo (este) | 25,2B totales / ~4B activos | 16.384 (config. ejemplo) | Apache 2.0 | GGUF en HF |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | Apache 2.0 (según tag) | HF |
| Alternativas de rol similares | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de rol o de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un dominio muy concreto (Home: Equestria); su rendimiento fuera de ese contexto no está documentado y probablemente sea inferior al del modelo base.
- Solo declara soporte de inglés; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el ajuste sobre registros de juego específicos.
- No incluye proyector de visión; no admite entradas de imagen.
- El modo de razonamiento está desactivado de forma nativa; no se debe esperar comportamiento de thinking.
- El guiado con ReLU y DRY requiere un servidor llama.cpp parcheado específico; sin él, solo funciona la configuración estándar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- El repositorio tiene 0 likes y 602 descargas, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Home: Equestria: https://github.com/homedevanon/home-equestria
- Servidor llama.cpp parcheado: https://github.com/ponywizard/llama.cpp/releases/tag/cvec-relu-v1.0
- Paquete de steering v7: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF/resolve/main/equestria-v7-steering.zip
