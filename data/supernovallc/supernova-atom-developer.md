# Supernovallc/Supernova-Atom-Developer

## Resumen

Supernova-Atom-Developer (ATOM, por "Autonomous Trained Optimized Machine") es un modelo de lenguaje base de tipo decoder-only desarrollado por Supernova AI and Software Foundations, orientado a la modelizacion de lenguajes de programacion. Se trata de un modelo experimental muy compacto, con 8.916.224 parametros (unos 8,9 millones), disenado para aprender patrones estadisticos de codigo fuente y predecir el siguiente token en secuencias de codigo. Es relevante como objeto de estudio por su escala minima, que permite entrenamiento y experimentacion en hardware asequible, y por su enfoque multilingue sobre 13 categorias de lenguajes de programacion y consulta.

Arquitectonicamente es un transformer causal clasico con 6 capas, dimension oculta 256, 8 cabezas de atencion, normalizacion RMSNorm, activacion SwiGLU, codificacion posicional rotatoria (RoPE) y embeddings de entrada/salida compartidos. El contexto maximo es de 512 tokens y el tokenizador es Byte-Level BPE con un vocabulario de 16.000 entradas. Se distribuye bajo licencia Apache 2.0.

Es importante subrayar que se trata de un modelo base sin ajuste por instrucciones (sin SFT ni RLHF): no sigue ordenes en lenguaje natural y debe evaluarse como una pieza de investigacion, no como un asistente de programacion listo para produccion. El propio autor advierte de que la sintaxis generada puede parecer correcta sin serlo logicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal |
| Parametros totales | 8.916.224 (8,916 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP16; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible para lenguaje natural; entrenado sobre codigo en 13 lenguajes de programacion y consulta |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_model.pt`), mas `config.json` y `tokenizer.json` |
| Dimension oculta | 256 |
| Capas transformer | 6 |
| Cabezas de atencion | 8 (dimension por cabeza 32) |
| Dimension intermedia FFN | 704 |
| Vocabulario | 16.000 tokens (Byte-Level BPE) |
| Codificacion posicional | RoPE |
| Normalizacion | RMSNorm |
| Activacion FFN | SwiGLU |
| Embeddings | atados entrada/salida |
| Tokens especiales | PAD=0, UNK=1, BOS=2, EOS=3 |

## Arquitectura y entrenamiento

ATOM es un transformer causal estandar de 6 capas con dimension oculta 256 y 8 cabezas de atencion de 32 dimensiones cada una. Emplea RMSNorm para la normalizacion, SwiGLU en la red feed-forward (dimension intermedia 704), RoPE como codificacion posicional y embeddings de entrada y salida atados, lo que reduce el numero de parametros efectivos. El tokenizador es Byte-Level BPE con 16.000 tokens, con pruebas de ida y vuelta para preservar saltos de linea y sangria del codigo.

El entrenamiento se realizo sobre codigo extraido del dataset publico `nampdn-ai/tiny-codes`: de 1.632.309 filas originales se extrajeron 1.183.440 muestras de bloques de codigo del campo `response`, quedando 1.159.771 muestras de entrenamiento y 23.669 de validacion (split 98/2 con semilla 42). El volumen total ronda los 314,4 millones de tokens de entrenamiento y 6,4 millones de validacion. La configuracion de preentrenamiento fue de 19.000 pasos, batch efectivo de 32 (microbatch 8 con acumulacion de gradiente 4), secuencia de 512 tokens, learning rate inicial 3e-4 con decaimiento hasta 3e-5, 500 pasos de warmup, optimizador AdamW con weight decay 0,1 y precision mixta FP16 sobre una unica GPU NVIDIA T4. En total se procesaron aproximadamente 311,3 millones de tokens. No se aplico SFT, RLHF ni DPO; es un modelo estrictamente base.

## Capacidades

- Prediccion de siguiente token sobre secuencias de codigo en 13 categorias: Rust, TypeScript, Python, JavaScript, Julia, Bash, C#, Ruby, Java, Go, C++, SQL y Cypher.
- Generacion de estructuras sintacticas reconocibles: funciones, declaraciones, clausulas SQL, comentarios y bloques de control.
- Modelizacion de patrones multilingues de codigo a nivel estadistico (sin garantia de rendimiento homogeneo entre lenguajes).
- Completado de codigo causal (code completion) a partir de un prefijo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision ni audio.
- No sigue instrucciones en lenguaje natural de forma fiable (modelo base sin SFT).
- Capacidades multilingues de lenguaje natural: no disponibles.

## Casos de uso

- Investigacion sobre modelos de lenguaje compactos: sirve como banco de pruebas de bajo coste para estudiar dinamicas de entrenamiento (curvas de perdida, efecto de hiperparametros) en una sola GPU T4, gracias a sus 8,9 M de parametros.
- Estudio de tokenizacion de codigo: permite analizar como un vocabulario Byte-Level BPE de 16.000 tokens segmenta lenguajes con sintaxis muy distinta (Rust frente a SQL o Cypher) y evaluar la preservacion de sangria y saltos de linea.
- Experimentos docentes con transformers decoder-only: su tamano reducido permite recorrer el pipeline completo (dataset, tokenizador, preentrenamiento, evaluacion de perplejidad) en un curso o taller sin infraestructura dedicada.
- Investigacion en code completion causal: util para medir la capacidad de un modelo minimo de continuar prefijos de codigo y comparar la perplejidad entre lenguajes del corpus.
- Analisis de transferencia entre lenguajes de programacion: al haberse entrenado con 13 categorias, permite estudiar si un modelo pequeno mezcla patrones sintacticos entre lenguajes (el autor documenta este fenomeno) y disenar experimentos de mitigacion.
- Generacion de datos sinteticos de baja fidelidad para pruebas de pipelines: util para validar herramientas de parseo o linters que deben tolerar codigo malformado, ya que el modelo produce sintaxis plausible pero a menudo incorrecta.
- Baseline de referencia en articulos o comparativas: como modelo base minimo contra el que medir mejoras de arquitecturas o datasets en tareas de modelizacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de validacion del preentrenamiento:

| Metrica | Resultado |
|---|---|
| Ventanas de evaluacion | 1.000 |
| Tokens evaluados | 512.000 |
| Mejor validation loss en entrenamiento | 1,5633 |
| Validation loss en evaluacion | 1,5691 |
| Perplejidad de evaluacion | 4,8023 |
| Tokens totales procesados en entrenamiento | 311.296.000 |

Las observaciones cualitativas del autor indican que el modelo produce estructuras de codigo reconocibles pero con errores frecuentes: continuaciones irrelevantes respecto al prefijo, mezcla de sintaxis entre lenguajes, sentencias o variables duplicadas y SQL con joins invalidos o alias repetidos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP16 (8,9 M de parametros equivalen a unos 18 MB de pesos; el resto corresponde a activaciones y buffers del tokenizador). Cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso integradas; el autor entreno en una NVIDIA T4. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs de portatil con poca VRAM.
- Opciones de despliegue: el repositorio solo incluye pesos PyTorch (`best_model.pt`) y `config.json`; no se publican variantes GGUF, por lo que llama.cpp u Ollama requeririan conversion manual. Es desplegable con PyTorch nativo y `transformers`/`tokenizers`; vLLM o TGI no estan documentados para este modelo y su utilidad seria marginal por el tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova-Atom-Developer | 8,9 M | 512 | Codigo multilingue, base | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | Texto general, base/instruct | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5 B | 32.768 | Codigo, base/instruct | Apache 2.0 | Hugging Face |
| StarCoder2-3B | 3 B | 16.384 | Codigo, base | BigCode OpenRAIL-M | Hugging Face |

No se dispone de benchmarks comparativos publicados para Supernova-Atom-Developer, por lo que la comparacion se limita a parametros, contexto y licencia. Frente a alternativas como SmolLM2-135M o Qwen2.5-Coder-0.5B, ATOM es entre uno y dos ordenes de magnitud menor y con un contexto mucho mas corto, lo que lo situa en una categoria distinta: experimentacion educativa mas que uso practico.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe explicitamente como no apto para produccion y sin revision humana no debe usarse en sistemas reales.
- Sintaxis reconocible no implica logica correcta: puede generar codigo con errores sintacticos o semanticos.
- El SQL generado puede no ejecutarse (joins invalidos, alias duplicados, sentencias incompletas).
- Puede mezclar patrones sintacticos de distintos lenguajes de programacion.
- Puede producir continuaciones irrelevantes o repetitivas respecto al prefijo.
- No sigue instrucciones en lenguaje natural de forma fiable al no tener SFT.
- Contexto muy limitado (512 tokens), insuficiente para archivos o funciones largas.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con `nampdn-ai/tiny-codes` hereda los sesgos y la distribucion de ese dataset.
- Riesgo de alucinacion elevado en terminos de codigo plausible pero incorrecto.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo hace desaconsejable cualquier uso en produccion sin validacion exhaustiva.
- No hay variantes cuantizadas ni formatos GGUF publicados, lo que limita el despliegue en herramientas de inferencia habituales sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/Supernovallc/Supernova-Atom-Developer
- Dataset de entrenamiento: https://huggingface.co/datasets/nampdn-ai/tiny-codes
- Repositorio del autor en Hugging Face: https://huggingface.co/Supernovallc
