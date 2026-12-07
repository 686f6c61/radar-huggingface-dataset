# yujiepan/hy4-flash-tiny-random

## Resumen

`yujiepan/hy4-flash-tiny-random` es un checkpoint diminuto de inicialización aleatoria construido a partir de la arquitectura del modelo `tencent/Hy4-flash`. No es un modelo entrenado ni utilizable para tareas reales: su propósito es servir como banco de pruebas para validar la implementación de la arquitectura `hy_v4_flash` en Transformers, SGLang y otras herramientas de inferencia. El autor, `yujiepan`, lo publica con fines de depuración y verificación de pipelines.

El modelo reproduce fielmente la topología del Hy4-flash original (atención híbrida con ventana deslizante e indexación dispersa, capas Latent-MoE, memoria Engram de n-gramas y un módulo de borrador DFly2 para decodificación especulativa), pero con dimensiones reducidas drásticamente: 14,16 millones de parámetros totales frente a los 220,24 mil millones del checkpoint de referencia. La anchura oculta es de 16 dimensiones y el MLP denso de 128, con 10 capas de backbone en lugar de 42.

Su relevancia es puramente técnica: permite a desarrolladores verificar que la integración de `hy_v4_flash` en Transformers (PR #50903, aún no fusionado en una release estable) y en SGLang (PR #51672) funciona correctamente antes de desplegar el modelo completo. También sirve para probar el procesador multimodal (texto, imagen y vídeo) sin necesidad de GPUs de gran capacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HYV4-Flash (transformer híbrido con SWA + atención dispersa indexada, Latent-MoE, memoria Engram, borrador DFly2) |
| Parámetros totales | 14.161.986 |
| Parámetros activos | no disponible (MoE con 8 expertos enrutados, top-k 8, 1 compartido) |
| Longitud de contexto | no disponible (ventana SWA de 512 tokens en la configuración del repo) |
| Tipos de cuantización | no disponible (checkpoint en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, F32, I32) |
| Vocabulario | 120.832 filas, embeddings no atados |
| Capas de backbone | 10 (2 indexadas + 2 ciclos de 3 SWA + 1 indexada) |
| Anchura oculta / MLP denso | 16 / 128 |
| Expertos enrutados / top-k / compartidos | 8 / 8 / 1 |
| Anchura intermedia de experto / latente | 128 / 128 |
| Cabezas Q; dims no-RoPE / RoPE / V | 8; 32 / 64 / 32 |
| Rango LoRA Q / KV | 64 / 512 |
| Memoria Engram | 2 capas, 2 órdenes de n-gramas, 8 cabezas por orden |
| Indexador comprimido | recall grueso de etapa 2, ratio 4 |
| Ventana SWA | 512 |
| Hiper-conexiones independientes | 4 flujos, pre-ramas con compuerta |
| Capas de borrador DFly2 | 5 capas MLA densas + fusión + corrección oculta |
| Precisión del checkpoint | BF16 |
| Tamaño del repo | 29,2 MB (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura `hy_v4_flash` combina atención por ventana deslizante (SWA) intercalada en proporción 3:1 con atención dispersa indexada, un indexador comprimido de etapa 2 para recall grueso y una memoria Engram basada en tablas de búsqueda con hash por capa y órdenes de n-gramas. El MLP es Latent-MoE: una capa densa inicial seguida de 9 capas MoE con proyecciones latentes (`routed_expert_up_proj` de latente a oculto y `routed_expert_down_proj` de oculto a latente). Incorpora además hiper-conexiones independientes con 4 flujos y pre-ramas con compuerta, y un módulo de borrador DFly2 de 5 capas MLA densas con fusión y corrección oculta para decodificación especulativa.

No hay entrenamiento: el checkpoint es de inicialización aleatoria. Los tensores se generan con las mismas formas que el modelo original pero con dimensiones reducidas (por ejemplo, 13,78M elementos BF16 frente a 220,24B del original). El modelo base `tencent/Hy4-flash` no tiene una implementación publicada en Transformers; este repo se construye con el PR #50903, que añade la memoria Engram, el indexador comprimido, la atención SWA intercalada y las proyecciones Latent-MoE. La memoria Engram y el indexador comprimido solo funcionan con atención eager en esta implementación.

## Capacidades

- Generación de texto autoregresiva (con pesos aleatorios, la salida no es coherente).
- Procesamiento multimodal de imagen y vídeo: el procesador acepta mensajes con partes `image` y `video`, y el pipeline es `image-text-to-text`.
- Soporte de plantilla de chat conversacional (`apply_chat_template`).
- Verificación de la implementación de atención híbrida (SWA + dispersa indexada) y de la memoria Engram.
- Verificación del módulo de decodificación especulativa DFly2.
- Compatible con endpoints de OpenAI a través de SGLang (`/v1/chat/completions`).
- No dispone de tool calling, agentes ni modo thinking entrenados; su función es exclusivamente de prueba.

## Casos de uso

- Validación de la integración en Transformers: instalar el PR #50903 y ejecutar el script de ejemplo para comprobar que el modelo carga, procesa imagen y vídeo, y genera logits finitos antes de pasar al checkpoint completo.
- Pruebas de humo en CI/CD: el repo pesa 29,2 MB y cabe en cualquier GPU consumer, por lo que se puede incluir en pipelines de integración continua para detectar regresiones en la arquitectura `hy_v4_flash`.
- Verificación de servidores SGLang: lanzar `sglang serve` con `--tp 2` y `--context-length 4096` para comprobar que el endpoint OpenAI responde correctamente con entradas de texto e imagen.
- Depuración del procesador multimodal: probar `VideoMetadata` con `total_num_frames`, `fps` y `frames_indices` para validar el manejo de vídeo sin muestreo de frames (`do_sample_frames=False`).
- Desarrollo de kernels y operadores: al tener dimensiones pequeñas (oculto 16, experto 128), permite iterar rápidamente sobre implementaciones de atención SWA, indexador comprimido y proyecciones latentes.
- Pruebas de compatibilidad de cuantización: aunque el checkpoint está en BF16, su tamaño permite experimentar con conversiones a otros formatos sin consumir recursos significativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (29,2 MB de pesos más activaciones y caché KV; el contexto de 512 tokens SWA mantiene el consumo muy bajo).
- GPU recomendadas: cualquier GPU con soporte CUDA y BF16; el ejemplo del autor usa `device_map="cuda"` sin especificar modelo.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas básicas.
- Despliegue con Transformers (atención eager obligatoria para Engram e indexador comprimido) y con SGLang (PR #51672, requiere pila CUDA 13: torch 2.14.1+cu130, flashinfer 0.7.4, `sgl-fa3`, `sgl-flash-mla`, y `SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1`).
- En SGLang sobre H20 con driver 535 es necesario anteponer `libcuda.so.1` de `cuda-compat-13` a `LD_LIBRARY_PATH` y `LIBRARY_PATH`.
- Latencia y throughput: no disponibles; al ser un modelo aleatorio, las mediciones no serían representativas del Hy4-flash completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yujiepan/hy4-flash-tiny-random` | 14,16M | no disponible (SWA 512) | Pruebas de arquitectura Hy4-flash | no disponible | Hugging Face |
| `tencent/Hy4-flash` | 220,24B (checkpoint) | no disponible | Modelo multimodal de producción | no disponible | Hugging Face |
| Otros tiny-random de Hugging Face | variable (típicamente <100M) | variable | Pruebas de integración | variable | Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos tiny de prueba) no aporta métricas de rendimiento porque ninguno está entrenado. Frente al Hy4-flash completo, la diferencia es de más de cuatro órdenes de magnitud en parámetros y de 440,52 GB a 29,2 MB en peso de checkpoint.

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: el modelo no produce texto coherente ni respuestas útiles; cualquier salida generada carece de valor semántico.
- No es apto para producción ni para evaluación de calidad; su único uso es la verificación técnica de la implementación.
- La licencia no está declarada, lo que impide determinar condiciones de uso comercial o redistribución.
- Los idiomas soportados no están declarados; el vocabulario de 120.832 filas proviene del modelo base pero no se especifica cobertura lingüística.
- La memoria Engram y el indexador comprimido solo funcionan con atención eager en Transformers, lo que limita el rendimiento y descarta implementaciones optimizadas como FlashAttention en esta ruta.
- Requiere una versión no publicada de Transformers (PR #50903) y de SGLang (PR #51672); no funciona con wheels estables.
- El contexto efectivo está limitado por la ventana SWA de 512 tokens en la configuración del repo, aunque el modelo base podría soportar más.
- Riesgo de confusión: el nombre puede llevar a pensar que es un modelo funcional de la familia Hy4-flash; conviene revisar la model card antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/hy4-flash-tiny-random
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- PR de Transformers #50903: https://github.com/huggingface/transformers/pull/50903
- PR de SGLang #51672: https://github.com/sgl-project/sglang/pull/51672
- Cookbook de SGLang para Hy4-flash: https://docs.sglang.io/cookbook/autoregressive/Tencent/Hy4-flash
- Script de creación: `.meta/create_model.py` (en el repo)
- Log de estructura: `.meta/model.log` (en el repo)
- Entorno: `.meta/env.json` (en el repo)
