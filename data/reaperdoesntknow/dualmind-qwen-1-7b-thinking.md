# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un modelo de lenguaje de 1,7B parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC) mediante ajuste fino supervisado (SFT) sobre Qwen3-1.7B. Su propuesta principal es destilar las trazas de razonamiento de Claude Opus 4.6 en un modelo pequeno apto para entornos con recursos limitados: el entrenamiento utilizo aproximadamente 2,5 millones de tokens del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered, con cadenas de razonamiento extendidas y sin rechazos.

El modelo pertenece a la familia DualMind y se posiciona como la variante "Opus" frente a otras versiones entrenadas con LogicInference o datos de fisica topologica. Hereda de su modelo base (Disctil-Qwen3-1.7B) una base ya refinada dentro de la cadena de destilacion DistilQwen, sobre la que se aplica la senal de razonamiento deliberativo de Opus.

Es relevante ahora porque muestra hasta que punto un modelo de 1,7B puede absorber patrones complejos de deliberacion (autocorreccion, backtracking, sintesis de enfoques) mediante SFT estandar, lo que lo hace atractivo para despliegues en edge y experimentos de destilacion de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, GQA) |
| Parametros totales | 2.031.739.904 (2,03B; 1,7B efectivos segun el autor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (max_position_embeddings) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 8,1 GB) |

Detalles arquitectonicos adicionales: hidden_size 2048, 28 capas, 16 cabezas de atencion Q y 8 KV (GQA), head_dim 128, dimensión intermedia 6144, vocabulario 151.936 tokens, activacion SiLU y precision BF16.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso con Grouped Query Attention (GQA) en BF16. El entrenamiento se realizo mediante SFT con TRL SFTTrainer sobre el base Disctil-Qwen3-1.7B, utilizando aproximadamente 2,5 millones de tokens adicionales del dataset Opus-4.6-Reasoning-3000x-filtered, con secuencia maxima de 4096 tokens, 512 pasos totales (unas 7,4 epocas) y ejecucion en NVIDIA H100 en precision BF16.

La perdida de entrenamiento paso de 1,744 a 1,455, con una perdida de evaluacion final de 1,406 y una precision de token que subio del 61,0% al 67,8%. El autor destaca que la perdida de evaluacion queda por debajo de la de entrenamiento, lo que sugiere ausencia de sobreajuste. La tesis metodologica (DualMind) es que el bucle cognitivo "explorar, examinar, responder" se puede incorporar como senal de entrenamiento mediante SFT sobre trazas de razonamiento de un profesor frontera.

## Capacidades

- Generacion de texto conversacional y cadenas de razonamiento extendidas, con estructura deliberativa multi-fase.
- Razonamiento "thinking": el modelo puede autocorregirse, hacer backtracking y sintetizar enfoques multiples de forma natural.
- Soporte de etiquetas think y modo de razonamiento conversacional.
- Capacidad declarada de curacion de contenido razonado extenso (el dataset adicional zai-org/LongWriter-6k figura entre los datasets del modelo).
- Multilingue: solo ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes o multi-step automatico: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible (modelo solo texto).

## Casos de uso

- Asistencia en entornos edge o embebidos: con 1,7B parametros y 8,1 GB de repo en BF16, el modelo puede ejecutarse en GPU de consumo o en estaciones de trabajo modestas, sirviendo como asistente conversacional local con razonamiento extended para tareas tecnicas.
- Generacion de explicaciones paso a paso y pseudo-profesores: util para crear contenido educativo o tutoriales donde se requieren cadenas de razonamiento visibles y autorevision, gracias al estilo de trazas de Opus aprendido.
- Prototipado rapido de sistemas de razonamiento en investigacion: sirve como estudiante destilado para estudiar como se transfieren patrones de deliberacion de modelos frontera a modelos pequenos.
- Analisis de problemas con incertidumbre: preguntas de fisica, matematicas o logica donde la respuesta requiere explorar enfoques y descartar hipotesis debiles; el modelo tiende a producir multiples fases de razonamiento.
- Iteracion conversacional multi-turno: la ventana de contexto de hasta 40.960 tokens (aunque entrenado con 4096 de secuencia maxima) permite conversaciones largas con historial extenso.
- Evaluacion de tecnicas de destilacion SFT: como referencia reproducible en pipelines de investigacion comparando senales de profesores (LogicInference, Opus, TopologicalQwen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de entrenamiento: perdida final 1,455 (eval 1,406) y precision de token final del 67,8%.

## Requisitos de hardware

- VRAM estimada: BF16 alrededor de 4,1 GB solo de pesos (2,03B parametros); con cache de contexto y activaciones, entre 5 y 6 GB para ventanas cortas, y 8-10 GB o mas para ventanas largas (hasta 40.960 tokens).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) sobran ampliamente; en modelos profesionales, A100 o H100 con BF16, aunque el modelo es pequeno para ese hardware.
- Cabe en GPU de consumo: si. RTX 4070 (12 GB), RTX 3060 (12 GB) y GPUs con 8 GB en cuantizacion (se desprende de su tamano, aunque el autor no publica cuantizaciones GGUF).
- Opciones de despliegue: transformers (libreria declarada), TGI (tag text-generation-inference) y endpoints compatibles. No hay ficheros GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento / enfoque | Licencia | Benchmark publicado |
|---|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | 2,03B (1,7B efectivos) | 40.960 tokens | SFT sobre trazas Opus 4.6 | Apache 2.0 | No disponible |
| DualMind (LogicInference) | No disponible (familia DualMind) | No disponible | SFT sobre LogicInference | No disponible | No disponible |
| TopologicalQwen | No disponible | No disponible | Destilacion 30B-Thinking (TKD) | No disponible | No disponible |
| Qwen3-1.7B (base upstream) | 1,7B | 40.960 tokens | Preentrenamiento Qwen | Apache 2.0 | Si (documentados por Alibaba) |

La comparativa con modelos externos publicados no esta disponible en la informacion proporcionada. Dentro de la propia familia DualMind, la variante Opus se distingue por trazas de razonamiento mas largas y autocorreccion frente a la variante LogicInference, orientada a deduccion logica mas mecanica.

## Limitaciones y advertencias

- Solo ingles: el modelo no maneja castellano ni otros idiomas de forma fiable segun los metadatos.
- Entrenado con secuencia maxima de 4096 tokens: el contexto nativo declarado es 40.960, pero el fine-tuning se realizo con ventanas cortas, por lo que el razonamiento de muy largo alcance puede degradarse.
- Riesgo de alucinacion heredado de la destilacion de trazas: el modelo imita el estilo deliberativo de Opus, pero no garantiza la correccion factual de las conclusiones.
- No se han publicado cuantizaciones GGUF, lo que dificulta su uso en pipelines de inferencia ligera tipo llama.cpp sin conversion previa.
- Licencia Apache 2.0: uso comercial permitido con atribucion; el autor no impone restricciones adicionales conocidas, pero conviene revisar el modelo base Qwen3 en caso de redistribucion.
- El modelo proviene de una cadena de fine-tuning ("uncensored SFT" + refinamiento DISC) que puede afectar a la calibracion de rechazos y a la fiabilidad en dominios sensibles.
- No se han publicado benchmarks independientes; las unicas metricas disponibles (loss y token accuracy) no permiten comparar calidad real frente a alternativas.
- Repositorio creado en marzo de 2026 y actualizado en diciembre de 2026, con solo 1 like y 2.101 descargas: ecosistema de usuarios todavia pequeno, sin validacion externa extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Dataset principal: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset adicional: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Modelo base de la familia DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base de destilacion: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
