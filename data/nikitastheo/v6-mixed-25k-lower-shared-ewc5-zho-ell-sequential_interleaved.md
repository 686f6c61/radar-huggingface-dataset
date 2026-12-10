# nikitastheo/v6-mixed-25k-lower-shared-ewc5-zho-ell-sequential_interleaved

## Resumen

v6-mixed-25k-lower-shared-ewc5-zho-ell-sequential_interleaved es un modelo de lenguaje causal de pequeno tamano (123,9 millones de parametros) publicado por el usuario nikitastheo en Hugging Face. Se trata de un experimento de entrenamiento continuo y multilingue sobre una arquitectura GPT-2 base, en el que se combinan tecnicas de regularizacion (EWC, Elastic Weight Consolidation) con un cambio de idioma planificado en la epoca 10 del entrenamiento. El nombre del repositorio sugiere una estrategia de entrenamiento secuencial intercalada sobre dos idiomas: chino (zho) y griego (ell).

El modelo emplea un tokenizador propio, nikitastheo/goldfish-25k-zho-lower-tokenizer, con un vocabulario de aproximadamente 25.000 entradas y normalizacion a minusculas. El entrenamiento se realizo con un script propio (train_clm.py) basado en Hugging Face Accelerate, sin usar la clase Trainer, durante 23.210 pasos con una tasa de aprendizaje de 1e-4 y un scheduler lineal con 2.321 pasos de calentamiento.

Su relevancia es fundamentalmente academica y experimental: sirve como caso de estudio de olvido catastrofico y de entrenamiento multi-etapa en modelos pequenos. No dispone de model card detallada, benchmarks publicados ni licencia declarada, y su numero de descargas es muy bajo (19), por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (configuracion gpt_base_config.json) |
| Parametros totales | 123.886.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via llama.cpp/GGUF, no verificada por el autor) |
| Idiomas soportados | chino (zho) y griego (ell) segun el nombre del modelo; no confirmado en model card |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con la configuracion base de GPT-2 (gpt_base_config.json), lo que implica atencion multi-cabeza clasica, embeddings posicionales aprendidos y activacion Gelu. Con 123,9 millones de parametros, el modelo se situa en la escala de GPT-2 small, aunque el vocabulario del tokenizador (25.000 tokens) difiere del original.

El entrenamiento se realizo con train_clm.py, un script propio basado en Hugging Face Accelerate (sin Trainer), durante 23.210 pasos, con batch size de 32 por dispositivo, acumulacion de gradientes de 1 paso, tasa de aprendizaje de 1e-4 y scheduler lineal con 2.321 pasos de calentamiento. El nombre del repositorio indica el uso de EWC (Elastic Weight Consolidation) con un coeficiente de 5 para mitigar el olvido catastrofico, y un cambio de idioma planificado en la epoca 10 (language switch epoch), lo que sugiere un regimen de entrenamiento secuencial intercalado entre chino y griego. No se especifican el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto causal en los idiomas de entrenamiento (chino y griego, segun la denominacion del modelo).
- Modelado de lenguaje autoregresivo basico; no se documentan capacidades de razonamiento avanzado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a los idiomas del entrenamiento; no se declaran otros.
- No se documentan modos especiales (thinking mode, vision, audio).
- Compatible con el pipeline text-generation de transformers y con text-generation-inference segun los tags del repositorio.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve para reproducir y analizar el efecto de EWC y del cambio de idioma en la epoca 10 sobre la retencion de capacidades en modelos pequenos.
- Experimentos de entrenamiento secuencial multilingue: util para comparar estrategias de intercalado de datos (sequential_interleaved) frente a entrenamiento conjunto en chino y griego.
- Generacion de texto de bajo coste en chino o griego: al ser un modelo de 124M de parametros, puede ejecutarse en CPU o GPU de gama baja para prototipos de completado de texto.
- Fine-tuning academico: base ligera para experimentos de ajuste supervisado o DPO en entornos con recursos limitados.
- Evaluacion de tokenizadores: permite estudiar el comportamiento de un tokenizador de 25k con normalizacion a minusculas en tareas de generacion.
- Docencia y demostraciones: ejemplo practico de pipeline de entrenamiento con Accelerate sin Trainer para cursos de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline text-generation), text-generation-inference (segun tags), y conversion a GGUF para llama.cpp u Ollama (no verificada por el autor).
- Latencia y throughput: no disponibles; por el tamano, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nikitastheo/v6-mixed-25k-lower-shared-ewc5-zho-ell-sequential_interleaved | 123,9M | no disponible | zho, ell (segun nombre) | no disponible | Hugging Face, 19 descargas |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | ingles principalmente | MIT | Ampliamente disponible |
| Qwen2.5-0.5B | 494M | 32.768 tokens | multilingue (29 idiomas) | Apache 2.0 | Hugging Face, muy usado |
| SmolLM2-135M | 135M | 8.192 tokens | ingles principalmente | Apache 2.0 | Hugging Face |

La comparativa es orientativa: el modelo de nikitastheo no publica benchmarks ni licencia, por lo que la comparacion se limita a parametros y disponibilidad. Frente a GPT-2 small, el modelo usa un tokenizador distinto y un regimen de entrenamiento experimental; frente a SmolLM2-135M o Qwen2.5-0.5B, carece de documentacion, evaluacion y licencia clara.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, composicion del corpus ni evaluacion.
- Licencia no disponible: no se puede asumir permiso para uso comercial; contactar con el autor antes de cualquier uso en produccion.
- Riesgo elevado de alucinacion y de texto incoherente por el tamano reducido y la falta de RLHF/DPO documentado.
- Posible olvido catastrofico pese al uso de EWC: el cambio de idioma en la epoca 10 puede degradar el rendimiento en el primer idioma; no hay evaluaciones que lo cuantifiquen.
- Idiomas limitados a chino y griego segun la denominacion; el soporte de castellano no esta documentado ni es esperable.
- Longitud de contexto no especificada; no apto para tareas que requieran ventanas largas sin verificacion previa.
- Numero de descargas muy bajo (19) y sin likes: no hay validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-zho-ell-sequential_interleaved
- Tokenizador: https://huggingface.co/nikitastheo/goldfish-25k-zho-lower-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
