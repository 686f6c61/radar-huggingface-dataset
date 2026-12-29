# softmargin/henrik-1.0-201m-base

## Resumen

Henrik 1.0 201M base es un modelo de lenguaje en inglés de 200.972.672 parámetros desarrollado por SoftMargin y entrenado desde cero en dos GPU T4 de nivel gratuito de Kaggle. Es el primer modelo de la familia Henrik y sucesor de PicoLM-V4-85M. Se carga con la arquitectura `Qwen3ForCausalLM` (20 capas, tamaño oculto 896, 14 cabezas de atención y 7 cabezas clave-valor, dimensión de cabeza 64, SwiGLU 2432, RoPE 10000, RMSNorm y QK-norm) y emplea un vocabulario de 24.576 tokens, el mismo tokenizer que PicoLM-V4.

Es un modelo base: continúa texto y no ha recibido ajuste por instrucciones ni alineación de seguridad, por lo que no sigue peticiones de forma fiable. Su relevancia radica en ser un ejemplo reproducible de preentrenamiento de un modelo pequeño desde cero con recursos muy limitados (8.388.608.000 tokens de entrenamiento y ventana de contexto de 2.048 tokens), útil como punto de partida para experimentación y ajuste fino en investigación y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, carga como `Qwen3ForCausalLM` (20 capas, hidden size 896, 14 cabezas de atención / 7 cabezas KV, head dim 64, SwiGLU 2432, RoPE 10000, RMSNorm, QK-norm) |
| Parametros totales | 200.972.672 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con embeddings atados, 20 capas, tamaño oculto de 896, 14 cabezas de atención con 7 cabezas clave-valor (GQA), dimensión de cabeza 64, capa feed-forward SwiGLU de 2432, RoPE con base 10000, RMSNorm y QK-norm. Se entrenó desde cero durante 8.388.608.000 tokens en dos GPU T4 de Kaggle, con un cambio a ventanas de 2.048 tokens y comienzo del decaimiento de la tasa de aprendizaje a partir del paso 51.200.

Los datos de entrenamiento provienen de HuggingFaceTB/smollm-corpus, mlfoundations/dclm-baseline-1.0-parquet, HuggingFaceTB/finemath y wikimedia/wikipedia. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo estrictamente preentrenado. El autor indica que la pérdida de validación se vigiló durante el entrenamiento y que no se auditó por separado el solapamiento entre los shards de validación y el conjunto de entrenamiento.

## Capacidades

- Generación y continuación de texto en inglés.
- Modelado de lenguaje general con pérdida de validación media de 2,1188 nats/token en seis shards de validación.
- Capacidad básica de completar código (el ejemplo de la model card muestra una función de Fibonacci truncada).
- Capacidad limitada de conocimiento factual y razonamiento de sentido común, propia de un modelo de 201M parámetros sin ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación sobre modelos de lenguaje pequeños: sirve como referencia reproducible de preentrenamiento desde cero con 8.388.608.000 tokens en hardware gratuito, útil para estudiar curvas de pérdida y decisiones de arquitectura.
- Ajuste fino supervisado (SFT) como punto de partida: al ser un modelo base con licencia Apache-2.0 y 201M parámetros, se puede adaptar a tareas concretas de clasificación o generación con presupuestos de cómputo reducidos.
- Docencia y formación: permite ilustrar el ciclo completo de tokenización, entrenamiento y evaluación con un modelo que cabe en una GPU de consumo.
- Experimentación con destilación y cuantización: su tamaño reducido facilita probar técnicas de compresión y comparar pérdidas de calidad frente al modelo en float32.
- Generación de texto de dominio acotado tras ajuste: por ejemplo, completar plantillas o descripciones en inglés en un corpus específico, siempre que se valide la calidad tras el fine-tuning.
- Evaluación comparativa de modelos pequeños: puede integrarse en pipelines de `lm-evaluation-harness` como baseline junto a PicoLM-V4, SmolLM2-135M, Pythia-160M, GPT-2 124M y OPT-125M.
- Prototipado de inferencia con `transformers` y text-generation-inference: el repositorio declara compatibilidad con endpoints, lo que permite desplegar demos de continuación de texto en entornos de prueba.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness 0.4.9.1, 0-shot, conjuntos de test completos, contexto de 1.024. Precisión en porcentaje.

