# orca-zhang/SonicJev-4B

## Resumen

SonicJev-4B es un modelo de decisión multimodal y enrutamiento de herramientas (tool-routing) de 4.205.751.296 parámetros, desarrollado por orca-zhang. Se trata de un modelo destilado a partir de Cloudflare/clef-2 (57B) sobre un backbone Qwen3.5-4B y comprimido mediante cuantización de precisión mixta guiada por sensibilidad ARQ (Sensitivity-Guided Mixed-Precision Quantization). Forma parte de la serie SonicJev Multimodal Decision, que incluye variantes de 0.8B, 2B y 4B.

El modelo está diseñado para entornos de edge computing y despliegue en dispositivos con recursos limitados, donde se necesita un modelo compacto capaz de tomar decisiones y enrutar llamadas a herramientas en una sola pasada (single-pass). Su distribución principal es en formato GGUF cuantizado (plan IQ2_XS, 2.65 bpw), con un archivo de pesos de 1784.1 MiB y un proyector multimodal (mmproj) de 641.3 MiB, lo que facilita su ejecución con llama.cpp y servidores compatibles.

Es relevante ahora porque propone una alternativa de muy bajo coste computacional para tareas de decisión y routing multimodal, un nicho habitualmente cubierto por modelos mucho más grandes. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B) con proyector multimodal; destilado de Cloudflare/clef-2 (57B) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con plan ARQ IQ2_XS (2.65 bpw); mmproj en f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal) y mmproj f16 (proyector multimodal) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Qwen3.5-4B de arquitectura transformer, al que se añade un proyector multimodal (mmproj) para procesar entradas visuales. El entrenamiento se basa en destilación desde Cloudflare/clef-2, un modelo de 57B, hacia el backbone de 4B. Posteriormente, los pesos se comprimen mediante ARQ Sensitivity-Guided Mixed-Precision Quantization, una técnica que asigna precisión de forma diferenciada según la sensibilidad de cada capa, logrando un plan de cuantización IQ2_XS de 2.65 bits por peso (bpw).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. La model card menciona que el modelo está optimizado para inferencia en una sola pasada (single-pass) y para tareas de decisión y routing.

## Capacidades

- Generación de texto y toma de decisiones en una sola pasada (single-pass decision).
- Enrutamiento de herramientas (tool-routing): selección de la herramienta o función adecuada ante una consulta.
- Procesamiento multimodal: clasificación y decisión sobre entradas visuales (evaluado en beans y cifar10).
- Clasificación general de texto (evaluado en ag_news y sst2).
- Capacidades conversacionales (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se menciona soporte explícito de tool calling en formato estándar, agentes multi-paso, thinking mode ni capacidades de audio.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo selecciona qué función o API invocar ante una consulta del usuario, ejecutándose en dispositivos edge gracias a su tamaño de 1784.1 MiB en GGUF.
- Clasificación de texto en producción: tareas de categorización (como las evaluadas en ag_news y sst2) con un modelo de 4B cuantizado a 2.65 bpw, adecuado para servidores con poca VRAM.
- Decisión visual en edge: clasificación de imágenes (beans, cifar10) mediante el proyector multimodal de 641.3 MiB, para aplicaciones de inspección o filtrado en dispositivos con recursos limitados.
- Servidor de inferencia local con llama.cpp: despliegue mediante `llama-server` con `--embedding` y `-ngl 99`, integrándose en pipelines locales de decisión.
- Filtrado y pre-clasificación en pipelines de datos: uso del modelo como primera etapa de decisión antes de invocar modelos mayores, reduciendo coste computacional.
- Prototipado rápido de agentes de decisión: al ser destilado de un modelo de 57B, permite experimentar con routing multimodal sin infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados medidos en benchmarks no vistos (held-out), según la model card:

| Modelo | Base | Cuantización ARQ | Tamaño GGUF | Tamaño mmproj | Tool-Route (eval.json) | Decisión general (ag_news+sst2) | Decisión visual (beans+cifar10) |
|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | Qwen3.5-0.8B | IQ3_XS (3.55 bpw) | 448.2 MiB | 195.5 MiB | 6/11 (54.5%) | 17/20 (85.0%) | 20/20 (100.0%) |
| SonicJev-2B | Qwen3.5-2B | IQ2_XS (2.75 bpw) | 902.5 MiB | 637.3 MiB | 7/11 (63.6%) | 16/20 (80.0%) | 19/20 (95.0%) |
| SonicJev-4B | Qwen3.5-4B | IQ2_XS (2.65 bpw) | 1784.1 MiB | 641.3 MiB | 7/11 (63.6%) | 15/20 (75.0%) | 19/20 (95.0%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.8 GiB para el modelo GGUF (1784.1 MiB) más 641.3 MiB del mmproj, en torno a 2.5 GiB en total si se cargan ambos en memoria.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--embedding`), y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tool-route) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonicJev-4B | 4.205.751.296 | No disponible | 7/11 (63.6%) | Apache 2.0 | Hugging Face (GGUF) |
| SonicJev-2B | No disponible | No disponible | 7/11 (63.6%) | Apache 2.0 | Hugging Face (GGUF) |
| SonicJev-0.8B | No disponible | No disponible | 6/11 (54.5%) | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de decisión destilado, su fiabilidad en tareas abiertas de generación no está documentada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el rendimiento en tool-routing es moderado (7/11, 63.6%) y la decisión general en el modelo de 4B (75.0%) es inferior a la de la variante de 0.8B (85.0%), lo que sugiere que el modelo mayor no siempre rinde mejor en todas las tareas. La cuantización agresiva (2.65 bpw) puede degradar la calidad frente a pesos completos. No hay información sobre estabilidad en producción ni sobre el formato exacto de las salidas de decisión.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
