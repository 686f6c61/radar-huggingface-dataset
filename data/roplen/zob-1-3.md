# roplen/zob-1.3

## Resumen

Zob 1.3 es un modelo de lenguaje de 10.142.208 parámetros entrenado desde cero por un autor individual (roplen) como proyecto personal en una única GPU RTX 4060. Se trata de un modelo de chat de escala "tiny" que responde preguntas aritméticas sencillas, escribe funciones Python pequeñas, mantiene conversaciones cortas y genera historias. Su relevancia radica en que documenta de forma completa un pipeline de entrenamiento reproducible (base más fase de chat) con innovaciones de atención recientes aplicadas a un modelo de 10M.

La arquitectura es un transformer de 10 capas con d_model 256, 4 cabezas, SwiGLU de 704 dimensiones intermedias, contexto de 512 tokens, RoPE, RMSNorm, embeddings atados, QK-norm tras RoPE y normalización de embeddings. Incorpora dos técnicas recientes: Exclusive Self Attention (XSA) y una compuerta sigmoide por cabeza de atención (gated attention).

El modelo se distribuye exclusivamente en PyTorch y safetensors: las dos técnicas de atención no están soportadas por llama.cpp, LM Studio ni Ollama, por lo que no existe versión GGUF. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; 10 capas, d_model 256, 4 cabezas, SwiGLU 704, RoPE, RMSNorm, embeddings atados, QK-norm tras RoPE, embedding norm, Exclusive Self Attention (XSA), gated attention (una compuerta sigmoide por cabeza) |
| Parametros totales | 10.142.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (no hay versiones cuantizadas publicadas; solo pesos en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch); repo de 0,1 GB; incluye `base/` con el modelo pre-chat |

## Arquitectura y entrenamiento

Zob 1.3 es un transformer decoder-only de 10 capas con dimensión de modelo 256, 4 cabezas de atención y capa feed-forward SwiGLU de dimensión intermedia 704. Usa RoPE, RMSNorm, embeddings atados entre entrada y salida, QK-norm aplicada después de RoPE y normalización del embedding. Las dos innovaciones técnicas destacadas son Exclusive Self Attention (XSA, arXiv:2603.09078) y una gated attention con una compuerta sigmoide por cabeza (arXiv:2505.06708). El tokenizador es un BPE byte-level de 8.192 tokens con los dígitos separados uno a uno y token de fin `<|end|>` con id 0.

El entrenamiento se realizó con el optimizador Muon en una RTX 4060 y consta de dos fases. La fase de lectura (base) suma 16.500 pasos y aproximadamente 541M tokens procedentes de historias, diálogos, Wikipedia en inglés simple, Python y aritmética; da como resultado el checkpoint en `base/`. La fase de chat añade 6.000 pasos y unos 197M tokens de conversaciones con formato You/Zob, con cálculo de pérdida únicamente sobre las respuestas; produce el modelo principal.

Los datasets empleados son roneneldan/TinyStories (cdla-sharing-1.0), allenai/soda (cc-by-4.0), flytech/python-codes-25k (mit), ProCreations/SimpleMath (mit), Vezora/Tested-143k-Python-Alpaca (apache-2.0), HuggingFaceTB/everyday-conversations-llama3.1-2k (apache-2.0), wikimedia/wikipedia en inglés simple de 2023-11-01 (cc-by-sa-3.0, gfdl) y HuggingFaceTB/smol-smoltalk (apache-2.0). Buena parte de los ejemplos aritméticos se generaron con script y son siempre correctos.

## Capacidades

- Generación de texto en inglés con foco en historias cortas y diálogo breve.
- Aritmética de números pequeños: suma, resta, división, multiplicación y problemas verbales.
- Escritura de funciones Python pequeñas, con datos de python-codes-25k y Tested-143k-Python-Alpaca.
- Modo "step by step": puede escribir pasos intermedios si se le pide explícitamente (por ejemplo, "23 x 47 step by step").
- Conversación de formato fijo You/Zob según el prompt documentado en la model card.
- Continuación de texto con el modelo base (`base/`).
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta capacidad multilingüe: el único idioma declarado es inglés.
- No tiene visión, audio ni modo de razonamiento tipo etiquetas think.

## Casos de uso

