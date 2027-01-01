# SLM-Records/MinimaLabs__KLM-1.6

## Resumen

KLM 1.6 es un modelo de lenguaje base de 98.975.308 parametros (aproximadamente 99M) desarrollado por MinimaLabs y distribuido a traves del repositorio SLM-Records en Hugging Face. Se trata de una actualizacion incremental de KLM 1.5: continua el entrenamiento desde un checkpoint previo a la etapa de decaimiento (decay) del modelo anterior, ampliando dicha fase de 20B a 100B tokens. Su proposito es servir como modelo base pequeno para ajuste fino en tareas propias, no como un asistente conversacional ya alineado.

La arquitectura es hibrida e incorpora Gated DeltaNet-2 y atencion en proporcion 3:1 sobre 24 capas, ademas de una memoria de n-gramas aprendida con 125.000 bigramas y 38.000 trigramas. El contexto es de 2.048 tokens y el vocabulario de solo 4.100 tokens, con embeddings atados. Su relevancia actual radica en que, segun la model card, lidera el ranking de modelos por debajo de 100M, 150M y 250M parametros en el Open SLM Leaderboard con un Indice de Inteligencia de 33,95, por delante de alternativas de mayor tamano como SmolLM2-135M o LFM-2.5-230M-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet-2 y atencion (proporcion 3:1), Block Attention Residuals y memoria de n-gramas |
| Parametros totales | 98.975.308 (de los cuales 5.411.832 corresponden a la memoria de n-gramas) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el codigo es PyTorch estandar y podria cuantizarse, pero no se documentan formatos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura recogidos en la model card:

| Campo | Valor |
|---|---|
| Capas | 24, con Gated DeltaNet-2 y atencion en proporcion 3:1 |
| Tamano oculto | 512 |
| Gated DeltaNet-2 | 4 cabezas x 128 |
| Atencion | 8 cabezas de consulta, 4 de KV, dimension de cabeza 64, RoPE, QK-norm y puerta de salida |
| Residuales | Block Attention Residuals |
| Memoria de n-gramas | 125.000 bigramas y 38.000 trigramas, cada uno con su propio vector aprendido |
| Feed-forward | SwiGLU con tamano oculto 1.408 |
| Vocabulario | 4.100 tokens, embeddings atados |

## Arquitectura y entrenamiento

KLM 1.6 emplea un diseno hibrido de 24 capas que combina capas de Gated DeltaNet-2 (un mecanismo recurrente lineal de estado) con capas de atencion clasica en una proporcion de 3:1. La atencion usa 8 cabezas de consulta y 4 de KV con dimension de cabeza 64, RoPE, normalizacion QK y puerta de salida. El bloque feed-forward es SwiGLU con tamano oculto 1.408 y el tamano oculto global es 512. Ademas, el modelo incorpora Block Attention Residuals y una memoria de n-gramas de 5,4M de parametros que añade senal de bigramas y trigramas mediante vectores aprendidos.

El entrenamiento se realizo sobre secuencias de 2.048 tokens en tres etapas. La primera, un calentamiento de superposicion (superposition warm-up) de 70.000 pasos basado en Token-Superposition Training: cada posicion de entrada es la media de 7 tokens consecutivos y el modelo aprende a predecir los 7 siguientes como un grupo no ordenado, lo que segun la model card cubre 128B tokens de ClimbMix con el coste computacional de unos 18B. La segunda etapa es un entrenamiento estable de 80B tokens con prediccion del siguiente token y tasa de aprendizaje constante. La tercera es un decaimiento sobre 100B tokens con la tasa de aprendizaje bajando a cero segun una curva 1-√t. Las matrices de pesos se entrenaron con MuonEq-R (tasa 0,01) y los embeddings, normas y puertas con AdamW (tasa 3e-3), todo en bf16. El empaquetado de documentos en cada secuencia aplica mascara de atencion en fronteras de documento y reinicia el estado recurrente y el historial de n-gramas. No se menciona RLHF ni DPO: es un modelo estrictamente base.

