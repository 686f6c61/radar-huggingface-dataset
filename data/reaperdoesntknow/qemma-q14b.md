# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo de lenguaje híbrido experimental desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos arquitecturas distintas: el backbone de Gemma-3-1B-it (Google) y la atención de Qwen3-14B (Alibaba). El resultado es un transformer de aproximadamente 1.009 millones de parámetros según los metadatos del Hub, con atención estilo Qwen proyectada y alineada al tamaño oculto de Gemma, y un tokenizador Gemma-3.

El modelo se presenta como una prueba de concepto de la técnica que el autor denomina "Gap Envelope Integral" (GEI), un marco matemático de "Discrepancy Calculus" (DISC) para medir discontinuidades en la fusión de geometrías de pesos. Tras la fusión, se aplicó un ajuste supervisado (SFT) breve para instrucciones y razonamiento paso a paso, además de escalado RoPE de tipo YaRN con `max_position_embeddings` de 524.288 tokens.

Su relevancia es principalmente investigadora: explora la fusión cross-architecture sin adaptadores y el entrenamiento ligero sobre modelos fusionados. No es un modelo orientado a producción y su uso previsto es la investigación, la generación de texto en inglés y el ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (backbone Gemma-3 + atención Qwen3) |
| Parametros totales | 1.009.478.016 (metadatos Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens (`max_position_embeddings` con YaRN) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, `torch_dtype=torch.bfloat16` en el ejemplo de uso) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 24,3 GB |
| Capas | 26 (Gemma-3 backbone), `num_hidd_layers=40` según model card |
| Hidden size | 1152 (Gemma) / 5120 (Qwen, proyectado) |
| Cabezas de atención | 40 (4x256 en Gemma), `head_dim=128`, 8 KV heads |
| Tokenizador | Gemma-3 (con `chat_template.jinja`) |
| Modelos base | google/gemma-3-1b-it, Qwen/Qwen3-14B |
| Datasets de entrenamiento | HuggingFaceH4/ultrachat_200k, TIGER-Lab/MathInstruct |
| Framework | TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1, Tokenizers 0.22.1 |

## Arquitectura y entrenamiento

La arquitectura combina el cuerpo MLP de Gemma-3-1B (26 capas, hidden 1152, MLP 6912) con la atención de Qwen3-14B (hidden 5120, `intermediate_size=17408`, 40 cabezas de atención, 8 KV heads, `head_dim=128`), proyectada y alineada al tamaño oculto de Gemma. La fusión se realiza a nivel de pesos, sin adaptadores, y el autor indica que la lógica de fusión se actualizó para favorecer la fusión por capas y la alineación de embeddings posterior.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, una ronda posterior de 8 pasos para realinear embeddings y unas 256 iteraciones de SFT con TIGER-Lab/MathInstruct y ultrachat_200k. Se aplica escalado RoPE de tipo YaRN con ratio 1:* sobre un `max_position_embeddings` de 524.288. La model card incluye una formulación matemática propia (operador de discrepancia, identidad fundamental de malla y Gap Envelope Integral) que justifica la fusión como medición de discontinuidades entre geometrías de pesos; no se documentan métricas de evaluación asociadas a dicha teoría.

## Capacidades

- Generación de texto en inglés con plantilla de chat Gemma (`<|user|>` / `<|assistant|>`).
- Razonamiento paso a paso mediante etiquetas think y etiquetas `reasoning_step` en el prompt de ejemplo.
- Ajuste para instrucciones (instruction following) tras SFT con ultrachat_200k.
- Razonamiento matemático básico por el entrenamiento con MathInstruct.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el entrenamiento SFT busca razonamiento por pasos.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponibles (el pipeline es text-generation y la arquitectura es `gemma3_text`).

## Casos de uso

