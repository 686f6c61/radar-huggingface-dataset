# SupraLabs/Supra2.6-Pro-Base

## Resumen

Supra2.6 Pro Base es un checkpoint de investigación publicado por SupraLabs como vista previa de la arquitectura que llevará Supra 3. Se trata de un modelo de lenguaje de 85.135.291 parámetros (unos 85 millones) entrenado sobre 22,5 mil millones de tokens, con una arquitectura híbrida que combina 24 bloques Gated DeltaNet-2 con 8 bloques de atención con compuerta, intercalados en proporción 3 a 1. Su contexto es de 8192 tokens, extendido desde 2048 mediante un ajuste fino completo con RoPE escalado.

El modelo no busca competir en capacidad bruta con LLM de gran escala: con 85M de parámetros y un vocabulario de solo 4100 identificadores, su propósito es validar empíricamente una arquitectura híbrida attention/SSM (state space model) en un régimen de cómputo reducido y con un presupuesto de tokens relativamente alto para su tamaño. Resulta relevante para investigadores interesados en arquitecturas alternativas al transformer puro, en especial en la combinación de DeltaNet con atención clásica y en estrategias de extensión de contexto.

La model card es explícita sobre el estado del artefacto: los pesos publicados no son el checkpoint final del entrenamiento (la ejecución continuó hasta 24,1B de tokens, pero ese checkpoint puntuó peor en la suite de evaluación), y la extensión de contexto se detuvo a 150M de los 250M de tokens previstos. Es, por tanto, un modelo base sin ajuste por instrucciones, orientado a inglés y con licencia "other" no detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer/SSM: 32 bloques, 24 Gated DeltaNet-2 y 8 bloques de atención con compuerta (intercalado 3:1) |
| Parametros totales | 85.135.291 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (extendido desde 2048) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | safetensors, con código personalizado (trust_remote_code) para transformers |
| Ancho del modelo | 384 |
| Feed-forward | SwiGLU, dimensión 1376 |
| Atención | 3 cabezas de consulta y 1 cabeza KV de dimensión 128; RoPE sobre 64 de los 128 canales |
| Vocabulario | 4100 ids (BPE de 4096 + 4 tokens especiales ChatML/think) |
| Normalización | RMSNorm |
| Embeddings | Entrada y salida atadas (tied) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura sustituye la mayoría de las capas de atención por bloques Gated DeltaNet-2, un mecanismo de estado recurrente con compuerta, manteniendo ocho bloques de atención clásica con compuerta intercalados cada tres capas DeltaNet. El ancho es de 384 con feed-forward SwiGLU de 1376, atención con 3 cabezas de consulta y 1 KV de dimensión 128, RoPE aplicado solo sobre 64 de los 128 canales y embeddings de entrada/salida atados con RMSNorm. El vocabulario es deliberadamente pequeño (4096 entradas BPE más cuatro tokens añadidos: inicio y fin de turno ChatML y las etiquetas think), y los cuatro tokens añadidos no recibieron señal durante el preentrenamiento: existen para que un futuro ajuste fino conversacional no tenga que redimensionar el embedding.

El preentrenamiento usó 22,5B de tokens de un corpus de 24,13B repartido en once fuentes, con predominio de climbmix-400b-shuffle (8B), Ultra-FineWeb (4,3B) y smollm-corpus/Cosmopedia v2 (4,3B), complementado con datos matemáticos (OpenMathInstruct-2, 2,35B; open-web-math, 1,36B; NuminaMath-CoT, 0,55B), texto educativo y TinyStories. Las secuencias se construyen por documentos completos con máscara de segmento para impedir que atención y convolución DeltaNet crucen fronteras de documento. El entrenamiento tuvo dos fases: una de calentamiento de 2B tokens con superposición de tokens (entropía cruzada multi-hot sobre k=7 objetivos por posición), seguida de 20,5B tokens con entropía cruzada estándar de siguiente token. El optimizador combina Muon a 0,01 para matrices de bloque y AdamW a 3e-3 para embeddings, normas y sesgos, con recorte de gradiente 1.0 y decaimiento lineal en el último 50 % del entrenamiento. Un módulo de memoria de n-gramas de 8,78M de parámetros se mantuvo durante el preentrenamiento y se eliminó antes de la extensión de contexto; no está en estos pesos. Todo el entrenamiento corrió en una única NVIDIA RTX Pro 6000 de 96 GB.

La extensión de 2048 a 8192 tokens se hizo en una sola etapa con ajuste fino completo (sin LoRA), subiendo la base RoPE de 10000 a 100000, con tasa de aprendizaje 1e-4, calentamiento de 100 pasos y decaimiento coseno. El 60 % de los datos fueron documentos largos naturales del corpus dolma3_longmino_mix-50B-1025 (cortados en fronteras alineadas a 8192, sin fuentes PDF sintéticas) y el 40 % la mezcla de preentrenamiento empaquetada con máscara de segmento. El checkpoint publicado corresponde a 150M de tokens dentro de esta etapa.

## Capacidades