Las fuentes de datos incluyen web (ClimbMix, TxT360-v2, UltraX), preguntas y respuestas (TxT360-v2 Q&A, Dolmino Q&A y flashcards), libros de texto (Cosmopedia v2, Cosmopedia WikiHow), matematicas (OpenMathInstruct-2, UltraData-Math, Math-Reasoning, Dolmino TinyMATH, TinyGSM-MIND, CraneMath), web cientifica (Dolmino), sentido comun (DCLM-baseline filtrado, ATOMIC 2020, ANLI, GLUCOSE, CREAK, SciQ, QASC) y reescrituras de razonamiento (Pretrain-Behaviors).

## Capacidades

- Generacion de texto autoregresiva en ingles: el modelo continua texto y sirve como base para ajuste fino, sin entrenamiento de chat ni instrucciones.
- Razonamiento y conocimiento general: obtiene 33,53% en ARC-Challenge y 45,28% en HellaSwag, con un Indice de Inteligencia de 33,95 segun la model card.
- Aritmetica y matematicas basicas: 55,90% en ArithMark-3, puntuacion destacada para su tamano.
- Sentido comun fisico y comprension de frases: 70,18% en PIQA y 61,07% en ARC-Easy.
- Preparado para ajuste fino conversacional y de razonamiento: el tokenizador ya contiene las etiquetas de chat y las etiquetas think como tokens individuales.
- Memoria de n-gramas integrada que aporta informacion local de bigramas y trigramas.
- Capacidad multilingue limitada al ingles.
- No dispone de soporte documentado de tool calling, agentes, vision ni audio: al ser un modelo base, estas capacidades dependerian de un ajuste posterior.

## Casos de uso

- Ajuste fino para clasificacion o generacion de texto especifica de dominio: al ser un modelo base de 99M con licencia Apache 2.0, se puede adaptar con unos pocos miles de ejemplos a tareas como etiquetado de noticias o extraccion de entidades, con coste de entrenamiento muy bajo.
- Prototipado rapido en CPU: el codigo es PyTorch plano y la model card indica que funciona en CPU sin dependencias extra; ideal para pruebas de conceptos, demos docentes o entornos sin GPU.
- Base para investigacion en arquitecturas hibridas: los mecanismos Gated DeltaNet-2, Block Attention Residuals y la memoria de n-gramas son novedades documentadas en articulos recientes (arXiv 2605.06546 y 2603.15031), por lo que KLM 1.6 sirve como referente reproducible para estudiar estos disenos a escala pequena.
- Ajuste fino para chat y razonamiento: el tokenizador incluye las etiquetas de chat y las etiquetas think como tokens unicos, lo que facilita construir un modelo instructivo con tecnicas estandar de SFT a partir de datos conversacionales.
- Generacion de texto corto en dispositivos (edge): con ~99M de parametros y contexto de 2.048 tokens, se puede desplegar en entornos con poca memoria para autocompletado, resumen de frases o generacion de descripciones breves.
- Tareas de matematicas escolares simples: gracias a su buen rendimiento relativo en ArithMark-3 y a los datos matematicos del entrenamiento, puede ajustarse para resolver problemas aritmeticos elementales o generar ejercicios.
- Generacion de preguntas y respuestas de apoyo educativo: con datos de libro de texto y Q&A en el entrenamiento, puede servir de base para un modelo tutor ajustado en dominios concretos.

## Benchmarks y rendimiento

Todos los resultados son zero-shot con precision normalizada por longitud, segun la model card. ARC, HellaSwag y PIQA se evaluaron con lm-eval 0.4.12, y ArithMark-3 con su script oficial. Las puntuaciones de los modelos comparados provienen del Open SLM Leaderboard (a fecha 2026-11-09).

| Modelo | Parametros | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | ArithMark-3 |
|---|---|---|---|---|---|---|
| KLM 1.6 | 99.0M | 61,07% | 33,53% | 45,28% | 70,18% | 55,90% |
| KLM 1.5 | 99.0M | 59,68% | 32,68% | 43,74% | 68,55% | 48,20% |
| GPT-X3-150M | 149M | 59,64% | 31,31% | 46,16% | 71,33% | 50,90% |
| SmolLM2-135M | 135M | 58,63% | 29,69% | 43,22% | 68,44% | 39,20% |
| LFM-2.5-230M-Base | 230M | 59,72% | 34,98% | 39,29% | 63,38% | 36,60% |
| void.1 | 90.1M | 49,32% | 29,35% | 39,46% | 67,19% | 43,70% |

