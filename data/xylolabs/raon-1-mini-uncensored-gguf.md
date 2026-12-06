# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini Uncensored GGUF es una versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) con 28.783 millones de parámetros totales. La desarrolla Xylolabs (publicada bajo la cuenta hletrd) y su rasgo definitorio es la eliminación quirúrgica de la dirección de rechazo de los pesos, lo que da lugar a una variante "abliterated" o "uncensored" que no rechaza peticiones por motivos de seguridad aprendidos.

El modelo base es de KRAFTON y está orientado a generación de texto conversacional en coreano e inglés. La intervención de Xylolabs no reentrena el modelo: modifica directamente los pesos eliminando una dirección por capa medida en cada nivel, con los canales 1031 y 189 puestos a cero, aplicada a las proyecciones de salida de atención de las capas 6 a 20, a las proyecciones down de expertos enrutados y compartidos de esas mismas capas y a los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20 (1.955 tensores en total). La cabeza de salida y el embedding quedan intactos.

Es relevante ahora porque ofrece el modelo completo en ocho niveles de cuantización (de Q8_0 a Q2_K) con métricas de fidelidad publicadas (KL divergence y top-1 agreement frente al original), además de una matriz de importancia (imatrix) para las cuantizaciones de 4 bits. Requiere una bifurcación específica de llama.cpp mantenida por KRAFTON, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con expertos enrutados y compartidos y vectores de control de esfuerzo |
| Parametros totales | 28.783.231.402 (28,78 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun hardware (64K en 24 GB, 256K en 48 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix adicional) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer de mezcla de expertos con 28,78 mil millones de parámetros totales. La model card menciona explícitamente "expertos enrutados y compartidos" (routed and shared expert down projections) y "vectores de control de esfuerzo" (effort-steering vectors) en las capas 12, 14, 16, 18 y 20, lo que sugiere un mecanismo de control de profundidad o esfuerzo de razonamiento por capas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La modificación de Xylolabs es un proceso de abliteración: se calcula una dirección de rechazo por capa y se resta de los pesos en ubicaciones concretas (proyecciones de atención y down de expertos de las capas 6 a 20, más los vectores de esfuerzo de cinco capas), con los canales 1031 y 189 anulados. Afecta a 1.955 tensores y deja intactos embedding y cabeza de salida. Las cuantizaciones se generan con una matriz de importancia (imatrix) propia, publicada junto a los GGUF, y las métricas de fidelidad (KL divergence y top-1 agreement frente al modelo sin cuantizar) están publicadas por nivel.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento de múltiples pasos y respuesta a instrucciones (el modelo base está orientado a chat).
- Control de esfuerzo de razonamiento mediante los vectores de esfuerzo presentes en las capas 12 a 20 (según la descripción de la intervención).
- Ejecución local vía llama.cpp con soporte de plantilla Jinja (`--jinja`).
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Sin censura: no aplica rechazos aprendidos por alineación de seguridad (HarmBench refused 0,0 %, Alpaca refused 0,0 % en todos los niveles de cuantización).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE de 28,7 mil millones de parámetros sin la capa de rechazo, comparando respuestas con el modelo base para analizar qué direcciones de activación codifican el rechazo.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles sin bloqueos automáticos, aprovechando la ventana de contexto de hasta 256K para mantener coherencia en obras largas.
- Despliegue local en estación de trabajo: con el fichero Q4_K_S (18,68 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con 64K de contexto, lo que permite inferencia privada sin conexión a servicios externos.
- Evaluación de cuantizaciones: los ocho niveles publicados con métricas de KL y top-1 permiten medir el impacto real de cada cuantización en tareas propias antes de fijar un tamaño de despliegue en producción.
- Procesamiento de documentos largos en coreano e inglés: la ventana de 256K en GPUs de 48 GB o más permite analizar contratos, informes o transcripciones extensas en ambos idiomas.
- Servicio de chat autoalojado: mediante `llama-server` con plantilla Jinja se puede exponer una API compatible con endpoints y atender conversaciones multi-turno en un entorno controlado.
- Análisis de contenido sensible para moderación o auditoría: al no rechazar por defecto, puede clasificar o resumir material que otros modelos se niegan a procesar, siempre bajo supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo publica métricas de fidelidad de cuantización frente al modelo sin cuantizar, además de tasas de rechazo:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Check 33 items | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 | 95,23 % | 0,009899 | 95,98 % | 0,006364 | 96,16 % | 32/33 | 0,0 % | 0,0 % |
| Q6_K | 25,84 GB | 0,017447 | 94,08 % | 0,012158 | 95,77 % | 0,008316 | 95,33 % | 32/33 | 0,0 % | 0,0 % |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31 % | 0,014079 | 95,02 % | 0,010392 | 94,72 % | 32/33 | 0,0 % | 0,0 % |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75 % | 0,020167 | 93,59 % | 0,016603 | 93,20 % | 32/33 | 0,0 % | 0,0 % |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48 % | 0,020802 | 93,82 % | 0,017451 | 93,37 % | 32/33 | 0,0 % | 0,0 % |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31 % | 0,027501 | 92,31 % | 0,027526 | 91,69 % | 32/33 | 0,0 % | 0,0 % |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43 % | 0,039828 | 91,41 % | 0,044974 | 89,75 % | 32/33 | 0,0 % | 0,0 % |
| Q2_K | 13,14 GB | 0,280896 | 79,37 % | 0,094192 | 86,43 % | 0,125588 | 82,77 % | 32/33 | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la caché KV para el contexto elegido (hasta 256K).
- GPU consumer: una RTX 4090 o RTX 3090 de 24 GB ejecuta Q4_K_S con 64K de contexto; una RTX 5090 de 32 GB ejecuta Q6_K con 64K.
- GPU profesional: una RTX 6000 Ada o dos GPUs de 24 GB (48 GB) ejecutan Q8_0 con 256K; también una H100 de 80 GB, una RTX PRO 6000 Blackwell de 96 GB, un DGX Spark con 128 GB unificados, una H200 de 141 GB, una B200 de 192 GB o una B300 de 288 GB.
- Despliegue: obligatorio usar la bifurcación krafton-ai/llama.cpp, rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior, compilada con CUDA (`-DGGML_CUDA=ON`). El servidor se lanza con `llama-server -m <fichero> --jinja -ngl 99 -c 32768`.
- No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible; el uso de `llama.cpp` estándar no está garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored (este) | 28,78 mil millones (MoE) | hasta 256K | Apache 2.0 | GGUF | Abliterado, requiere llama.cpp de KRAFTON |
| KRAFTON/Raon-1-mini (base) | 28,78 mil millones (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original con alineación de seguridad |
| Alternativas abliterated de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de información suficiente para comparar rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo degrada o anula la alineación de seguridad: el modelo puede producir contenido dañino, ilegal o sexualmente explícito sin filtros. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación: no hay datos de benchmarks de capacidades que permitan acotar la fiabilidad factual.
- Cobertura lingüística limitada a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Dependencia de una bifurcación no estándar de llama.cpp: la integración con otros motores (vLLM, TGI, Ollama) no está soportada y complica el despliegue en producción.
- El proceso de abliteración puede afectar a la coherencia o al razonamiento en tareas que dependían de las direcciones eliminadas; no hay evaluación de capacidades publicada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el cumplimiento normativo (por ejemplo, la Ley de IA de la UE o la DSA) recae sobre quien despliega el modelo.
- El tamaño del repositorio (161,9 GB) obliga a descargar ficheros individuales, no el conjunto completo.
- La model card no documenta sesgos específicos ni evaluación de toxicidad más allá de las tasas de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Bifurcación de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
