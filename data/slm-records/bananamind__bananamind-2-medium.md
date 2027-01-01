# SLM-Records/BananaMind__BananaMind-2-Medium

## Resumen

BananaMind-2-Medium es un modelo de lenguaje causal decoder-only entrenado desde cero por BananaMind sobre un currículo de 50.000 millones de tokens. Con 49.559.552 parámetros (unos 50M), pertenece a la categoría de small language models (SLM) y su meta es ofrecer una base compacta y entrenable en hardware modesto para tareas educativas, de razonamiento aritmético y de generación de código Python.

El modelo destaca por dos decisiones técnicas concretas: un tokenizador BPE a nivel de byte con conciencia de dígitos (12.288 tokens, con cada dígito aislado) y un plan de entrenamiento por fases que concentra datos de matemáticas y Python en la segunda mitad del cómputo. La ventana de contexto es de 3.072 tokens, suficiente para documentos cortos y diálogos multi-turno acotados pero lejos de los modelos contemporáneos de 8K-128K.

Es relevante ahora porque ejemplifica la tendencia de modelos base pequeños con recetas de entrenamiento publicadas en detalle, licencia Apache 2.0 y una comparativa pública con otros modelos del mismo orden de magnitud (Supra, Veyra2), lo que permite reproducir o auditar la metodología.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BananaMind2MediumForCausalLM), GQA con QK norm, RoPE theta 100.000, SwiGLU, RMSNorm (eps 1e-6), embeddings atados |
| Parámetros totales | 49.559.552 (model card; metadatos del Hub: 55.851.008) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens |
| Profundidad | 12 capas, hidden size 512, intermediate 1.920, 8 cabezas de atención, 2 cabezas KV, head dim 64 |
| Tipos de cuantización | no disponible (pesos publicados en precisión sin cuantizar; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código custom: `configuration_bananamind2medium.py`, `modeling_bananamind2medium.py`; requiere `trust_remote_code`) |
| Tamaño de vocabulario | 12.288 (BPE byte-level con pre-tokenización conciente de dígitos y normalización NFKC) |
| Tokens especiales | `<|pad|>` 0, `<|bos|>` 1, `<|eos|>` 2, `<|unk|>` 3 |
| Caché de generación | KV cache soportada (`generation_config.json`) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

Arquitectura Transformer decoder-only custom con 12 capas, hidden size 512, MLP SwiGLU de dimensión intermedia 1.920, atención de grupo de consulta (GQA) con 8 cabezas de consulta y 2 de clave/valor, normalización de QK, RoPE con theta 100.000, RMSNorm y embeddings atados de entrada/salida. El tokenizador BPE es byte-level con dígitos aislados antes de la fusión BPE (por ejemplo, `18` se convierte en los tokens 20 y 27), lo que evita que enteros largos se colapsen en tokens únicos y favorece la aritmética por dígitos.

Entrenamiento: 50.000B de mezcla final con FineWeb-Edu (22,836B, 45,67%), DCLM (10,942B, 21,88%), Cosmopedia-v2 (8,564B, 17,13%), FineMath-4+ (5,233B, 10,47%) y NPSet-2 Python Edu (2,424B, 4,85%). La receta usó un currículo por fases con rebalanceo explícito: fase de foundation (0-10B tokens) dominada por web educativa; skill ramp (10-20B) sube Python del 0,61% al 7,31% y FineMath del 5,29% al 13,59%; reasoning hold (20-36B); rebalance (36-46B); y cooldown de calidad (46-50B) con retorno parcial a web educativa. Pasos: 90.421 (planificados 90.422), secuencia 3.072, micro batch 12, grad accum 15, batch efectivo 180 secuencias (552.960 tokens por paso). Optimizador AdamW (betas 0,9/0,95), lr pico 1,8e-3, warmup 2.000 pasos, schedule warmup-stable-decay con decaimiento coseno y ratio 0,15, weight decay 0,1 hasta 20B tokens y 0,01 después, gradient clipping 1,0, z-loss 1e-4 hasta 20B tokens, PyTorch compile activado, semilla 1337. No se documenta RLHF, DPO ni SFT: es un modelo base.

## Capacidades

- Generación de texto en inglés (unigramas, completados, resúmenes cortos) condicionada por prefijo; es un modelo base sin ajuste instructivo.
- Razonamiento aritmético básico apoyado en el tokenizador con dígitos aislados (ArithMark 2.0 evalúa operaciones por dígitos).
- Comprensión y generación de código Python (corpus NPSet-2 Python Edu, 2,424B tokens).
- Sentido común y conocimiento enciclopédico acotado (evaluado por HellaSwag, ARC, PIQA).
- Ventana de contexto de 3.072 tokens con KV cache para generación autoregresiva.
- Tool calling / function calling: no soportado (modelo base, sin plantilla de chat ni formato de llamadas).
- Agentes y multi-step reasoning: no disponibles en inferencia sin ajuste posterior.
- Multilingüe: limitado a inglés; el tokenizador byte-level puede codificar otros idiomas, pero el entrenamiento solo cubre en.

## Casos de uso

