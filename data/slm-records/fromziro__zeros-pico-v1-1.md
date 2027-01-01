# SLM-Records/fromziro__ZeroS-Pico-v1.1

## Resumen

ZeroS-Pico-v1.1 es un modelo de lenguaje de escala minima (59.769 parametros, aproximadamente 59,8K) desarrollado por FromZero (organizacion con repositorio en el usuario SLM-Records de Hugging Face). Es la evolucion de ZeroS-Pico-v1.0 y busca demostrar que un transformer con arquitectura propia y tokenizador a nivel de byte puede entrenarse desde cero ("fromzero") y competir con modelos varias veces mayores en tablas de evaluacion orientadas a SLM.

El modelo resuelve un problema de investigacion: explorar la eficiencia del presupuesto de parametros en redes muy pequenas. Para ello adopta un enfoque "profundo y estrecho" (12 capas, hidden size 32), renuncia a mecanismos auxiliares como los embeddings Engram y el enrutado multi-lane (mHC), y dedicando el presupuesto a profundidad del transformer. Se entreno sobre 1,7B tokens en ingles procedentes de mezclas de texto web, material educativo, matematicas y codigo.

Es relevante ahora porque sus cifras se presentan como superiores a las de modelos mas grandes en el Open SLM Leaderboard, con una licencia permisiva Apache 2.0 y un coste de inferencia trivial. No obstante, sus resultados absolutos son bajos (media de 32,04% en el conjunto de tareas publicado) y no es un modelo util para produccion en tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de arquitectura personalizada (deep-and-narrow), sin Engram, mHC de 1 lane, SwiGLU, KV heads 2 |
| Parametros totales | 59.769 (aprox. 59,8K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 155 tokens (max_position_embeddings de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `custom_code`) |

Otros datos de arquitectura del modelo: 12 capas, hidden size 32, 4 cabezas de atencion, 2 KV heads, intermediate size 64, SwiGLU interval 6, vocab size 260 (tokenizador byte-level personalizado), tie word embeddings activado.

## Arquitectura y entrenamiento

ZeroS-Pico-v1.1 es un transformer decoder-only con tokenizador byte-level propio (vocab de 260, que cubre los 256 valores de byte mas tokens especiales). El diseno prioriza profundidad frente a anchura: mantiene hidden size 32 e intermediate size 64, pero pasa de 9 a 12 capas respecto a v1.0. El "SwiGLU interval" sube de 4 a 6 conservando la capacidad de la FFN. Se eliminan dos mecanismos presentes en v1.0: las "Engram embeddings" (se redirigen los parametros a las capas) y el enrutado mHC de 4 lanes, que se reduce a 1 lane con el objetivo de aumentar el throughput de entrenamiento "con una perdida de precision practicamente nula", segun el autor. La longitud maxima de posicion pasa de 96 a 155 tokens.

El entrenamiento se realizo sobre 1,7B tokens (frente a 600M en v1.0), con la siguiente composicion: FineWeb-Edu 36,0%, DCLM Baseline 1.0 22,9%, FinePhrase 13,4%, MGA FineWeb-Edu 10,3%, Tiny Strange Textbooks 8,2%, OpenMathInstruct-2 7,6% y NPset-2 Python-Edu 1,6%. La model card no indica si hubo RLHF, DPO ni ninguna etapa de alineamiento posterior al pretraining. El hardware de entrenamiento citado es un AMD Ryzen 5 2600.

## Capacidades

- Generacion de texto en ingles a nivel de byte, con calidad muy limitada dado el tamano (59,8K parametros).
- Razonamiento basico y tareas de eleccion multiple evaluadas en ARC, HellaSwag y PIQA, con precisiones cercanas al azar (24%-51%).
- Aritmetica elemental evaluada en ArithMark-3.0 (32,00%).
- Exposicion a codigo Python y matematicas en el corpus de entrenamiento (NPset-2 y OpenMathInstruct-2), aunque sin capacidad demostrada de generar codigo funcional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre eficiencia de parametros en SLM: el modelo sirve como punto de comparacion reproducible para estudiar el efecto de la profundidad, el tokenizador byte-level y la eliminacion de mecanismos auxiliares en redes de decenas de miles de parametros.
- Docencia y divulgacion de arquitecturas transformer: el codigo personalizado y el tamanio reducido permiten inspeccionar pesos, capas y flujo de atencion sin infraestructura de GPU.
- Experimentos de tokenizacion byte-level: su vocab de 260 tokens permite analizar el comportamiento de modelos que operan directamente sobre bytes frente a tokenizadores BPE/WordPiece.
- Validacion de pipelines de evaluacion de SLM: con contexto de 155 tokens y tamanio minimo, es util para probar harness de benchmarks (ARC, HellaSwag, PIQA) en entornos sin recursos.
- Pruebas de integracion de `custom_code` en Hugging Face: el modelo requiere cargar codigo remoto (`trust_remote_code`), por lo que sirve para validar el flujo de despliegue de modelos con arquitectura no estandar.
- Generacion de texto en entornos extremadamente restringidos (microcontroladores, tests unitarios, simulacion): el modelo cabe en memoria minima y puede ejecutarse en CPU, aunque la calidad de la salida es muy baja para uso real.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Tarea | ZeroS-Pico-v1.0 | ZeroS-Pico-v1.1 | Diferencia |
|---|---|---|---|
| ARC Challenge | 22,95% | 24,57% | +1,62% |
| ARC Easy | 27,65% | 26,30% | -1,35% |
| HellaSwag | 25,94% | 26,19% | +0,25% |
| PIQA | 49,62% | 51,14% | +1,52% |
| ArithMark-3.0 | 31,50% | 32,00% | +0,50% |
| Media | 31,53% | 32,04% | +0,51% |

El autor afirma que, con 59,8K parametros, el modelo queda por delante de Supra-Mini-v4-2M (2,6M parametros) en el Open SLM Leaderboard. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en precision de 32 bits (59.769 parametros), por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no aplica; no requiere GPU. El autor indica como hardware de entrenamiento un AMD Ryzen 5 2600.
- Cabe en GPU consumer y en CPU; puede ejecutarse incluso en entornos embebidos.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` al usar `custom_code`. No se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; al no existir pesos GGUF publicados, llama.cpp y Ollama no estan disponibles de forma directa.
- Latencia y throughput estimados: no disponibles. Dado el tamano y el contexto maximo de 155 tokens, la inferencia en CPU deberia ser del orden de milisegundos, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroS-Pico-v1.1 | 59.769 | 155 tokens | Media 32,04% (ARC C, ARC E, HellaSwag, PIQA, ArithMark) | Apache 2.0 | Hugging Face, safetensors con `custom_code` |
| ZeroS-Pico-v1.0 | no disponible | 96 tokens | Media 31,53% | no disponible | Hugging Face (fromziro/ZeroS-Pico-v1.0) |
| Supra-Mini-v4-2M | 2,6M | no disponible | Por debajo de ZeroS-Pico-v1.1 en el Open SLM Leaderboard, segun el autor | no disponible | Hugging Face (SupraLabs/Supra-Mini-v4-2M) |

No hay datos comparativos de otros modelos de escala equivalente (por ejemplo, modelos de menos de 100K parametros) en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento absoluto muy bajo: las puntuaciones medias rondan el 32%, con HellaSwag y ARC cerca del nivel de azar. No es apto para tareas de generacion, razonamiento ni codigo en produccion.
- Contexto maximo de 155 tokens, lo que impide conversaciones multi-turno o documentos de cierta extension.
- Solo entrenado en ingles; no hay capacidades multilingues.
- Tokenizador byte-level con vocab de 260: genera secuencias mas largas en tokens que un tokenizador BPE, lo que agrava la limitacion de contexto.
- Riesgo de alucinacion y de texto incoherente muy elevado por el reducido numero de parametros y de tokens de entrenamiento (1,7B).
- Requiere `trust_remote_code` por el uso de arquitectura y tokenizador personalizados, lo que implica ejecutar codigo del autor.
- No consta etapa de alineamiento (RLHF/DPO) ni filtros de seguridad; no se recomienda su uso directo con usuarios finales.
- Licencia Apache 2.0 permisiva para uso comercial, pero las limitaciones tecnicas hacen inviable el uso comercial en la practica.
- La afirmacion de superioridad frente a Supra-Mini-v4-2M proviene de la propia model card y se basa en una tabla concreta (Open SLM Leaderboard), no en una evaluacion independiente.

## Enlaces

- Hugging Face (repositorio en SLM-Records): https://huggingface.co/SLM-Records/fromziro__ZeroS-Pico-v1.1
- Modelo predecesor: https://huggingface.co/fromziro/ZeroS-Pico-v1.0
- Modelo comparable citado: https://huggingface.co/SupraLabs/Supra-Mini-v4-2M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/finephrase, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0, https://huggingface.co/datasets/nampdn-ai/tiny-strange-textbooks, https://huggingface.co/datasets/ByteDance-Seed/mga-fineweb-edu, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/AxiomicLabs/NPset-2-Python-Edu
