# nikitastheo/v6-mixed-25k-lower-shared-ewc5-gle-ell-sequential_interleaved

## Resumen

El modelo `nikitastheo/v6-mixed-25k-lower-shared-ewc5-gle-ell-sequential_interleaved` es un modelo de lenguaje causal publicado por el usuario nikitastheo en Hugging Face. Se trata de un experimento de entrenamiento de tipo GPT-2 con 123,9 millones de parametros, entrenado desde cero mediante un script propio de causal-LM basado en Hugging Face Accelerate (sin `Trainer`). El nombre del repositorio sugiere un entrenamiento secuencial e intercalado de idiomas con tecnicas de regularizacion (EWC, elastic weight consolidation) para evitar el olvido catastrofico, aunque la model card no lo confirma de forma explicita.

El modelo resuelve el problema generico de generacion de texto autoregresiva y parece orientado a la investigacion sobre aprendizaje continuo y cambio de idioma durante el entrenamiento ("language switch epoch": 10). Su relevancia es limitada fuera del ambito experimental: apenas acumula 16 descargas, no tiene likes y carece de documentacion sobre datos de entrenamiento, licencia o evaluacion.

No se dispone de informacion sobre la arquitectura exacta mas alla de la etiqueta `gpt2` de transformers, ni sobre el contexto maximo, los idiomas soportados o los resultados de benchmarks. Toda la ficha se limita a los datos verificables del repositorio y a inferencias prudentes a partir de la configuracion base citada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (etiqueta `gpt2` en transformers) |
| Parametros totales | 123.886.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponibles (el nombre sugiere gle/ell, posiblemente irlandes y griego) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizer | `nikitastheo/goldfish-25k-gle-lower-tokenizer` (vocabulario de 25k) |
| Tamano del repo | 1.0 GB |
| Pasos de entrenamiento | 35.820 |
| Learning rate | 1e-4, scheduler lineal, warmup 3.582 pasos |
| Batch size total | 32 (32 por dispositivo, sin acumulacion) |
| Epoch de cambio de idioma | 10 |

## Arquitectura y entrenamiento

La model card indica que el modelo se entreno con `train_clm.py`, un script de entrenamiento causal-LM basado en Hugging Face Accelerate que no utiliza la clase `Trainer`. La configuracion base es `configurations/gpt_base_config.json`, lo que apunta a una arquitectura transformer decoder-only de tipo GPT-2 con aproximadamente 124 millones de parametros, coherente con el recuento real de safetensors. El tokenizer es un vocabulario propio de 25.000 tokens (`goldfish-25k-gle-lower-tokenizer`), lo que sugiere un corpus especializado y probablemente en minusculas.

El entrenamiento se prolongo durante 35.820 pasos con un learning rate de 1e-4, scheduler lineal y 3.582 pasos de warmup (10 % del total), con un batch efectivo de 32. El parametro "language switch epoch: 10" y los sufijos del nombre del repositorio (`ewc5`, `gle-ell`, `sequential_interleaved`) indican un experimento de aprendizaje continuo multilingue: entrenamiento secuencial o intercalado de dos idiomas (probablemente irlandes, `gle`, y griego, `ell`) con regularizacion EWC para mitigar el olvido catastrofico. No se especifican el numero de tokens vistos, la composicion del dataset ni si hubo RLHF, DPO o ajuste por instrucciones; tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en el dominio del corpus de entrenamiento.
- Modelado causal de lenguaje (causal-LM) para continuacion de texto y perplexity.
- Posible soporte de dos idiomas concretos (irlandes y griego, segun el sufijo `gle-ell`), aunque no confirmado en la model card.
- Compatible con text-generation-inference y endpoints de Hugging Face (tags `text-generation-inference` y `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta capacidad de instrucciones ni dialogo; es un modelo base, no ajustado por instrucciones.

## Casos de uso

- Investigacion sobre aprendizaje continuo: el modelo sirve como artefacto reproducible para estudiar el olvido catastrofico y el efecto de EWC al cambiar de idioma en la epoca 10, comparando la perplexity antes y despues del cambio.
- Experimentos de tokenizacion: permite evaluar el tokenizer de 25k tokens en minusculas (`goldfish-25k-gle-lower-tokenizer`) frente a tokenizers multilingues estandar en tareas de cobertura y fertilidad.
- Generacion de texto de dominio restringido: util para prototipos de continuacion de texto en el corpus de entrenamiento, siempre que se valide la calidad con perplexity en un conjunto reservado.
- Baseline en comparativas de modelos pequenos: con 124M de parametros sirve como referencia de bajo coste frente a GPT-2 small en experimentos academicos.
- Pruebas de integracion con TGI: al estar etiquetado como compatible con text-generation-inference, puede desplegarse para validar pipelines de inferencia antes de escalar a modelos mayores.
- Docencia y divulgacion: ejemplo didactico de entrenamiento causal-LM con Accelerate sin `Trainer`, util para explicar bucles de entrenamiento personalizados y schedulers lineales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (124M de parametros x 4 bytes), mas activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En fp16/bf16: alrededor de 0,25 GB de pesos, ejecutable en GPU integradas o incluso en CPU con latencia aceptable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; tambien funciona en CPU y en GPUs de portatil.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), y conversion a GGUF con llama.cpp u Ollama si se desea, aunque no se publican pesos GGUF.
- Latencia y throughput: no disponibles; para un modelo de este tamano se espera un throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nikitastheo/v6-mixed-25k-lower-shared-ewc5-gle-ell-sequential_interleaved | 123,9M | no disponible | no disponible | Hugging Face, 16 descargas |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | MIT | Ampliamente disponible |
| GPT-2 medium (OpenAI) | 355M | 1.024 tokens | MIT | Ampliamente disponible |
| Modelos tipo Pythia-160M (EleutherAI) | 160M | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa es estructural: no hay datos de rendimiento del modelo de nikitastheo que permitan una comparacion cuantitativa con GPT-2 small o Pythia-160M. La diferencia principal es la licencia, no declarada en este caso, frente a las licencias permisivas de las alternativas.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No hay informacion sobre la composicion del dataset de entrenamiento, lo que impide evaluar sesgos, toxicidad o contaminacion de benchmarks.
- Riesgo alto de alucinacion y de generar texto incoherente fuera del dominio del corpus, propio de un modelo base de 124M sin ajuste por instrucciones.
- Idiomas soportados no confirmados; el sufijo `gle-ell` sugiere irlandes y griego, pero no hay validacion.
- Longitud de contexto no documentada; probablemente limitada a la configuracion GPT-2 base (1.024 tokens), pero no confirmado.
- Modelo experimental con 16 descargas y sin evaluacion publica; no apto para produccion sin validacion previa.
- El entrenamiento secuencial con cambio de idioma puede inducir olvido parcial del primer idioma pese al uso de EWC.
- No soporta tool calling ni agentes; no debe emplearse en pipelines que requieran function calling.

## Enlaces

- Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-gle-ell-sequential_interleaved
- Tokenizer: https://huggingface.co/nikitastheo/goldfish-25k-gle-lower-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
