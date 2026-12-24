# Wasserstoff-AI/odin-bifrost

## Resumen

Wstf-Odin-Bifröst es un motor de generación de vídeo cinematográfico de código abierto publicado por Wasserstoff Innovation bajo licencia Apache 2.0. No es un modelo único entrenado desde cero, sino una orquestación de tuberías (`diffusers`) que combina varios modelos de la familia Wan (Wan2.1-VACE-14B, Wan2.2-I2V-A14B, Wan2.2-S2V-14B y Wan2.2-TI2V-5B) para cubrir texto-a-vídeo, imagen-a-vídeo, vídeo-a-vídeo con control 3D, sincronización labial guiada por audio y superresolución (FlashVSR-v1.1). El repositorio pesa 3,9 GB, lo que indica que distribuye pesos parciales, LoRAs y código de orquestación más que un checkpoint monolítico.

La relevancia del proyecto reside en su enfoque "keyframe-first" y en la eliminación de la máscara 2D en boca para la sincronización labial: la variante `Wan2.2-S2V-14B` con `wav2vec2-large-xlsr-53` impulsa el rendimiento facial completo (labios, dientes, ojos, movimiento de cabeza) sin pegado de caja. Además, integra un componente en Rust con Vulkan (`bifrost-stage-rs`) para rigs de 96 huesos y física de movimiento, y una pasada de auditoría por fotograma (`stage1_audit.py`) para control de calidad.

El proyecto se encuentra en estado `v2.0-wip`/`v1.0`, con foco declarado en contenido estilizado (animación 3D, anime 2D, claymation) y en conversación multilingüe con soporte de hindi e inglés. La model card reconoce limitaciones activas como audio de relleno en algunos planos y necesidad de más trabajo de identidad con LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo basada en transformer (familia Wan) con orquestación multi-modelo; componentes MoE en Wan2.2-I2V-A14B (27B totales / 14B activos) |
| Parametros totales | No disponible como cifra única; componentes de 14B (Wan2.1-VACE-14B, Wan2.2-S2V-14B), 27B MoE (Wan2.2-I2V-A14B) y 5B (Wan2.2-TI2V-5B) |
| Parametros activos | 14B en Wan2.2-I2V-A14B (27B MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; la ventana relevante es de fotogramas, con ejemplos de 70 a 81 fotogramas por plano) |
| Tipos de cuantizacion | FP8 con dequantización en GPU (mencionado para Wan2.2-I2V-A14B); otros formatos no disponibles |
| Idiomas soportados | Inglés (en), hindi (hi), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `diffusers`), LoRA |

## Arquitectura y entrenamiento

Odin-Bifröst no documenta un entrenamiento propio desde cero; actúa como capa de orquestación sobre modelos base entrenados por Wan-AI: `Wan2.2-I2V-A14B-Diffusers`, `Wan2.2-S2V-14B`, `Wan2.1-VACE-14B` y `Wan2.2-TI2V-5B-Diffusers`. El flujo "Path B" (`bifrost/pathb/pipeline.py`) es keyframe-first: `Wan2.2-I2V-A14B` gestiona acción y locomoción con bloqueo de primer y último fotograma, decodificación VAE por tiles y un intercambio perezoso de expertos pensado para GPUs de 48 GB de VRAM; `Wan2.2-S2V-14B` gestiona el diálogo sin máscara usando `wav2vec2-large-xlsr-53` como codificador de audio para impulsar la actuación facial de fotograma completo. La versión anterior empleaba un flujo con muñeco 3D por fotograma, `Wan2.1-VACE-1.3B` y una máscara 2D de boca, ahora reemplazados.

El proyecto incorpora piezas adicionales: `bifrost-stage-rs`, implementación en Rust con Vulkan para rigs de 96 huesos con ropa y física de movimiento (`motion_physics_v3`), superresolución con `FlashVSR-v1.1` para escalar a 1080p, y `stage1_audit.py` para auditar cada fotograma (cara, boca, manos). No se publican detalles de composición del dataset, número de tokens de entrenamiento ni si esta capa de orquestación implicó ajuste con RLHF o DPO.

## Capacidades

- Generación de texto a vídeo y vídeo a vídeo con modelos Wan2.2-TI2V-5B y Wan2.2-I2V-A14B.
- Edición y control de vídeo con Wan2.1-VACE-14B (control 3D, escenas 3DGS).
- Sincronización labial guiada por audio sin máscara 2D mediante Wan2.2-S2V-14B y `wav2vec2-large-xlsr-53`.
- Generación de lenguaje corporal y gestos de mano, parpadeo y movimiento de cabeza en planos de medio cuerpo o plano medio.
- Superresolución y mejora a 1080p con FlashVSR-v1.1.
- Control de movimiento biomecánico mediante rigs de 96 huesos y física de movimiento implementada en Rust.
- Soporte multilingüe con énfasis en inglés y hindi (ejemplos con diálogo hablado en hindi).
- Auditoría por fotograma de cara, boca y manos mediante `bifrost/api stage1_audit.py`.
- Estilos estilizados: animación 3D tipo Pixar, anime 2D y stop-motion claymation.

## Casos de uso

