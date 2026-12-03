# rashidiqra/gpt2-dpo

## Resumen

gpt2-dpo es un ajuste fino del modelo GPT-2 de OpenAI (124 millones de parametros) mediante Optimizacion Directa de Preferencias (DPO, por sus siglas en ingles), realizado por el usuario rashidiqra. El objetivo declarado por el autor es demostrar, con fines didacticos, como el ajuste por preferencias modifica el comportamiento de un modelo de lenguaje pequeno. No se trata de un asistente seguro ni de un modelo destinado a produccion.

El modelo parte de los pesos de openai-community/gpt2 y se entrena sobre las primeras 2.000 parejas del dataset Anthropic/hh-rlhf, cada una descompuesta en prompt, respuesta elegida y respuesta rechazada. El entrenamiento emplea DPOTrainer de la libreria TRL con beta 0,1, tasa de aprendizaje 5e-6, una epoca, longitud maxima 256 y tamano de lote efectivo de 16 (lote 4 con acumulacion de gradientes 4). La perdida final de entrenamiento reportada es 0,6706.

Su relevancia es fundamentalmente pedagogica: sirve como ejemplo minimo y reproducible de un pipeline DPO completo sobre una arquitectura transformer decoder-only clasica, con licencia MIT y pesos en safetensors. No aporta mejoras de capacidad frente a GPT-2 original y su huella de descargas (404) y likes (0) refleja que es un experimento de bajo perfil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (GPT-2 base: 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible (GPT-2 base esta entrenado predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 estandar: un transformer decoder-only con atencion causal, 12 capas, 12 cabezas de atencion y dimension de embedding 768, sumando 124 millones de parametros. No incorpora innovaciones arquitectonicas; el interes esta en el procedimiento de alineacion.

El entrenamiento consiste en un ajuste DPO sobre 2.000 parejas de preferencia de Anthropic/hh-rlhf, con los hiperparametros ya citados (beta 0,1, lr 5e-6, 1 epoca, max length 256, lote efectivo 16). DPO optimiza directamente el modelo de politica frente a un modelo de referencia sin necesidad de un modelo de recompensa separado ni de RL con PPO. Al tratarse de una sola epoca sobre un subconjunto minimo, el desplazamiento respecto a GPT-2 base es pequeno, tal y como advierte el propio autor. No se documenta composicion completa del dataset, numero total de tokens vistos ni procesos adicionales de RLHF o SFT.

## Capacidades

- Generacion de texto autoregresiva en ingles (heredada de GPT-2 base).
- Ajuste de estilo orientado a preferencias: ligera tendencia a respuestas mas alineadas con las respuestas elegidas del dataset hh-rlhf.
- Formato de prompt conversacional simple con marcadores `Human:` y `Assistant:`.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking, vision ni audio.
- Capacidades multilingues muy limitadas y no garantizadas (herencia de GPT-2).
- No es un modelo de instrucciones robusto: no rechaza de forma fiable peticiones daninas.

## Casos de uso

- Docencia sobre alineacion: ilustrar en clase o talleres como DPO modifica la distribucion de respuestas de un modelo base, comparando salidas antes y despues del ajuste con los mismos prompts.
- Reproduccion de experimentos: servir de plantilla minima para montar un pipeline DPOTrainer con TRL y verificar hiperparametros y flujo de datos sobre hh-rlhf.
- Pruebas de infraestructura: validar pipelines de despliegue (transformers, text-generation-inference) con un modelo de 124M y repo de 0,5 GB antes de escalar a modelos mayores.
- Generacion de texto creativo de baja exigencia en entornos controlados y sin usuarios finales, como borradores o completado de frases en demos internas.
- Investigacion sobre sesgos: analizar como un ajuste DPO minimo afecta a la toxicidad y al sesgo heredados de GPT-2 y de los anotadores de hh-rlhf.
- Benchmark de referencia para comparativas: usar sus salidas como linea base "GPT-2 + DPO ligero" frente a otros ajustes del mismo modelo base.
- Ejemplo educativo de model card y publicacion en Hugging Face con licencia permisiva y pesos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento DPO (0,6706), que no es comparable con metricas de evaluacion estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,5 GB de pesos mas overhead de activaciones; en fp16/bf16, en torno a 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060 6 GB, RTX 3060, RTX 4090, e incluso en CPU para inferencia de baja latencia.
- GPU recomendadas para produccion: ninguna en particular; cualquier GPU moderna es sobredimensionada para este modelo. A100/H100 solo tendrian sentido en pruebas de pipelines a gran escala.
- Despliegue: transformers (pipeline), text-generation-inference (el repo incluye la etiqueta endpoints_compatible), llama.cpp u Ollama mediante conversion a GGUF, y vLLM para servir en lote.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por token en GPU consumer y decenas de tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rashidiqra/gpt2-dpo | 124M | no disponible (base 1.024) | DPO sobre hh-rlhf (2.000 pares) | MIT | Hugging Face |
| openai-community/gpt2 | 124M | 1.024 | ninguno (pretraining) | MIT | Hugging Face |
| GPT-2 medium | 355M | 1.024 | ninguno | MIT | Hugging Face |
| Modelos de instrucciones pequenos (p. ej. variantes de GPT-2 ajustadas con SFT) | ~124M-355M | 1.024 | SFT/RLHF variable | variable | Hugging Face |

La comparativa se limita al ecosistema GPT-2 porque no se dispone de datos de rendimiento de este ajuste frente a alternativas; cualquier comparacion cuantitativa seria especulativa.

## Limitaciones y advertencias

- Modelo pequeno entrenado sobre un subconjunto minimo durante una sola epoca: el cambio de comportamiento respecto a GPT-2 base es marginal.
- Puede generar texto incorrecto, grosero, danino o sesgado; no rechaza de forma fiable peticiones daninas.
- El dataset hh-rlhf contiene contenido ofensivo y refleja los sesgos de sus anotadores.
- El autor indica explicitamente que no debe usarse con usuarios reales ni para toma de decisiones.
- Capacidad multilingue no documentada y, por herencia de GPT-2, practicamente limitada al ingles.
- Ventana de contexto corta (1.024 tokens en el modelo base), insuficiente para conversaciones o documentos largos.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Licencia MIT permite uso comercial, pero las limitaciones tecnicas y de seguridad desaconsejan cualquier despliegue en produccion.
- Riesgo elevado de alucinacion por el reducido tamano del modelo y la ausencia de entrenamiento de instrucciones a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rashidiqra/gpt2-dpo
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Libreria TRL (DPOTrainer): https://github.com/huggingface/trl
- Paper DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Paper GPT-2 (Radford et al., 2019): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
