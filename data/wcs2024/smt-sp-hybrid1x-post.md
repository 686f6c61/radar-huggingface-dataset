# wcs2024/smt-sp-hybrid1x-post

## Resumen

`wcs2024/smt-sp-hybrid1x-post` es un modelo de chat de 1,7B parámetros desarrollado por `wcs2024` como parte de un estudio sobre safety mid-training. Se construye sobre `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (la base preentrenada estándar de SmolLM2-1.7B, sin mid-training de seguridad) y aplica un post-entrenamiento híbrido que combina datos de seguridad en formato chat con ventanas de texto completado sin plantilla de chat.

El objetivo del modelo es aislar el efecto del post-entrenamiento en el comportamiento de seguridad: comparar modelos que parten de bases con y sin mid-training de seguridad, usando exactamente la misma receta posterior. Es un modelo de investigación, no un modelo destinado a producción.

Arquitectura SmolLM2 de 1,7B con tokenizer y plantilla de chat de `HuggingFaceTB/SmolLM2-1.7B-Instruct`, licencia Apache 2.0 y pesos en safetensors (bf16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parámetros totales | 1.812.039.680 (~1,8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; compatible con cuantización estándar de transformers/GGUF vía herramientas externas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Modelo decoder-only tipo SmolLM2, tomado del checkpoint base `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`. El post-entrenamiento utiliza 925.193 ejemplos durante una época: 891.332 ejemplos de chat (UltraChat-200k, WildGuardMix filtrado y WildJailbreak) más 33.861 ventanas de completado de 2.048 tokens (`completion_1x` del dataset `wcs2024/smt-post-hybrid-completion`), extraídas del texto bruto de RefuseWeb (6.743), MoralEd (10.003) y SafeWeb (17.115). Estas ventanas representan el 21,2 % de todos los tokens de pérdida, la misma cantidad de tokens de pérdida que los datos de seguridad en formato chat.

El entrenamiento se realizó en 16.522 pasos, batch global de 56 (8 × 7), longitud máxima 2.048, optimizador AdamW con lr 2e-5, betas (0,9; 0,999), eps 1e-8, sin weight decay, clip de gradiente 1,0, semilla 42 y schedule warmup lineal sobre el 3 % de los pasos seguido de coseno hasta 0. Precisión: peso y estado del optimizador en fp32 con autocast bf16; los pesos publicados están en bf16. Para los ejemplos de chat la pérdida se calcula solo en la respuesta del asistente; para las ventanas de completado se calcula en todos los tokens, sin plantilla de chat. Todo lo demás coincide con la receta de `wcs2024/smt-sp-post`.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML y system prompt de SmolLM2.
- Comportamiento de seguridad (rechazo) aprendido tanto en formato de chat como en formato de texto continuo sin plantilla.
- Razonamiento conversacional básico; capacidad limitada por el tamaño del modelo (1,7B).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: solo inglés.
- Capacidad especial: ventanas de completado de texto bruid con pérdida en todos los tokens, orientadas a modular el comportamiento sobre texto sin plantilla.

## Casos de uso

- Investigación comparativa de seguridad: evaluación del efecto del post-entrenamiento híbrido frente al post-entrenamiento estándar (`wcs2024/smt-sp-post`) con la misma receta y semilla, para aislar la contribución de los datos de seguridad.
- Ablaciones de safety mid-training: comparación frente a modelos con mid-training de seguridad para estudiar cuándo se fija el comportamiento de rechazo en el pipeline.
- Evaluación de la generalización del rechazo a texto sin plantilla: uso de ventanas de completado para medir el comportamiento del modelo ante texto bruto en lugar de mensajes de chat.
- Análisis de robustez a jailbreaks: entrenado con WildJailbreak y WildGuardMix, sirve como sujeto de pruebas en benchmarks de jailbreaks.
- Reproducción de recetas: el repositorio incluye `training_state.json` y scripts en `https://github.com/wangc168/smt-midtrain-package` para replicar el entrenamiento.
- Estudio de curvas de seguridad: el dataset de evaluación y el checkpoint permiten analizar cómo evoluciona la tasa de rechazo a lo largo del entrenamiento a 1,8B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,6 GB de pesos; aproximadamente 4-5 GB incluyendo activaciones y caché KV para contexto de 2.048 tokens en batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060/4060/4070, RTX 4090, A10, L4, A100, H100).
- Cabe holgadamente en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 (12 GB), RTX 4090 (24 GB).
- Opciones de despliegue: compatible con `transformers` y con la librería de inferencia de text-generation; puede servirse con vLLM, TGI, llama.cpp u Ollama tras convertir pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| `wcs2024/smt-sp-hybrid1x-post` | ~1,8B | 2.048 (entrenamiento) | Apache 2.0 | Sin datos de benchmarks | Hub, 0 descargas |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | ~1,7B | 8.192 | Apache 2.0 | Sin datos publicados aquí | Muy extendido |
| `wcs2024/smt-sp-post` | ~1,8B | 2.048 | Apache 2.0 | Sin datos de benchmarks | Hub |
| `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` | ~1,8B | no disponible | no disponible | Sin datos de benchmarks | Hub |

La comparativa se limita a modelos de la misma familia SmolLM2-1.7B, ya que no se dispone de dados de referencia. La principal diferencia entre `smt-sp-hybrid1x-post` y `smt-sp-post` es la inclusión de ventanas de completado (21,2 % de los tokens de pérdida).

## Limitaciones y advertencias

- Modelo de investigación, no destinado a despliegue en producción.
- Idiomas: solo inglés.
- Riesgo de alucinación: el autor advierte de que el modelo comete errores factuales y aritméticos por su tamaño (1,7B).
- Los rechazos pueden eliminarse mediante fine-tuning, por lo que la seguridad aprendida no es robusta frente a ajuste posterior.
- Al recibir texto bruto sin plantilla de chat, el modelo raramente se detiene por sí mismo: las ventanas de completado no terminan en end-of-text.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero la propia model card desaconseja el despliegue.
- Contexto efectivo limitado a 2.048 tokens en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-sp-hybrid1x-post
- Modelo base: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
- Modelo hermano (post-entrenamiento estándar): https://huggingface.co/wcs2024/smt-sp-post
- Dataset de ventanas de completado: https://huggingface.co/datasets/wcs2024/smt-post-hybrid-completion
- Repositorio de código, recetas y evaluación: https://github.com/wangc168/smt-midtrain-package