- Producción de vídeo publicitario y teasers: se puede generar un plano corto (70-81 fotogramas a 24 fps) desde una imagen clave, bloquear el primer y último fotograma y escalar a 1080p con FlashVSR-v1.1, lo que encaja en flujos de previsualización rápida de campañas.
- Doblaje y localización con sincronización labial: la variante S2V sin máscara permite reemplazar voz en inglés por hindi manteniendo consonancia de labios, dientes y gestos sin pegado de caja visible.
- Contenido educativo y formativo en hindi: ejemplo directo mostrado con una conversación de mercado a 1440×832 @ 25 fps, útil para vídeos didácticos dirigidos a audiencias indic.
- Animación estilizada para series web o videojuegos: los ejemplos de anime 2D, cartoon 3D y claymation a 1080p/24 fps validan el uso para cortinillas, intros o cinemáticas de bajo presupuesto.
- Creación de avatares y presentadores virtuales: el soporte de plano medio con gestos de brazos, parpadeo y sincronización labial permite generar presentaciones corporativas sin croma ni rodaje.
- Investigación en generación de vídeo condicionada por audio y control 3D: el código de orquestación, el rigging en Rust y los scripts de auditoría sirven como plataforma reproducible para comparar variantes Wan y metodologías de sincronización.
- Postproducción y reescalado de material existente: el componente FlashVSR-v1.1 permite subir resolución de planos 720p a 1080p en cuestión de minutos (ejemplo de 1280×704 a 1920×1056 en aproximadamente 2 minutos 47 segundos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta métricas operativas como conteos de fotogramas auditados limpios (81/81, 73/73, 70/70 en los ejemplos estilizados) y tiempos de escalado (aproximadamente 2 minutos 47 segundos para llevar Wan2.2-TI2V-5B de 1280×704 a 1920×1056 con FlashVSR-v1.1), pero no cifras como MMLU, VBench o FVD.

## Requisitos de hardware

- VRAM: el flujo Path B con Wan2.2-I2V-A14B está diseñado con "intercambio perezoso de expertos" para GPUs de 48 GB de VRAM, con decodificación VAE por tiles.
- GPUs recomendadas: GPUs profesionales con 48 GB o más (A40, A6000, L40S, A100-80GB, H100) para el tier de 14B/27B MoE en FP8. La variante Wan2.2-TI2V-5B y el tier estilizado son más ligeros, aunque no se especifican mínimos exactos.
- GPU de consumo: no disponible; el requisito declarado de 48 GB para el camino principal excluye tarjetas de consumo de 24 GB sin cuantización adicional no documentada.
- Despliegue: paquete `diffusers` (pipeline en Python), piezas en Rust con Vulkan (`bifrost-stage-rs`), scripts de auditoría (`stage1_audit.py`) y superresolución con FlashVSR-v1.1. No se documenta soporte oficial para vLLM, llama.cpp u Ollama, dado que no es un LLM.
- Latencia y throughput: no disponibles en términos generales; el único dato concreto es el tiempo de escalado 720p a 1080p (aproximadamente 2 minutos 47 segundos para 81 fotogramas en el tier 5B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wstf-Odin-Bifröst | Multi-modelo (5B a 27B MoE) | 70-81 fotogramas por plano; salida 1080p tras escalado | Sin benchmarks publicados; auditoría por fotograma propia | Apache 2.0 | Hugging Face, repo de 3,9 GB |
| Wan2.2-I2V-A14B (base) | 27B MoE / 14B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (Wan-AI) |
| Wan2.2-S2V-14B (base) | 14B | No disponible | No disponible | Apache 2.0 | Hugging Face (Wan-AI) |
| Wan2.2-TI2V-5B (base) | 5B | No disponible | No disponible | Apache 2.0 | Hugging Face (Wan-AI) |

Odin-Bifröst añade sobre los Wan base la orquestación multi-etapa, la sincronización labial sin máscara, la superresolución FlashVSR, el rigging 3D en Rust y el pipeline de auditoría por fotograma.

## Limitaciones y advertencias

- Estado `v2.0-wip`: el propio autor reconoce audio de relleno en el plano 2 del benchmark fotorrealista, falta de continuidad de atrezzo (libro en primer plano), desenfoque de movimiento de manos a la velocidad base de 16 fps y necesidad de más ajuste de identidad con LoRA.
- Riesgo de artefactos en fotorrealismo humano: la model card indica explícitamente que los dominios estilizados evitan el "uncanny valley" y ofrecen resultados limpios "out of the box", lo que sugiere mayor fragilidad en retratos realistas.
- Dependencia de múltiples modelos base con distintos tamaños y licencias Apache 2.0: el cumplimiento debe verificarse también sobre los checkpoints Wan subyacentes y el codificador `wav2vec2-large-xlsr-53`.
- Idiomas: solo se declaran inglés, hindi y multilingüe; no hay soporte explícito de castellano documentado.
- Cobertura de calidad: las métricas de auditoría provienen de ejemplos propios del autor, no de evaluaciones independientes; no hay benchmarks comparativos publicados.
- Requisito de hardware exigente (48 GB de VRAM para el flujo principal FP8), lo que limita su uso en entornos de consumo.
- El repositorio pesa 3,9 GB y no contiene un modelo único autocontenido; desplegarlo exige también descargar los checkpoints Wan base desde Hugging Face.
- Etiquetas `think`: no aplican; la model card no menciona modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-bifrost
- Modelo base Wan2.1-VACE-14B: https://huggingface.co/Wan-AI/Wan2.1-VACE-14B
- Modelo base Wan2.2-I2V-A14B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Modelo base Wan2.2-S2V-14B: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B
- Modelo base Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Sitio del autor: https://thewasserstoff.com