- Experimentación académica con recetas de preentrenamiento: al publicarse el currículo por fases, la configuración por campo y el seed, se puede reproducir o modificar la receta en una sola GPU para estudiar efectos del tokenizador o del mix de datos.
- Inferencia local en portátil o mini-PC: con ~50M de parámetros y 0,2 GB de repo, se puede ejecutar en CPU o en una GPU consumer de gama baja como prueba de concepto sin cuantización avanzada.
- Prototipado de modelos de lenguaje para educación aritmética: el tokenizador con dígitos aislados lo hace adecuado para probar tareas de cálculo elementales (sumas, comparación de cifras) en investigación didáctica.
- Generación asistida de Python en entornos de bajo consumo: como base para ajustes supervisados en dominios Python educativos, ofreciendo completado de código en contextos cortos (<3.072 tokens).
- Evaluación de tokenizadores: sirve como referencia para medir impacto del digit-aware pre-tokenization frente a tokenizadores estándar sobre tareas numéricas y de razonamiento.
- Ajuste fino ligero en GPU consumer: entrene LoRA sobre el modelo con Hugging Face `transformers` para tareas de completado de texto en inglés o clasificación con cabecera encima, partiendo de una base Apache 2.0 sin restricciones comerciales.
- Comparativa de SLM en investigación: banco de pruebas para alinear metodologías de evaluación de ArithMark 2.0 y `lm_eval` sobre un modelo base sin post-entrenamiento.

## Benchmarks y rendimiento

Resultados autodeclarados con `lm_eval` y el script oficial de ArithMark 2.0 (acc_norm para ARC, PIQA y HellaSwag). No hay evaluación independiente en el Open SLM Leaderboard.

| Modelo | Media | HellaSwag | ARC Easy | ARC Challenge | PIQA | ArithMark 2.0 |
|---|---:|---:|---:|---:|---:|---:|
| BananaMind-2-Medium | 39,27 | 32,43 | 43,81 | 25,34 | 61,86 | 28,20 |
| Supra 1.5 Base | 39,52 | 29,78 | 48,40 | 25,51 | 60,01 | 31,32 |
| Supra 50M Base | 39,21 | 31,83 | 45,88 | 25,00 | 62,51 | 27,04 |
| Veyra2-Apricot-50M-Base | 38,81 | 31,28 | 42,47 | 23,29 | 62,13 | 28,96 |
| BananaMind-2-Mini | 37,67 | 29,80 | 39,06 | 25,34 | 59,41 | 29,28 |

Nota: las cifras pueden variar ligeramente según el entorno de evaluación. No se han publicado datos de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,2-0,4 GB con pesos en bf16/fp16 (0,2 GB de parámetros más activaciones); por debajo de 0,1 GB en cuantización int8/4-bit si se convirtiera a GGUF (no publicado).
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM; funciona sin problema en RTX 3060/4060/4070/4090, A100, H100 e incluso en GPU integrada.
- Cabe en GPU consumer: sí, ampliamente; también en CPU (Apple Silicon, x86 AVX2).
- Opciones de despliegue: Hugging Face `transformers` con `trust_remote_code=True` (arquitectura custom `BananaMind2MediumForCausalLM`); soporte en vLLM, llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: no disponibles; al ser un modelo de 50M en contexto corto debería ser muy bajo por token, pero no se reportan cifras.
- Almacenamiento: repo de 0,2 GB con pesos, tokenizador y código custom.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media benchmarks (según tabla) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BananaMind-2-Medium | 49,56M | 3.072 | 39,27 | Apache 2.0 | HF (custom code) |
| Supra 1.5 Base | no disponible | no disponible | 39,52 | no disponible | no disponible |
| Supra 50M Base | ~50M (por nombre) | no disponible | 39,21 | no disponible | no disponible |
| Veyra2-Apricot-50M-Base | ~50M (por nombre) | no disponible | 38,81 | no disponible | no disponible |
| BananaMind-2-Mini | no disponible | no disponible | 37,67 | no disponible | HF (mismo autor) |

Únicamente se dispone de los datos comparativos de la propia model card; no hay información de parámetros, contexto o licencias de los modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instructivo: no sigue instrucciones ni tiene plantilla de chat; cualquier uso conversacional requiere ajuste adicional.
- Únicamente inglés: el entrenamiento no cubre otros idiomas; el comportamiento fuera del inglés es impredecible.
- Ventana de contexto corta (3.072 tokens): no apta para documentos largos, RAG con muchos fragmentos ni conversaciones multi-turno extensas.
- Capacidad limitada por 50M de parámetros: tasas bajas en sentido común y conocimiento (HellaSwag 32,43; ARC Challenge 25,34); alto riesgo de alucinación en hechos específicos y plausible-sounding pero incorrecta.
- No soporta tool calling, agentes ni razonamiento en cadena: no está alineada con RLHF/DPO.
- Benchmarks autodeclarados y sin evaluación independiente en el Open SLM Leaderboard; la comparación con Supra y Veyra2 proviene de la propia model card del autor.
- Requiere `trust_remote_code=True` por la arquitectura custom (`bananamind2_medium`); auditar el código antes de producción.
- Discrepancia entre el recuento de parámetros de la model card (49.559.552) y los metadatos del Hub (55.851.008): conviene verificar la fuente antes de dimensionar despliegue.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales conocidas, manteniendo atribución y avisos.
- No se publican datos de cuantización, por lo que la reducción de memoria para despliegue requiere generarla con herramientas externas.
- Tokenizador custom con dígitos aislados: puede penalizar el rendimiento en textos donde los números aparezcan muy frecuentes por mayor longitud de secuencia resultante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2-Medium
- Dataset ArithMark 2.0 (referenciado): https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
