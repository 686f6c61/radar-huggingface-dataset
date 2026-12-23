# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA es un adaptador LoRA (PEFT) publicado por tenet-lab sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es eliminar el relleno conversacional y los preámbulos aduladores ("slop") de las respuestas del modelo, manteniendo la integridad de las etiquetas think y la alineación de las cabezas V (ssm_out) de GatedDeltaNet. Se distribuye en dos formatos: `adapter_model.safetensors` (PEFT, 9,5 MB) y un LoRA nativo en GGUF F16 (10,1 MB) para `llama.cpp`.

El adaptador está calibrado con una receta de subespacio Lancet (rank=2, capas 16..23, scale=0,35, d_model=2560, 32 capas) y orientado a entornos de borde y compresión de modelos. Según la model card, permite ejecutar el modelo base con el adaptador en 4–6 GB de VRAM o memoria unificada a unos 50–65 tok/s, lo que lo hace adecuado para portátiles y Mac con Apple Silicon. Es relevante porque aborda un problema práctico de despliegue: reducir la verbosidad y la sobre-rechazo (over-refusal) sin degradar el razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; el base usa GatedDeltaNet (SSM híbrido) según la model card |
| Parametros totales | No disponible (adaptador LoRA; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de `llama-server` usa `-c 16384`, pero no se confirma como máximo) |
| Tipos de cuantizacion | No disponible para el adaptador; el base GGUF de referencia se usa en Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors`), GGUF LoRA F16 (`Tenet-Qwen3.5-4B-Terse-Unslop-v4-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 aplicado sobre las capas 16 a 23 del modelo base Qwen/Qwen3.5-4B, con una receta de subespacio Lancet reproducible (`lancet_recipe.json`, scale=0,35, d_model=2560, 32 capas). La model card menciona que el modelo base emplea GatedDeltaNet (SSM) y que el adaptador preserva la alineación de las cabezas V (`ssm_out`), con las 24 cabezas GDN permutadas de forma nativa para `llama.cpp`.

El entrenamiento se asocia a tres datasets del autor: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. La calibración "Atom-Column H23" reporta `anchor_kl = 0,01525` (una reducción del 13,2 % de deriva KL frente a un control de proyección uniforme), un 95,8 % de integridad en las etiquetas think y trazas de deliberación concisas de 20–25 palabras. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con trazas de deliberación concisas (20–25 palabras) mediante etiquetas think.
- Reducción de relleno conversacional y preámbulos aduladores ("terse-unslop").
- Calibración de falsos rechazos (low-overrefusal, false-refusal-calibration).
- Capacidades de visión e image-text-to-text, heredadas del modelo base (pipeline `image-text-to-text`).
- Soporte de codigo y seguridad de aplicaciones (appsec, devsecops) según las etiquetas del repositorio.
- Compatibilidad con `llama.cpp` (LoRA GGUF nativo), vLLM (`--enable-lora`), Transformers + PEFT y LM Studio.
- Apilamiento de múltiples adaptadores LoRA en `llama.cpp` (separados por comas).
- No se documenta explícitamente soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistentes de código en local: el adaptador reduce preámbulos y respuestas verbosas, lo que acelera la lectura de sugerencias en editores y pipelines de CI/CD sobre portátiles con 4–6 GB de VRAM.
- Revisión de seguridad de aplicaciones (AppSec): combinado con el adaptador de parcheo Tenet Edge-4B AppSec Pro v4, puede usarse en flujos DevSecOps para analizar y proponer parches con respuestas concisas.
- Despliegue en borde y Apple Silicon: con 4–6 GB de memoria unificada y 50–65 tok/s, es viable en Mac y portátiles para tareas de asistencia offline.
- Procesamiento de imágenes y texto: al heredar el pipeline image-text-to-text del base, sirve para describir imágenes o responder preguntas sobre capturas en entornos con recursos limitados.
- Generación de SQL en incidentes: el dataset `Tenet-Incident-SQL-RLVR` sugiere uso en consultas SQL para respuesta a incidentes, con salidas breves y directas.
- Servido multi-adaptador con vLLM: permite cargar el adaptador junto al base y servir múltiples variantes LoRA en un mismo despliegue para comparar comportamiento terse frente al base.
- Calibración de rechazos en producción: útil para reducir falsos rechazos en sistemas de atención al cliente o clasificación, manteniendo trazas de razonamiento auditables.

## Benchmarks y rendimiento

La model card reporta métricas de calibración del adaptador, no benchmarks estándar del adaptador en sí:

| Metrica | Valor |
|---|---|
| anchor_kl (H23 Atom-Column) | 0,01525 |
| Reduccion de deriva KL vs control uniforme | 13,2 % |
| Integridad de etiquetas think | 95,8 % |
| Longitud de trazas de deliberacion | 20–25 palabras |

Para el modelo base con el adaptador GGUF asociado (`Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF`), la model card cita un 83,3 %–88,3 % de media macro en GSM8K + HumanEval. No se han publicado resultados de benchmarks adicionales del adaptador LoRA en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4–6 GB en inferencia con el modelo base cuantizado y el adaptador (según la model card).
- GPU recomendadas: no se especifican modelos concretos; el caso de uso citado son portátiles y Mac con Apple Silicon.
- Cabe en GPU de consumo: sí, según la model card, en equipos con 4–6 GB de memoria unificada o VRAM.
- Opciones de despliegue: `llama.cpp` (`llama-server --lora`), vLLM (`--enable-lora --max-lora-rank 16`), Transformers + PEFT, LM Studio, Ollama y PocketPal (para el build GGUF asociado).
- Latencia y throughput estimados: aproximadamente 50–65 tok/s en portátiles y Apple Silicon según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA | Adaptador LoRA sobre base 4B | No disponible | 95,8 % integridad think; 83,3 %–88,3 % macro GSM8K+HumanEval (build GGUF asociado) | Apache-2.0 | Hugging Face (PEFT + GGUF LoRA) |
| Qwen/Qwen3.5-4B (base) | 4B (no verificado) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF | Build GGUF del mismo base | No disponible | 83,3 %–88,3 % macro GSM8K+HumanEval | Apache-2.0 | Hugging Face (2,44–4,29 GiB) |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (adaptadores de estilo o calibración sobre modelos de 4B).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no modifica el conocimiento del base.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto máximo no se confirma (el ejemplo usa 16 384 tokens).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B, no detallada aquí.
- El adaptador está calibrado para las capas 16..23 y rank=2; su efecto puede variar fuera de ese rango o al combinarse con otros adaptadores.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Algunas etiquetas (appsec, devsecops, vision) provienen de metadatos del autor y no están respaldadas por benchmarks detallados en la información disponible.
- La fecha de creación (2026-12-06) y el DOI de Zenodo indican un proyecto reciente; la madurez y el soporte comunitario (0 likes, 105 descargas) son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build GGUF asociado: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
