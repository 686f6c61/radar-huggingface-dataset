# VisualGenMi/StepBridge-4step-bridge

## Resumen

StepBridge-4step-bridge es un repositorio de VisualGenMi que agrupa tres checkpoints de destilación de difusión para generación de vídeo texto-a-vídeo (text-to-video) en cuatro pasos de inferencia (4-NFE). Los tres "puentes" (bridges) se construyen sobre la familia Wan2.1 de Wan-AI: dos variantes DMD (una de 1.3B y otra de 14B, ambas con muestreador renoise) y una variante DMD2 de 1.3B con muestreador Euler. Cada directorio contiene un transformer Wan2.1 completo en pesos completos, por lo que puede usarse de forma autónoma para generar vídeos en 4 pasos, o como backbone de fusión para los LoRA de dos pasos publicados en VisualGenMi/StepBridge-2step-LoRA.

El modelo resuelve el coste computacional de la generación de vídeo con difusión: en lugar de decenas de pasos de denoising, estos checkpoints destilados producen vídeo de 81 fotogramas a 480×832 y 16 fps en solo 4 pasos. Es relevante ahora porque la destilación de pocos pasos permite reducir drásticamente la latencia y hacer viable la generación de vídeo en GPUs de consumo, manteniendo la arquitectura y el espacio latente de Wan2.1.

Los checkpoints DMD se conservan en precisión float32 nativa (para que la fusión de LoRA reproduzca el pipeline de entrenamiento bit a bit), mientras que el checkpoint DMD2 está en bfloat16 con espacio de nombres de diffusers. Los tres requieren el embedding sinusoidal de timestep original de Wan, que se activa automáticamente mediante la opción `official_sinusoidal: true` de sus configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (Wan2.1), destilación DMD / DMD2 |
| Parametros totales | 1.3B (variantes dmd-wan2.1-1.3b-4step y dmd2-wan2.1-1.3b-4step); 14B (dmd-wan2.1-14b-4step) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusión) |
| Tipos de cuantizacion | no disponible (pesos en float32 para DMD, bfloat16 para DMD2) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (DMD 14B en 2 shards fp32 con index; DMD2 en bfloat16) |

## Arquitectura y entrenamiento

Los tres bridges son checkpoints completos de transformer Wan2.1 destilados mediante DMD (Distribution Matching Distillation) o DMD2. El objetivo de la destilación es colapsar la trayectoria de difusión multi-paso en una trayectoria de 4 pasos (4-NFE) sobre la rejilla de flujo rectificado (rectified-flow) con shift 5.0. Los dos checkpoints DMD (1.3B y 14B) se derivan de `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` y `Wan-AI/Wan2.1-T2V-14B-Diffusers` respectivamente, y requieren el muestreador renoise (el Euler simple produce artefactos "cartoonish" según la model card). El checkpoint DMD2 (1.3B) usa muestreador Euler estándar.

Un detalle técnico relevante es que los DMD se mantienen en float32 nativo para que la fusión de los LoRA de dos pasos (DMD/DMD2) sobre ellos reproduzca exactamente el pipeline de entrenamiento. Además, los bridges exigen el embedding sinusoidal de timestep original de Wan, activado automáticamente por `official_sinusoidal: true` en la configuración. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de vídeo texto-a-vídeo en 4 pasos de inferencia (4-NFE) sobre la rejilla rectified-flow (shift 5.0).
- Producción de vídeos de 81 fotogramas a 480×832 píxeles y 16 fps.
- Generación autónoma con pesos completos del transformer Wan2.1 (sin necesidad de LoRA).
- Servir como backbone de fusión para los LoRA de dos pasos DMD/DMD2 del repositorio VisualGenMi/StepBridge-2step-LoRA.
- Compatibilidad con el ecosistema diffusers/transformers/safetensors.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni visión en la información disponible.

## Casos de uso

