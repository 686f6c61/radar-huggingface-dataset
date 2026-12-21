# nerology/Nero-XS

## Resumen

Nero XS es un modelo de lenguaje causal de 2.996.480 parámetros desarrollado por nerology y entrenado desde cero con MLX sobre Apple Silicon. Su propuesta técnica se apoya en una arquitectura de transformer recurrente con atención XSA (value-subtraction tras la atención causal) y un vocabulario de 2.048 tokens byte-level BPE, lo que lo sitúa en la categoría de small language models de investigación con huella de almacenamiento de 0,2 GB.

El modelo se entrena en dos etapas: una base sobre un corpus derivado de DCLM y una continuación de preentrenamiento sobre `HuggingFaceFW/finephrase`, con un presupuesto total registrado de 9.999.998.976 tokens. La relevancia actual reside en su carácter experimental: demuestra que un modelo por debajo de tres millones de parámetros, con bloques recurrentes compartidos y una modificación de atención propia, obtiene resultados por encima del azar en tareas de elección múltiple zero-shot.

No es un checkpoint compatible con `AutoModelForCausalLM` de Transformers: requiere la implementación standalone incluida en el repositorio (`modeling_nero_xs_mlx.py`) y la librería MLX. Está orientado a investigación y experimentación en arquitecturas pequeñas, no a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal recurrente con atención XSA (`NeroXSAForCausalLM`) |
| Parámetros totales | 2.996.480 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa secuencias de 256 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (librería MLX) |

## Arquitectura y entrenamiento

La arquitectura `NeroXSAForCausalLM` combina un layout recurrente con atención modificada. Dispone de 10 bloques físicos que se traducen en 14 transformaciones efectivas: 1 bloque de preludio, 4 bloques intermedios aplicados dos pasadas cada uno y 5 bloques de coda. La anchura residual es de 128, con 4 cabezas de atención de 32 dimensiones y proyecciones Q/K/V/O de rango completo. El MLP es denso con compuertas y anchura 540. La señal posicional son coordenadas sinusoidales fijas con base 20.000, la normalización es una normalización unitaria centrada aprendida y la tabla de embeddings está atada a la de salida.

La innovación principal es XSA: tras la atención causal, se resta de la salida de cada cabeza su proyección sobre el vector de valor del token actual. Los cuatro bloques intermedios se aplican dos veces, lo que ofrece catorce transformaciones efectivas sin almacenar un segundo juego de pesos recurrentes, reduciendo el coste de parámetros.

El entrenamiento consta de dos etapas con presupuesto idéntico de 4.999.999.488 tokens cada una (total registrado de 9.999.998.976 tokens). La etapa base usa un corpus local derivado de DCLM con longitud de secuencia 256, batch de 16, AdamW con pico de learning rate 0,012, warmup de 10 millones de tokens, decaimiento coseno hasta 0,0012, weight decay 0,1 y betas (0,9, 0,95). La etapa de continuación de preentrenamiento usa `HuggingFaceFW/finephrase` (revisión `78cf4a5ed0099214979c094c963e699c19163838`), equilibrada a partes iguales entre las configuraciones `faq`, `math`, `table` y `tutorial`, con pico de learning rate 0,0012, sin warmup y decaimiento coseno hasta 0,00012, preservando el estado completo del optimizador. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva en inglés con ventana corta (secuencias de entrenamiento de 256 tokens).
- Modelado de lenguaje causal y evaluación zero-shot de elección múltiple mediante verosimilitud de continuación.
- Razonamiento aritmético básico, evaluado con el protocolo de tokenización independiente de ArithMark-3.
- Capacidad muy limitada de conocimiento factual y sentido común, coherente con su tamaño.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Monolingüe en inglés; no hay capacidades multilingües declaradas.
- Sin modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en arquitecturas recurrentes: sirve como banco de pruebas para estudiar el efecto de la recurrencia de bloques compartidos y de la modificación XSA en modelos de menos de tres millones de parámetros, con implementación MLX autocontenida y reproducible.
- Experimentos de entrenamiento desde cero en Apple Silicon: el pipeline completo (DCLM base más FinePhrase CPT, con presupuestos de tokens y semillas documentados) permite reproducir y variar configuraciones de optimizador y datos en hardware de consumo.
- Evaluación de protocolos de benchmark: los ficheros crudos en `evals/` y el uso de `lm-eval` 0.4.12 con `acc_norm` lo convierten en un caso de estudio para validar metodologías de evaluación en modelos diminutos.
- Docencia y formación: su tamaño (0,2 GB) y su código de inferencia standalone permiten explicar atención causal, embeddings atados, normalización y decodificación en un entorno manejable.
- Prototipado de tokenizadores: el vocabulario de 2.048 tokens byte-level BPE es útil para analizar el compromiso entre tamaño de vocabulario y calidad en modelos muy pequeños.
- Generación de texto exploratoria en local: con prompts cortos en inglés y parámetros de muestreo ajustados (temperatura 0,8, top-p 0,95, penalización de repetición 1,1) puede usarse para demostraciones de inferencia en MLX, siempre con expectativas de calidad muy bajas.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot normalized accuracy, split completo, `lm-eval` 0.4.12 para HellaSwag, ARC y PIQA; protocolo oficial de continuación con tokenización independiente para ArithMark-3). Ninguno está verificado.

| Benchmark | Ejemplos | Nero XS |
|---|---:|---:|
| HellaSwag | 10.042 | 27,38 % |
| ARC-Easy | 2.376 | 30,98 % |
| ARC-Challenge | 1.172 | 20,73 % |
| PIQA | 1.838 | 53,86 % |
| ArithMark-3 | 1.000 | 32,10 % |
| Media no ponderada | — | 33,01 % |

El propio autor advierte de que los resultados deben interpretarse junto con los tamaños de muestra y que no implican competencia lingüística amplia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (2,996 millones de parámetros en fp32 equivalen a unos 12 MB de pesos; el repositorio ocupa 0,2 GB incluyendo código y ficheros de evaluación).
- GPU recomendadas: no requiere GPU dedicada; está diseñado para Apple Silicon mediante MLX (se cita `mlx>=0.32` y `transformers>=5`).
- Cabe en cualquier GPU de consumo e incluso en CPU, dado su tamaño.
- Opciones de despliegue: MLX con la implementación standalone `modeling_nero_xs_mlx.py`; no es compatible como checkpoint directo de `AutoModelForCausalLM`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, los modelos de menos de tres millones de parámetros son poco habituales en el ecosistema abierto; las alternativas más cercanas en tamaño suelen ser modelos didácticos o de investigación sin benchmarks públicos comparables, por lo que no se ofrece tabla comparativa con datos.

## Limitaciones y advertencias

- Modelo de investigación extremadamente pequeño: los resultados en benchmarks son propios de un modelo diminuto y no deben extrapolarse a tareas reales de lenguaje.
- Riesgo alto de alucinación y de texto incoherente, especialmente en generaciones largas.
- Contexto de entrenamiento de solo 256 tokens; no hay longitud de contexto extendida documentada.
- Solo inglés; sin soporte multilingüe.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está destinado a producción por su calidad.
- No es un checkpoint estándar de Transformers; requiere cargar código del repositorio, lo que implica revisar `modeling_nero_xs_mlx.py` antes de ejecutarlo.
- Los benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- Dependencia de MLX y Apple Silicon para el flujo documentado; no hay instrucciones para otros backends.

## Enlaces

- Hugging Face: https://huggingface.co/nerology/Nero-XS
- Dataset de continuación de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset de evaluación aritmética: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
