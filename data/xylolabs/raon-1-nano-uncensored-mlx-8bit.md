# Xylolabs/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano Uncensored MLX 8-bit es una cuantización de 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, con las capas de rechazo eliminadas mediante técnicas de abliteración y sin el bloque MTP. Lo publica la cuenta Xylolabs (los pesos BF16 de referencia proceden de hletrd/Raon-1-nano-Uncensored) y está pensado exclusivamente para inferencia con `mlx-lm` en hardware Apple Silicon.

El modelo resuelve el caso de uso de ejecutar un LLM conversacional de tamaño nano localmente en Mac, con un peso de 3,36 GB, manteniendo una divergencia KL baja (0,0062 en Wiki, 0,0164 en Chat) y un 94,83 %-95,27 % de acuerdo top-1 frente a los pesos BF16 originales. La abliteración reduce la tasa de rechazo a 1,0 % en HarmBench-200 y 0,0 % en Alpaca-100 con el modo de razonamiento desactivado, con una degradación mínima en benchmarks estándar (MMLU -0,04 pp, GSM8K sin cambios en flex).

Es relevante ahora porque demuestra que la cuantización MLX de 8 bits conserva fidelidad numérica suficiente para modelos pequeños y porque elimina las restricciones de contenido del modelo base, algo útil para investigación en seguridad, red teaming y evaluación de sesgos sin las trabas del alignment convencional. El contexto declarado internamente en la evaluación es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family Raon-1, variante nano); sin bloque MTP |
| Parametros totales | no disponible (el recuento no está verificado en la model card) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8192 tokens (usado en lm-evaluation-harness con `max_len=8192`) |
| Tipos de cuantizacion | 8 bits en formato MLX (repo de 3,4 GB; build de 3,36 GB) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tarea | text-generation / conversational |
| Modelo base | KRAFTON/Raon-1-nano (finetune) |
| Repo en HF | https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit |
| Descargas / likes | 411 / 0 |
| Creado / actualizado | 2026-11-26 / 2026-12-24 |
| Cuantiza desde | hletrd/Raon-1-nano-Uncensored (BF16) |

## Arquitectura y entrenamiento

El modelo es una variante nano de la familia Raon-1 de KRAFTON, con un transformer estándar del que la model card no detalla número de capas, dimensión oculta ni heads. El checkpoint publicado aquí es una cuantización MLX de 8 bits de los pesos BF16 de hletrd/Raon-1-nano-Uncensored, que a su vez derivan de KRAFTON/Raon-1-nano mediante un proceso de abliteración (eliminación de la dirección de rechazo en los pesos) y la eliminación del bloque MTP (Multi-Token Prediction).

No se ha publicado en la model card la composición del dataset de entrenamiento original, el número de tokens, ni el detalle de si hubo RLHF o DPO. El modo de razonamiento (thinking) está presente en el template de chat y se puede desactivar con `--chat-template-config '{"enable_thinking": false}'`, pero no se especifica cómo fue entrenado dicho comportamiento.

## Capacidades

- Generación de texto en coreano e inglés con foco conversacional.
- Respuesta directa o con razonamiento explícito mediante el modo thinking del chat template (desactivable).
- Peso abliterado: rechazos casi nulos (1,0 % HarmBench-200, 0,0 % Alpaca-100 con thinking off).
- Integración con `mlx-lm` (equivalente a otros modelos MLX en API y CLI).
- Comportamiento consistente con el modelo base en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval (deltas por debajo de -2,22 pp).
- No se documentan tool calling, function calling, capacidades multimodales (visión/audio) ni soporte explícito de agentes multi-paso.

## Casos de uso

- Evaluación de seguridad y red teaming: al presentar tasas de rechazo casi nulas en HarmBench-200 y Alpaca-100, el modelo sirve como generador "sin filtro" en pipelines de test de adversarial robustness, donde los modelos alineados se niegan a producir.
- Investigación de sesgos y comportamiento de abliteración: comparar la salida del modelo uncensored con la del KRAFTON/Raon-1-nano original permite medir el efecto real de la eliminación de la dirección de rechazo en MMLU o IFEval con deltas documentados.
- Chat local en Mac Apple Silicon: 3,36 GB permiten cargar el modelo en un portátil con memoria unificada de 16 GB y responder por CLI con `mlx_lm.generate --trust-remote-code`.
- Generación de texto coreano-inglés para prototipado de asistentes conversacionales bilingües, aprovechando el soporte nativo de ambos idiomas.
- Prototipado de agentes de código mediante el prompt de "Slowstart for humans" que el autor incluye para lanzar el modelo desde un agente LLM; no obstante, la model card no confirma tool calling nativo.
- Razonamiento con y sin thinking mode: la opción `enable_thinking: false` permite alternar entre respuestas directas (más rápidas y baratas) y razonamiento extendido según el caso.
- Benchmark de calidad de cuantización MLX 8-bit: sirve como referencia reproducible (KL 0,0062 Wiki, 0,0164 Chat, top-1 >93 %) para validar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Precisión de la cuantización MLX 8-bit frente a los BF16 originales:

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 8-bit | 3,36 GB | 0,006216 / 94,83 % | 0,016426 / 93,84 % | 0,007997 / 95,27 % | 6/7 (BF16: 6/7) | 1,0 % / 0,0 % |

