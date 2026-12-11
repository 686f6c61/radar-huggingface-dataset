# Nexus-Labs/Nexus-v1.1-10M

## Resumen

Nexus-v1.1-10M es un modelo de lenguaje base de 9.971.968 parametros construido con la arquitectura Qwen2 (`Qwen2ForCausalLM`) y entrenado desde cero por Nexus-Labs. Se trata de la revision del modelo Nexus-v1-10M, con la misma arquitectura, tokenizer y configuracion de entrenamiento, pero con un cambio en los datos de preentrenamiento (la mezcla "Nexus pretraining mix v3.1") y el doble de pasadas sobre ellos (2 en lugar de 1). No esta ajustado por instrucciones: es un modelo base puro.

El modelo resuelve un problema muy concreto: demostrar que es posible entrenar un transformer funcional desde cero en una unica GPU de portatil (NVIDIA RTX 5090 Laptop). Con 256 dimensiones de ancho, 10 capas y una ventana de contexto de 512 tokens, esta disenado como banco de pruebas para experimentacion de bajo coste, no como modelo de produccion.

Su relevancia actual es la de un "small language model" (SLM) reproducible y ligero, util para estudiar dinamicas de entrenamiento, tokenizers y curvas de aprendizaje en entornos con recursos minimos. Los resultados publicados son modestos y el propio autor advierte que el modelo genera texto fluido pero a menudo incorrecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only con embeddings de entrada/salida atados |
| Parametros totales | 9.971.968 (2.097.152 corresponden a la tabla de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de ~10M parametros, la cuantizacion es poco relevante en la practica) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos); los datos de entrenamiento tienen licencias mixtas, con dos fuentes no comerciales (wikiHow CC BY-NC-SA y SciQ CC-BY-NC-3.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2 con 256 dimensiones de ancho y 10 capas. La atencion usa 4 cabezas de 64 dimensiones con 2 cabezas key-value (grouped-query attention) y RoPE con base 1.000.000. El MLP es SwiGLU con dimension intermedia de 768. El vocabulario es de 8.192 tokens, con un tokenizer BPE byte-level de 8.192 entradas construido al estilo del tokenizer de Qwen2.5: normalizacion NFC, mismo pre-tokenizer (cada digito es un token separado) y `<|endoftext|>` (id 0) para fin de documento y padding. Los embeddings de entrada y salida estan atados.

El entrenamiento se realizo desde cero con inicializacion aleatoria (semilla 42), en float32 con autocast bfloat16, sobre una unica NVIDIA RTX 5090 Laptop GPU. Se dieron 70.224 pasos en total: 2 pasadas de 35.112 pasos, con 64 secuencias de 512 tokens por paso, lo que suma 2.300 millones de tokens procesados. El optimizador fue AdamW (beta 0.9/0.95, weight decay 0.1, eps 1e-8), con clipping de gradiente 1.0, learning rate pico de 1.5e-3, 500 pasos de warmup y decaimiento coseno hasta 1.5e-4 a lo largo de ambas pasadas. La perdida de validacion final fue de 2.349 sobre 1.000 secuencias reservadas de la misma mezcla.

Los datos de entrenamiento (Nexus pretraining mix v3.1) suman aproximadamente 1.000 millones de tokens Qwen2.5 (1,97 millones de documentos en ingles) en cuatro partes iguales orientadas a las categorias del leaderboard: explicaciones cientificas escolares (ARC), actividades cotidianas y guias practicas (HellaSwag), texto fisico de "como hacer" (PIQA) y aritmetica de primaria con soluciones paso a paso. Las fuentes principales incluyen FineWeb-Edu, Cosmopedia v1/v2, wikiHow, SimpleStories, Atlantic-CC, NVIDIA Nemotron (generativo, CC-Math), TinyGSM, NuminaMath, OpenMathInstruct-2, Tulu-3 persona math, OpenStax, SciQ, QASC, OpenBookQA y ScienceQA. Se aplico descontaminacion eliminando cualquier documento que compartiera una secuencia de 10 palabras con items de validacion o test de ARC, HellaSwag, PIQA o ArithMark (unos 19.000 documentos), ademas de duplicados exactos y casi-duplicados por MinHash y plantillas repetidas. El propio autor advierte que la mezcla se selecciono hacia los temas de esos benchmarks, por lo que las puntuaciones en ellos son superiores a lo que daria la capacidad general del modelo.

## Capacidades

- Generacion de texto en ingles: completado de frases y parrafos coherentes a nivel superficial, con coherencia local limitada por el tamano del modelo.
- Razonamiento aritmetico basico: entrenado especificamente con aritmetica de primaria y soluciones trabajadas; obtiene resultados por encima del azar en ArithMark-2 y ArithMark-3, aunque por debajo de Nexus-v1-10M en NX-Math.
- Conocimiento escolar de ciencias: cubierto por las fuentes ARC, SciQ, QASC, OpenBookQA y ScienceQA.
- Texto procedimental y de "como hacer": cubierto por wikiHow y PIQA.
- No soporta tool calling ni function calling: es un modelo base sin ajuste por instrucciones.
- No soporta agentes ni razonamiento multi-paso: carece de modo thinking y de cualquier capacidad de planificacion.
- Multilingue: no, solo ingles.
- Sin capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Experimentacion educativa con SLMs: sirve para estudiar curvas de aprendizaje, efectos del numero de pasadas sobre los datos y del diseno de la mezcla de entrenamiento en un modelo que cabe en una GPU de consumo. Es adecuado porque todo el proceso de entrenamiento cabe en una RTX 5090 Laptop y esta documentado paso a paso.
- Banco de pruebas de tokenizers: al compartir tokenizer con Nexus-v1-3M y Nexus-v1-10M, permite comparar el efecto del tokenizer en el rendimiento sin cambiar otras variables. Util para investigacion de tokenizacion BPE byte-level.
- Reproduccion de baselines de bajo coste: su configuracion (semilla, pasos, learning rate, hardware) esta completamente especificada, lo que lo convierte en un baseline reproducible para comparar tecnicas de entrenamiento.
- Generacion de texto de relleno en ingles: para prototipos de UI, tests de pipelines de generacion o demos de `text-generation-inference`, donde la correccion factual no es critica.
- Evaluacion de harnesses de benchmarks: el autor lo usa como entrada en el Nexus Open SLM Leaderboard (listado como `Nexus-10M-v31data-2ep`); sirve para validar pipelines de evaluacion zero-shot con lm-eval.
- Docencia sobre limitaciones de los LLM: genera texto fluido pero incorrecto, lo que lo hace util como ejemplo didactico de por que el tamano y los datos importan, y de como se disenan mezclas sesgadas hacia benchmarks.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (ejecucion propia, float32, conjuntos completos, harness lm-eval):

| Benchmark | Nexus-v1.1-10M | Nexus-v1-10M | Metrica |
|---|---|---|---|
| ARC-Easy | 45,96 | 41,41 | acc_norm |
| ARC-Challenge | 24,06 | 23,98 | acc_norm |
| HellaSwag | 28,91 | 27,79 | acc_norm |
| PIQA | 62,30 | 60,55 | acc_norm |
| ArithMark-3 | 38,00 | 35,90 | precision de log-verosimilitud normalizada por longitud |
| ArithMark-2 | 37,88 | 32,08 | precision de log-verosimilitud bruta |
| NX-Math (conjunto propio de 1.210 preguntas aritmeticas) | 29,50 | 32,23 | precision de log-verosimilitud normalizada por token |
| Indice (media normalizada por azar de HellaSwag, ARC y PIQA) | 14,38 | 11,70 | - |

Nota: el autor indica que ARC-Challenge esta por debajo del azar y HellaSwag apenas por encima, y que la mezcla de datos esta sesgada hacia estas categorias.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (9,97M parametros x 4 bytes ≈ 40 MB de pesos, mas overhead de activaciones y contexto); en la practica cabe en cualquier GPU con mas de 1 GB.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una NVIDIA RTX 5090 Laptop. Para inferencia basta con una GTX 1050, RTX 3050 o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo de la ultima decada, y tambien en CPU.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con safetensors de transformers. No se documentan variantes GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nexus-v1.1-10M | 9,97M | 512 | en | Apache-2.0 | Objeto de esta ficha; base, sin instruction tuning |
| Nexus-v1-10M | ~10M | 512 | en | Apache-2.0 | Version anterior del mismo autor; peor indice (11,70 frente a 14,38) |
| Nexus-v1-3M | ~3M | no disponible | en | no disponible | Modelo menor del mismo autor que comparte tokenizer |
| Modelos de tamano similar de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Calidad: es un modelo base de ~10M parametros; genera texto fluido en apariencia pero a menudo incorrecto. El propio autor lo advierte explicitamente.
- Sin ajuste por instrucciones: no sigue instrucciones, no soporta chat ni tool calling; no debe usarse como asistente.
- Contexto muy corto: 512 tokens de entrenamiento, insuficiente para la mayoria de casos de uso reales con documentos largos.
- Solo ingles: no soporta castellano ni otros idiomas.
- Rendimiento debil en benchmarks: ARC-Challenge por debajo del azar (24,06) y HellaSwag apenas por encima del azar (28,91).
- Sesgo de mezcla de datos: el entrenamiento se selecciono hacia las categorias de ARC, HellaSwag, PIQA y aritmetica, por lo que las puntuaciones en esos benchmarks sobreestiman la capacidad general.
- Riesgo de alucinacion: alto; al ser un modelo base pequeno, no hay garantia de veracidad factual.
- Licencia de los datos: aunque los pesos son Apache-2.0, dos fuentes de entrenamiento son no comerciales (wikiHow CC BY-NC-SA y SciQ CC-BY-NC-3.0), lo que conviene revisar antes de un uso comercial de los pesos.
- Sin datos de benchmarks independientes: todas las cifras proceden de la ejecucion del propio autor.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nexus-Labs/Nexus-v1.1-10M
- Modelo anterior Nexus-v1-10M: https://huggingface.co/Nexus-Labs/Nexus-v1-10M
- Modelo Nexus-v1-3M (tokenizer compartido): https://huggingface.co/Nexus-Labs/Nexus-v1-3M
- Leaderboard Nexus Open SLM: https://huggingface.co/spaces/Nexus-Labs/Nexus-Open-SLM-Leaderboard
