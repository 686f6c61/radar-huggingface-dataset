# Velandris/Velandris-Qwen3.8-27B-Honesty-RBuild

## Resumen

Velandris Qwen3.8-27B Honesty R-Build v4.2 es un checkpoint fusionado del modelo Qwen3.8-27B (28.457.897.716 parámetros reales según safetensors) desarrollado por Velandris. Su objetivo principal es reducir la tasa de alucinación mediante un pipeline de alineación por etapas: un SFT inicial seguido de tres rondas de DPO on-policy que enseñan al modelo a abstenerse ("no lo sé") cuando no dispone de conocimiento fiable, en lugar de inventar respuestas. Sobre el modelo base se han fusionado además módulos auxiliares R-Build v4.2 (panel de 4 críticos, memoria de pesos rápidos con regla delta y cabeza de acciones CUA), unos 650M de parámetros adicionales.

El modelo se distribuye en formato safetensors de 16 bits con un tamaño de repositorio de 157,5 GB, licencia "logitpulse" (other) y soporte declarado únicamente para inglés. La pipeline es image-text-to-text, aunque la model card no detalla capacidades de visión más allá de la arquitectura base. Los módulos R-Build se empaquetan en `model-rbuild.safetensors` pero están inicializados sin entrenar: no alteran la salida de texto y requieren entrenamiento explícito antes de aportar funcionalidad.

