# Nexus-Labs/Nexus-v1-50M

## Resumen

Nexus-v1-50M es un modelo de lenguaje base de 47.602.944 parametros (incluyendo embeddings) desarrollado por Nexus-Labs. Se trata de un modelo preentrenado desde cero, no ajustado por instrucciones, que sigue la arquitectura Qwen2 (`Qwen2ForCausalLM`) con embeddings de entrada y salida atados. Su interes principal es metodologico: demuestra que es posible entrenar un modelo de lenguaje funcional en aproximadamente 6,5 horas sobre una unica GPU de portatil (NVIDIA RTX 5090 Laptop), con un corpus de 1.040 millones de tokens en una sola pasada.

El modelo se ha disenado especificamente para alinearse con las cuatro categorias de un leaderboard de modelos pequenos (ARC, HellaSwag, PIQA y aritmetica tipo ArithMark), seleccionando los documentos de entrenamiento mediante clasificadores fastText de relevancia. Con 512 dimensiones de ancho, 13 capas, atencion GQA de 8 cabezas con 2 cabezas clave-valor y un vocabulario de 16.384 tokens, es un modelo extremadamente compacto (0,2 GB de repositorio) orientado a investigacion y experimentacion con modelos de escala reducida.

Es relevante ahora como referencia reproducible de entrenamiento desde cero a muy baja escala, con un tokenizador byte-level BPE propio y una documentacion detallada del proceso de curado de datos. No obstante, sus capacidades practicas son muy limitadas: no esta ajustado por instrucciones, solo maneja ingles y su contexto de entrenamiento es de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only, embeddings de entrada/salida atados |
| Parametros totales | 47.602.944 (8.388.608 corresponden a la tabla de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento bajo licencias de sus fuentes (ODC-By, Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, GFDL y terminos DeepSeek/Phi-4) |
| Formato de pesos | safetensors (libreria transformers) |
| Ancho / capas | 512 / 13 |
| Atencion | 8 cabezas de 64 dimensiones, 2 cabezas key-value (grouped-query), RoPE base 1.000.000 |
| MLP | SwiGLU, dimension 1536 |
| Vocabulario | 16.384 tokens (byte-level BPE, NFC, `<\|endoftext\|>` id 0) |
| Precision de entrenamiento | pesos float32, autocast bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Qwen2, de 13 capas y 512 dimensiones ocultas. Usa atencion agrupada por consultas (GQA) con 8 cabezas de consulta y 2 cabezas clave-valor, RoPE con base 1.000.000 y MLP SwiGLU de dimension 1536. La tabla de embeddings (8.388.608 parametros) esta atada a la capa de salida. El tokenizador es un byte-level BPE de 16.384 tokens entrenado especificamente para este modelo sobre 160 MB de texto (mitad del pool de fuentes del mix de entrenamiento, mitad de FineWeb-Edu), con normalizacion NFC y el mismo split que el tokenizador de Qwen2.5; en texto held-out promedia 4,19 bytes por token y genera aproximadamente 1,09 veces mas tokens que el de Qwen2.5.

El entrenamiento consistio en una unica pasada sobre 1.040 millones de tokens (1,41 millones de documentos en ingles), seleccionados para cubrir al 25% cada una de las cuatro categorias del leaderboard (ciencia escolar tipo ARC, descripciones de actividades cotidianas tipo HellaSwag, texto fisico tipo PIQA y problemas aritmeticos con soluciones). La composicion del corpus fue: FineWeb-Edu 28,4%, Cosmopedia v2 28,2%, NVIDIA Nemotron-Pretraining-Specialized 18,5%, FineMath-4+ 11,4%, NuminaMath-CoT 8,1% y DCLM-baseline/Ultra-FineWeb 5,4%. La seleccion de documentos se realizo con dos clasificadores fastText de relevancia entrenados sobre los splits de entrenamiento de ARC-Easy/Challenge, HellaSwag y PIQA, que rankearon 75,9 millones de documentos candidatos (48,2B tokens); se eliminaron documentos con secuencias de 10 palabras compartidas con validacion o test. El entrenamiento uso 7.912 pasos (128 secuencias de 1.024 tokens por paso, 16x8 de acumulacion de gradiente), AdamW con pico de learning rate 1e-3, 791 pasos de warmup y decaimiento coseno hasta 1e-4, clipping de gradiente 1.0, inicializacion aleatoria (semilla 42) y una unica RTX 5090 Laptop. La perdida de validacion final fue 2,191 sobre 1.000 secuencias held-out del mismo mix.

## Capacidades

- Generacion de texto autoregresiva en ingles, con calidad de modelo base muy pequeno (texto fluido pero frecuentemente incorrecto).
- Razonamiento basico de sentido comun y ciencia escolar de nivel elemental, derivado del sesgo del corpus hacia ARC y HellaSwag.
- Aritmetica elemental con problemas tipo word problem de nivel escolar, gracias a la inclusion de FineMath y NuminaMath-CoT.
- Continuacion de texto y completado de frases cortas dentro de una ventana de 1.024 tokens.
- No soporta tool calling ni function calling (no esta ajustado por instrucciones ni documenta plantillas de herramientas).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues: unicamente ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: reproducir el pipeline completo (tokenizador, curado de datos con fastText, entrenamiento en una GPU de portatil) para estudiar el efecto de la seleccion de datos en modelos de menos de 50M de parametros.
- Docencia y cursos de LLM: usar el modelo como ejemplo didactico de arquitectura Qwen2 a escala minima, con un repositorio de 0,2 GB que cabe en cualquier equipo y se carga con `transformers` en segundos.
- Experimentos de tokenizacion: comparar el tokenizador byte-level BPE de 16.384 tokens con el de Qwen2.5 (4,19 bytes/token, ~1,09x mas tokens) en tareas de compresion y eficiencia de contexto.
- Pruebas de infraestructura de inferencia: validar pipelines de `text-generation-inference`, endpoints compatibles y despliegues ligeros con un modelo que apenas consume VRAM.
- Generacion de texto de relleno en ingles para pruebas de UI, demos y benchmarks internos donde no se requiere correccion factual.
- Baseline para comparativas de modelos pequenos: servir como referencia inferior en estudios de escalado o en la evaluacion de tecnicas de ajuste (LoRA, destilacion) sobre arquitecturas Qwen2.
- Analisis de sesgos y alucinacion a baja escala: estudiar como un modelo de 47,6M parametros entrenado en un corpus estrecho falla en dominios fuera de su distribucion.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (lm-eval harness 0.4.13, float32, batch size 16):

| Benchmark | Puntuacion | Metrica |
|---|---|---|
| ARC-Easy | 48,06 | acc_norm |
| ARC-Challenge | 26,62 | acc_norm |
| HellaSwag | 29,98 | acc_norm |
| PIQA | 66,49 | acc_norm |
| ArithMark-3 | 37,50 | precision de log-verosimilitud normalizada por longitud |
| ArithMark-2 | 43,24 | precision de log-verosimilitud bruta |

Indice agregado: Open SLM Leaderboard Intelligence Index de 18,69 (calculado sin ArithMark-4, que es un conjunto held-out no ejecutado). Perdida de validacion final: 2,191. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (47,6M parametros x 4 bytes ≈ 190 MB de pesos, mas activaciones y cache KV); en bfloat16/float16 alrededor de 95 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo fue entrenado en una RTX 5090 Laptop y se puede ejecutar en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe holgadamente en GPU consumer e integradas; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (libreria oficial del modelo), `text-generation-inference` (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama, aunque la conversion seria trivial por el tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto y latencias de milisegundos en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nexus-v1-50M | 47,6M | 1.024 | en | Apache-2.0 | Base, preentrenado desde cero, sin ajuste por instrucciones |
| Nexus-v1-3M (mismo autor) | no disponible | no disponible | en | no disponible | Mismo corpus, tokenizador mas pequeno; referencia interna del autor |
| Qwen2.5 (variantes pequenas) | no disponible en la informacion | no disponible | multilingue | no disponible | Solo se cita su tokenizador como referencia de comparacion |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formatos conversacionales de forma fiable.
- Genera texto que parece fluido pero con frecuencia es facticamente incorrecto; riesgo alto de alucinacion.
- Solo ingles; no maneja castellano ni otros idiomas.
- Contexto de entrenamiento de 1.024 tokens: las entradas mas largas degradan la coherencia.
- Entrenado en una unica pasada sobre ~1.040 millones de tokens y con un corpus estrechamente sesgado hacia las cuatro categorias del leaderboard, lo que limita su generalizacion fuera de esos dominios.
- Sesgos desconocidos: no se documenta una evaluacion de sesgos; el corpus incluye fuentes web y sinteticas con posibles sesgos de dominio.
- Licencia de pesos Apache-2.0, pero los datos de entrenamiento tienen licencias heterogeneas (ODC-By, Apache-2.0, CC-BY-4.0, CC-BY-SA-4.0, GFDL y terminos DeepSeek/Phi-4 para algunos subconjuntos sinteticos de Nemotron); conviene revisar la procedencia antes de un uso comercial.
- No apto para produccion en tareas que requieran precision factual, razonamiento complejo o soporte multilingue.
- El indice de leaderboard reportado (18,69) se calculo sin ArithMark-4, por lo que no es directamente comparable con puntuaciones que incluyan ese conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nexus-Labs/Nexus-v1-50M
- Modelo predecesor Nexus-v1-3M: https://huggingface.co/Nexus-Labs/Nexus-v1-3M
- Resultados de busqueda web: sin enlaces relevantes al modelo (los resultados corresponden a Nexus Mods, la revista Nexus y la entrada de Wikipedia sobre "Nexus", no relacionados con Nexus-Labs).
