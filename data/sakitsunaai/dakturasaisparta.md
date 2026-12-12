# SakitsunaAI/DakturasAISparta

## Resumen

DakturasAISparta es un modelo de lenguaje decoder-only de tipo GPT entrenado desde cero por SakitsunaAI bajo la etiqueta "MicroGPT". Se trata de una reproducción a pequeña escala de la arquitectura GPT-2: 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y un vocabulario de 50.257 tokens con el tokenizador de GPT-2. El checkpoint publicado en safetensors contiene 162.954.240 parámetros, aunque la model card lo describe como "~124M", lo que sugiere que el recuento real incluye posibles embeddings adicionales o parámetros no ligados a la arquitectura base.

El modelo se ha preentrenado desde cero sobre aproximadamente 500 millones de tokens extraídos de `HuggingFaceFW/fineweb-edu` (subconjunto `sample-10BT`), en una única GPU A100 de Google Colab, con precisión bfloat16, SDPA (FlashAttention), `torch.compile` y AdamW fusionado con decaimiento coseno. No hay indicios de fases posteriores de ajuste fino supervisado, RLHF o DPO.

Su relevancia es fundamentalmente educativa y de investigación: sirve como referencia reproducible de un pipeline completo de preentrenamiento a pequeña escala, útil para estudiar dinámicas de entrenamiento, comparar tokenizadores y validar infraestructura. No está pensado para uso en producción ni para tareas que requieran razonamiento complejo, dado su tamaño y su ventana de contexto de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT-2, "MicroGPT") |
| Parametros totales | 162.954.240 (safetensors); la model card indica "~124M" |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16, sin cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 estándar: 12 bloques transformer con atención multi-cabeza (12 cabezas), dimensión oculta de 768, normalización previa a la atención y al MLP, y embeddings de token y posición aprendidos. El vocabulario de 50.257 entradas corresponde al tokenizador BPE de GPT-2, lo que facilita la compatibilidad con herramientas existentes para ese ecosistema.

El preentrenamiento se realizó desde cero sobre unos 500 millones de tokens de `fineweb-edu` (muestra `sample-10BT`), en 3.800 pasos con un tamaño de lote efectivo de aproximadamente 131.000 tokens por paso. Se empleó PyTorch con bfloat16, atención SDPA (equivalente a FlashAttention), `torch.compile` para acelerar el grafo y AdamW fusionado con decaimiento coseno del learning rate. No se documentan fases de instrucción, alineación ni ajuste con preferencias. La model card no detalla la composición exacta del dataset más allá de la fuente, ni hiperparámetros como learning rate máximo, warmup o weight decay.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt, limitada por el tamano del modelo y los 500M tokens de preentrenamiento.
- Modelado de lenguaje base: completado de frases, continuacion de parrafos y generacion de texto libre de dominio general.
- Capacidad limitada de seguir instrucciones: al no haber pasado por SFT ni RLHF, no se espera un comportamiento fiable de asistente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: practicamente nulas fuera del ingles; el tokenizador GPT-2 y el corpus fineweb-edu estan sesgados hacia ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Razonamiento matematico y generacion de codigo: no evaluadas; por tamano y datos, se espera un rendimiento muy bajo.

## Casos de uso

- Investigacion sobre dinamicas de preentrenamiento: reproducir el pipeline (fineweb-edu, bfloat16, SDPA, AdamW fusionado) para estudiar curvas de perdida, escalado y estabilidad en un presupuesto de una sola GPU.
- Docencia y formacion: usar el checkpoint como ejemplo tangible de un GPT-2 a escala reducida para explicar tokenizacion, atencion y decodificacion en cursos de NLP.
- Baseline para comparativas academicas: servir como referencia de "modelo pequeno entrenado desde cero" frente a modelos preentrenados mas grandes en tareas de perplejidad y generacion.
- Pruebas de infraestructura de inferencia: validar integraciones con llama.cpp, vLLM o TGI en un modelo ligero antes de desplegar modelos mayores.
- Generacion de texto creativo de baja exigencia: completar parrafos o generar borradores en ingles donde la coherencia a largo plazo no sea critica.
- Experimentos de ajuste fino supervisado: partir de este checkpoint para probar tecnicas de SFT o LoRA en un modelo pequeno y barato de entrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,33 GB solo para pesos (162,95M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits: unos 0,16 GB de pesos; en 4 bits, unos 0,08 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer, incluida la gama de entrada y portatiles con GPU integrada de gama alta.
- Opciones de despliegue: llama.cpp (previa conversion a GGUF), transformers de Hugging Face, vLLM y TGI (compatibilidad a validar por la configuracion exacta), y Ollama si se genera el Modelfile correspondiente.
- Latencia y throughput estimados: no disponibles; por tamano, se espera decodificacion en el orden de decenas a cientos de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DakturasAISparta | 162,95M (safetensors) | 1.024 | 500M tokens fineweb-edu, desde cero | MIT | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1.024 | WebText, desde cero | MIT | Pesos publicos |
| TinyLlama-1.1B | 1,1B | 2.048 | 3T tokens, desde cero | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 | 600B tokens, desde cero | Apache 2.0 | Hugging Face |

Las cifras de GPT-2 small, TinyLlama y SmolLM corresponden a sus model cards publicas y se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento directas con DakturasAISparta.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano y solo 500M tokens de entrenamiento: la coherencia a medio y largo plazo sera limitada y la tasa de alucinacion en tareas factuales, alta.
- Sin ajuste por instrucciones ni alineacion: no es fiable como asistente conversacional ni para seguir ordenes complejas.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- Sesgos heredados de fineweb-edu (corpus filtrado de web educativa en ingles): posibles sesgos de dominio, geograficos y de estilo, no documentados por el autor.
- La discrepancia entre "~124M" en la model card y 162.954.240 parametros reales en safetensors sugiere que el recuento incluye parametros no ligados (posiblemente embeddings o cabezas auxiliares); conviene verificarlo antes de integrarlo.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; el autor no ofrece soporte ni mantenimiento.
- No hay benchmarks ni evaluaciones independientes; cualquier uso en produccion requeriria una evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/SakitsunaAI/DakturasAISparta
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador GPT-2 (referencia): https://huggingface.co/gpt2
- Paper de GPT-2: https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Repositorio de llama.cpp (para conversion a GGUF): https://github.com/ggerganov/llama.cpp