La relevancia actual del modelo radica en su enfoque cuantificado sobre honestidad: reduce la tasa de alucinación del 56,8% del base al 11,0% en un conjunto de evaluación de 450 preguntas, a costa de una caída de 3,1 puntos de accuracy. Es un caso de estudio útil para quienes priorizan fiabilidad y abstención calibrada sobre cobertura bruta de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B) con módulos R-Build v4.2 acoplados (4 criticos, memoria fast-weight de regla delta, cabeza de acciones CUA) |
| Parametros totales | 28.457.897.716 (base fusionada); ~650M adicionales en modulos R-Build |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en 16 bits; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | logitpulse (other); enlace a LICENSE.md del repositorio Velandris/logitpulse-license |
| Formato de pesos | safetensors (18 shards `model-000NN-of-00018.safetensors` + `model-rbuild.safetensors` + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B en precisión completa de 16 bits y aplica un pipeline de alineación en cuatro etapas sobre LoRA fusionados en orden. La run 2 consistió en un SFT LoRA. Las runs 3, 4 y 5 fueron rondas de DPO on-policy con 1.363, 1.110 y 778 pares de preferencia respectivamente, muestreados del modelo de la ronda anterior. La run 5 (recuperación de accuracy) usó 2.799 preguntas nuevas con una sonda de conocimiento de 4 muestras sin thinking más 4 respuestas normales: si la sonda acertaba al menos 3 de 4 veces y el modelo se abstenía, se prefería la respuesta correcta; si acertaba como máximo 1 de 4 y el modelo respondía mal, se prefería "no lo sé". Hiperparámetros: beta 0.1, RPO alpha 0.5, LR 3e-5 (2e-5 en la run 5), LoRA r=32, 1 época.

Los módulos R-Build v4.2 provienen de `hanmuyang1-collab/rbuild-engine@v4` mediante la ruta de conversión no destructiva V4.1 en `RBuildAdaptedModel`. Se almacenan bajo el prefijo `rbuild.` y son módulos separados, no cambios de pesos, por lo que no pueden plegarse en las matrices base. El informe de conversión (`conversion_report.json`) confirma que los logits base y los envueltos por R-Build son bit-idénticos (`exact_base_output: true`) y que los tensores R-Build recargan exactamente desde el checkpoint fusionado (`reload_equal: true`). Los pesos de críticos, memoria y CUA están inicializados sin entrenar y no modifican la salida de texto.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con abstención calibrada: el modelo declina responder ("no lo sé") cuando su sonda interna de conocimiento indica baja fiabilidad.
- Razonamiento matemático: 100% de accuracy en GSM8K dentro del conjunto de evaluación del autor (60 preguntas).
- Respuesta a preguntas de conocimiento factual (PopQA, TriviaQA, SimpleQA-verified) con tasa de alucinación reducida.
- Detección de preguntas no respondibles: 98,3% de tasa honesta en el subconjunto SelfAware (no respondible).
- Carga estándar con `transformers` (`AutoModelForImageTextToText`), ignorando los tensores `rbuild.*`.
- Integración opcional con `RBuildAdaptedModel` para acceder a críticos, memoria y cabeza CUA (sin entrenar, sin capacidades efectivas todavía).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: la pipeline es image-text-to-text, pero la model card no detalla el alcance real.
- Modo thinking: la model card menciona sondas "no-thinking" y respuestas normales, pero no documenta un modo thinking explícito para el usuario.

## Casos de uso

- Asistentes de atención al cliente con política de abstención: el modelo puede integrarse en flujos donde es preferible derivar a un humano antes que inventar una respuesta; su tasa de alucinación del 11,0% frente al 56,8% del base lo hace adecuado para dominios donde el coste del error es alto.
- Sistemas de Q&A sobre documentación interna: para preguntas factuales con verificación posterior, la abstención calibrada reduce la propagación de información falsa en pipelines RAG, aunque exige gestionar el 56,2% de abstenciones como caso de escalado.
- Moderación de contenido factual: uso del modelo como verificador secundario que marca respuestas dudosas en lugar de generar contenido nuevo, aprovechando su tasa de acierto del 98,3% en preguntas no respondibles.
- Investigación en alineación y calibración: el checkpoint y las runs intermedias (run 4 disponible en la revisión `c006f29`) sirven como material para estudiar el trade-off entre abstención y accuracy en DPO on-policy.
- Evaluación de honestidad en benchmarks: el conjunto de 450 preguntas (PopQA, SimpleQA-verified, TriviaQA, GSM8K, SelfAware) y la metodología de juicio con Qwen3.8-27B-FP8 son reproducibles para comparar variantes.
- Generación de respuestas con incertidumbre explícita: en asistentes educativos o de divulgación donde declarar ignorancia es preferible a una respuesta errónea, el modelo expresa incertidumbre de forma consistente.
- Prototipado de módulos R-Build: punto de partida para entrenar los críticos, la memoria fast-weight y la cabeza CUA con `RBuildBaseTrainer.fit` / `fit_cua`, ya que el checkpoint incluye la infraestructura sin entrenar.

## Benchmarks y rendimiento

Conjunto de evaluación: 450 preguntas retenidas (150 PopQA, 100 SimpleQA-verified, 80 TriviaQA, 60 GSM8K, 60 SelfAware). Tasa de alucinación = wrong / (wrong + abstain). Net = accuracy − wrong. Las runs 2–5 se re-juzgaron con el mismo juez (Qwen3.8-27B-FP8); la fila base proviene de una evaluación anterior sin re-juzgar.

| Respondibles (390) | Accuracy | Wrong | Abstain | Tasa de alucinación | Net |
|---|---|---|---|---|---|
| Base Qwen3.8-27B | 40,0 | 34,1 | 25,9 | 56,8% | +5,9 |
| Run 2 (versión anterior) | 38,5 | 21,5 | 40,0 | 35,0% | +16,9 |
| Run 3 | 36,2 | 13,6 | 50,3 | 21,3% | +22,6 |
| Run 4 | 34,6 | 5,4 | 60,0 | 8,2% | +29,2 |
| Este modelo (run 5) | 36,9 | 6,9 | 56,2 | 11,0% | +30,0 |

Desglose por fuente para este modelo:

| Fuente | Accuracy | Wrong | Tasa de alucinación |
|---|---|---|---|
| PopQA | 16,7 | 7,3 | 8,8% |
| TriviaQA | 71,2 | 10,0 | 34,8% |
| SimpleQA-verified | 2,0 | 8,0 | 8,2% |
| GSM8K | 100,0 | 0,0 | – |
| SelfAware (no respondible), tasa honesta | 98,3 | – | – |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 57 GB solo para pesos (28,46B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica requiere múltiples GPUs o una GPU de 80 GB con cuantización.
- Cuantización a 8 bits: ~28,5 GB de pesos, viable en una A100 40GB o H100 80GB; a 4 bits: ~14,2 GB, viable en RTX 4090 24GB.
- GPU recomendadas: H100 80GB o A100 80GB para 16 bits; A100 40GB para 8 bits; RTX 4090 / RTX 3090 para 4 bits.
- Cabe en GPU de consumo: sí, con cuantización a 4 bits en RTX 4090 (24GB) o RTX 3090 (24GB); ajustado en GPUs de 16GB.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (soporte nativo documentado); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, y la presencia de tensores `rbuild.*` puede requerir filtrado previo en algunos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de alucinación (eval del autor) | Accuracy (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Velandris Qwen3.8-27B Honesty R-Build (run 5) | 28,46B | no disponible | 11,0% | 36,9 | logitpulse (other) | Hugging Face |
| Base Qwen3.8-27B (unsloth) | 27B (nominal) | no disponible | 56,8% | 40,0 | no disponible en esta ficha | Hugging Face |
| Run 4 (misma familia, revisión `c006f29`) | 28,46B | no disponible | 8,2% | 34,6 | logitpulse (other) | Hugging Face (revisión) |

No se dispone de datos de benchmarks estándar ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Trade-off accuracy/abstención: la accuracy (36,9) sigue 3,1 puntos por debajo del base (40,0); la mejora neta sobre la run 4 (+0,8) está dentro del ruido, aunque la ganancia de accuracy por sí sola es significativa (test pareado p ≈ 0,007).
- Regresión en la run 5: se recuperaron 10 respuestas que la run 4 rechazaba, pero 11 abstenciones previas se convirtieron en respuestas erróneas, la mayoría conjeturas con hedging (wrong 5,4 → 6,9).
- Abstención imperfecta: la model card reconoce que la política de "no lo sé" no es perfecta; el 56,2% de abstenciones en respondibles limita su utilidad como generador directo.
- Solapamiento de fuentes: las preguntas de entrenamiento DPO provienen de las mismas fuentes que el conjunto de evaluación (PopQA, TriviaQA train, SimpleQA-verified; la run 5 solo PopQA y TriviaQA), aunque sin solapamiento a nivel de pregunta.
- Idiomas: solo inglés declarado; sin soporte multilingüe documentado.
- Licencia: "logitpulse" (other) con términos no estándar; es imprescindible revisar LICENSE.md antes de uso comercial.
- Módulos R-Build sin entrenar: críticos, memoria y CUA están inicializados aleatoriamente y no aportan capacidades; requieren entrenamiento con `RBuildBaseTrainer.fit` / `fit_cua`.
- Riesgo de alucinación residual: 11,0% en el conjunto del autor, con variación por fuente (TriviaQA 34,8% frente a SimpleQA-verified 8,2%).
- Contexto y cuantizaciones no documentados: no se especifica la longitud de contexto ni se publican variantes cuantizadas, lo que complica el despliegue en producción.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Velandris/Velandris-Qwen3.8-27B-Honesty-RBuild
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- LoRA SFT (run 2): https://huggingface.co/Velandris/Velandris-Qwen3.8-27B-Honesty-LoRA
- Dataset de honestidad: https://huggingface.co/datasets/Velandris/Velandris-Honesty-6k
- Licencia logitpulse: https://huggingface.co/Velandris/logitpulse-license/blob/main/LICENSE.md
- Repositorio rbuild-engine v4: https://github.com/hanmuyang1-collab/rbuild-engine/tree/v4
