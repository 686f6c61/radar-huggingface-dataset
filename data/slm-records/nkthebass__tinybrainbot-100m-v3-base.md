# SLM-Records/nkthebass__tinybrainbot-100m-v3-base

## Resumen

TinyBrainBot-100M-v3-Base es un modelo de lenguaje de 100 millones de parámetros (100.092.672 en el repositorio del Hub, 75,5 millones sin contar los embeddings) entrenado desde cero por el usuario nkthebass y publicado bajo el identificador SLM-Records/nkthebass__tinybrainbot-100m-v3-base. Es un modelo base, no ajustado para chat ni alineado, pensado como pieza de investigación sobre modelos de lenguaje pequeños.

Su propuesta es competir con SupraLabs/Supra2-100M, de la misma clase y tamaño, empleando un presupuesto menor de tokens de entrenamiento: 25.000 millones frente a 30.000 millones. Según la model card, supera a Supra2-100M-Base en 6 de las 7 tareas evaluadas con EleutherAI lm-eval-harness en modo 0-shot.

Es relevante ahora por dos motivos: demuestra que un presupuesto de cómputo modesto (25B tokens) puede producir un modelo de 100M con capacidades medidas de razonamiento de opción múltiple, y por su licencia Apache 2.0 y su formato Llama-compatible con pesos safetensors y GGUF en F16, que lo hacen desplegable en cualquier portátil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama, embeddings atados |
| Parametros totales | 100.092.672 (75,5 millones sin embeddings) |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Pesos originales en safetensors; se publica un GGUF F16 (no se indica disponibilidad de cuantizaciones de menor precision) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (F16) |

Datos de arquitectura adicionales de la model card: hidden size 768, 12 capas, 12 cabezas de atención con 4 cabezas KV (GQA), dimensión de la feed-forward 2048 y vocabulario de 32.000 tokens.

## Arquitectura y entrenamiento

Modelo transformer decoder-only con esquema Llama y embeddings atados (tied embeddings). Usa GQA con 12 cabezas de consulta y 4 de clave/valor, hidden size de 768, 12 capas, FFN de 2048, ventana de 1024 tokens y vocabulario de 32.000 tokens.

El preentrenamiento se realiza con 25B tokens con un esquema de decrecimiento de learning rate WSD (warmup-stable-decay) sobre una mezcla de fineweb-edu, dclm, wikipedia, gutenberg y cosmopedia, seguida de una fase de anneal orientada a calidad. Después se aplica una continuación corta centrada en conocimiento. No se menciona ninguna fase de RLHF ni DPO, coherente con su condición de modelo base.

La model card no detalla innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, etc.). El GGUF F16 distribuido incorpora una plantilla con `add_space_prefix=false` y espacio inicial para replicar la tokenización original.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 1024 tokens.
- Razonamiento de opcion multiple: ARC-Easy, ARC-Challenge, OpenBookQA, PIQA y WinoGrande son los ámbitos donde el autor reporta mejores resultados.
- Conocimiento general muy limitado (MMLU en torno al 25 %), orientado a preguntas sencillas.
- Completado de texto, no chat ni seguimiento de instrucciones: es un modelo base. El autor referencia una variante instruct y otra math como modelos complementarios.
- Idiomas: únicamente inglés.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling o function calling: no disponible y no esperado para un modelo base de 100M sin fine-tuning.
- Agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Evaluación de técnicas de entrenamiento a baja escala: sirve como referencia reproducible (lm-eval v0.4.12, 0-shot) para comparar presupuestos de tokens, esquemas de LR tipo WSD y mezclas de datos en un ordenador personal.
- Investigación en dato/eficiencia de tokens: con 25B tokens frente a los 30B de Supra2-100M obtiene resultados comparables, lo que lo convierte en un caso de estudio para ablaciones de datos y número de tokens.
- Clasificación y puntuación por probabilidad (perplexity based scoring): puntuar candidatos en tareas de opción múltiple o de selección de respuesta, tareas típicas de los benchmarks del autor.
- Prototipado de pipelines de generación en local: con 0,4 GB de repositorio y un GGUF F16, cabe en portátiles y sirve para validar código de inferencia con transformers o llama.cpp antes de subir a un modelo mayor.
- Completado de texto corto y demostraciones didácticas: generación de continuaciones de hasta 1024 tokens para ilustrar cómo funciona un LM pequeño dentro de un curso o artículo técnico.
- Base para fine-tuning experimental: al estar bajo Apache 2.0 y sin alineación previa, es una pieza razonable para experimentos de SFT propio con conjuntos pequeños de datos en inglés.
- Benchmarking de herramientas de inferencia: útil para medir sobrecostes de plantillas de chat, cuantización y tokenización en motores como llama.cpp u Ollama antes de emplear modelos mayores.

## Benchmarks y rendimiento

Datos de la model card, EleutherAI lm-eval-harness v0.4.12, 0-shot, evaluado sobre el repositorio HF (no sobre el GGUF). Metodología: `acc_norm` en HellaSwag, ARC-Easy, ARC-Challenge, OpenBookQA y PIQA; `acc` en WinoGrande y MMLU.

