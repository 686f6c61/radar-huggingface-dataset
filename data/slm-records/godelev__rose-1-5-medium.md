# SLM-Records/GODELEV__Rose-1.5-Medium

## Resumen

Rose-1.5-Medium es un modelo de lenguaje causal de ~98 millones de parámetros desarrollado por SLM-Records (serie GODELEV), la tercera iteración de la familia Rose tras Rose-Mini, Rose-Medium y Rose Pro. Emplea la arquitectura Rose X1.5 (variante propia del autor con atención del tipo XSA, normalización QK, RoPE, SwiGLU y compuertas "refresh" en las capas 6 y 13), con 22 capas, tamaño oculto de 576 y un vocabulario de 32.768 tokens. Su ventana de contexto nativa es de 4.096 tokens y fue entrenado con aproximadamente 100.000 millones (100B) de tokens.

El modelo resulta relevante porque, con prácticamente el mismo presupuesto de parámetros que Rose-Medium (~97,8M), supera al antiguo buque insignia Rose Pro (151,3M) en el Intelligence Index de la clasificación Open SLM de AxiomicLabs (21,07 frente a 20,97) y es el primer modelo de la familia en superar el 40% en ArithMark-3 (40,70%). Está orientado a tareas de razonamiento básico, sentido común y aritmética elemental en inglés, y se publica bajo licencia Apache 2.0 con pesos en formato safetensors y código personalizado (`custom_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rose X1.5 (transformer causal con GQA, QK-Norm, RoPE, SwiGLU y compuertas "refresh") |
| Parametros totales | ~98M (98.612.288 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de configuracion: 22 capas, tamaño oculto 576, 9 cabezas de atencion, 3 cabezas KV, dimension de cabeza 64, tamaño intermedio 1532, vocabulario 32.768, embeddings atados, activacion SiLU, normalizacion RMSNorm y dropout 0. Las compuertas "refresh" se ubican en las capas 6 y 13.

## Arquitectura y entrenamiento

Rose-1.5-Medium utiliza la arquitectura Rose X1.5, una variante de transformer causal con atencion GQA (9 cabezas de consulta y 3 cabezas clave/valor), normalizacion QK, embeddings posicionales rotatorios (RoPE), MLP con activacion SwiGLU y RMSNorm. El autor denomina "XSA" a su esquema de atencion y añade dos compuertas "refresh" en las capas 6 y 13. Los embeddings de entrada y salida estan atados y el dropout es 0. El modelo incorpora `custom_code`, por lo que requiere `trust_remote_code=True` al cargarse contransformers.

El entrenamiento se realizo sobre aproximadamente 100.000 millones de tokens en ingles. No se detalla en la informacion disponible la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Las innovaciones tecnicas destacadas por el autor se limitan a los componentes descritos (atención XSA, QK-Norm, compuertas refresh) y a los resultados diferenciales en benchmarks.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana nativa de 4.096 tokens.
- Razonamiento basico, sentido comun y comprension de lenguaje general evaluados mediante benchmarks estandar (HellaSwag, ARC-Easy, ARC-Challenge, PIQA).
- Aritmetica elemental mejorada respecto a versiones anteriores (ArithMark-3: 40,70%).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Clasificacion y etiquetado ligero de texto en ingles: el modelo cabe en CPU o en cualquier GPU de consumo y puede emplearse para tareas de clasificacion o filtrado en pipelines de datos donde los modelos de 7B+ son sobredimensionados.
- Prototipado academico de arquitecturas de transformers: al ser una arquitectura propia (Rose X1.5) con codigo personalizado y solo ~98M de parametros, permite experimentar, hacer ablation y estudiar el efecto de componentes como las compuertas refresh.
- Generacion de texto corto en entornos con recursos limitados (edge, Raspberry Pi, portatiles sin GPU): el footprint de 1,3 GB del repositorio facilita despliegue en dispositivos modestos.
- Evaluacion de metricas de razonamiento y aritmetica en tablas comparativas: sirve como referencia de modelos sub-100M para articulos comparativos y benchmarks academicos.
- Fine-tuning especifico de dominio en ingles: su tamaño reducido permite ajustar el modelo completo en una sola GPU de consumo para tareas acotadas (clasificacion de intenciones, extraccion de entidades, etc.).
- Docencia e investigacion docente: ejemplo realista de arquitectura transformer moderna (GQA, RoPE, SwiGLU) con configuracion completa disponible para explicar cada componente.

## Benchmarks y rendimiento

Datos publicados por el autor de la model card:

| Modelo | Parametros | Intelligence Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rose-Mini | 49,4M | 10,85 | 28,95% | 36,62% | 24,32% | 58,54% | 36,50% |
| Rose-Medium | ~97,8M | 17,73 | 35,29% | 44,19% | 26,19% | 62,95% | 38,30% |
| Rose Pro | 151,3M | 20,97 | 38,24% | 48,65% | 26,96% | 65,18% | 38,20% |
| Rose-1.5-Medium | ~98M | 21,07 | 38,09% | 47,22% | 27,13% | 64,80% | 40,70% |

Segun la model card, Rose-1.5-Medium es el cuarto mejor modelo de toda la clasificacion Open SLM de AxiomicLabs en ArithMark-3. No se publican resultados en MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia (no confirmada por el autor): en fp16/bf16 en torno a 0,2 GB para pesos mas overhead de activaciones; en int8 aproximadamente 0,1 GB. Cualquier GPU moderna de consumo es sobrada.
- GPU recomendadas: innecesarias para inferencia; cualquier GPU consumer (incluso integradas), CPU o Apple Silicon es suficiente. Para fine-tuning se puede usar una RTX 3060/3090/4090 sin problemas.
- Cabe en cualquier GPU de consumo, incluso en configuraciones integradas.
- Opciones de despliegue: al usar `custom_code`, hay que indicar `trust_remote_code=True`. Transformers es la via natural; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI y no se han publicado pesos GGUF.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 1,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Intelligence Index) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Rose-1.5-Medium | ~98M | 4.096 | 21,07 | Apache 2.0 | Hugging Face (SLM-Records/GODELEV) |
| Rose-Medium | ~97,8M | no disponible | 17,73 | Apache 2.0 (serie GODELEV) | Hugging Face |
| Rose Pro | 151,3M | no disponible | 20,97 | Apache 2.0 (serie GODELEV) | Hugging Face |
| Rose-Mini | 49,4M | no disponible | 10,85 | Apache 2.0 (serie GODELEV) | Hugging Face |

No se dispone de datos sobre modelos comparables externos a la familia Rose en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sub-100M: rendimiento limitado en tareas complejas (razonamiento, codigo, matematicas avanzadas) incluso cuando los benchmarks estandar son competitivos dentro de su categoria.
- Solo soporta ingles; cualquier uso en castellano u otros idiomas producira resultados degradados.
- Riesgo de alucinacion alto en generacion abierta, dado el tamaño y el dataset de entrenamiento (~100B tokens).
- Ventana de contexto limitada a 4.096 tokens; no apto para documentos largos ni agentes con historial extenso.
- La model card del autor no documenta composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que deja abiertas consideraciones de sesgos.
- Requiere `trust_remote_code=True` al cargarse por `custom_code`; auditar el codigo remoto antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan limitaciones especificas del autor al respecto.
- Las cifras de benchmarks proceden unicamente de la model card del autor y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Rose-1.5-Medium
- Graph del modelo en hfviewer: https://hfviewer.com/GODELEV/Rose-1.5-Medium
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
