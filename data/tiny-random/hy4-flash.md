# tiny-random/hy4-flash

## Resumen

`tiny-random/hy4-flash` es un checkpoint diminuto de inicialización aleatoria construido a partir de la arquitectura de `tencent/Hy4-flash`, un modelo vision-lenguaje de tipo Mixture-of-Experts. No es un modelo entrenado ni utilizable en producción: su propósito es servir como banco de pruebas para el desarrollo y la depuración de la implementación de referencia en Transformers y en SGLang. El autor (`tiny-random`) lo publica para que ingenieros y contribuidores puedan validar el pipeline de carga, el procesado multimodal y la generación sin necesidad de descargar los 440 GB del checkpoint original.

La relevancia de este repositorio es fundamentalmente técnica: reproduce fielmente la estructura del modelo grande (arquitectura `HYV4-Flash`, memoria Engram con búsquedas n-gram, indexador comprimido de segunda etapa, atención de ventana deslizante intercalada 3:1 con atención dispersa, proyecciones Latent-MoE y borrador especulativo DFly2) pero con anchos ocultos de 16 dimensiones y solo 10 capas en lugar de 42. Esto permite ejecutar el modelo completo en una GPU de consumo y verificar que las formas de los tensores, las máscaras de atención y el flujo multimodal son correctos.

Con 14,16 millones de parámetros totales y un único fichero `model.safetensors` de 29,2 MB, el modelo se carga en BF16 y expone el pipeline `image-text-to-text`. No debe confundirse con el modelo base de Tencent: no tiene capacidades reales de razonamiento, generación de código ni comprensión de imágenes, ya que sus pesos son ruido aleatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV4-Flash (transformer híbrido con atención dispersa DSA, SWA 3:1, Latent-MoE y memoria Engram) |
| Parametros totales | 14.161.986 |
| Parametros activos | no disponible (MoE con 8 expertos enrutados, top-k 8, 1 compartido) |
| Longitud de contexto | no disponible (la configuración de SGLang del ejemplo usa 4096) |
| Tipos de cuantizacion | BF16 (checkpoint en BF16; no se documentan otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, F32 e I32 mezclados en un único fichero) |

## Arquitectura y entrenamiento

El modelo replica la topología de `tencent/Hy4-flash`: un backbone de 10 capas con una cadencia de atención de 2 capas indexadas más 2 ciclos de (3 capas SWA + 1 capa indexada), ventana SWA de 512 tokens, 8 cabezas Q con dimensiones no-RoPE/RoPE/V de 32/64/32, rangos LoRA de Q/KV de 64/512 y un MLP compuesto por 1 capa densa y 9 capas Latent-MoE con 8 expertos enrutados (top-k 8) más 1 compartido, con anchura intermedia latente de 128. Incorpora además memoria Engram de 2 capas con 2 órdenes de n-gramas y 8 cabezas por orden, un indexador comprimido de segunda etapa con ratio de recuerdo 4, Hyper-Connections independientes con 4 flujos y un borrador especulativo DFly2 de 5 capas MLA densas con fusión y corrección oculta.

No hay entrenamiento: los pesos se inicializan aleatoriamente. La model card indica que el repositorio se genera con `DeepSeek-V4.1-Flash` y que la implementación requiere el PR #50903 de Transformers (no incluido en ninguna versión publicada) o el PR #51672 de SGLang. Las capas Engram y el indexador comprimido solo funcionan con atención eager en Transformers. El vocabulario es de 120.832 filas con embeddings no atados.

## Capacidades

- Carga y ejecución de un grafo multimodal completo (texto, imagen y vídeo) con formas de tensor verificadas.
- Validación del pipeline `AutoModelForImageTextToText` y `AutoProcessor` con plantilla de chat.
- Soporte de `mm_token_type_ids` para distinguir tokens de texto, imagen y vídeo.
- Generación autoregresiva con `model.generate` (salida no significativa por pesos aleatorios).
- Compatibilidad con servidor OpenAI en SGLang (`/v1/chat/completions`) con contenido `image_url`.
- Verificación de la atención eager frente a las implementaciones optimizadas (flash-attention, FlashMLA).
- No soporta tool calling, agentes, matemáticas, código ni capacidades multilingües reales.