| Benchmark | Henrik 1.0 (201M) | PicoLM-V4 (85M) | SmolLM2-135M | Pythia-160M | GPT-2 124M | OPT-125M |
|---|---|---|---|---|---|---|
| HellaSwag acc | 32,4 | 30,0 | 35,5 | 28,4 | 28,9 | 29,2 |
| HellaSwag acc_norm | 37,8 | 32,8 | 43,1 | 30,3 | 31,1 | 31,3 |
| ARC-Easy acc | 58,8 | 54,8 | 64,4 | 43,6 | 43,8 | 43,5 |
| ARC-Challenge acc | 25,7 | 22,8 | 28,1 | 19,5 | 19,0 | 18,9 |
| PIQA acc | 65,7 | 63,7 | 68,4 | 62,3 | 62,9 | 63,0 |
| Winog | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Pérdida de validación media (nats/token, menor es mejor) sobre 256 ventanas fijas de 1.024 tokens por shard:

| Fuente | Henrik 1.0 | PicoLM-V4 |
|---|---|---|
| cosmopedia | 1,7646 | 1,9800 |
| dclm | 2,9672 | 3,1321 |
| finemath3 | 1,3102 | 1,4004 |
| fineweb_edu | 2,7625 | 2,9342 |
| python_edu | 1,3266 | 1,4522 |
| wikipedia | 2,5816 | 2,7516 |
| media | 2,1188 | 2,2751 |

Evolución de la pérdida de validación durante el entrenamiento (extracto):

| Paso | Pérdida |
|---|---|
| 2.000 | 2,7328 |
| 8.000 | 2,5005 |
| 14.000 | 2,4480 |
| 20.000 | 2,4223 |
| 24.000 | 2,4105 |
| 32.000 | 2,3944 |
| 40.000 | 2,3860 |
| 48.000 | 2,3743 |
| 51.000 | 2,3737 |
| 52.000 | 2,3405 |
| 56.000 | 2,2505 |
| 60.000 | 2,1781 |
| 64.000 | 2,1188 |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,8 GB de pesos más activaciones y caché KV; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090, T4, etc.); el entrenamiento original se realizó en dos T4 de Kaggle.
- Cabe en GPU de consumo: sí, en modelos muy modestos (por ejemplo, GTX 1650 de 4 GB o superiores).
- Opciones de despliegue: `transformers` (probado con la versión 4.57.1), text-generation-inference (el repositorio declara `endpoints_compatible`), y en general cualquier runtime compatible con arquitectura Qwen3; no se documentan GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag acc_norm | ARC-Easy acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Henrik 1.0 201M | 200.972.672 | 2.048 | 37,8 | 58,8 | Apache-2.0 | Hugging Face |
| PicoLM-V4 85M | 85M (aprox.) | no disponible | 32,8 | 54,8 | no disponible | Hugging Face |
| SmolLM2-135M | 135M (aprox.) | no disponible | 43,1 | 64,4 | no disponible | Hugging Face |
| Pythia-160M | 160M (aprox.) | no disponible | 30,3 | 43,6 | no disponible | Hugging Face |
| GPT-2 124M | 124M (aprox.) | 1.024 | 31,1 | 43,8 | no disponible | Hugging Face |
| OPT-125M | 125M (aprox.) | 2.048 | 31,3 | 43,5 | no disponible | Hugging Face |

Henrik 1.0 supera a PicoLM-V4, Pythia-160M, GPT-2 124M y OPT-125M en los benchmarks publicados, pero queda por debajo de SmolLM2-135M pese a tener más parámetros.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni alineación de seguridad: no responde de forma fiable a preguntas ni sigue órdenes; solo continúa texto.
- Riesgo alto de alucinación: los ejemplos de la model card muestran afirmaciones factualmente incorrectas (por ejemplo, sobre el descubrimiento de humanos en 1969 o la capital de Francia situada "en la frontera entre dos países").
- Sesgos conocidos: no se documentan análisis específicos; al entrenarse con corpus web (smollm-corpus, dclm, wikipedia), es previsible que herede sesgos de esas fuentes.
- Limitación de contexto: 2.048 tokens, insuficiente para tareas que requieran documentos largos.
- Limitación de idioma: solo inglés; no hay soporte multilingüe declarado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente usos donde una salida errónea u ofensiva cause daño (búsqueda factual, asesoramiento).
- Caveat de evaluación: el autor no auditó el solapamiento entre los shards de validación y el conjunto de entrenamiento, por lo que las cifras de pérdida de validación podrían estar optimistas.
- No se documentan cuantizaciones oficiales ni formatos GGUF; el despliegue en producción requeriría conversión y validación propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/softmargin/henrik-1.0-201m-base
- Modelo predecesor PicoLM-V4-85M: https://huggingface.co/aethertp/PicoLM-V4-85M
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset mlfoundations/dclm-baseline-1.0-parquet: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
