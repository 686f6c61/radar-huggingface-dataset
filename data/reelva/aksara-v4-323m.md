# reelva/AKSARA-v4-323M

## Resumen

AKSARA-v4-323M es un modelo de lenguaje de 323 millones de parametros (289,5M sin contar los embeddings) desarrollado por reelva, entrenado desde cero con arquitectura transformer decoder-only densa. Su objetivo es servir como linea base abierta, reproducible y ligera para indonesio e ingles, con soporte adicional de codigo y matematicas. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors bfloat16 (646,1 MB).

La relevancia del proyecto radica en su enfoque de entrenamiento completo desde cero: tokenizer BPE propio de 32.768 tokens con division de digitos individuales, 6,50B de tokens unicos en un curriculum WSD (warmup-stable-decay), y una fase de SFT empaquetada al 100%. El autor reporta un rendimiento de entrenamiento de 838k tok/s (aproximadamente 58% de MFU en BF16) sobre 8 GPU RTX PRO 6000 Blackwell, completando el preentrenamiento en 101,6 minutos.

El modelo incorpora tool calling offline (calculadora basada en AST, ejecucion aislada de Python y busqueda local en Wikipedia mediante SQLite FTS5), lo que lo convierte en una opcion interesante para entornos con recursos limitados o sin acceso a red. El contexto maximo es de 4.096 tokens y el modelo esta disenado para ejecutarse incluso en CPU (35,1 tok/s reportados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA, SwiGLU, pre-norm RMSNorm + QK-RMSNorm, RoPE) |
| Parametros totales | 323,0M (289,5M sin embeddings) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 646,1 MB) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas (n_layers) | 24 |
| Dimension oculta (d_model) | 1.024 |
| Dimension FFN | 3.072 (SwiGLU) |
| Atencion | GQA: 16 cabezas query, 4 cabezas KV, head_dim=64 |
| Normalizacion | Pre-norm RMSNorm + QK-RMSNorm (eps=1e-6) |
| Embeddings posicionales | RoPE (theta=100.000, max_seq_len=4.096) |
| Vocabulario | 32.768 tokens, ByteLevel BPE con division de digitos individuales, embeddings atados |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con mejoras modernas: atencion con grouped-query attention (GQA) de 16 cabezas query y 4 cabezas KV, capas FFN con activacion SwiGLU de dimension 3.072, normalizacion RMSNorm pre-norm combinada con QK-RMSNorm, y embeddings posicionales rotatorios RoPE con theta de 100.000. El tokenizer es un ByteLevel BPE de 32.768 tokens entrenado desde cero, con division nativa de digitos individuales para favorecer el razonamiento aritmetico, y embeddings de entrada y salida atados.

El preentrenamiento consume 6,50B de tokens unicos con un curriculum WSD: 4,98B en fase estable y 1,52B en fase de annealing con decaimiento 1 - sqrt(t) sobre datos de alta densidad (Wikipedia, libros de texto, matematicas, codigo y Dolmino). Los datasets empleados incluyen FineWeb2-HQ (indonesio), FineWeb-Edu, SmolLM-corpus, Wikipedia, CodeParrot, FineMath, Dolmino-Mix-1124, entre otros. El autor reporta 27/27 caidas monotonicas de validacion hasta una loss de 2,2151 (PPL 9,16) sin picos de loss. El entrenamiento se realizo con Muon repartido por rangos combinado con AdamW de pesos maestros en FP32, torch.compile, casting residual BF16 tras embeddings y DDP con bf16_compress_hook.

La fase de SFT utiliza empaquetado best-fit-decreasing con seq_len=2.048, position_ids reiniciados y mascara causal 4D en bloque diagonal para evitar fuga de atencion entre conversaciones. Los datasets de instrucciones incluyen smol-smoltalk, evol-instruct-indonesian, alpaca-gpt4-indonesian, aya_dataset, Magicoder-OSS-Instruct-75K, GSM8K y MBPP. La decodificacion aplica repetition_penalty y no_repeat_ngram_size=6 solo sobre tokens generados.

## Capacidades