- Investigación sobre fusión de modelos: el modelo sirve como banco de pruebas para estudiar la fusión cross-architecture a nivel de pesos y la alineación de embeddings entre Gemma y Qwen, evaluando el impacto de la proyección de dimensiones.
- Experimentación con contextos largos: el escalado YaRN hasta 524.288 tokens permite probar técnicas de extensión de contexto en modelos fusionados, aunque la calidad real en ventanas muy largas no está documentada.
- Generación de texto conversacional en inglés: uso como base de chatbot experimental siguiendo la plantilla de chat Gemma, con respuestas de razonamiento paso a paso.
- Ajuste fino posterior (SFT/RLHF): el autor lo declara explícitamente como uso previsto, por lo que puede servir de punto de partida para experimentos de alineación con datasets propios.
- Análisis y asistencia de código: la model card menciona "code/help" entre los usos previstos, aunque no hay benchmarks que respalden el rendimiento en programación.
- Docencia y demostraciones sobre arquitecturas híbridas: útil para ilustrar cómo se combinan tokenizadores, cabezas de atención y cuerpos MLP de modelos distintos en un único checkpoint.
- Validación de pipelines de inferencia con Transformers: el ejemplo de la model card permite probar carga en `bfloat16`, generación con `max_new_tokens` y decodificación con `skip_special_tokens`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `bfloat16` ocupa aproximadamente 24,3 GB (tamaño del repo), por lo que se necesitan del orden de 24-30 GB de VRAM para cargarlo completo en `bfloat16` con margen para el contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para `bfloat16` completo. En GPUs consumer de 24 GB (RTX 3090/4090) no cabe en `bfloat16` sin cuantización o descarga parcial a CPU.
- Cuantización: la model card no publica versiones GGUF ni cuantizaciones oficiales; sería necesario generarlas con herramientas como llama.cpp o GPTQ/AWQ, con riesgo de incompatibilidad por la arquitectura híbrida.
- Opciones de despliegue: Transformers (soporte nativo según la model card, con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documenta soporte para vLLM, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q14B | ~1.009 M (metadatos Hub) | 524.288 (YaRN) | OSL-3.0 | Hugging Face (2225 descargas, 3 likes) | Fusión híbrida Gemma-3-1B + Qwen3-14B, SFT breve |
| Qwen3-14B | 14.000 M | 32.768 nativo (extensible) | Apache-2.0 | Hugging Face | Modelo base de la atención; mucho mayor |
| Gemma-3-1B-it | 1.000 M | 32.768 | Gemma Terms of Use | Hugging Face | Modelo base del backbone; instrucciones |
| Qwen3-1.7B | 1.700 M | 32.768 nativo | Apache-2.0 | Hugging Face | Alternativa pequeña de la misma familia Qwen |

La comparación directa es difícil porque Qemma-Q14B no es un modelo estándar: combina piezas de dos modelos de tamaños muy distintos (1B y 14B) y sus metadatos de parámetros (1.009 M) no coinciden con el tamaño del repo (24,3 GB), lo que sugiere una discrepancia entre el conteo declarado y los pesos reales. No hay benchmarks que permitan comparar su rendimiento con los modelos base.

## Limitaciones y advertencias

- Riesgo de alucinación: la propia model card advierte que el modelo puede alucinar y que no debe usarse en decisiones críticas de seguridad, médicas, legales o financieras.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni documentado.
- Licencia OSL-3.0: es una licencia con obligaciones de código abierto (Open Software License); conviene revisar sus condiciones antes de uso comercial o de distribución de derivados.
- Discrepancia de parámetros: los metadatos del Hub indican 1.009.478.016 parámetros, pero el repo ocupa 24,3 GB, lo que es inconsistente con un modelo de 1B en `bfloat16`; hay que verificar el tamaño real antes de planificar despliegues.
- Arquitectura híbrida no estándar: al mezclar capas y dimensiones de Gemma y Qwen, es probable que herramientas de cuantización, servidores de inferencia y kernels optimizados no la soporten sin adaptaciones.
- Entrenamiento muy corto: ~512 pasos de warm-start, 8 pasos de realineación y ~256 pasos de SFT son insuficientes para un ajuste robusto; el modelo debe considerarse experimental.
- Contexto declarado de 524.288 tokens: el escalado YaRN no garantiza calidad efectiva en ventanas tan largas; no hay evaluaciones publicadas.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede avalar su rendimiento frente a alternativas.
- Soporte de tool calling y agentes no documentado: no asumir su funcionamiento en producción.
- Documentación matemática no verificada: la teoría DISC/GEI es una formulación propia del autor sin revisión por pares documentada en la información disponible.
- Uso previsto limitado a investigación: el autor lo declara explícitamente como modelo para investigación y ajuste posterior, no para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
- Colección DistilQwen del autor: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Paper citado en la model card ("On the Formal Analysis of Discrepancy Calculus", CIx, 2026): no disponible como enlace en la información proporcionada.