- Práctica de entrenamiento desde cero: reproduce un pipeline completo (base más chat, Muon, BPE byte-level de 8k) en una GPU de consumo, útil para aprender y validar recetas de preentrenamiento en miniatura.
- Tareas educativas de aritmética elemental: el modelo acierta sumas, restas y divisiones de números pequeños (100 %, 99 % y 79 % en la evaluación del autor), por lo que sirve como demostración didáctica de capacidades aritméticas con 10M parámetros.
- Asistente de juguete para cuentos cortos: con contexto de 512 tokens y TinyStories en el entrenamiento, genera historias muy breves en inglés; encaja en aplicaciones recreativas integradas en terminal.
- Generación de fragmentos de código Python muy pequeños: evita la sobrecarga de un modelo grande cuando solo se necesitan funciones triviales de una o dos líneas.
- Ejemplo reproducible de integración con Hugging Face: `chat.py` y `model.py` ilustran cómo cargar un modelo custom con XSA y gated attention en PyTorch con tokenizers y safetensors.
- Evaluación de técnicas de atención (XSA y gated attention): sirve como banco de pruebas a pequeña escala para comparar arquitecturas alternativas frente a una línea base; el autor compara con la anterior versión Zob 1.2.1.
- Demos de bajo consumo en entornos sin GPU dedicada: con 10M de parámetros y 0,1 GB de repo, el modelo se carga en CPU sin problemas para experimentos puntuales.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Tarea | Zob 1.3 | Zob 1.2.1 |
|---|---|---|
| Aritmética (media, held-out) | 86 % | 70 % |
| Sumas | 100 % | no disponible |
| Restas | 99 % | no disponible |
| Divisiones | 79 % | no disponible |
| Multiplicaciones | 52 % | no disponible |
| Problemas verbales | 73 % | no disponible |
| Bits per character | 0,867 | 0,889 |
| Brain Dead quiz | 5/10 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repo pesa 0,1 GB y los parámetros son 10,1M. En fp32 ocupa del orden de 40 MB más overhead, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: el propio autor entrenó en una RTX 4060; cualquier GPU con unos pocos cientos de MB de VRAM es suficiente. También funciona en CPU.
- Cabe en cualquier GPU consumer actual (RTX 30xx, 4xxx, integradas) y en Apple Silicon sin problemas.
- Opciones de despliegue: solo PyTorch. El autor avisa de que llama.cpp, LM Studio y Ollama no soportan XSA ni la compuerta por cabeza; para esas herramientas propone usar la versión anterior Zob 1.2.1. Uso previsto: `pip install torch tokenizers safetensors` y `python chat.py` (o `python chat.py --base` para continuar texto con el modelo base).
- Latencia y throughput: no disponibles en la información proporcionada; con 10M de parámetros son muy reducidos en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zob 1.3 | 10.142.208 | 512 tokens | Aritmética media 86 %, BPC 0,867 | apache-2.0 | Hugging Face, solo PyTorch/safetensors |
| Zob 1.2.1 | no disponible | no disponible | Aritmética media 70 %, BPC 0,889 | no disponible | Hugging Face, compatible con GGUF (según el autor) |
| Otros modelos tiny comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada por el autor es frente a la versión anterior Zob 1.2.1; no se han facilitado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Alucinación: el propio autor advierte de que el modelo inventa hechos y que a menudo pierde el hilo de la conversación. No debe usarse en producción real.
- Escala: 10M de parámetros y 512 tokens de contexto limitan gravemente el razonamiento y la memoria conversacional.
- Idioma: entrenado solo en inglés; no es fiable en castellano ni en otras lenguas.
- Aritmética: pese a la mejora respecto a 1.2.1, la multiplicación (52 %) y los problemas verbales (73 %) siguen siendo puntos débiles; las cifras provienen de evaluación del propio autor.
- Compatibilidad: no hay versión GGUF por incompatibilidad de XSA y gated attention con llama.cpp, LM Studio y Ollama; para esos entornos hay que recurrir a Zob 1.2.1.
- Licencia: los pesos y el código están bajo Apache 2.0, pero los datasets conservan sus licencias propias (CDLA-Sharing-1.0 para TinyStories, cc-by-sa-3.0/gfdl para Wikipedia, entre otras), lo que conviene revisar si se redistribuyen derivados.
- Prompt format rígido: el modelo espera el formato You/Zob con `<|end|>` para el corte de turno; desviarse de ese formato degrada la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roplen/zob-1.3
- Versión anterior compatible con GGUF: https://huggingface.co/roplen/zob-1.2.1
- Paper Exclusive Self Attention: https://arxiv.org/abs/2603.09078
- Paper gated attention: https://arxiv.org/abs/2505.06708
- Dataset roneneldan/TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset allenai/soda: https://huggingface.co/datasets/allenai/soda
- Dataset flytech/python-codes-25k: https://huggingface.co/datasets/flytech/python-codes-25k
- Dataset ProCreations/SimpleMath: https://huggingface.co/datasets/ProCreations/SimpleMath
- Dataset Vezora/Tested-143k-Python-Alpaca: https://huggingface.co/datasets/Vezora/Tested-143k-Python-Alpaca
- Dataset HuggingFaceTB/everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HuggingFaceTB/smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