- Generación de texto autoregresiva en inglés, con entrenamiento específico en matemáticas (más de 4B de tokens de fuentes matemáticas y CoT).
- Razonamiento aritmético básico, medido con ArithMark-3 (39,00 en zero-shot acc_norm).
- Comprensión lectora y sentido común a nivel de modelo pequeño (HellaSwag 37,23; PIQA 65,56).
- Contexto de 8192 tokens con enmascaramiento entre documentos durante el entrenamiento, lo que permite procesar documentos largos sin contaminación cruzada.
- Soporte de plantilla ChatML a nivel de tokenizador (tokens de inicio y fin de turno reservados), aunque el modelo no está ajustado por instrucciones.
- Etiquetas think reservadas en el vocabulario para un futuro ajuste fino de razonamiento, sin señal entrenada en estos pesos.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio: es un modelo base de texto.
- Multilingüismo: únicamente inglés según la model card.

## Casos de uso

- Investigación en arquitecturas híbridas attention/SSM: el modelo permite reproducir y analizar el comportamiento de Gated DeltaNet-2 intercalado con atención clásica en un entorno de cómputo asequible, comparando perplejidad y curvas de entrenamiento frente a un transformer de tamaño equivalente.
- Estudio de extensión de contexto: sirve para evaluar el efecto de subir la base RoPE de 10000 a 100000 y de mezclar documentos largos naturales con datos empaquetados, midiendo degradación en tareas de contexto corto.
- Experimentos de tokenización de vocabulario reducido: con solo 4096 entradas BPE, es un banco de pruebas para analizar el equilibrio entre longitud de secuencia, cobertura léxica y eficiencia computacional en modelos pequeños.
- Ajuste fino conversacional con ChatML: los tokens de turno ya están reservados en el vocabulario, de modo que un fine-tune de instrucciones no requiere redimensionar embeddings; útil para probar recetas de alineamiento a pequeña escala.
- Generación de texto educativo y de cuentos: el corpus incluye TinyStories y OpenStax, por lo que el modelo puede generar texto narrativo y explicativo sencillo en inglés tras un ajuste mínimo.
- Prototipado de pipelines de inferencia con código personalizado: al requerir trust_remote_code, es un caso práctico para validar integraciones con transformers, serialización safetensors y despliegue en una sola GPU.
- Docencia y divulgación: su tamaño (0,2 GB de pesos) permite ejecutarlo en hardware modesto y mostrar de forma tangible cómo se comporta un modelo base sin alineamiento.

## Benchmarks y rendimiento

Evaluación zero-shot con acc_norm y contexto de 8192 tokens, según la model card:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 37,23 |
| ARC-Easy | 45,41 |
| ARC-Challenge | 25,43 |
| PIQA | 65,56 |
| ArithMark-3 | 39,00 |
| Índice compuesto antiguo (con peso ArithMark-3) | 20,124 |

El checkpoint previo a la extensión de contexto marcaba 19,993 en el mismo índice compuesto, por lo que la extensión aportó una mejora marginal de 0,131 puntos. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 85M de parámetros (0,34 GB de pesos) más cachés de atención y estado DeltaNet; en la práctica, cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere GPU de datacenter; una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria unificada son adecuadas. El entrenamiento original se hizo en una NVIDIA RTX Pro 6000 de 96 GB, pero por velocidad, no por necesidad de memoria.
- Cabe holgadamente en GPU de consumo y en CPU.
- Opciones de despliegue: transformers con trust_remote_code es la vía soportada; al no publicarse pesos GGUF, llama.cpp u Ollama requerirían conversión previa y verificación del código personalizado. vLLM y TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Supra2.6 Pro Base | 85M | 8192 | Híbrida DeltaNet/atención | other | Vista previa de arquitectura, solo inglés |
| SmolLM-135M | 135M | 2048 | Transformer | Apache 2.0 | Modelo pequeño de referencia con datos públicos similares |
| Pythia-70M | 70M | 2048 | Transformer | Apache 2.0 | Suite de investigación con checkpoints intermedios |

La comparación con SmolLM y Pythia es orientativa por tamaño y propósito de investigación; no se dispone de evaluaciones cruzadas en la información proporcionada y los resultados de benchmarks no son directamente comparables por diferencias en tokenizador y protocolo de evaluación.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni RLHF/DPO: no sigue instrucciones de forma fiable y no debe usarse directamente como asistente.
- Los cuatro tokens añadidos (ChatML y etiquetas think) no tienen señal de preentrenamiento; usarlos sin un fine-tune previo produce comportamiento no entrenado.
- El checkpoint publicado no es el final del entrenamiento: la ejecución continuó hasta 24,1B de tokens y ese checkpoint puntuó peor, lo que sugiere inestabilidad o sobreajuste en la fase final.
- La extensión de contexto está incompleta (150M de 250M de tokens), por lo que el rendimiento en 8192 tokens puede ser subóptimo.
- Solo inglés; el vocabulario de 4096 entradas limita la cobertura léxica y penaliza idiomas distintos del inglés y dominios técnicos.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas, propio de un modelo de 85M de parámetros.
- Licencia "other" sin términos detallados en la información disponible: verificar en el repositorio antes de cualquier uso comercial.
- Requiere trust_remote_code, lo que implica ejecutar código del autor; auditar antes de desplegar en producción.
- Los benchmarks son zero-shot acc_norm y no incluyen evaluaciones de seguridad, sesgo ni toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SupraLabs/Supra2.6-Pro-Base
- Dataset karpathy/climbmix-400b-shuffle: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset openbmb/Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset open-web-math/open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset AI-MO/NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset roneneldan/TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset crumb/openstax-text: https://huggingface.co/datasets/crumb/openstax-text
- Dataset microsoft/orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset allenai/dolma3_longmino_mix-50B-1025: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