| Benchmark | Este modelo | Supra2-100M-Base | Supra2-100M-Instruct |
|---|:---:|:---:|:---:|
| ARC-Easy | 54,7 | 47,8 | 44,4 |
| ARC-Easy (acc bruta) | 58,6 | 54,3 | 51,4 |
| ARC-Challenge | 30,1 | 24,8 | 24,7 |
| ARC-Challenge (acc bruta) | 26,6 | 22,4 | 22,7 |
| OpenBookQA | 34,0 | 32,0 | 30,4 |
| OpenBookQA (acc bruta) | 22,6 | 19,0 | 17,2 |
| WinoGrande | 53,0 | 50,7 | 50,5 |
| PIQA | 66,2 | 65,5 | 64,4 |
| PIQA (acc bruta) | 65,7 | 65,4 | 64,3 |
| MMLU | 25,0 | 23,3 | 25,8 |
| HellaSwag | 32,6 | 36,0 | 35,9 |
| HellaSwag (acc bruta) | 30,0 | 31,7 | 31,5 |

El autor resume el resultado como 6 de 7 tareas por delante de Supra2-Base y 5 de 7 frente a Supra2-Instruct, con HellaSwag como la única tarea donde gana Supra. No se publican resultados de HumanEval, GSM8K ni otras tareas de generación abierta en la información disponible.

## Requisitos de hardware

- VRAM estimada: en float32 (como en el script de lm-eval) unos 400 MB solo de pesos más activaciones; con el GGUF F16 ronda los 200 MB más overhead de contexto y búferes.
- GPU recomendadas: cualquier GPU moderna es suficiente; para uso intensivo no se necesita nada más allá de una GeForce GTX/RTX de gama baja o media, y el modelo funciona también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con 1 GB de VRAM libre o menos, e incluso en Raspberry Pi.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, text-generation-inference y endpoints compatibles (según los tags del modelo), llama.cpp, Ollama y LM Studio mediante el GGUF F16 incluido.
- Latencia y throughput estimados: no disponibles; no se aportan mediciones del autor. A título orientativo por tamaño, no por medición publicada, un modelo de 100M en una GPU de consumo genera cientos de tokens por segundo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Evaluacion clave | Disponibilidad |
|---|---|---|---|---|---|
| TinyBrainBot-100M-v3-Base | 100M (75,5M no embeddings) | 1024 | Apache 2.0 | ARC-Easy 54,7; ARC-C 30,1; PIQA 66,2; MMLU 25,0; HellaSwag 32,6 | HF: safetensors y GGUF F16 |
| Supra2-100M-Base | ~100M | no disponible | no disponible en la informacion | ARC-Easy 47,8; ARC-C 24,8; PIQA 65,5; MMLU 23,3; HellaSwag 36,0 | HF: SupraLabs/Supra2-100M |
| Supra2-100M-Instruct | ~100M | no disponible | no disponible en la informacion | ARC-Easy 44,4; ARC-C 24,7; PIQA 64,4; MMLU 25,8; HellaSwag 35,9 | HF: SupraLabs/Supra2-100M |

Solo se dispone de estos dos modelos comparables en la información proporcionada; no se aportan otras alternativas de la misma clase.

## Limitaciones y advertencias

- Modelo base: no está ajustado para chat ni sigue instrucciones; la model card recomienda la variante instruct para conversación y la math para aritmética.
- Generación abierta limitada y factibilidad poco fiable: un modelo de 100M con benchmark MMLU en 25,0 puede producir afirmaciones incorrectas con apariencia creíble; usar solo con verificación humana.
- Ventana de contexto corta: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idioma: solo inglés; el rendimiento en castellano no está evaluado y es previsiblemente pobre.
- Sin alineación ni seguridad: no se realizó RLHF/DPO, por lo que la salida puede ser sesgada, tóxica o inconsistente sin filtros externos.
- Evaluación limitada: los números publicados son de opción múltiple 0-shot; no hay resultados de generación libre, código ni matemáticas, y no se pueden extrapolar a otros usos.
- Advertencia sobre el GGUF: la model card indica que hay que evaluar el repositorio HF, no el GGUF, porque la ruta `--multiple-choice` de llama.cpp infravalora estas tareas; la ruta `.hellaswag` sí es válida.
- Licencia: Apache 2.0 permite uso comercial y modificación con atribución; sigue las obligaciones estándar de la licencia (incluir aviso de copyright y cambios).
- El repositorio se publicó el 2026-12-31 con 0 descargas y 0 likes: no hay comunidad, informes de incidencias ni validación independiente de los benchmarks reportados por el autor.
- Tamaño del repositorio: 0,4 GB, correspondiente a los pesos safetensors más el GGUF F16.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-100m-v3-base
- Variante instruct: https://huggingface.co/nkthebass/tinybrainbot-100m-v3-instruct
- Variante math: https://huggingface.co/nkthebass/tinybrainbot-100m-v3-math
- Modelo comparable Supra2-100M: https://huggingface.co/SupraLabs/Supra2-100M
- EleutherAI lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