## Casos de uso

- Pruebas de integración de Transformers: validar que el PR #50903 carga correctamente el checkpoint y que las formas de los tensores coinciden con la arquitectura declarada antes de escalar al modelo de 220B.
- Depuración de SGLang: ejecutar `sglang serve` con `--tp 2` y verificar el enrutado de peticiones multimodales sin consumir recursos del checkpoint real.
- Desarrollo de kernels: comprobar la corrección numérica de implementaciones de atención SWA, indexador comprimido y Latent-MoE contra la referencia eager en una sola GPU.
- CI/CD de la librería: incluir el modelo en tests automáticos de regresión que verifiquen la paridad de logits y la ausencia de NaN en pasos forward.
- Validación de plantillas de chat: probar `apply_chat_template` con mensajes que combinan imagen, vídeo y texto antes de desplegar el modelo grande.
- Formación de contribuidores: permitir que nuevos desarrolladores reproduzcan el flujo completo de carga y generación en una GPU de consumo sin acceso a infraestructura de 440 GB.
- Pruebas de compatibilidad de API: verificar el cliente OpenAI contra el endpoint SGLang con contenido multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicialización aleatoria, cualquier métrica de calidad (MMLU, HumanEval, GSM8K, etc.) sería equivalente a azar y no resulta informativa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (29,2 MB de pesos más activaciones y caché KV).
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; el ejemplo de SGLang usa `--tp 2` sobre H20, pero es sobredimensionado para este checkpoint.
- Cabe en GPU de consumo: sí, en cualquier RTX 30xx/40xx, e incluso en CPU para pruebas de carga.
- Opciones de despliegue: Transformers con el PR #50903 (atención eager obligatoria para Engram e indexador), SGLang con el PR #51672 y stack CUDA 13 (torch 2.14.1+cu130, flashinfer 0.7.4, `sgl-fa3`, `sgl-flash-mla`), y `SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| tiny-random/hy4-flash | 14,16 M | no disponible | no disponible | Pruebas de la arquitectura Hy4-flash |
| tencent/Hy4-flash | 220,24 B (BF16) | no disponible | no disponible | Modelo vision-lenguaje de producción |
| tiny-random/otros checkpoints | variable | variable | variable | Pruebas de carga de arquitecturas específicas |

La comparación directa con alternativas de la misma categoría (checkpoints aleatorios de validación) no aporta métricas de calidad; la única referencia relevante es el modelo base de Tencent, del que este repositorio hereda la estructura pero no los pesos ni las capacidades.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: la salida generada es ruido y no debe interpretarse como texto, descripción de imagen ni respuesta válida.
- No apto para producción, investigación de capacidades ni evaluación de calidad.
- Requiere versiones no publicadas de Transformers (PR #50903) y SGLang (PR #51672); cualquier actualización de estas librerías puede romper la compatibilidad.
- Las capas Engram y el indexador comprimido solo funcionan con atención eager, lo que limita el rendimiento y descarta kernels optimizados.
- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución.
- Idiomas no documentados; el vocabulario de 120.832 filas proviene del modelo base pero no se ha validado su comportamiento.
- El modelo base `tencent/Hy4-flash` no tiene una versión publicada en Transformers, por lo que la integración depende de ramas de desarrollo.
- Riesgo de confusión: el nombre y la etiqueta `base_model` pueden llevar a pensar que es un fine-tune utilizable del modelo de Tencent; no lo es.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiny-random/hy4-flash
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- PR de Transformers #50903: https://github.com/huggingface/transformers/pull/50903
- PR de SGLang #51672: https://github.com/sgl-project/sglang/pull/51672
- Cookbook de SGLang para Hy4-flash: https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4-flash
- Script de creación: https://huggingface.co/tiny-random/hy4-flash/blob/main/.meta/create_model.py
- Log de estructura del modelo: https://huggingface.co/tiny-random/hy4-flash/blob/main/.meta/model.log
- Entorno de generación: https://huggingface.co/tiny-random/hy4-flash/blob/main/.meta/env.json
