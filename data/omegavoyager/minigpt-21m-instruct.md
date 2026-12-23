# OmegaVoyager/minigpt-21m-instruct

## Resumen

minigpt-21m-instruct es un modelo de lenguaje de 21 millones de parametros entrenado integramente desde cero (tokenizer, corpus de preentrenamiento, arquitectura y pipeline de SFT) por el usuario OmegaVoyager sobre una unica GPU H100 mediante Modal. No emplea pesos preentrenados ni destilacion: es un ejercicio de investigacion sobre que capacidades emergen a esa escala.

El modelo es un transformer causal tipo GPT con 10 capas, 6 cabezas de atencion, dimension 384, contexto de 512 tokens y vocabulario BPE de 8.002 tokens. Tras el preentrenamiento sobre unos 264 millones de tokens (75 % FineWeb-Edu, 20 % Wikipedia, 5 % Cosmopedia), se aplico un ajuste supervisado (SFT) de 2.000 pasos que le permite mantener conversaciones en formato ChatML y seguir instrucciones basicas.

Su relevancia es puramente investigadora y educativa: sirve como referencia reproducible de un pipeline completo de entrenamiento a escala reducida, con pesos de ~84 MB que se ejecutan en CPU. No es un modelo apto para tareas que requieran conocimiento factual fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT (pre-norm, GELU, SDPA causal) |
| Parametros totales | 21.007.426 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB, ~84 MB de pesos) |
| Capas / cabezas / dimension | 10 / 6 / 384 |
| Vocabulario | 8.002 (BPE-8000 + `<|im_start|>`, `<|im_end|>`) |
| Expansion FFN | 4x con activacion GELU |
| Dropout | 0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica: 10 bloques con normalizacion previa (pre-norm), atencion causal con scaled dot-product attention (SDPA), capas feed-forward con expansion 4x y activacion GELU, y embeddings de entrada y salida atados. El tokenizer es un BPE propio de 8.000 tokens al que se anaden dos tokens especiales de chat (`<|im_start|>` y `<|im_end|>`) para el formato ChatML.

El preentrenamiento se realizo durante 14.500 pasos con batch de 128, secuencia de 512, autocast en bf16 y tasa de aprendizaje 6e-4 con warmup y decaimiento coseno, sobre un corpus de 264 millones de tokens compuesto por FineWeb-Edu (75 %), Wikipedia (20 %) y Cosmopedia (5 %). La perdida de validacion final fue 4,012 (1,526 bits por byte). La fase de SFT consta de 2.000 pasos con tasa 1e-4 y perdida enmascarada solo sobre la respuesta, usando una mezcla a partes iguales de TriviaQA, OpenHermes y conversaciones cotidianas/de sistema (~9.900 ejemplos empaquetados), con perdida de validacion de 2,673. Todo el pipeline esta documentado en un repositorio de GitHub.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 512 tokens.
- Conversacion en formato ChatML (`<|im_start|>user`, `<|im_start|>assistant`), con aprendizaje de persona de asistente y formato de respuesta.
- Seguimiento basico de instrucciones y estructura de respuesta adquirido en la fase SFT.
- Generacion de texto con muestreo configurable (temperatura, top-p).
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- No dispone de vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: el modelo y su repositorio permiten reproducir de principio a fin tokenizer, preentrenamiento y SFT en una sola GPU, lo que lo convierte en una referencia practica para cursos y talleres de LLM.
- Validacion de pipelines de entrenamiento y evaluacion: sirve como banco de pruebas rapido y barato (84 MB, ejecutable en CPU) para depurar harness de evaluacion, plantillas de chat o scripts de inferencia antes de escalar a modelos mayores.
- Pruebas de integracion de infraestructura de despliegue: su tamano minimo permite verificar endpoints de inferencia, integracion con `transformers` y flujos de CI sin coste de GPU.
- Demostraciones didacticas de ChatML y ajuste supervisado: ilustra como un modelo pequeno aprende formato de conversacion y persona de asistente tras SFT, util para explicar la diferencia entre modelo base y modelo instruct.
- Generacion de texto corto y plantillas en ingles: puede producir respuestas breves y bien formateadas en tareas de estilo o estructura, siempre que no se requiera contenido factual.
- Experimentos de investigacion sobre escalado: permite estudiar curvas de perdida, bits por byte y capacidad emergente en el regimen de ~20 M de parametros y ~950 M de tokens vistos.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| `eval_factual` (12 preguntas, decodificacion greedy, puntuacion por palabras clave) | 1/5 con credito parcial; 0/5 estricto | Benchmark propio del autor |
| Formato / seguimiento de instrucciones | Aprendido (sin metrica numerica publicada) | Evaluacion cualitativa |
| Perdida de validacion (preentrenamiento) | 4,012 | bpb 1,526 |
| Perdida de validacion (SFT) | 2,673 | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (~84 MB de pesos mas activaciones y cache KV para 512 tokens); practicamente despreciable.
- GPU recomendadas: ninguna en particular; el modelo esta pensado para ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado por el autor). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, aunque la conversion a GGUF seria trivial por el tamano.
- Latencia y throughput estimados: no disponibles. Por el tamano (21 M de parametros, contexto 512), la generacion en CPU deberia ser del orden de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| minigpt-21m-instruct | 21 M | 512 | MIT | Entrenado desde cero, SFT incluido, solo ingles |
| GPT-2 small | 124 M | 1.024 | MIT | Preentrenado en ingles, sin SFT oficial |
| TinyStories (modelos de ~1-33 M) | 1-33 M | 512 | MIT (segun variante) | Enfocados en narrativa simple, no en chat |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Preentrenado a gran escala, con version instruct |

La comparativa es orientativa: minigpt-21m-instruct es aproximadamente 6 veces menor que GPT-2 small y no dispone de benchmarks estandar publicados que permitan comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Sin fiabilidad factual: el propio autor documenta una puntuacion de 1/5 con credito parcial (0/5 estricto) en su benchmark factual de 12 preguntas; es un techo de capacidad a 21 M de parametros, no un fallo corregible.
- Solo ingles y distribucion de texto web; no hay soporte multilingue.
- Tendencia a la repeticion en generaciones largas si no se aplican penalizaciones de muestreo.
- Contexto muy corto (512 tokens), insuficiente para documentos o conversaciones largas.
- Riesgo de alucinacion alto: no debe usarse para responder preguntas factuales ni en produccion orientada a usuario final.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no tiene calidad suficiente para aplicaciones comerciales reales.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura; conviene auditar dicho codigo antes de ejecutarlo.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face (modelo instruct): https://huggingface.co/OmegaVoyager/minigpt-21m-instruct
- Hugging Face (modelo base): https://huggingface.co/OmegaVoyager/minigpt-21m-base
- Repositorio GitHub del pipeline completo: no disponible (la model card contiene un marcador `<GITHUB_URL>` sin resolver)
- Modal (plataforma de entrenamiento citada): https://modal.com
