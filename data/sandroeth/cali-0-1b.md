# Sandroeth/cali-0.1B

## Resumen

CALI-0.1B es un modelo de lenguaje causal en ingles de 114,16 millones de parametros, desarrollado por Sandroeth y entrenado desde cero con una version actualizada de la arquitectura CALI. Implementa una arquitectura transformer propia (custom architecture) con embeddings atados, 12 capas, dimension oculta de 768, 12 cabezas de atencion con 4 cabezas KV (GQA) y dimension FFN de 2048 con SwiGLU. Su ventana de contexto es de 1024 tokens y el vocabulario es de 50.304 tokens con BPE tipo GPT-2.

El repositorio ofrece dos ramas: la principal (`main`), preentrenada sobre 3,9 miles de millones de tokens de texto en ingles procedentes de FineWeb-Edu, FineMath, OpenThoughts3-1.2M y Cosmopedia-v2; y la rama `instruct`, afinada sobre 21.924 pares instruccion-respuesta en ingles de no_robots, smoltalk, alpaca-cleaned y databricks-dolly-15k. Es relevante por ser un ejemplo de preentrenamiento completo de un LLM pequeño en abierto y por documentar esos datos de forma ligera, util para investigacion y experimentacion en entornos de pocos recursos.

Los resultados publicados son modestos (Intelligence Index de 14,62/100), lo que lo situa como modelo de estudio o para tareas muy acotadas, no para uso general productivo. La licencia Apache 2.0 permite uso comercial y modificacion bajo sus terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con arquitectura personalizada CALI (custom architecture), embeddings atados, GQA con 12 cabezas de atencion y 4 cabezas KV, FFN SwiGLU de 2048 |
| Parametros totales | 114.157.222 (114,16 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors, inferencia documentada en float16 y float32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con `trust_remote_code` y `custom_code`) |

Capas: 12. Dimension oculta: 768. Vocabulario: 50.304 (BPE GPT-2). Tamano del repositorio: 1,3 GB.

## Arquitectura y entrenamiento

CALI-0.1B es un transformer decoder-only causal de 12 capas con dimension oculta de 768, 12 cabezas de atencion y 4 cabezas KV (atención con query grouping, GQA), dimension FFN de 2048 con activacion SwiGLU y embeddings atados. La arquitectura se describe como "custom-architecture" y requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo remoto del repositorio. El preentrenamiento se hizo desde cero sobre 3,9B de tokens en ingles, con duracion y composicion exactas no detalladas mas alla de las fuentes: FineWeb-Edu, FineMath, OpenThoughts3-1.2M y Cosmopedia-v2.

La rama `instruct` se obtiene por ajuste fino supervisado sobre 21.924 pares instruccion-respuesta en ingles (no_robots, smoltalk, alpaca-cleaned, databricks-dolly-15k). La model card no menciona RLHF, DPO ni otras tecnicas de alineacion. Como detalle operativo, el autor indica explicitamente desactivar la cache (`use_cache=False`) durante la generacion, lo que reduce el rendimiento y sugiere limitaciones en la implementacion de atencion con cache. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles (preentrenamiento de base y variante instruct).
- Seguimiento basico de instrucciones en la rama `instruct`, con formato de prompt simple `User:` / `Assistant:`.
- Razonamiento elemental y aritmetica muy basica: ArithMark-3.0 con 38,80 % frente a 25 % aleatorio.
- Comprension lectora limitada: ARC-Easy 48,65 % y PIQA 61,86 %.
- No soporta tool calling ni function calling (no documentado).
- No hay soporte de agentes, multi-step reasoning ni modo de pensamiento (etiquetas think) documentado.
- Solo ingles; sin capacidades multilingues.
- Sin vision, audio ni multimodalidad.
- Atencion de contexto hasta 1024 tokens (poco margen para conversaciones largas).

## Casos de uso

