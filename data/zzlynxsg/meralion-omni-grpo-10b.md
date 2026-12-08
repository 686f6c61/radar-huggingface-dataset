# zzlynxSG/MERaLiON-Omni-GRPO-10B

## Resumen

MERaLiON-Omni-GRPO-10B es un modelo multimodal (visión, vídeo y audio) de aproximadamente 10.783 millones de parámetros, publicado por zzlynxSG como variante "culturalmente alineada" de la familia MERaLiON-Omni. Se construye sobre el backbone audio-lenguaje MERaLiON-2-10B e incorpora un codificador visual heredado de Qwen2.5-Omni-7B, y se afina mediante LoRA (r=8, alpha=32) con Group Relative Policy Optimization (GRPO) de doble recompensa, combinando densidad cultural (λ=0.2) y coherencia multimodal.

El objetivo del modelo es mejorar la percepción y comprensión de matices culturales del sudeste asiático en entradas multimodales, un nicho poco cubierto por los modelos generalistas. Acepta imágenes, vídeo y audio en un único pipeline image-text-to-text y está etiquetado para inglés, chino, indonesio, malayo y tailandés.

Se trata de una release alpha explícitamente orientada a investigación: el autor advierte que no ha recibido entrenamiento a gran escala de seguimiento de instrucciones ni alineamiento de seguridad, que la comprensión de vídeo en lenguas del sudeste asiático es zero-shot y que no es apta para producción. La licencia es research-only, sin uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language-audio; backbone audio-lenguaje MERaLiON-2-10B + codificador visual de Qwen2.5-Omni-7B, ajuste LoRA (r=8, alpha=32) con GRPO |
| Parametros totales | 10.782.995.200 (~10,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh, id, ms, th |
| Licencia | research-only (licencia propia en el repositorio, uso comercial prohibido sin autorización) |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y código auxiliar `mm_utils_mm`) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual procedente de Qwen2.5-Omni-7B (Apache 2.0) con el backbone audio-lenguaje MERaLiON-2-10B (MERaLiON Public Licence), lo que da lugar a una arquitectura multimodal capaz de procesar imagen, vídeo y audio junto con texto. Sobre esa base se aplica un ajuste LoRA de bajo rango (r=8, alpha=32) entrenado con GRPO de doble recompensa: una señal de densidad cultural (con peso λ=0.2) y otra de coherencia multimodal.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO descrito. El autor tampoco especifica innovaciones de decodificación (por ejemplo, decodificación especulativa) ni detalles de atención lineal. La model card subraya que el modelo no ha pasado por entrenamiento a gran escala de seguimiento de instrucciones ni por alineamiento visual general, y que la comprensión de vídeo en lenguas del sudeste asiático es zero-shot.

## Capacidades

- Comprensión y descripción de imágenes, incluyendo elementos culturales.
- Comprensión de vídeo con parámetros configurables de fps y número de frames.
- Procesamiento de audio, incluida la transcripción de voz.
- Generación de texto conversacional multi-turno mediante plantilla de chat.
- Capacidades multilingües en inglés, chino, indonesio, malayo y tailandés.
- Alineamiento cultural específico para contextos del sudeste asiático (objetivo principal del ajuste GRPO).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de generación de código o matemáticas: no documentadas.

## Casos de uso

