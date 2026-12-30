# WhirlwindAI/SubSet-5M

## Resumen

Sub3M-v5 (publicado en el repositorio `WhirlwindAI/SubSet-5M`) es un modelo de lenguaje causal en ingles de tamano muy reducido, con 2.978.448 parametros (~2,98 M) distribuidos en diez capas de atencion. Lo desarrolla WhirlwindAI y se presenta explicitamente como un modelo base para investigacion en modelos pequenos, no como un asistente conversacional.

El modelo parte de la implementacion `Qwen3ForCausalLM` de la libreria `transformers` y emplea una arquitectura transformer clasica con normalizacion, atencion agrupada (3 cabezas de consulta y 1 de clave/valor), MLP SwiGLU de dimension 424 y embeddings rotatorios (RoPE). Su vocabulario es de 4.096 tokens y la longitud de contexto maxima es de 1.024 tokens. Se distribuye en FP32 con un unico archivo `safetensors` de 11,9 MB.

Es relevante ahora porque sirve como banco de pruebas de bajo coste para estudiar dinamicas de entrenamiento, escalado y evaluacion en el regimen sub-3M, donde la mayoria de benchmarks se situan cerca del azar. La model card declara ~587 M tokens vistos a lo largo de la linea de versiones y unos 202 M tokens adicionales en el tramo que va de v3 a v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Qwen3ForCausalLM`), 10 capas, hidden size 144, MLP SwiGLU 424, RoPE |
| Parametros totales | 2.978.448 (~2,98 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible; los pesos se publican en FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, archivo de 11,9 MB) |

Datos adicionales: 3 cabezas de consulta y 1 de clave/valor (atencion agrupada), vocabulario de 4.096 tokens, `pad_token_id` 4095 en el ejemplo de la model card.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con 10 capas, dimension oculta de 144, atencion agrupada (GQA con 3 cabezas de query y 1 de key/value), MLP SwiGLU de 424 unidades y embeddings posicionales rotatorios (RoPE). El modelo se instancia con `AutoModelForCausalLM` y la clase `Qwen3ForCausalLM`, lo que facilita su carga en `transformers` sin codigo personalizado.

El entrenamiento de la version v5 continua desde el checkpoint Sub3M-v3 con aproximadamente 202 M tokens nuevos. La composicion declarada de ese tramo es: 130 M tokens de FineWeb-Edu, 40 M de Cosmopedia v2, 30 M de aritmetica sintetica y 1,7 M de GSM8K train. Se ejecutaron 24.689 pasos con batch size 16, longitud de secuencia 512, optimizador AdamW, learning rate pico de 3e-4 con warmup y decaimiento coseno, y precision mixta FP16. La model card no documenta el uso de RLHF ni DPO; el modelo se describe como base, no alineado para chat.

El repositorio contiene, ademas del checkpoint principal en la raiz (Sub3M-v5), una carpeta `v3/` con el checkpoint anterior y una carpeta `v6/` con una ejecucion experimental parcial.

## Capacidades

- Generacion de texto autoregresiva en ingles, mediante prompt y decodificacion con muestreo (`temperature`, `top_p`).
- Continuacion de texto breve y tareas de lenguaje a corta distancia (completar frases, eleccion entre opciones).
- Senales debiles en tareas de sentido comun y comprension linguistica (BLiMP 69,16%, SciQ 57,20%, COPA 58,00%, WinoGrande 52,72%).
- No dispone de modo chat ni de formateo de conversacion; la model card indica que es un modelo base.
- Sin soporte declarado de tool calling ni de function calling.
- Sin capacidades de agente, planificacion multi-paso o razonamiento encadenado.
- Sin capacidades de vision, audio ni multimodalidad.
- Sin etiquetas think ni modo de razonamiento explicito.
- Multilingue: solo ingles; no hay evaluacion en otros idiomas.

## Casos de uso

- Investigacion sobre escalado en el regimen sub-3M: sirve como punto de partida reproducible para estudiar como varian las metricas (HellaSwag, ARC, PIQA, BLiMP) al cambiar profundidad, ancho, vocabulario o mix de datos, con coste de entrenamiento minimo.
- Experimentos de tokenizacion: su vocabulario de 4.096 tokens permite comparar la relacion entre tamano de vocabulario, eficiencia del embedding y calidad final en modelos muy pequenos sin incurrir en costes de GPU elevados.
- Validacion de pipelines de evaluacion: al ser un modelo de 11,9 MB, permite ejecutar arneses tipo `lm-eval` de extremo a extremo en CPU o en una sola GPU pequena para depurar scripts de evaluacion (0-shot, multiple-choice).
- Docencia y formacion practica: sirve para ilustrar en un curso el flujo completo de preentrenamiento causal con `transformers`, desde la carga con `AutoTokenizer` hasta la generacion con muestreo y el calculo de perplejidad.
- Estudio de artefactos de evaluacion: el caso documentado de ArithMark-3 (100% en la categoria `time`, cerca del azar en el resto, y 28,6% sin esa categoria) es un ejemplo util de como un modelo minusculo puede explotar sesgos de formato en benchmarks y sesgar la interpretacion de resultados.
- Pruebas de cuantizacion y despliegue: aunque la model card no publica pesos cuantizados, los 2,98 M de parametros hacen del modelo un candidato para probar flujos de conversion (por ejemplo, a partir del `safetensors` en FP32) y medir el impacto de la cuantizacion en un modelo donde cualquier degradacion es visible.
- Generacion de texto de relleno en pruebas de integracion: puede usarse como backend de texto en pruebas end-to-end de servidores de inferencia (API compatible con endpoints, por ejemplo via `transformers` o TGI) sin consumir recursos de GPU de produccion.

## Benchmarks y rendimiento

Resultados 0-shot en `float32` publicados en la model card. Las tareas de eleccion multiple se evaluaron con `lm-eval`; ArithMark-3 con su script oficial.

| Benchmark | Sub3M-v5 | Azar |
|---|---:|---:|
| HellaSwag | 27,35% | 25% |
| ARC-Easy | 32,41% | 25% |
| ARC-Challenge | 21,76% | 25% |
| PIQA | 54,68% | 50% |
| ArithMark-3 | 32,50% | 25% |
| Int Index | 5,96 | 0 |

Resultados extendidos:

| Benchmark | Score |
|---|---:|
| BLiMP | 69,16% |
| SciQ | 57,20% |
| COPA | 58,00% |
| WinoGrande | 52,72% |
| BoolQ | 38,41% |
| Social IQa | 35,67% |
| TruthfulQA MC1 | 26,44% |
| RACE | 25,36% |
| OpenBookQA | 23,60% |
| MMLU | 23,22% |
| CommonsenseQA | 19,98% |
| LAMBADA | 15,93% |

Notas del autor: Int Index = (HellaSwag + media de ARC + PIQA + 0,65 x ArithMark-3) / 3,65, con cada puntuacion normalizada frente al azar. En ArithMark-3, la categoria `time` alcanza el 100% mientras el resto se situa cerca del azar; sin esa categoria, ArithMark-3 baja a ~28,6% y el Int Index a ~5,03.

## Requisitos de hardware

- VRAM estimada: alrededor de 12 MB para pesos en FP32 (2,98 M parametros x 4 bytes), mas una cantidad pequena para activaciones; en la practica cabe en cualquier GPU, iGPU o incluso en CPU.
- GPU recomendadas: no se requiere GPU. Funciona en CPU, y cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso una iGPU es suficiente. Para lotes grandes de evaluacion, cualquier tarjeta con unos pocos GB de memoria es mas que suficiente.
- Cabe en GPU consumer: si, en todas; no hay requisito minimo practico.
- Opciones de despliegue: `transformers` (libreria principal y ejemplo de la model card), utilidades derivadas de `text-generation-inference` (el tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos del Hub). No se documenta soporte especifico de llama.cpp, Ollama, vLLM ni TGI en la model card, aunque la arquitectura `Qwen3ForCausalLM` facilita su integracion en servidores que soporten modelos Qwen3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 2,98 M de parametros y contexto de 1.024 tokens, el coste computacional por token es minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Sub3M-v5 | 2,98 M | 1.024 | HellaSwag 27,35%, PIQA 54,68%, BLiMP 69,16% | Apache 2.0 | Hugging Face (`WhirlwindAI/SubSet-5M`) |
| Sub3M-v3 | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 (asumida por herencia del repo) | carpeta `v3/` del mismo repositorio |
| Modelos sub-10M comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar Sub3M-v5 con su version anterior (v3) dentro del mismo repositorio. No hay datos de otros modelos de parametros similares en la informacion disponible, por lo que la comparativa externa queda como "no disponible".

## Limitaciones y advertencias

- Conocimiento factual y capacidad de razonamiento muy limitados: la propia model card indica que cabe esperar "muy poco" y que varias puntuaciones estan en el nivel del azar o por debajo.
- Riesgo de alucinacion y texto incoherente alto: al ser un modelo base de ~3 M de parametros, las continuaciones pueden ser gramaticalmente plausibles pero sin anclaje factual; LAMBADA (15,93%), MMLU (23,22%) y CommonsenseQA (19,98%) estan en ese orden de magnitud.
- Artefacto documentado en ArithMark-3: el 100% en la categoria `time` sugiere preferencia por numeros redondos y no capacidad aritmetica real. Cualquier evaluacion futura debe revisar por categoria antes de agregar.
- Contexto muy corto: 1.024 tokens; no admite documentos largos ni conversaciones extensas.
- Solo ingles: no hay soporte ni evaluacion en castellano u otros idiomas.
- No es un modelo de chat ni esta alineado: no hay RLHF/DPO documentado; las respuestas de usuario no estan protegidas frente a contenido inapropiado.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales (incluir aviso de licencia y cambios). Aun asi, no se recomienda su uso en produccion para tareas que requieran fiabilidad.
- Los tags del Hub indican uso con `text-generation-inference` y compatibilidad con endpoints, pero la model card no publica configuraciones de despliegue ni verificaciones asociadas; conviene validarlas antes de asumir soporte.
- El repositorio incluye checkpoints `v3/` y `v6/` (este ultimo, ejecucion parcial); conviene fijar el identificador de revision al usar la raiz para no cargar un estado distinto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhirlwindAI/SubSet-5M
- Assets del repositorio citados en la model card: https://huggingface.co/WhirlwindAI/SubSet-5M/resolve/main/assets/hero.svg
- Grafica de puntuaciones: https://huggingface.co/WhirlwindAI/SubSet-5M/resolve/main/assets/scores.svg
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- No se han proporcionado enlaces a papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