- Experimentacion academica con arquitecturas transformer personalizadas: el codigo es abierto bajo Apache 2.0 y permite estudiar el diseno CALI, la GQA con 4 cabezas KV y el efecto de embeddings atados en un modelo de 114M.
- Aprendizaje de entrenamiento desde cero: util como punto de partida para reproducir el pipeline con FineWeb-Edu, FineMath, Cosmopedia-v2 y datos de instrucciones, usando un presupuesto de computo bajo (3,9B de tokens).
- Generacion de texto corto en ingles para tareas de autocompletado o continuacion de prompts de menos de 1024 tokens en entornos locales.
- Base para ablaciones de fine-tuning: el checkpoint base permite probar SFT, LoRA o destilacion en un modelo pequeno sin coste de GPU elevado.
- Prototipado de pipelines de generacion en CPU/GPU consumer: el modelo en float32 ocupa menos de 0,5 GB, adecuado para pruebas de integracion con transformers antes de pasar a modelos mayores.
- Evaluacion de harnesses de benchmark (HellaSwag, ARC, PIQA, ArithMark) con un modelo conocido y resultados publicados como referencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Benchmark | Muestras | Azar | CALI | Intelligence Index |
|---|---:|---:|---:|---:|
| HellaSwag | 10.042 | 25,00 % | 28,34 % | 4,45 |
| ARC-Easy | 2.376 | 25,00 % | 48,65 % | 31,53 |
| ARC-Challenge | 1.172 | 25,00 % | 21,25 % | -5,00 |
| PIQA | 1.838 | 50,00 % | 61,86 % | 23,72 |
| ArithMark-3.0 | 1.000 | 25,00 % | 38,80 % | 18,40 |
| **Intelligence Index** (total) | **16.428** | — | — | **14,62/100** |

No se publican resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,23 GB en float16 y unos 0,46 GB en float32, mas overhead de activaciones (contexto de 1024 tokens y `use_cache=False`).
- GPU recomendadas: cualquier GPU con mas de 1 GB de VRAM, incluidas NVIDIA GTX 1050 Ti, RTX 3050, RTX 4090, A100 o H100; funciona igualmente en CPU.
- Cabe sobradamente en GPU consumer y en portatiles; requiere `trust_remote_code=True` por la arquitectura personalizada.
- Opciones de despliegue: transformers (documentado en el README). No hay informacion sobre vLLM, llama.cpp, Ollama o TGI; los formatos publicados son safetensors y no se indican GGUF ni cuantizaciones preparadas.
- Latencia y throughput: no disponibles. El requisito `use_cache=False` reduce el throughput frente a generacion con cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| CALI-0.1B | 114,16 M | 1024 | Apache 2.0 | Hugging Face (transformers, custom code) | Intelligence Index 14,62/100; ARC-Easy 48,65 % |
| Alternativas de ~100-140M (p. ej. GPT-2 small, Pythia-160M) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada; la comparativa cuantitativa con modelos de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Entrenado solo en ingles; no hay soporte multilingue declarado.
- Ventana de contexto de 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Rendimiento bajo en comprension: ARC-Challenge por debajo del azar (21,25 % frente a 25 %), HellaSwag con 28,34 % apenas por encima del azar; alto riesgo de salidas incoherentes o alucinadas en temas facticos.
- Requiere `trust_remote_code=True` para cargar el modelo: implica ejecutar codigo Python del repositorio, un riesgo de seguridad en produccion que debe auditarse antes de su despliegue.
- El autor indica `use_cache=False` en generacion, lo que penaliza rendimiento y latencia; cualquier integracion debe respetarlo.
- La rama `instruct` se entreno con 21.924 pares y sin RLHF/DPO documentado: alineacion limitada, probable reproduccion de patrones y sesgos de los datasets de origen (alpaca, dolly, smoltalk).
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion con las obligaciones de aviso de copyright, copia de licencia y cambios; no es una limitacion restrictiva, pero conviene conservar esos avisos.
- No apto para tareas de razonamiento complejo, codigo, matematicas avanzadas, agentes ni tool calling: no hay soporte documentado ni evidencia de rendimiento en esas areas.
- No se publican evaluaciones de toxicidad, sesgo ni fallos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sandroeth/cali-0.1B
- Visor de arquitectura hfviewer: https://hfviewer.com/Sandroeth/cali-0.1B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
