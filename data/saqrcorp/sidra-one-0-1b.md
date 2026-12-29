# SaqrCorp/sidra-one-0.1B

## Resumen

Sidra One 0.1B es un modelo de lenguaje de 104,8 millones de parametros desarrollado desde cero por Saqr Tech and Development, con Karim Mohammed Yossry Saqr como fundador e investigador. Utiliza una arquitectura hibrida propia denominada CGS, que combina capas de mezcla de tokens Gated DeltaNet con atencion causal completa cada cuatro capas, y se distribuye como modelo solo de investigacion, sin evaluacion de seguridad.

El modelo se entrena con 2,5B de tokens en 2 GPU NVIDIA T4 mediante Muon y AdamW, usando FineWeb-Edu, FineWeb2 en arabe, arabe egipcio, frances, espanol y aleman, y Wikipedia en ingles y arabe. Tras el preentrenamiento recibe un ajuste fino de 21.342 pasos con Dolly 15k, OASST1, GSM8K, SQuAD 2.0, ARCD, turnos de herramientas generados por reglas y datos plantilla escritos por IA.

Su relevancia actual es metodologica: demuestra que es posible entrenar una arquitectura hibrida no estandar (Gated DeltaNet + atencion) desde cero con presupuesto minimo de computo, y publica los pesos en safetensors, GGUF y un parche para llama.cpp. No obstante, su rendimiento zero-shot esta por debajo de modelos de tamano similar como GPT-2 124M, Pythia-160M o SmolLM2-135M, y su licencia aun no esta definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida CGS: Gated DeltaNet con atencion causal completa (RoPE, QK-norm) cada 4 capas; SwiGLU 1536; RMSNorm; embeddings atados |
| Parametros totales | 104.774.168 (104,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF (cuantizaciones GGUF no detalladas); safetensors en precision nativa |
| Idiomas soportados | Ingles, arabe (incluido arabe egipcio en datos), frances, espanol, aleman |
| Licencia | other (licencia no elegida aun; uso solo de investigacion segun la model card) |
| Formato de pesos | safetensors, GGUF, carpeta llama/ (parche para llama.cpp) |

Capas / ancho / cabezas: 16 / 576 / 9. Tokenizer: byte-level BPE con 64.000 entradas. Modalidad: solo texto. Tamano del repo: 1,3 GB.

## Arquitectura y entrenamiento

Sidra One emplea una arquitectura hibrida propia llamada CGS. La mezcla de tokens se realiza mayoritariamente con Gated DeltaNet, un mecanismo de estado recursivo con decaimiento controlado por puertas, y cada cuarta capa incorpora atencion causal completa con RoPE y normalizacion de consultas y claves (QK-norm). El bloque de alimentacion hacia delante es SwiGLU con dimension 1536, se usa RMSNorm y los embeddings de entrada y salida estan atados. El tokenizador es byte-level BPE de 64.000 entradas y el contexto de entrenamiento es de 1024 tokens.

El preentrenamiento consumio 2,5B de tokens en 2 GPU NVIDIA T4 (Kaggle) con optimizadores Muon y AdamW, sobre FineWeb-Edu, FineWeb2 (arabe, arabe egipcio, frances, espanol y aleman) y Wikipedia (ingles y arabe). El ajuste fino se extendio 21.342 pasos con Dolly 15k, OASST1, GSM8K, SQuAD 2.0, ARCD, turnos de herramienta construidos mediante reglas fijas, datos plantilla escritos por IA (identidad, reglas, aritmetica) y datos de Aya en arabe escritos por humanos. Como herramienta de ejecucion, la model card menciona que el uso de herramientas depende del runtime y que la busqueda solo lee introducciones de Wikipedia.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, arabe, frances, espanol y aleman.
- Llamada a herramientas (tool calling) con turnos de herramienta construidos por reglas: la comprobacion interna `tool_call_valid` marca 1,0.
- Razonamiento basico y aritmetica elemental: la comprobacion `calc_correct` marca 1,0, aunque GSM8K solo alcanza 0,05 de acierto.
- Aceptacion de desconocimiento: la comprobacion `admits_unknown` marca 0,58.
- Identidad y respuestas a preguntas de identidad segun datos plantilla: la comprobacion `identity` marca 0,833.
- Ejecucion mediante runtime propio en Python (`runtime.py`) con modo chat y servidor estilo OpenAI (`--serve`).
- Disponibilidad en formato GGUF para cuantizacion y en un parche de llama.cpp.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: sirve como banco de pruebas reproducible para estudiar el comportamiento de Gated DeltaNet frente a atencion completa en un modelo de 105M entrenado desde cero con 2,5B de tokens.
- Experimentacion docente con presupuesto de computo minimo: permite reproducir un ciclo completo de preentrenamiento y ajuste fino en 2 GPU T4 de Kaggle.
- Evaluacion de la mezcla de datos multilingue: al incluir FineWeb2 en arabe, amara egipcia, frances, espanol y aleman, es un caso util para medir el efecto de datos por idioma en modelos pequenos.
- Pruebas de mecanismos de llamada a herramientas: con `tool_call_valid` a 1,0 y una tasa de falsas llamadas de 0,13, sirve para estudiar el encuadre de herramientas con reglas fijas en modelos de baja escala.
- Benchmarking de tokenizadores: el byte-level BPE de 64.000 entradas puede compararse frente a tokenizadores de 32k o 50k en tareas de cobertura multilingue.
- Integracion experimental en pipelines de inferencia locales: mediante `runtime.py` o el parche de llama.cpp se puede desplegar una demo conversacional en un portatil sin GPU dedicada.
- Analisis de sesgos y alucinacion: sirve como caso de estudio de deterioro de rendimiento tras el ajuste fino, ya que las puntuaciones de la variante chat son inferiores a las de base (por ejemplo, lambada_openai baja de 25,2 a 17,0).

## Benchmarks y rendimiento

Resultados zero-shot (%), lm-evaluation-harness 0.4.13, hasta 1000 ejemplos por prueba (100 por parte de BLiMP), medidos el 2026-12-29. Conjuntos reducidos en algunos casos, por lo que las diferencias pequenas no son significativas.

| Modelo | Parametros | lambada_openai | hellaswag | piqa | arc_easy | winogrande | blimp |
|---|---|---|---|---|---|---|---|
| Sidra One (base) | 105M | 25,2 | 32,4 | 61,5 | 50,1 | 52,0 | 78,7 |
| Sidra One (chat) | 105M | 17,0 | 31,5 | 59,2 | 42,5 | 50,5 | 65,6 |
| GPT-2 (124M) | 124M | 33,8 | 33,4 | 63,1 | 42,1 | 50,5 | 82,2 |
| Pythia-160M | 162M | 35,1 | 32,2 | 62,8 | 43,6 | 53,5 | 77,1 |
| OPT-125M | 125M | 38,0 | 33,7 | 63,4 | 42,2 | 52,0 | 80,8 |
| GPT-Neo-125M | 125M | 37,5 | 33,4 | 63,1 | 42,8 | 51,5 | 80,0 |
| SmolLM2-135M | 135M | 44,2 | 37,5 | 68,8 | 64,1 | 52,5 | 78,6 |

Nivel de azar: HellaSwag y ARC-Easy alrededor de 25; PIQA, WinoGrande y BLiMP alrededor de 50.

Comprobaciones de ajuste fino (pruebas propias de los autores, no benchmarks publicos):

| Comprobacion | Resultado |
|---|---|
| tool_call_valid | 1,0 |
| false_call_rate | 0,13 |
| admits_unknown | 0,58 |
| identity | 0,833 |
| calc_correct | 1,0 |
| gsm8k_accuracy | 0,05 |
| test_loss | 1,358 |

## Requisitos de hardware

- La arquitectura es personalizada: no carga con `transformers`. Requiere `torch`, `safetensors`, `tokenizers>=0.22.1`, `huggingface_hub` y el `runtime.py` incluido en el repositorio.
- VRAM estimada para inferencia: en fp32 (tamano del repo, 1,3 GB) aproximadamente 2-3 GB; en fp16/bf16 alrededor de 500-600 MB; cuantizado en GGUF Q4, del orden de 100-200 MB, sin cifra oficial publicada.
- GPU recomendadas: el modelo se entreno en 2 NVIDIA T4; para inferencia basta una GPU consumer como RTX 3050/3060 o superior, y puede ejecutarse en CPU.
- Cabe en GPU consumer: si, incluidas tarjetas con 4-8 GB de VRAM por cuantizacion, y en CPU con GGUF.
- Opciones de despliegue: `runtime.py` (chat y servidor estilo OpenAI con `--serve`), GGUF para llama.cpp mediante el parche incluido en `llama/`. Stock llama.cpp y Ollama no pueden ejecutarlo segun la model card. vLLM y TGI no estan disponibles al no existir implementacion en `transformers`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | lambada_openai | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sidra One 0.1B (base) | 105M | 1024 | 25,2 | other (uso solo de investigacion) | safetensors, GGUF, parche llama.cpp |
| GPT-2 (124M) | 124M | 1024 | 33,8 | MIT | transformers, llama.cpp, Ollama |
| Pythia-160M | 162M | 2048 | 35,1 | Apache 2.0 | transformers |
| OPT-125M | 125M | 2048 | 38,0 | OFL / MIT segun modelo | transformers |
| SmolLM2-135M | 135M | 2048 | 44,2 | Apache 2.0 | transformers, llama.cpp, Ollama |

En todos los benchmarks publicados Sidra One base queda por debajo de los modelos de parametros similares, salvo en arc_easy frente a GPT-2 (50,1 frente a 42,1) y en piqa close. La ventaja diferencial es la arquitectura hibrida no estandar y el caracter reproducible del entrenamiento desde cero.

## Limitaciones y advertencias

- La model card la etiqueta explicitamente como modelo solo de investigacion: no debe usarse en productos ni para decisiones reales.
- Sin evaluacion de seguridad ni filtros: no es apta para consejo medico, legal o financiero.
- Alucinacion: la model card advierte que el modelo inventa hechos; la tasa de falsas llamadas a herramientas es 0,13 y la aceptacion de desconocimiento es de solo 0,58.
- Razonamiento y matematicas debiles: GSM8K 0,05; test_loss 1,358.
- El ajuste fino degrada el rendimiento frente a la variante base en casi todos los benchmarks evaluados (por ejemplo, blimp de 78,7 a 65,6 y lambada_openai de 25,2 a 17,0).
- Sesgos heredados de datos web: la model card los menciona sin cuantificar.
- Contexto muy corto: 1024 tokens de entrenamiento, insuficiente para conversaciones largas o documentos extensos.
- Idiomas: los benchmarks son en ingles y no miden el rendimiento en arabe, frances, espanol ni aleman.
- Licencia sin elegir ("other"): el autor indica que los datos de entrenamiento tienen sus propios terminos, incluidos requisitos de atribucion y share-alike (CC BY-SA), que deben revisarse antes de cualquier reutilizacion.
- Compatibilidad: no funciona con `transformers`, llama.cpp estandar ni Ollama; cualquier despliegue exige el runtime o el parche del autor.
- La busqueda integrada en el runtime de herramientas solo lee introducciones de Wikipedia.

## Enlaces

- Hugging Face: https://huggingface.co/SaqrCorp/sidra-one-0.1B
- Web del desarrollador: https://saqrcorp.tech
- Cita BibTeX: https://huggingface.co/SaqrCorp/Sidra-One-0.1B (segun la model card)
