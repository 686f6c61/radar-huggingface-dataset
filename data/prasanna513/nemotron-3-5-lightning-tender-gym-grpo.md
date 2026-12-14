# prasanna513/nemotron-3.5-lightning-tender-gym-grpo

## Resumen

Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado originalmente por NVIDIA, con 31.577.940.288 parámetros totales en pesos completos según los metadatos del Hub. Esta ficha concreta, publicada por el usuario prasanna513, es un ajuste fino del modelo base de NVIDIA realizado para la competición White Circle Halo (track `ft-nemotron`), orientado a tareas de auditoría de licitaciones (tender gym) mediante un pipeline de dos etapas: SFT con LoRA y posterior GRPO offline con máscara de asistente.

El modelo resuelve el problema de alinear un modelo base generalista con un dominio muy específico de evaluación de integridad documental en procesos de licitación, empleando recompensas de política `audit_integrity` de White Circle y verificación cruzada con modelos externos (Qwen3.8-27B como juez y DeepSeek-V4.1-Flash como auditor). La relevancia actual radica en que demuestra un flujo completo de post-entrenamiento reproducible (SFT + RL offline) sobre una arquitectura MoE de gran tamaño, con evaluación abierta mediante juez automático.

La arquitectura subyacente es `nemotron_h` (híbrida, según el tag del Hub), con un total de 31.577.940.288 parámetros en pesos completos. El repositorio ocupa 126,3 GB en formato safetensors BF16. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni la composición exacta del dataset de entrenamiento más allá de las referencias a Verran Tender Gym.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nemotron_h (híbrida, según tag del Hub) |
| Parámetros totales | 31.577.940.288 |
| Parámetros activos | no disponible (el nombre indica A3B, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (BF16, merged) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un modelo de arquitectura híbrida etiquetada como `nemotron_h` en el Hub. El ajuste se realizó con Halo 1.3.1 sobre el dataset Verran Tender Gym, en dos etapas. La primera etapa consistió en un SFT con LoRA de 5 épocas y 45 pasos (revisión `ep4`), ejecutado sobre 4 GPUs H200 y fusionado posteriormente en BF16. La segunda etapa aplicó GRPO offline con máscara de asistente durante 2 épocas y 44 pasos sobre 720 rollouts con doble puntuación, usando pérdida DAPO y ventajas normalizadas por cuantiles, también fusionado en BF16.

Las recompensas provienen de la política `audit_integrity` de White Circle (entorno `4cfb4ea6-8334-402c-bced-8b95b50beafd`), con calificación mediante Nebius Token Factory usando `Qwen/Qwen3.8-27B` como juez y verificación cruzada de auditoría con Baseten y `deepseek-ai/DeepSeek-V4.1-Flash`. El pipeline combina SFT supervisado con RL offline, una innovación relevante porque permite optimizar recompensas de dominio sin necesidad de un entorno interactivo en línea durante el entrenamiento.

## Capacidades

- Generación de texto y razonamiento en el dominio de auditoría de licitaciones (tender gym).
- Evaluación de integridad documental mediante la política `audit_integrity` de White Circle.
- Detección de señales de alarma (false alarm) y cálculo de recall en tareas de auditoría.
- Razonamiento multi-paso orientado a la evaluación de licitaciones (entrenado con GRPO sobre rollouts).
- Capacidades generales heredadas del modelo base Nemotron-3.5-Lightning-30B-A3B (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Modo thinking, visión o audio: no disponible en la información.

## Casos de uso

- Auditoría automatizada de licitaciones: el modelo evalúa documentos de licitación y detecta inconsistencias o señales de fraude, usando la política `audit_integrity` con la que fue entrenado, lo que lo hace adecuado para triaje previo en departamentos de contratación pública.
- Verificación cruzada de integridad documental: puede integrarse como primer filtro en pipelines donde un segundo modelo (por ejemplo, DeepSeek-V4.1-Flash) actúa como auditor de contraste, tal como se usó durante el entrenamiento.
- Revisión de pliegos y ofertas en procesos de compra: el ajuste sobre Verran Tender Gym lo orienta a identificar discrepancias entre requisitos y propuestas, reduciendo el trabajo manual de revisión.
- Generación de informes de auditoría estructurados: el modelo puede producir evaluaciones con métricas de recall y falsas alarmas, útiles para paneles de control de integridad.
- Investigación en RL offline aplicado: sirve como referencia reproducible de un pipeline SFT + GRPO offline con pérdida DAPO y ventajas normalizadas por cuantiles para experimentos de alineamiento.
- Evaluación comparativa de post-entrenamiento: útil para estudiar el impacto de recompensas de dominio frente al modelo base, dado que la model card publica métricas F1/F2, recall y false alarm del base frente a las etapas SFT y GRPO.
- Despliegue en entornos con GPUs de datacenter: al publicarse en BF16 fusionado, puede servirse con frameworks estándar de inferencia para modelos de 30B+ en hardware de alta gama (ver sección de hardware).

## Benchmarks y rendimiento

Evaluación con juez abierto `Qwen/Qwen3.8-27B-FP8` sobre 64 tareas de test reservadas × 4 intentos = 256 episodios por semilla:

| Modelo | Semillas | F2 medio | F1 medio | Recall | False alarm | Natural-Mix Score |
|---|---:|---:|---:|---:|---:|---:|
| Base (`NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`) | 3 | 0,1590 | 0,1240 | 19,57% | 54,87% | -0,7400 |
| Etapa 1 SFT (`@v1-nemotron-lightning-sft`) | 1 | 0,4070 | 0,3250 | 48,90% | 42,10% | -0,3570 |
| Etapa 2 GRPO offline + White Circle (`@v1-nemotron-lightning-offline-grpo`) | 3 | 0,4293 | 0,3350 | 52,90% | 45,13% | -0,3133 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,58 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 80 GB.
- Cuantización: no se publican versiones GGUF ni cuantizadas en el repositorio; para reducir VRAM habría que cuantizar el modelo uno mismo (por ejemplo, a 8 bits o 4 bits), lo que reduciría el requisito a ~32 GB o ~16 GB respectivamente, a costa de posible pérdida de calidad.
- GPUs recomendadas: A100 80 GB, H100 80 GB, H200 (usadas durante el entrenamiento). Para consumer GPU, una RTX 4090 de 24 GB no permite cargar el modelo en BF16; sería necesario cuantizar a 4 bits (ajustado, ~16 GB) o usar descarga parcial en CPU.
- Opciones de despliegue: vLLM, TGI o llama.cpp (este último requiere conversión a GGUF, no disponible en el repo). El formato safetensors BF16 es compatible con transformers y vLLM.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Nemotron-3.5-Lightning-30B-A3B, tender gym GRPO) | 31,58 B | no disponible | F2 0,4293 (juez Qwen3.8-27B) | openmdw-1.1 | Hugging Face (repo de terceros) |
| Base `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` | 31,58 B | no disponible | F2 0,1590 (mismo juez) | openmdw-1.1 | Hugging Face (NVIDIA) |
| `Qwen/Qwen3.8-27B` (usado como juez) | 27 B | no disponible | no disponible | no disponible | Hugging Face |
| `deepseek-ai/DeepSeek-V4.1-Flash` (usado como auditor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa más relevante es contra el modelo base de NVIDIA: el ajuste multiplica por ~2,7 el F2 medio (0,1590 → 0,4293) y eleva el recall de 19,57% a 52,90%, a costa de una ligera mejora en false alarm (54,87% → 45,13%, sigue siendo alto). No se dispone de datos de benchmarks estándar para comparar con otros modelos de 30B.

## Limitaciones y advertencias

- Tasa de falsas alarmas elevada: 45,13% en la evaluación con juez, lo que implica que casi la mitad de las alertas de integridad son incorrectas; no apto como único filtro en producción.
- Especialización estrecha: el ajuste está orientado al dominio de licitaciones (Verran Tender Gym); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base y el ajuste con RL pueden generar justificaciones plausibles pero incorrectas en auditorías.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; no se confirman idiomas soportados ni longitud de contexto.
- Licencia openmdw-1.1: es una licencia "other"; deben revisarse los términos en https://openmdw.ai/license/1-1/ antes de uso comercial, y respetar las condiciones del modelo base de NVIDIA.
- Repositorio de terceros con 0 descargas y 0 likes: no hay validación comunitaria independiente; las métricas provienen del propio autor.
- El pipeline de evaluación usa modelos juez externos (Qwen3.8-27B, DeepSeek-V4.1-Flash); los resultados pueden no ser reproducibles sin acceso a esos servicios.
- Pesos en BF16 (126,3 GB de repo): el despliegue requiere hardware de datacenter o cuantización manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prasanna513/nemotron-3.5-lightning-tender-gym-grpo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup de la competición: https://huggingface.co/spaces/prasanna513/verran-tender-gym-nemotron-writeup
- Dataset Verran Tender Gym: https://huggingface.co/datasets/narangankit86/verran-tender-gym-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