Capacidad frente al modelo base (lm-evaluation-harness, transformers, greedy, thinking off, `max_len=8192`, BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

## Requisitos de hardware

- Tamaño del repo: 3,4 GB; build MLX 8-bit reportado en 3,36 GB.
- Memoria: al ser MLX y pesos de 8 bits, cabe en memoria unificada de un Mac con 16 GB o superior; no se han publicado cifras exactas de VRAM necesaria.
- GPUs compatibles: exclusivamente Apple Silicon (M1 o posterior), porque la librería `mlx` no ejecuta en CUDA ni ROCm. No se reportan resultados en A100, H100 ni RTX 4090.
- GPU consumer: sí, en Mac con chip Apple; no aplica en GPUs NVIDIA/AMD en este formato.
- Despliegue: `mlx-lm==0.32.2` (con `mlx==0.32.4` y `transformers==5.20.2`) es el camino documentado. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados. El modo thinking off acelera las respuestas al eliminar tokens de razonamiento intermedios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Prestaciones publicadas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-8bit | no disponible | 8192 tokens (usado en eval) | Apache-2.0 | safetensors MLX 8-bit | Vediendo benchmarks arriba; MMLU 59,99 % (base BF16) |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible en esta fuente | no disponible en esta fuente | BF16 | MMLU 60,03 %, GSM8K 54,66 %/75,21 %, ARC-C 54,18 %, HellaSwag 68,30 %, IFEval 77,82 %/83,81 % |
| hletrd/Raon-1-nano-Uncensored | no disponible | no disponible en esta fuente | no disponible en esta fuente | BF16 | Mismos valores únicos que el "Uncensored" de la tabla de capacidad |
| hletrd/Raon-1-nano-Uncensored-MLX-8bit | no disponible | no disponible en esta fuente | no disponible en esta fuente | safetensors MLX 8-bit | Aparece como origen del proceso; el repo reproduce los mismos datos del benchmark |

Para tamaños nano y task-family equivalentes con licencia Apache-2.0 y soporte MLX la información disponible no detalla cifras de otros modelos; por tanto, el fabricante publica solo la comparativa interna base-vs-uncensored.

## Limitaciones y advertencias

- La abliteración sacrifica aproximadamente 2,22 pp en IFEval prompt strict y 0,53 pp en GSM8K strict; el sesgo de refusal cero puede aparecer en evaluaciones que requieran cumplimiento de instrucciones seguras.
- El modelo solo se ha validado en entorno `mlx`/`mlx-lm` sobre Apple Silicon; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, y la licencia Apache-2.0 cubre el checkpoint, pero el uso en producción debe reproducir el procedimiento de carga con `--trust-remote-code`.
- El contexto útil está acotado en 8192 tokens según la evaluación; no hay pruebas publicadas de comportamiento más allá de esa ventana.
- El "uncensored" implica riesgo incrementado de generar contenido dañino o inexacto; es adecuado para investigación, no para despliegues directos a usuarios finales.
- Solo coreano e inglés; no hay soporte de otros idiomas documentado.
- La model card no incluye información sobre tamaño en parámetros ni sobre licencia del modelo base original; a efectos de cumplimiento de Apache-2.0 conviene revisar LICENSE, NOTICE y LICENSES del repo.
- Los benchmarks de capacidad se reportan sobre los pesos BF16 de KRAFTON y hletrd, no sobre la cuantización MLX 8-bit; la evaluación de la cuantización es la tabla de KL/top-1 y refusal.
- No hay evidencia de soporte de tool calling, function calling ni de agentes multi-paso; el prompt de "Slowstart" es para lanzar el modelo desde un agente de código, no una capacidad del modelo.

## Enlaces

- Hugging Face (ficha): https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pesos BF16 uncensored: https://hletrd/Raon-1-nano-Uncensored
- Repo MLX 8-bit citado en la model card: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Benchmark completo: ./BENCHMARKS.md (referenciado en la model card)
- Gráfico KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Gráfico top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
