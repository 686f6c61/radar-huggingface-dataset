# torulab/Toru-2B

## Resumen

Toru-2B (透) es un modelo de 2.500 millones de parametros desarrollado por Toru Lab, obtenido por ajuste fino (finetune) del modelo base openbmb/MiniCPM5-2B. Su proposito no es la generacion de texto generalista, sino actuar como arbitro estructurado en juegos de deduccion en chino, concretamente juegos de "sopa de tortuga" (海龟汤) y adivinacion de palabras. Resuelve el problema de emitir un veredicto consistente y verificable ante afirmaciones de un jugador, con una salida de un solo token y, cuando es necesario, un segundo token que ancla la evidencia.

Su relevancia actual radica en que demuestra que un modelo de 2,5B parametros ajustado con destilacion multi-profesor supera a modelos generalistas de 27B-31B en esta tarea restringida, con una ventaja de casi 12 puntos en precision de veredicto y una tasa de inversion de orden de hechos del 1,18% frente a cifras muy superiores en los modelos grandes. Ademas, la variante GGUF Q8_0 se ejecuta en cuatro nucleos de CPU con un pico de RSS de 2,70 GiB, lo que lo hace desplegable en entornos sin GPU.

La evaluacion se ha construido con benchmarks publicos y reproducibles (D_dev_450, r4_blind_320, toru_open_eval_85), orientados a medir consistencia, fidelidad de cuantizacion y ausencia de fugas de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en MiniCPM5-2B (familia llama en tags), ajuste fino con LoRA y destilacion de conocimiento multi-profesor; decodificacion restringida para salida de 1-2 tokens |
| Parametros totales | 2,5B (segun la model card; el tamano del repo es de 11,4 GB e incluye tambien cuantizaciones GGUF y pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y GGUF Q8_0 (disponibles en la carpeta `gguf` del repo) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers), GGUF, LoRA |

Otros datos del repositorio: 3.817 descargas, creado el 25 de diciembre de 2026 y actualizado el 26 de diciembre de 2026. La model card declara `inference: false` en los metadatos de Hugging Face, aunque ofrece quickstart y demo en Spaces.

## Arquitectura y entrenamiento

Toru-2B parte de MiniCPM5-2B y se ajusta mediante LoRA combinado con destilacion de conocimiento de multiples profesores. El modelo mapea 11 etiquetas internas a 9 veredictos de arbitraje para juegos de deduccion en chino. La salida esta disenada para ser producida por decodificacion restringida: un token emite el veredicto y, cuando el protocolo lo requiere, un segundo token localiza el ancla de hecho. El prompt sigue el llamado "Route B Prompt Protocol" con un vocabulario de 32 tokens.

El repositorio incluye etiquetas relacionadas con "turtle-soup", "word-guessing", "structured-referee" y "constrained-decoding", coherentes con un entrenamiento orientado a arbitraje estructurado mas que a chat abierto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si hay evidencia de evaluaciones especificas para medir consistencia de orden de hechos (dos pasadas con hechos invertidos), fidelidad de cuantizacion Q8_0 frente a BF16 y una evaluacion abierta "cero fuga" (toru_open_eval_85).

## Capacidades

- Arbitraje estructurado de afirmaciones en juegos de deduccion tipo sopa de tortuga y adivinacion de palabras, con 9 clases de veredicto.
- Emision de un veredicto en un solo token y anclaje de evidencia en un segundo token mediante decodificacion restringida.
- Clasificacion con 11 etiquetas internas mapeadas a 9 veredictos finales.
- Estabilidad ante permutacion del orden de los hechos presentados (metricas de tasa de inversion de dos pasadas).
- Soporte de chino e ingles; los benchmarks descritos se centran en chino.
- Ejecucion en CPU con el build GGUF Q8_0 (cuatro nucleos, pico de RSS de 2,70 GiB).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, razonamiento multi-paso abierto ni generacion de codigo.

## Casos de uso