- Generacion de texto en indonesio e ingles con calidad de modelo pequeno (323M).
- Razonamiento basico y respuesta a instrucciones tras la fase SFT.
- Generacion de codigo y resolucion de problemas matematicos elementales (entrenado con CodeParrot, Magicoder, FineMath, GSM8K y MBPP).
- Tool calling offline integrado: calculadora basada en AST (soporta ceros iniciales como `100*09`), ejecucion aislada de Python en subproceso y busqueda local en Wikipedia via SQLite FTS5 (herramienta `cari`).
- Soporte de conversaciones multi-turno mediante plantilla de chat empaquetada en SFT.
- Decodificacion segura con penalizacion de repeticion y control de n-gramas repetidos.
- Capacidad de ejecucion en CPU (35,1 tok/s reportados) ademas de GPU.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- Asistente conversacional en indonesio para entornos sin GPU: el modelo puede ejecutarse en CPU a 35,1 tok/s y gestionar dialogos multi-turno dentro de su ventana de 4.096 tokens, adecuado para prototipos, demos docentes o despliegues en dispositivos modestos.
- Educacion y tutoria basica en matematicas: con la herramienta de calculadora AST integrada, el modelo puede resolver operaciones aritmeticas de forma verificable sin depender de la precision aritmetica interna del propio modelo, util en aplicaciones de refuerzo escolar.
- Generacion asistida de codigo en entornos aislados: la ejecucion de Python en subproceso permite construir un asistente de programacion que valida sus propias sugerencias antes de mostrarlas, apropiado para sandboxes de formacion o pruebas internas.
- Busqueda y resumen sobre corpus locales: la herramienta de busqueda Wikipedia en SQLite FTS5 permite montar un asistente de consulta offline sobre una copia local de Wikipedia en indonesio, sin llamadas a APIs externas.
- Linea base de investigacion para modelos pequenos: por su entrenamiento 100% desde cero, tokenizer propio y curriculum documentado, sirve como referencia reproducible para estudiar tecnicas como Muon, WSD o empaquetado de SFT en modelos de menos de 500M.
- Clasificacion y extraccion de texto en indonesio: el modelo puede usarse con prompts estructurados para tareas de etiquetado, resumen o extraccion de entidades en aplicaciones de procesamiento documental en indonesio, donde modelos mas grandes resultan sobredimensionados.
- Generacion de texto en aplicaciones embebidas: con 646 MB en bfloat16 y soporte CPU, es viable integrarlo en servicios con presupuesto de memoria reducido o en pipelines de inferencia por lotes de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| IndoMMLU (subconjunto de 300, log-prob) | Accuracy | 22,67% | Azar = 20% |
| GSM8K (primeros 100 de test, closed-book) | Accuracy | 2,0% | Sin herramientas |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor reporta ademas una loss de validacion final de 2,2151 (PPL 9,16) tras 6,50B de tokens, con losses por dominio de code=1,35, math=1,83, en=2,76 e id=2,92.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en bfloat16 (646 MB de pesos mas cache KV y activaciones para contexto de 4.096 tokens); en cuantizaciones de 8 o 4 bits (no publicadas oficialmente) bajaría a menos de 500 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en 8x RTX PRO 6000 Blackwell, pero la inferencia es viable en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien funciona en CPU (35,1 tok/s reportados por el autor).
- Opciones de despliegue: el repositorio incluye `demo.py` y un modulo `aksara.chat` con soporte de GPU/CPU y herramientas; la libreria es `custom` (PyTorch + tokenizers + safetensors). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: 35,1 tok/s en CPU segun el autor; no se proporcionan cifras de throughput en GPU para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AKSARA-v4-323M | 323M | 4.096 | id, en | Apache 2.0 | Entrenado desde cero, tool calling offline, ejecucion CPU |
| SmolLM2-360M | 360M | 8.192 | en (principalmente) | Apache 2.0 | Modelo pequeno de HuggingFace, sin foco en indonesio |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue | Apache 2.0 | Mayor contexto y cobertura multilingue, incluye indonesio parcial |
| Gemma 2 2B | 2.600M | 8.192 | multilingue | Gemma Terms | Mayor tamano y rendimiento, licencia no Apache |

La comparativa se basa en caracteristicas publicas conocidas de estos modelos; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano reducido (323M): el rendimiento en tareas complejas de razonamiento, matematicas y conocimiento factual es limitado; el propio autor reporta 2% en GSM8K closed-book y 22,67% en IndoMMLU (cerca del azar del 20%).
- Riesgo de alucinacion elevado en conocimiento factual, especialmente fuera de los dominios de entrenamiento; el uso de herramientas (calculadora, Python, Wikipedia) mitiga parte del problema en aritmetica y consultas.
- Cobertura linguistica restringida a indonesio e ingles; no se garantiza calidad en otros idiomas.
- Contexto maximo de 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse con cautela.
- No se publican pesos cuantizados (GGUF, INT8, INT4) ni integraciones con motores de inferencia estandar (vLLM, llama.cpp, Ollama), lo que limita su despliegue en infraestructura existente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias de calidad para produccion sin evaluacion previa en el dominio objetivo.
- El pipeline de herramientas (ejecucion de Python, busqueda Wikipedia) requiere configuracion local y un indice SQLite de Wikipedia; su comportamiento en produccion no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reelva/AKSARA-v4-323M
- Informe tecnico (PDF): https://huggingface.co/reelva/AKSARA-v4-323M/resolve/main/AKSARA_v4_Technical_Report.pdf
- Repositorio de pesos: https://huggingface.co/reelva/AKSARA-v4-323M (git clone)
- Logo del proyecto: https://huggingface.co/reelva/AKSARA-v4-323M/resolve/main/assets/aksara_logo.svg
- Figura de loss WSD: https://huggingface.co/reelva/AKSARA-v4-323M/resolve/main/paper/fig_wsd_loss.png