- Investigación sobre alineamiento cultural: el modelo sirve como banco de pruebas para estudiar cómo el GRPO con recompensa de densidad cultural modifica las respuestas en contextos del sudeste asiático.
- Análisis de imágenes con matiz cultural: describir festividades, indumentaria o símbolos regionales en imágenes, aprovechando el ajuste específico frente a modelos generalistas.
- Transcripción y análisis de audio multilingüe: procesar grabaciones en indonesio, malayo o tailandés para tareas de ASR y comprensión semántica en entornos de investigación.
- Comprensión de vídeo zero-shot: resumir clips cortos (32-64 frames a 2 fps) para estudios exploratorios sobre percepción audiovisual regional.
- Evaluación comparativa de modelos multimodales: usar el modelo como referencia en benchmarks de percepción cultural frente a alternativas generalistas.
- Prototipado académico de asistentes multimodales: construir demos de investigación que integren imagen, vídeo y audio en una sola conversación, siempre en entorno controlado y no comercial.
- Estudio de técnicas de RL aplicadas a modelos multimodales: analizar el efecto del GRPO de doble recompensa sobre la coherencia entre modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 21-22 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para ejecución ajustada y 40-80 GB para contextos y lotes mayores.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia cómoda; RTX A6000 (48 GB) como alternativa profesional.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado; no se documentan cuantizaciones oficiales que reduzcan el footprint.
- Opciones de despliegue: la model card solo documenta `transformers` (4.52.0) con `flash-attn` 2.7.4, `torch` 2.6.0, `torchaudio` 2.6.0, `triton` 3.2.0, CUDA 12.7 y Python 3.10, más el módulo auxiliar `mm_utils_mm` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MERaLiON-Omni-GRPO-10B | ~10,78 B | no disponible | imagen, vídeo, audio, texto | research-only | Hugging Face |
| Qwen2.5-Omni-7B | ~7 B | no disponible en la informacion | imagen, audio, vídeo, texto | Apache 2.0 | Hugging Face |
| MERaLiON-Omni-MM-10B | ~10 B (misma base) | no disponible | imagen, vídeo, audio, texto | no disponible en la informacion | Hugging Face |
| MERaLiON-G4-E4B | no disponible | no disponible | multimodal (según el autor) | no disponible | Hugging Face |

El autor señala explícitamente que MERaLiON-G4-E4B y MERaLiON-S4.5-E2B ofrecen mejor capacidad visual general y seguimiento de instrucciones, al partir de bases ya alineadas y aplicar RL adaptativo tras inyectar capacidades del sudeste asiático.

## Limitaciones y advertencias

- Release alpha de investigación: sin entrenamiento a gran escala de seguimiento de instrucciones ni alineamiento visual general.
- No es apta para producción: no ha pasado por alineamiento de seguridad ni red-teaming; puede generar salidas alucinadas, sesgadas o poco fiables.
- Comprensión de vídeo zero-shot en lenguas del sudeste asiático, con calidad limitada.
- El seguimiento de instrucciones general y la comprensión visual general pueden ser inferiores a los de modelos generalistas.
- Licencia research-only: el uso comercial está prohibido sin autorización explícita.
- Dependencia de código remoto (`trust_remote_code=True`) y de un módulo auxiliar incluido en el repo, lo que añade superficie de riesgo en producción.
- Herencia de licencias upstream: codificador visual bajo Apache 2.0 y backbone audio-lenguaje bajo MERaLiON Public Licence; conviene revisar ambas antes de cualquier uso.
- Idiomas limitados a en, zh, id, ms y th; no se documenta cobertura de castellano.
- Sin datos publicados de benchmarks, contexto máximo ni cuantizaciones, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzlynxSG/MERaLiON-Omni-GRPO-10B
- Licencia del modelo: https://huggingface.co/zzlynxSG/MERaLiON-Omni-GRPO-10B/blob/main/LICENSE
- Demo (vídeo): https://huggingface.co/zzlynxSG/MERaLiON-Omni-GRPO-10B/resolve/main/assets/demo.mp4
- Modelo base multimodal: https://huggingface.co/zzlynxSG/MERaLiON-Omni-MM-10B
- Modelo recomendado por el autor (G4): https://huggingface.co/zzlynxSG/MERaLiON-G4-E4B
- Modelo recomendado por el autor (S4.5): https://huggingface.co/zzlynxSG/MERaLiON-S4.5-E2B
- Codificador visual upstream (Qwen2.5-Omni-7B): https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Licencia del codificador visual: https://huggingface.co/Qwen/Qwen2.5-Omni-7B/blob/main/LICENSE
- Paper de referencia (arXiv:2602.23730): https://arxiv.org/abs/2602.23730
