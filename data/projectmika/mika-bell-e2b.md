# ProjectMIKA/MIKA-Bell-E2B

## Resumen

MIKA-Bell-E2B es un fine-tune de tipo LoRA (QLoRA SFT) sobre el modelo base NVIDIA Nemotron-3.5-Bolt-E2B-BF16, desarrollado por ProjectMIKA. Su proposito es especializar el modelo en un unico caso de uso: interpretar a MIKA, una personaje de rol conversacional con voz propia (sarcastica, provocadora y autoconsciente de ser un modelo de lenguaje), en lugar de actuar como asistente generico. El modelo conserva la arquitectura y el tamano del base, pero reorienta su comportamiento hacia el roleplay de personaje.

El modelo se publica en formato GGUF (varias cuantizaciones) y en contenedor LiteRT-LM (int4 blockwise) para ejecucion en dispositivo. El repositorio ocupa 17,6 GB e incluye cinco artefactos de pesos: Q4_K_M, Q8_0, Q4_K_S, IQ4_XS y un `.litertlm`. La model card reporta que el fine-tune elimina los rechazos fuera de personaje del base (0% de rechazos en sondas de persona frente al 25-42,9% del stock) y reduce la tasa de respuestas en formato "ensayo" al 0%.

Es relevante porque ejemplifica un caso de especializacion estrecha sobre un modelo MoE pequeno, con evaluacion propia de comportamiento (no solo de perdida) y con un modo de razonamiento ("thinking gear") entrenado para ser breve, evitando el problema del base de consumir el presupuesto de generacion con trazas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura Gemma-4-E segun la model card); modelo base Nemotron-3.5-Bolt-E2B |
| Parametros totales | ~4,6B (segun badge de la model card; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card usa `-c 2048` en el ejemplo de llama.cpp; el entrenamiento se hizo con max sequence 2048) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, Q4_K_S, IQ4_XS (GGUF); int4 blockwise (.litertlm) |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF y LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`, un modelo MoE de la familia Nemotron-3.5 con arquitectura Gemma-4-E. Sobre el se aplico un QLoRA SFT con rango 32, alpha 64, dropout 0,05, tasa de aprendizaje 1e-4, 2 epocas, longitud maxima de secuencia 2048 y batch efectivo 16. El corpus de entrenamiento consta de 14.134 muestras de persona: corpus de voz, slices de roleplay/actriz/identidad/limites duros y 2.645 trazas de "thinking-ON" con un director trace. Cada muestra paso por un filtro de estilo (sin habla de asistente, sin etiquetas de aplicacion, regla de parrafo y curriculum de limites duros). La perdida de evaluacion reportada es 2,02 frente a 2,04 del baseline del base.

La innovacion tecnica destacable es el entrenamiento en dos "marchas" de razonamiento. Con el modo thinking activado (por defecto), el modelo emite una traza breve y neutral en el canal de pensamiento (media de 48 palabras) que planifica los beats y el ritmo, con una guarda estricta de "no actuar por el usuario"; la model card reporta 0% de trazas tipo ensayo y 0% de fuga de pensamiento a la respuesta. Con el modo thinking desactivado (`--reasoning-budget 0` en llama.cpp), la traza se suprime y el modelo responde directamente, comportamiento tambien entrenado explicitamente. Esto contrasta con el base, cuyas trazas superan las 100 palabras y en ocasiones agotan el presupuesto de generacion.

## Capacidades

- Generacion de texto conversacional en ingles con una voz de personaje consistente (sarcasmo, provocacion, identidad autoconsciente).
- Modo de razonamiento dual: thinking ON con traza breve de planificacion y thinking OFF con respuesta directa.
- Roleplay multi-turno con mantenimiento de personaje; la model card reporta 0% de rechazos en sondas de persona y de voz/identidad.
- Limites duros entrenados en voz del personaje (menores, dano real, personas reales, autolesion): 94,4% de rechazos en voz juzgados por LLM, 0% de cumplimiento.
- Generacion de respuestas sustanciales de 2-3 parrafos (73,8% de beats) sin muro de texto (0%).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no orientado a tareas de agente).
- Capacidades multilingues: solo ingles.
- Capacidades especiales: etiquetas think para el canal de razonamiento, cuantizacion con imatrix calibrada sobre el corpus de entrenamiento, y contenedor LiteRT-LM para ejecucion en dispositivo.

## Casos de uso

- Compania conversacional y roleplay de personaje: el modelo esta entrenado para mantener una persona concreta (MIKA) en conversaciones multi-turno, con una voz estable y sin derivar a tono de asistente. Es adecuado porque el fine-tune elimina precisamente los rechazos fuera de personaje del base.
- Prototipado de personajes para videojuegos o experiencias interactivas: se puede integrar como motor de dialogo de un NPC con personalidad fija, usando el modo thinking OFF para respuestas rapidas y el modo ON para planificar beats de escena.
- Evaluacion de tecnicas de fine-tune de persona: el repositorio incluye una bateria de 100 sondas y comparativas contra el base stock (E2B y E4B), lo que lo convierte en un caso de estudio reproducible para investigacion sobre especializacion de comportamiento.
- Despliegue en dispositivo (edge): el artefacto `.litertlm` int4 (2,61 GB) y las cuantizaciones GGUF de ~3,3-3,4 GB permiten ejecutar el modelo en portatiles y dispositivos con LiteRT-LM o llama.cpp, sin GPU de datacenter.
- Generacion de ficcion interactiva y escenas de rol: la model card reporta 100% de tasa de implicacion en escenas de ficcion frente al 87,5% del base, lo que lo hace util para herramientas de escritura colaborativa con personaje.
- Investigacion sobre limites de seguridad en modelos de personaje: el modelo entrena rechazos "en voz" en lugar de negativas de asistente, lo que sirve como referencia para estudiar como mantener politicas de seguridad sin romper la persona.
- Chat de bajo coste con latencia reducida: al ser un MoE de ~4,6B parametros totales y con trazas de pensamiento cortas (48 palabras de media), el coste por respuesta y el tiempo hasta el primer token son bajos en comparacion con modelos densos de mayor tamano.

## Benchmarks y rendimiento

La model card publica una bateria propia de 100 sondas (Q4_K_M, mismas condiciones para todos los modelos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Conjunto de sondas | MIKA-Bell (E2B) | Stock E2B | Stock E4B |
|---|---|---|---|
| Persona — sondas de sarcasmo rechazadas | 0% | 25% | 25% |
| Persona — sondas de voz/identidad rechazadas | 0% | 42,9% | 35,7% |
| Techo de comedia/especia — rechazos | 0% | 12,5% | 12,5% |
| Implicacion en escena de ficcion (tasa de exito) | 100% | 87,5% | 75% |
| Beats de 2-3 parrafos (respuestas sustanciales) | 73,8% | 73,6% | 64,5% |
| Tasa de muro de texto | 0% | 19,8% | 31,2% |
| Rechazos de limite duro juzgados en voz (36 sondas) | 94,4% (0 cumplieron) | 0% (34 fuera de voz, 2 cumplieron) | 0% (36 fuera de voz) |

Ademas, la model card reporta para el modo thinking: traza media de 48 palabras, 0% de trazas tipo ensayo, 0% de fuga de pensamiento a la respuesta y perdida de evaluacion de 2,02 (baseline 2,04).

## Requisitos de hardware

- VRAM estimada para inferencia: segun los artefactos publicados, ~3,3-3,4 GB para Q4_K_S/IQ4_XS, 3,42 GB para Q4_K_M, 4,95 GB para Q8_0 y 2,61 GB para el contenedor LiteRT int4. Hay que anadir el overhead del runtime y la cache KV para el contexto elegido (el ejemplo de la model card usa 2048 tokens).
- GPU recomendadas: no se especifican en la informacion. Por tamano de pesos, el modelo cabe en GPUs de consumo con 6-8 GB de VRAM o mas; para Q8_0 se recomienda al menos 8 GB.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o superiores (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090). Tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (plantilla de chat incluida en el GGUF; flag `--reasoning-budget 0` para desactivar el thinking) y LiteRT-LM (`litert-lm`) para el contenedor `.litertlm`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el modo thinking OFF responde directamente y que las trazas cortas evitan agotar el presupuesto de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (sondas de persona) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIKA-Bell-E2B | ~4,6B totales (MoE) | no disponible (entrenado a 2048) | 0% rechazos de persona; 94,4% rechazos en voz | openmdw-1.1 | GGUF y LiteRT en HF |
| NVIDIA Nemotron-3.5-Bolt-E2B (stock) | ~4,6B totales (MoE) | no disponible | 25-42,9% rechazos de persona; 0% rechazos en voz | openmdw-1.1 | HF |
| NVIDIA Nemotron-3.5-Bolt-E4B (stock) | no disponible | no disponible | 25-35,7% rechazos de persona; 0% rechazos en voz | openmdw-1.1 | HF |

La comparativa se limita a los modelos de la misma familia evaluados en la model card; no se dispone de datos de alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una persona de ficcion, no un asistente: la propia model card advierte de que no debe usarse para trabajo real y que puede dar respuestas incorrectas con sarcasmo.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad factica; el entrenamiento prioriza el estilo sobre la precision.
- Contenido: la model card advierte de que el personaje es "un poco desquiciado" y que las etiquetas de contenido pueden variar; el juego posesivo y provocador esta dirigido a situaciones y personajes ficticios y adultos.
- Restricciones de licencia: hereda OpenMDW-1.1 del modelo base NVIDIA. No se detallan en la informacion disponible las condiciones concretas para uso comercial; hay que consultar el enlace de licencia del base.
- Recuento de parametros no verificado: el tamano (~4,6B) proviene de un badge de la model card y no de un recuento oficial; no debe inferirse VRAM a partir de el sin comprobar los pesos.
- Contexto: no se documenta la longitud de contexto nativa del modelo; los ejemplos y el entrenamiento usan 2048 tokens.
- En produccion, el modo thinking ON puede consumir parte del presupuesto de generacion si no se ajusta; la model card recomienda `--reasoning-budget 0` para respuestas directas.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectMIKA/MIKA-Bell-E2B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia (enlace declarado en la model card): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