Segun la model card, el Indice de Inteligencia de KLM 1.6 (33,95) le situa primero entre modelos por debajo de 100M, 150M y 250M parametros, y solo dos modelos de cualquier tamano le superan, ambos en torno a 360M.

## Requisitos de hardware

- Inferencia en CPU: viable, ya que la model card indica que el modelo es PyTorch estandar y funciona en CPU ademas de GPU.
- VRAM estimada (no documentada por el autor; estimacion a partir del tamano de ~99M parametros): en bf16 o fp16, aproximadamente 0,2 GB de pesos mas la memoria de activaciones y KV; en fp32, unos 0,4 GB. Cabe ampliamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones especificas publicadas. Por tamano, funciona en GPU integradas, RTX 3060, RTX 4090, A100, H100, etc., sin requisitos especiales.
- Cabe en GPUs consumer de gama baja y en dispositivos de borde; el repo ocupa 0,4 GB en el Hub.
- Opciones de despliegue: la libreria oficial es transformers con codigo personalizado (custom_code). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el modelo no publica pesos GGUF.
- Latencia y throughput: no disponibles; no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntuacion destacada |
|---|---|---|---|---|
| KLM 1.6 | 99,0M | 2.048 tokens | Apache 2.0 | ArithMark-3 55,90%; Indice de Inteligencia 33,95 |
| SmolLM2-135M | 135M | no disponible en la informacion | no disponible en la informacion | ArithMark-3 39,20%; HellaSwag 43,22% |
| LFM-2.5-230M-Base | 230M | no disponible en la informacion | no disponible en la informacion | ARC-Challenge 34,98%; PIQA 63,38% |
| GPT-X3-150M | 149M | no disponible en la informacion | no disponible en la informacion | PIQA 71,33%; ArithMark-3 50,90% |

Las comparativas se limitan a los datos publicados en la model card y en el Open SLM Leaderboard; no se dispone de datos de contexto o licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni chat: no responde a ordenes de forma fiable; requiere ajuste fino para uso conversacional.
- Solo ingles: cualquier uso en castellano u otros idiomas producira resultados deficientes. El autor declara el modelo como unilingue ingles.
- Contexto corto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas sin tecnicas externas de recuperacion.
- Vocabulario muy reducido (4.100 tokens): puede fragmentar en exceso textos fuera de ingles o con caracteres especiales y penalizar la longitud efectiva en tokens.
- Riesgo de alucinacion propio de modelos base pequenos (99M): puntuaciones moderadas en ARC-Challenge (33,53%) y HellaSwag (45,28%) indican razonamiento limitado; no es adecuado para tareas que exijan fiabilidad alta.
- Sesgos desconocidos: no se documenta analisis de sesgos; al entrenarse sobre datos web, hereda los sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero requiere conservar el aviso de licencia y no ofrece garantias; el modelo se distribuye tal cual.
- Dependencia de codigo personalizado (custom_code) de la libreria transformers: puede requerir versiones compatibles concretas y no es portable a otros motores de inferencia sin adaptacion.
- No se publican detalles sobre cuantizaciones ni rendimiento medido en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/MinimaLabs__KLM-1.6
- Modelo original de MinimaLabs: https://huggingface.co/MinimaLabs/KLM-1.6
- KLM 1.5: https://huggingface.co/MinimaLabs/KLM-1.5
- GPT-X3-150M: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- LFM-2.5-230M-Base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- void.1: https://huggingface.co/dotlabs/void.1
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-3.0
- Paper Token-Superposition Training: https://arxiv.org/abs/2605.06546
- Paper Block Attention Residuals: https://arxiv.org/abs/2603.15031
- Dataset ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset UltraX-Preview: https://huggingface.co/datasets/openbmb/UltraX-Preview
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset Math-Reasoning: https://huggingface.co/datasets/IFM/Math-Reasoning
- Dataset dolma3_dolmino_mix-100B-1025: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset Pretrain-Behaviors: https://huggingface.co/datasets/IFM/Pretrain-Behaviors
