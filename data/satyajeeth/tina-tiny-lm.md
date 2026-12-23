# Satyajeeth/tina-tiny-lm

## Resumen

TINA 5.8M es un modelo de lenguaje causal en inglés de 5,84 millones de parámetros entrenado desde cero por The Quintessential Gate para el leaderboard Tiny-ML de modelos por debajo de 100M de parámetros. Se trata de un decoder-only tipo GPT con 6 capas, anchura 256, 8 cabezas de atención y longitud de bloque de 256 tokens, con vocabulario ByteLevel-BPE de 4096 entradas y embeddings atados.

Su relevancia radica en que demuestra qué nivel de competencia lingüística se puede alcanzar con un presupuesto de entrenamiento muy reducido (un solo GPU de Apple Silicon vía MPS y aproximadamente 1.100 millones de tokens BPE procesados en dos etapas). Obtiene un 69,05% en BLiMP (67 tareas) y una perplejidad por byte de 2,5466 en WikiText-2, lo que lo sitúa como referencia útil para investigar eficiencia en modelos sub-10M y para validar protocolos de evaluación canónicos en modelos muy pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer tipo GPT (6 capas, anchura 256, 8 cabezas, bloque de 256 tokens) |
| Parametros totales | 5.839.360 (5,84M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`); no se menciona safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estándar de 6 capas con dimensión de modelo 256, 8 cabezas de atención y contexto de 256 tokens. El tokenizador es ByteLevel-BPE con un vocabulario de 4096 entradas y los embeddings de entrada y salida están atados (weight tying), lo que reduce el número de parámetros en un modelo de este tamaño.

El preentrenamiento se realizó desde cero en dos etapas sobre un único GPU de Apple Silicon (MPS), con aproximadamente 1.100 millones de tokens BPE procesados en total. La etapa 1 utilizó el split de entrenamiento de WikiText-103-raw junto con los splits de entrenamiento de ai2_arc (ARC-Easy y ARC-Challenge, pares pregunta + respuesta correcta). La etapa 2 se inicializó desde la etapa 1 y continuó sobre un corpus de 884 millones de tokens que combinaba WikiText-103-raw, aproximadamente 500.000 documentos de FineWeb-Edu y los splits de entrenamiento de ai2_arc; la incorporación de texto web elevó la competencia gramatical en 3,4 puntos de BLiMP. Solo se usaron splits de entrenamiento, sin datos de validación ni de test. El optimizador fue AdamW con schedule coseno y warmup, seleccionando el mejor checkpoint según la validación de WikiText.

## Capacidades

- Generación de texto en inglés en modo causal (continuación y completado de prompts).
- Modelado de lenguaje y puntuación de perplejidad por byte sobre corpus de texto.
- Competencia gramatical evaluada en BLiMP (67 tareas, 69,05%), orientada a fenómenos sintácticos y de concordancia.
- Razonamiento elemental de opción múltiple evaluado en ARC-Easy (32,83% en test), por encima del azar en preguntas de ciencia de nivel escolar.
- Capacidad de seguir la estructura de preguntas y respuestas cortas en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en eficiencia de modelos: sirve como línea base reproducible de 5,84M de parámetros para estudiar curvas de escalado, impacto del tamaño de vocabulario y efecto de la mezcla de datos en modelos sub-10M.
- Evaluación de protocolos de benchmark: al publicar el script `canonical_evaluate.py` y el `evaluation-report.json`, permite validar protocolos de evaluación canónicos (perplejidad por byte, BLiMP, ARC-Easy) en modelos muy pequeños.
- Prototipado de tokenizadores y arquitecturas: su configuración compacta (vocabulario de 4096, 6 capas, 256 de anchura) lo hace adecuado para experimentos rápidos en un solo equipo con Apple Silicon.
- Completado de texto en inglés de dominio restringido: puede emplearse para autocompletado en aplicaciones con vocabulario acotado y prompts cortos (hasta 256 tokens), siempre que no se requiera precisión factual.
- Filtrado y puntuación de texto: su perplejidad por byte permite puntuar y ordenar documentos en inglés en pipelines de curación de datos, comparando con la referencia de WikiText-2 (2,5466).
- Educación y demostraciones: útil para explicar en clase cómo se entrena un LM desde cero, con coste computacional bajo y trazabilidad completa del dataset y del protocolo de evaluación.
- Pruebas de infraestructura de inferencia: por su tamaño mínimo, sirve para validar pipelines de despliegue en PyTorch antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo el protocolo canónico de Glint (`glint-1.3-c3f99e2-256-byte-v1`), en FP32 y con contexto de 256 tokens:

| Metrica | Resultado |
|---|---:|
| Parametros | 5.839.360 |
| BLiMP (67 tareas) | 69,05% |
| ARC-Easy (test, 2376) | 32,83% |
| WikiText-2 byte perplexity | 2,5466 |
| Leaderboard efficiency | 74,30 |
| Size multiplier | 1,136 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de razonamiento, código o matemáticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (5,84M de parámetros, aproximadamente 23 MB de pesos más estados de activación para contexto de 256 tokens); en cuantizaciones de 8 o 4 bits sería de unos pocos megabytes, aunque no se distribuyen variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el autor lo entrenó en un GPU de Apple Silicon vía MPS.
- Cabe holgadamente en cualquier GPU consumer, en GPUs integradas y en CPU.
- Opciones de despliegue: PyTorch (librería declarada en la model card) con el script `load_model.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| TINA 5.8M | 5,84M | 256 | BLiMP 69,05%; ARC-Easy 32,83%; WikiText-2 byte ppl 2,5466 | CC-BY-4.0 | Pesos PyTorch en Hugging Face |
| Modelos del Tiny-ML Leaderboard (por debajo de 100M) | Hasta 100M | No disponible | Comparables bajo el mismo protocolo Glint | Variable | Hugging Face Spaces del leaderboard |
| Alternativas concretas de ~5M-10M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables concretos en la información proporcionada; la referencia natural es el propio Tiny-ML Leaderboard, donde el modelo reporta una eficiencia de 74,30 y un multiplicador de tamaño de 1,136.

## Limitaciones y advertencias

- Ventana de contexto muy corta (256 tokens), lo que impide tareas que requieran contexto largo, conversaciones multi-turno extensas o documentos completos.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo alto de alucinación y de afirmaciones incorrectas: con 5,84M de parámetros y 1.100M de tokens de entrenamiento, el conocimiento factual es muy limitado (ARC-Easy en 32,83%).
- No apto para generación de código, matemáticas complejas, razonamiento multi-paso ni uso como asistente general en producción.
- No se documenta alineación (RLHF, DPO ni filtros de seguridad), por lo que puede reproducir sesgos y contenido inapropiado presente en WikiText, FineWeb-Edu y ai2_arc.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y mantener la referencia a la licencia; conviene revisar las condiciones de los datasets de entrenamiento (WikiText, FineWeb-Edu, ai2_arc) antes de un despliegue comercial.
- El modelo se evaluó únicamente en FP32 con el protocolo Glint; no hay datos de robustez en cuantización ni de comportamiento fuera de ese protocolo.
- Repositorio con tamaño de 0.0 GB y sin variantes de pesos alternativas (safetensors, GGUF), lo que puede complicar la integración con herramientas de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Satyajeeth/tina-tiny-lm
- The Quintessential Gate: https://thequintessentialgate.vercel.app
- Tiny-ML Leaderboard (Glint Research): https://huggingface.co/spaces/Glint-Research/Tiny-ML-Leaderboard
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