- Arbitraje en un juego de sopa de tortuga en produccion: el modelo recibe la frase del jugador y el estado factual de la partida, y devuelve un veredicto de una de 9 clases en un token, suficiente para ser procesado por logica de juego sin parseo de texto libre.
- Adivinacion de palabras en modo "mundo cerrado": aunque el resto de categorias son mas abiertas, el benchmark reporta un 100% en precision de palabra adivinada dentro de un vocabulario cerrado, apto para juegos de palabras con listas fijas.
- Validacion en tiempo real de preguntas de si/no: al ser un arbitro estructurado y rapido (2,26 pares de dos pasadas por segundo en CPU), puede resolver la respuesta en linea mientras el jugador espera.
- Despliegue embebido sin GPU: la variante Q8_0 ocupa 2,70 GiB de RSS pico y corre en 4 nucleos de CPU, por lo que encaja en el backend de una aplicacion web o movil ligera con miles de jugadores concurrentes.
- Moderacion de argumentos de usuario en un juego de deduccion: el modelo clasifica afirmaciones en 9 categorias concretas (por ejemplo, si la afirmacion es cierta, falsa, invalida, redundante), util para evitar trampas y usos maliciosos del turno.
- Anclaje de evidencia para auditoria: cuando se requiere justificar un veredicto, el segundo token identifica el hecho que lo respalda, lo que permite registrar en base de datos la causa del rechazo o aceptacion.
- Evaluacion como componente de un pipeline de juegos: la salida restringida (32 tokens de vocabulario) elimina la necesidad de post-procesado con regex o clasificadores auxiliares.

## Benchmarks y rendimiento

Los datos que siguen son declarados por el autor del modelo y figuran como no verificados (verified: false).

### Resultados del model-index

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Adjudicacion estructurada en dominio | D_dev_450 | Precision de veredicto 9 clases | 98,44% |
| Adjudicacion estructurada en dominio | D_dev_450 | Precision conjunta veredicto + ancla de hecho | 98,44% |
| Adjudicacion ciega fuera de dominio | r4_blind_320 | Precision global 9 clases | 96,25% |
| Adjudicacion ciega fuera de dominio | r4_blind_320 | Precision adivinacion de palabra (mundo cerrado) | 100% |
| Adjudicacion ciega fuera de dominio | r4_blind_320 | Tasa de inversion de orden en 2 pasadas (menor es mejor) | 2,50% |
| Adjudicacion abierta adversaria | toru_open_eval_85 (Q8_0) | Precision de veredicto 9 clases | 91,76% |
| Adjudicacion abierta adversaria | toru_open_eval_85 (Q8_0) | Tasa de inversion de orden en 2 pasadas | 1,18% |
| Fidelidad de cuantizacion | Q8_0 GGUF vs BF16 (D_dev_450) | Acuerdo exacto | 99,78% |

### Calib-187 (187 preguntas, comparativa multi-modelo)

| Modelo | 9 clases | 11 clases |
|---|---|---|
| Toru-2B | 99,5% | 99,5% |
| Qwen3.8-27B | 87,2% | 85,6% |
| Gemma-4-31B | 85,0% | 82,9% |
| Muse-1.5-30B | 82,9% | 82,3% |

### Estabilidad de orden (dos ordenes de hechos invertidos) y throughput

