# VisualGenMi/StepBridge-4step-bridge

## Resumen

StepBridge-4step-bridge es un repositorio de pesos publicado por VisualGenMi que contiene tres generadores de vídeo texto-a-vídeo de cuatro pasos de difusión (4-NFE), destilados a partir de los modelos Wan2.1 de Alibaba. El repositorio no entrena un modelo nuevo desde cero: distribuye checkpoints completos del transformer Wan2.1 (variantes de 1.3B y 14B parámetros) sometidos a destilación por matching de distribución (DMD y DMD2), de modo que cada uno genera un vídeo completo en solo cuatro evaluaciones del modelo de difusión, frente a las decenas que requiere el muestreo estándar.

El artefacto cumple una doble función. Por un lado, cada puente (bridge) es utilizable de forma autónoma como generador de pocos pasos. Por otro, sirve de base de fusión para los LoRA de dos pasos publicados en el repositorio hermano StepBridge-2step-LoRA, que son adaptadores relativos a estos puentes y no al Wan base original. Esa dependencia hace que el repositorio sea relevante para quien quiera reproducir el pipeline completo de destilación descrito en el artículo asociado.

Los pesos se publican con licencia Apache 2.0, en formato safetensors, con un tamaño total de repositorio de 65,7 GB. La generación se realiza sobre la rejilla de flujo rectificado con shift 5.0 y produce vídeos de 81 fotogramas a 480×832 píxeles y 16 fps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (Wan2.1) con destilación de trayectoria (DMD/DMD2) |
| Parametros totales | 1.3B (variantes `dmd-wan2.1-1.3b-4step` y `dmd2-wan2.1-1.3b-4step`); 14B (variante `dmd-wan2.1-14b-4step`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-vídeo, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en fp32 (DMD) y bfloat16 (DMD2) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; idiomas no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `stepbridge_config.json`; la variante 14B en dos shards fp32 con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es el transformer de difusión Wan2.1 en sus variantes de 1.3B y 14B parámetros, que opera sobre flujo rectificado (rectified flow) con shift 5.0. Sobre esa base, VisualGenMi aplica destilación de trayectoria y de distribución: las variantes DMD usan el muestreador *renoise* y se conservan en precisión float32 nativa para que la fusión posterior de LoRA reproduzca de forma bit-exacta el pipeline de entrenamiento; la variante DMD2 usa muestreador Euler simple y se distribuye en bfloat16 con el espacio de nombres de diffusers. Todos los puentes requieren la incrustación sinusoidal de timestep del Wan original, que el código de inferencia activa automáticamente mediante el flag `official_sinusoidal: true` en sus configuraciones.

El artículo de referencia se titula "Unifying Trajectory and Distribution Supervision for Efficient Two-Step Diffusion Generation" (Song et al., 2027) y describe la unificación de supervisión de trayectoria y de distribución para generación de difusión eficiente en dos pasos; los puentes de cuatro pasos son el sustrato sobre el que se construyen los estudiantes de dos pasos. No se detallan en la información disponible el número de tokens, la composición del dataset de destilación ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo en cuatro pasos de difusión (4-NFE) con resolución 480×832 y 81 fotogramas a 16 fps.
- Generación autónoma: cada puente es un checkpoint completo de pesos Wan2.1 utilizable sin los LoRA de dos pasos.
- Base de fusión para los LoRA DMD/DMD2 de dos pasos del repositorio `VisualGenMi/StepBridge-2step-LoRA`.
- Muestreo sobre rejilla de flujo rectificado con shift 5.0.
- Dos muestreadores según variante: *renoise* para los puentes DMD (Euler simple produce resultados caricaturescos) y Euler simple para el puente DMD2.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento, por tratarse de un modelo de generación de vídeo.

## Casos de uso

- Generación rápida de vídeo en producción: con solo cuatro evaluaciones del modelo, el puente de 1.3B permite generar clips de 81 fotogramas en segundos en una GPU moderna, adecuado para previsualizaciones o prototipado de guiones gráficos.
- Iteración creativa en estudio: la variante DMD2 de 1.3B (2,8 GB en bfloat16) cabe en GPUs de consumo y permite probar prompts de vídeo de forma interactiva sin infraestructura dedicada.
- Generación de vídeo de mayor calidad con la variante de 14B: para piezas finales donde la fidelidad visual importa, el puente de 14B en dos shards fp32 ofrece la capacidad del Wan2.1 grande con coste de muestreo reducido.
- Reproducción de investigación: sirve como base de fusión bit-exacta para validar los LoRA de dos pasos del repositorio hermano, útil para investigadores que replican el pipeline de destilación.
- Aumento de datos sintéticos de vídeo: generación por lotes de clips cortos para entrenar modelos de vídeo o de visión por computador, con coste de inferencia bajo gracias a los cuatro pasos.
- Integración en pipelines de difusión personalizados: al distribuirse con configuración explícita (`stepbridge_config.json`) y muestreador declarado, se puede conectar a frameworks basados en diffusers para tareas de edición o condicionamiento adicional.
- Demostraciones y aplicaciones web: el tamaño reducido de la variante 1.3B DMD2 facilita desplegar demos de texto-a-vídeo en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante `dmd2-wan2.1-1.3b-4step` ocupa 2,8 GB en bfloat16 y es la más ligera; la variante `dmd-wan2.1-1.3b-4step` ocupa 5,5 GB en float32; la variante `dmd-wan2.1-14b-4step` ocupa 54 GB en dos shards fp32.
- GPU recomendadas: la variante de 1.3B DMD2 cabe en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090); la variante de 1.3B DMD en fp32 requiere al menos 8 GB; la variante de 14B en fp32 requiere GPUs de datacenter (A100 80 GB, H100 80 GB) o inferencia con sharding.
- Cabe en GPU de consumo: sí para las variantes de 1.3B; la de 14B no en su precisión nativa.
- Opciones de despliegue: el código de inferencia oficial (`infer.py`) usa torch, diffusers, transformers, safetensors, huggingface_hub, av y ftfy; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por diseño, cuatro evaluaciones del transformer por vídeo de 81 fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Resolucion / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StepBridge-4step-bridge (DMD2 1.3B) | 1.3B | 4 | 480×832, 81 frames, 16 fps | Apache 2.0 | Hugging Face |
| StepBridge-4step-bridge (DMD 14B) | 14B | 4 | 480×832, 81 frames, 16 fps | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-1.3B (base) | 1.3B | decenas (estandar) | 480×832, 81 frames | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-14B (base) | 14B | decenas (estandar) | 480×832, 81 frames | Apache 2.0 | Hugging Face |

La comparación directa con otros modelos destilados de pocos pasos (por ejemplo, variantes de destilación de otros modelos de vídeo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Wan2.1, hereda los sesgos del dataset de entrenamiento original, no descritos aquí.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir contenido incoherente o físicamente implausible, especialmente en prompts ambiguos.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados; la calidad con prompts en idiomas distintos del inglés no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Wan2.1 y de los datasets de destilación.
- Dependencia del muestreador: los puentes DMD requieren el muestreador *renoise*; usar Euler simple produce resultados caricaturescos, según la model card.
- Dependencia de la incrustación sinusoidal original: los puentes no funcionan correctamente sin la incrustación de timestep sinusoidal del Wan original (`official_sinusoidal: true`).
- Precisión fp32 en las variantes DMD: el uso de float32 para reproducibilidad bit-exacta eleva los requisitos de VRAM frente a alternativas en bfloat16.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-11-30) y artículo de 2027: metadatos que conviene verificar antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/VisualGenMi/StepBridge-4step-bridge
- LoRA de dos pasos: https://huggingface.co/VisualGenMi/StepBridge-2step-LoRA
- Página del proyecto: https://visualgenmi.github.io/StepBridge-Page/
- Modelo base Wan2.1 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Modelo base Wan2.1 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
