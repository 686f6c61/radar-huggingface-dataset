# SLM-Records/Emergent-Knowledge__kestrel-preview

## Resumen

Kestrel Preview es un modelo de lenguaje base en inglés de 98,6 M de parámetros desarrollado por Emergent Knowledge, entrenado desde cero en una única GPU (una RTX PRO 6000 Blackwell) durante unas 8 horas. Se trata de un checkpoint experimental y temprano de la arquitectura Kestrel, concebido para validar si una columna vertebral híbrida recurrente combinada con memoria de n-gramas tensorizada y entrenamiento con superposición de tokens (token superposition) permite obtener más capacidad con un presupuesto de tokens muy reducido.

El modelo procesa 7.850 millones de tokens brutos (3.150 millones de posiciones hacia delante) y utiliza una ventana de contexto de 2.048 tokens con un tokenizador de 4.100 tokens. No es un modelo final: forma parte de la ruta pública hacia el modelo Kestrel completo.

Con licencia Apache-2.0, código de arquitectura personalizado (requiere `trust_remote_code=True`) y pesos en safetensors, está orientado a investigación y experimentación reproducible más que a despliegue en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente-transformer de 24 capas: 18 capas Gated DeltaNet-2 y 6 capas de Grouped-Query Attention (3:1), con TN-gram tensorizado y Block Attention Residuals |
| Parámetros totales | 98.631.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (código de arquitectura personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Kestrel Preview es un modelo híbrido de 24 capas con tamaño oculto 576. El backbone alterna en proporción 3:1 entre capas Gated DeltaNet-2 (18 capas, 4 cabezas × 128) y capas de Grouped-Query Attention (6 capas, 9 cabezas de consulta y 3 de clave-valor × 64, con RoPE, QK-norm y mezcla de residuales de valor). La red feed-forward usa SwiGLU con tamaño oculto 1.088. Los residuales se organizan como Block Attention Residuals en 8 bloques de 3 capas. Como memoria adicional incorpora TN-gram, un conjunto de embeddings tensorizados de n-gramas de órdenes 2, 3, 4 y 5 (rango CP de 224) insertados antes de las capas 2 y 18. Los embeddings de entrada y salida están atados.

El entrenamiento se ejecutó en 12.000 pasos de `128 × 2.048` durante aproximadamente 8,1 horas en una única RTX PRO 6000 Blackwell. Los pasos 0 a 2.999 emplearon una fase de Token-Superposition (`s = 7`, unos 5.500 millones de tokens brutos de ClimbMix) con TN-gram desactivado; los pasos 3.000 a 11.999 usaron predicción estándar de siguiente token con decaimiento de learning rate `1 − √t` sobre una mezcla equilibrada y descontaminada (ClimbMix, FinePhrase, Cosmopedia v2, FineWeb-Edu, Dolmino Q&A y flashcards, WikiHow, Pretrain-Behaviors, FineMath-4+, OpenMathInstruct-2, Dolmino math, SciQ/QASC y aritmética procedural), incorporando TN-gram progresivamente en 763 pasos. La optimización combinó MuonEq-R (lr 0,01, weight decay 0,05) para pesos 2D y AdamW (lr 3e-3) para embeddings, normas, convoluciones y factores de memoria. El modelo está escrito en PyTorch puro para inferencia portable en CUDA, Apple Silicon o CPU sin kernels personalizados.

## Capacidades

- Generación de texto en inglés en modo base (completado de secuencia), sin ajuste instructivo documentado.
- Modelado de lenguaje causal con ventana de contexto de 2.048 tokens.
- Razonamiento aritmético elemental y continuaciones de tipo matemático, entrenado con aritmética procedural y datasets matemáticos.
- Conocimiento factual y de sentido común de nivel básico, propio de un checkpoint de 98,6 M con 7,85 B de tokens vistos.
- Arquitectura híbrida recurrente (Gated DeltaNet-2) que reduce el coste de atención frente a un transformer puro convirtiéndola en portable sin kernels dedicados.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio, ni modo de razonamiento explícito; tampoco soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación de arquitecturas híbridas recurrentes: sirve como referencia reproducible para estudiar cómo se comportan Gated DeltaNet-2, TN-gram y Block Attention Residuals con presupuestos de cómputo mínimos, partiendo de un entrenamiento documentado de 8 horas en una sola GPU.
- Experimentación con token superposition: el checkpoint permite replicar o variar la fase de superposición de tokens (`s = 7`) y medir su efecto en benchmarks de sentido común mediante `lm-eval`.
- Prototipado educativo de LLM: adecuado para fines docentes por su tamaño (0,4 GB de repositorio), licencia Apache-2.0 y ejecución en CPU o Apple Silicon con `trust_remote_code=True`.
- Evaluación comparativa de tokenizadores y mezclas de datos: al reutilizar el tokenizador de 4.100 tokens de KLM-1.6, facilita comparaciones controladas de datos de entrenamiento contra otros SMLL.
- Base para ajuste fino experimental de tareas acotadas en inglés: por su peso reducido puede afinarse en una sola GPU de consumo para clasificación o generación de texto en dominios restringidos.
- Pruebas de inferencia portable en entornos sin GPU: la implementación en PyTorch puro permite ejecutar el modelo en CPU para benchmarking de latencias, análisis de memoria o validación de scripts sin dependencias de kernels CUDA.

## Benchmarks y rendimiento

Evaluación cero-shot publicada en la suite Open SLM Leaderboard (`lm-eval` 0.4.13, `acc_norm` en ARC, HellaSwag y PIQA; verosimilitud de continuación de log en ArithMark-3):

| Benchmark | Kestrel Preview (98,6M, 7,85B brutos) |
|---|---:|
| ARC-Easy | 52,53 % |
| ARC-Challenge | 26,11 % |
| HellaSwag | 34,50 % |
| PIQA | 63,76 % |
| ArithMark-3 | 41,00 % |
| Intelligence Index | 20,04 |

No se han publicado otros resultados ni comparación directa con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 los 98,6 M de parámetros ocupan unos 0,4 GB; en FP16/BF16 alrededor de 0,2 GB; en INT8 unos 0,1 GB; en INT4 unos 0,05 GB, más la memoria de las cachés de atención y estado recurrente.
- GPUs recomendadas: cualquier GPU moderna es suficiente; el modelo se entrenó en una RTX PRO 6000 Blackwell y puede ejecutarse en A100, H100, RTX 4090 o incluso GPUs de entrada.
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4070, RTX 4090, etc., así como en Apple Silicon y CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (única opción documentada); no hay GGUF, ni soporte/instrucciones para vLLM, llama.cpp, Ollama o TGI en la información disponible. La implementación en PyTorch puro funciona en CUDA, Apple Silicon y CPU sin kernels personalizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativa directa publicada en la información disponible. A título de contexto de tamaño y licencia:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kestrel Preview | 98,6 M | 2.048 | Apache-2.0 | Hugging Face (safetensors, código personalizado) |
| MinimaLabs/KLM-1.6 (tokenizador reutilizado) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Kestrel (run completo, referenciado) | No disponible | No disponible | No disponible | Hugging Face (enlace oficial) |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental "preview" de solo 7,85 B de tokens brutos vistos; el rendimiento en sentido común es bajo (HellaSwag 34,50 %, PIQA 63,76 %), no apto para tareas de razonamiento general.
- Solo idioma inglés; no se documenta soporte multilingüe.
- Contexto limitado a 2.048 tokens.
- Riesgo elevado de alucinación y de generación incoherente por el reducido presupuesto de entrenamiento.
- No es un modelo instruido: sin chat template ni ajuste por RLHF/DPO documentado, por lo que no debe usarse directamente como asistente.
- Requiere `trust_remote_code=True` por arquitectura personalizada, lo que implica ejecutar código del repositorio al cargar el modelo.
- No se documentan tipos de cuantización oficiales ni integración con servidores de inferencia (vLLM, TGI, llama.cpp/Ollama).
- Licencia Apache-2.0 que permite uso comercial, pero con la reserva técnica de su calidad experimental.
- Sesgos: no disponibles (no se publican evaluaciones de sesgo ni de toxicidad).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Emergent-Knowledge__kestrel-preview
- Kestrel (run completo): https://huggingface.co/Emergent-Knowledge/kestrel
- Tokenizador MinimaLabs/KLM-1.6: https://huggingface.co/MinimaLabs/KLM-1.6
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2: arXiv:2605.22791
- Attention Residuals: arXiv:2603.15031
- TN-gram: arXiv:2606.08347
- Token-Superposition Training: arXiv:2605.06546
- MuonEq: arXiv:2603.28254
- Lium (soporte de cómputo): https://lium.io