- Generación rápida de clips de vídeo para prototipado creativo: con solo 4 pasos de inferencia (4-NFE), el modelo permite iterar sobre prompts y obtener clips de 81 fotogramas a 480×832 en segundos en GPUs adecuadas, lo que acelera el ciclo de exploración visual.
- Generación de vídeo en GPUs de consumo: la variante DMD2 de 1.3B (2.8 GB en bfloat16) cabe en GPUs consumer, lo que permite ejecutar text-to-video localmente sin infraestructura de datacenter.
- Base para destilación a dos pasos: los bridges sirven como backbone sobre el que se fusionan los LoRA DMD/DMD2 de dos pasos, permitiendo construir pipelines de generación aún más rápidos (2-NFE) manteniendo la fidelidad del pipeline de entrenamiento (float32 bit-exacto en DMD).
- Integración en pipelines de producción de vídeo corto: el formato de salida fijo (81 frames, 480×832, 16 fps) encaja en flujos automatizados de generación de clips para redes sociales o publicidad, donde la latencia baja es crítica.
- Investigación en destilación de difusión: los tres checkpoints permiten comparar DMD frente a DMD2 y 1.3B frente a 14B en el mismo marco de 4 pasos, útil para estudios de eficiencia y calidad.
- Evaluación de muestreadores: la distinción entre renoise (DMD) y Euler (DMD2) permite estudiar el impacto del muestreador en la calidad de vídeo destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante DMD2 de 1.3B en bfloat16 (2.8 GB de pesos) requiere aproximadamente 6-8 GB de VRAM incluyendo activaciones y el pipeline de vídeo; la variante DMD de 1.3B en float32 (5.5 GB de pesos) requiere del orden de 10-12 GB; la variante DMD de 14B en float32 (54 GB en dos shards) requiere múltiples GPUs o una GPU de 80 GB con offloading.
- GPU recomendadas: la 14B en float32 necesita A100/H100 de 80 GB o sharding multi-GPU; las variantes de 1.3B funcionan en RTX 4090 (24 GB) y, con cuantización u offloading, en GPUs consumer de 12-16 GB.
- Cabe en GPU consumer: sí para las variantes de 1.3B (DMD2 en bfloat16 es la más ligera); la 14B no cabe en una sola GPU consumer.
- Opciones de despliegue: el repositorio incluye `infer.py` con dependencias torch, diffusers, transformers, safetensors, huggingface_hub, av y ftfy; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión).
- Latencia y throughput estimados: no disponibles; la model card solo indica 4-NFE por generación.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de inferencia | Contexto/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StepBridge-4step-bridge (DMD/DMD2) | 1.3B / 14B | 4-NFE | Vídeo 81 frames, 480×832, 16 fps | apache-2.0 | Hugging Face (VisualGenMi) |
| Wan2.1-T2V-1.3B / 14B (base) | 1.3B / 14B | Multi-paso (decenas de NFE) | Vídeo texto-a-vídeo | apache-2.0 | Hugging Face (Wan-AI) |
| StepBridge-2step-LoRA | LoRA sobre 1.3B/14B | 2-NFE | Vídeo texto-a-vídeo | no disponible en la información | Hugging Face (VisualGenMi) |

La comparativa se limita a la familia Wan2.1 y sus derivados StepBridge, ya que no se proporcionan datos de otros modelos de difusión de vídeo en la información disponible.

## Limitaciones y advertencias

- Los checkpoints DMD requieren obligatoriamente el muestreador renoise; usar Euler simple produce resultados "cartoonish" según la model card.
- Los bridges exigen el embedding sinusoidal de timestep original de Wan; si no se activa `official_sinusoidal: true`, la inferencia no es correcta.
- La variante DMD de 14B se distribuye en dos shards fp32 (54 GB); el código de inferencia debe fusionarlos a partir del index, lo que añade complejidad y requisitos de memoria.
- La salida está fijada a 81 fotogramas, 480×832 y 16 fps; no se documenta flexibilidad de resolución o duración.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Los idiomas soportados no están documentados; los ejemplos usan prompts en inglés.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones heredadas de Wan2.1 base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- La fecha de creación (2026-11-30) y la cita con año 2027 indican que el material es muy reciente; puede faltar documentación y soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/VisualGenMi/StepBridge-4step-bridge
- LoRA de dos pasos: https://huggingface.co/VisualGenMi/StepBridge-2step-LoRA
- Proyecto StepBridge: https://pixctrol.github.io/StepBridge/
- Base Wan2.1 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Base Wan2.1 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