| Modelo | Consistencia | Pares de dos pasadas por segundo |
|---|---|---|
| Toru-2B | 99,7% | 2,26 |
| Qwen3.8-27B | 93,6% | 0,93 |
| Gemma-4-31B | 95,2% | 1,08 |
| Muse-1.5-30B | 95,7% | 0,09 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explicita; con 2,5B parametros el orden de magnitud esperado es de 5-6 GB, pero la ficha no ofrece la cifra exacta.
- VRAM en GGUF Q8_0: no disponible de forma explicita; la model card indica un pico de RSS de 2,70 GiB en un entorno de 4 vCPU sin GPU.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en tarjetas consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090) en BF16 o Q8_0, aunque el autor no lo documenta.
- Cabe en CPU: si, el build Q8_0 se ejecuta en 4 nucleos de CPU con 2,70 GiB de RSS pico.
- Opciones de despliegue: transformers para BF16; llama.cpp u Ollama para GGUF; el tag `text-generation-inference` aparece en el repositorio, por lo que se espera compatibilidad con TGI.
- Throughput estimado: 2,26 pares de dos pasadas por segundo en el entorno CPU del autor (frente a 0,93 en Qwen3.8-27B, 1,08 en Gemma-4-31B y 0,09 en Muse-1.5-30B). Latencia por peticion individual no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calib-187 (9 clases) | Consistencia de orden | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Toru-2B | 2,5B | No disponible | 99,5% | 99,7% | Apache-2.0 | HF (weights BF16, GGUF, LoRA), demo en Spaces |
| Qwen3.8-27B | 27B | No disponible | 87,2% | 93,6% | No disponible | No disponible |
| Gemma-4-31B | 31B | No disponible | 85,0% | 95,2% | No disponible | No disponible |
| Muse-1.5-30B | 30B | No disponible | 82,9% | 95,7% | No disponible | No disponible |

La comparativa es solo contra modelos generalistas evaluados en el mismo conjunto Calib-187 por el autor. No se han identificado en la informacion disponible modelos especializados de arbitraje para juegos de deduccion como alternativas directas. Los datos de contexto y licencia de los modelos de referencia no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado sobre juegos en chino, puede sesgarse hacia convenciones linguisticas y de juego de esa comunidad.
- Riesgo de alucinacion: el modelo emite una salida restringida de 1-2 tokens mediante decodificacion restringida, lo que reduce el riesgo de texto inventado, pero la precision fuera de dominio baja al 91,76% en toru_open_eval_85 y al 96,25% en r4_blind_320, por lo que no es infalible.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; los benchmarks se han realizado en chino y no hay evidencia publicada de rendimiento equivalente en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y con obligaciones de la licencia; el modelo base (MiniCPM5-2B) tiene su propia licencia que debe verificarse antes de publicar derivados.
- Caveat de produccion: el modelo esta disenado para un protocolo de prompt muy especifico ("Route B", vocabulario de 32 tokens) y requiere decodificacion restringida; usarlo fuera de ese esquema puede degradar mucho el rendimiento.
- La model card tiene `inference: false` en los metadatos de Hugging Face, lo que puede impedir el uso directo del Inference API de HF; es necesario desplegarlo por cuenta propia o usar el Space de demo.
- Los resultados del model-index estan marcados como `verified: false` y el autor declara no haber verificado los numeros de benchmarks de la comparativa Calib-187, por lo que conviene reproducirlos antes de tomarlos como referencia en produccion.
- El repositorio ocupa 11,4 GB, lo que incluye safetensors BF16, GGUF y LoRA; debe seleccionarse solo el subconjunto necesario para evitar descargas y almacenamiento innecesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torulab/Toru-2B
- Demo en Spaces: https://huggingface.co/spaces/torulab/Toru-2B-Demo
- Carpeta GGUF: https://huggingface.co/torulab/Toru-2B/tree/main/gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Perfil de Toru Lab: https://huggingface.co/torulab
- Dataset D_dev_450: https://huggingface.co/datasets/torulab/d_dev_450
- Dataset r4_blind_320: https://huggingface.co/datasets/torulab/r4_blind_320
- Dataset toru_open_eval_85: https://huggingface.co/datasets/torulab/toru_open_eval_85
- Dataset q8_bf16_parity: https://huggingface.co/datasets/torulab/q8_bf16_parity
- Banner: https://huggingface.co/torulab/Toru-2B/resolve/main/assets/toru_banner.png
- Grafico de especificaciones: https://huggingface.co/torulab/Toru-2B/resolve/main/toru-specs.png
- Grafico de evidencias de evaluacion: https://huggingface.co/torulab/Toru-2B/resolve/main/toru_eval_evidence.png
