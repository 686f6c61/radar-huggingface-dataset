# SLM-Records/edededdy__DeepKedi-376M-A149M-Base

## Resumen

DeepKedi-376M-A149M-Base es un modelo de lenguaje de 375,68 millones de parametros totales y 149,19 millones de parametros activos por token, desarrollado desde cero por SLM-Records (autor `edededdy`). Utiliza una arquitectura de mezcla de expertos (MoE) inspirada en DeepSeek-V3, con atencion multi-cabeza latente (MLA) y capas prelude densas que sustituyen a los expertos en las dos primeras capas. El checkpoint es la version base "anelada" (annealed) tras 25.000 millones de tokens unicos de entrenamiento.

El modelo es relevante por su eficiencia: se entreno integramente en GPU de consumo y de una sola tarjeta (L40S y RTX 4090) en la nube por unos 113 dolares, y aun asi supera en varias tareas de evaluacion a modelos de mayor tamano y muchas mas horas de entrenamiento, como Pythia-1.4B o Llama-2-7B, en pruebas como HumanEval o ARC-Easy. Incluye soporte nativo en `transformers` mediante `trust_remote_code=True`, con una diferencia maxima de logits de 0.0 frente a su implementacion nativa en `deepkedi`.

Al tratarse de un modelo base, no esta instruido ni optimizado para chat: el autor recomienda usar la variante `R1-Instruct` para razonamiento, tool calling y conversacion. Su licencia es Apache 2.0 y esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Head Latent Attention (MLA), estilo DeepSeek-V3; 2 capas densas prelude (L00-L01) y 16 capas MoE |
| Parametros totales | 375.681.312 (375,68M) |
| Parametros activos | 149,19M por token (124,02M sin embeddings) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para este checkpoint base (la variante GGUF del Instruct publica F32, F16, Q8_0, Q5_0 y Q4_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, requiere `trust_remote_code=True`); codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con atencion de cabezas latentes (MLA), la misma familia tecnica que DeepSeek-V3, pero a escala de modelo de lenguaje pequeno (SLM). El preset original `deepkedi-404m-a149m-mla-moe` pasa de 404,14M a 375,68M de parametros al sustituir las capas MoE por capas densas prelude en las dos primeras capas (L00-L01), manteniendo los 149,19M de parametros activos. El entrenamiento se realizo desde cero con 25.000 millones de tokens unicos sin repeticion de epocas, lo que supone 3,33 veces el presupuesto Chinchilla. La primera etapa es un plateau WSD (warmup-stable-decay) con 21.000 millones de tokens y la segunda una fase de annealing lineal sobre 4.000 millones de tokens. Durante esa segunda etapa se introdujo un mid-training ligero con formato ChatML.

Las fuentes de datos son publicas y de dominio abierto: FineWeb-Edu, Wikipedia, SmolLM Corpus, Cosmopedia, CodeParrot Clean, NVIDIA OpenCodeInstruct, CodeFeedback Filtered Instruction, FineMath, SmolTalk y Tulu 3 SFT Mixture. El modelo base no ha pasado por RLHF ni DPO en esta version; la alineacion para chat y tool calling se reserva para la variante `R1-Instruct`, que el autor describe como entrenada con RLVR en tres fases y Online RFT. No se han detallado innovaciones extra como decodificacion especulativa o atencion lineal; la innovacion principal declarada es la combinacion MLA + DeepSeekMoE a pequena escala con carga equilibrada de expertos.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de prompt (modelo base).
- Completion de codigo: HumanEval Pass@1 18,90% en modo greedy 0-shot, con 9 de 9 aciertos en pruebas unitarias de Python.
- Razonamiento cientifico y matematicas basicas (SciQ 80,50%, ArithMark-3.0 46,40%).
- Razonamiento de sentido comun y fisica cotidiana (HellaSwag 39,69%, PIQA 66,05%).
- Conocimiento general multi-materia (MMLU Cloze 30,05% en 57 asignaturas).
- Soporte multilingue: solo ingles (etiqueta `language: en`).
- Capacidad de chat: no en este checkpoint (solo mid-training ligero con ChatML; la conversacion completa esta en la variante Instruct).
- Tool calling y uso de agentes: no disponible en este modelo base (disponible en `DeepKedi-376M-A149M-R1-Instruct` segun el autor).
- Modo de razonamiento (thinking): no disponible en el base (la variante Instruct lo expone con etiquetas think).

## Casos de uso

- Generacion y autocompletado de funciones Python: con prompts de firma y docstring, el modelo completa el cuerpo de la funcion con muestreo greedy, un uso directo y bien medido por su Pass@1 en HumanEval.
- Evaluacion de arquitecturas MoE a pequena escala: investigadores que estudian la carga de expertos, la atencion MLA o la磅礴 de entrenamiento con 25B tokens en un unico GPU pueden usar este checkpoint como referencia reproducible.
- Experimentos de fine-tuning con recursos limitados: al ser un modelo base de 375M con licencia Apache 2.0 y formato `transformers`, sirve como punto de partida para SFT o LoRA sobre dominios concretos sin gran coste de VRAM.
- Investigacion sobre annealing de learning rate: el autor publica el fork intermedio (21B tokens, `DeepKedi-404M-A149M-Base-Preview`) y las graficas de evolucion, lo que permite comparar fases de preentrenamiento y cooldown en un mismo modelo.
- Clasificacion de respuestas por likelihood: tareas como SciQ o ARC pueden resolverse por evaluacion de acc_norm sin decodificacion, de forma barata y sin API externa.
- Prototipos educativos de lenguaje y ciencias: el modelo puede servir como base para ejercicios guiados de completion en entornos de aprendizaje o notebooks, siempre con la advertencia de que es base y no instruido.
- Pruebas de despliegue en local (RTX 4090 o incluso CPU en cuantizacion no oficial) para validar pipelines de `transformers` con `trust_remote_code=True` antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor (0-shot, Base):

| Benchmark | DeepKedi-376M-A149M-Base | Referencia |
|---|---:|---|
| HumanEval Pass@1 | 18,90% (31/164) | Pythia-1.4B: 4,3%; Llama-2-7B: 12,8%; Llama-2-13B: 18,3% |
| SciQ acc_norm | 80,50% (acc raw 84,50%) | +21,0 pts sobre DeepKedi-216M-A98M-base |
| ARC-Easy acc_norm | 55,64% (raw 60,27%) | SmolLM2-360M: 53,0%; Pythia-410M: 51,9%; Pythia-1.4B: 54,0% |
| ARC-Challenge acc_norm | 28,33% | Pythia-1.4B: 26,0%; SmolLM2-135M: 25,3%; GPT-2 Medium: 25,0%; Pythia-410M: 24,2% |
| ArithMark-3.0 | 46,40% (raw 46,80%) | SmolLM2-135M: 39,2% (+7,2 pts) |
| HellaSwag acc_norm | 39,69% | No disponible |
| PIQA | 66,05% | No disponible |
| MMLU Cloze (57 materias) | 30,05% | 32,96% Other; 32,43% Social Sciences; 31,85% Biology & Medicine; 28,64% STEM |
| Open SLM Intelligence Index | 25,53 (AM3-proxy) / 24,78 (3-comp) | No disponible |

El autor tambien informa de 0 de 160 expertos MoE muertos y una carga mediana de 1,233x y peor capa de 1,740x en las 16 capas MoE. No se han detallado en la model card el contexto maximo ni resultados de MMLU con 5-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: con 375,68M parametros totales, en BF16 se requiere aproximadamente 0,75 GB solo para pesos mas overhead de activaciones; en FP32, alrededor de 1,5 GB. No se han publicado cifras oficiales para cuantizaciones de este checkpoint base.
- GPU recomendadas: la model card indica entrenamiento en L40S y RTX 4090; para inferencia, cualquier GPU con 2-4 GB o mas es suficiente.
- Cabe en consumer GPU: si, incluso en tarjetas de gama media y potencialmente en CPU (sin cuantizacion oficial verificada en este repositorio).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ruta oficial verificada), implementacion nativa `deepkedi` en `github.com/EdmundMartin/DeepKedi`. Para GGUF cuantizado, el autor remite a la variante Instruct: `edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF` (F32, F16, Q8_0, Q5_0, Q4_0). vLLM, llama.cpp u Ollama no se mencionan oficialmente para este base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (act / tot) | Tokens de entrenamiento | HumanEval | ARC-Easy | ARC-Challenge | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| DeepKedi-376M-A149M-Base | 149,19M / 375,68M | 25B | 18,90% | 55,64% | 28,33% | Apache 2.0 | Hugging Face, safetensors |
| Pythia-1.4B | no disponible / 1.400M | 300B | 4,3% | 54,0% | 26,0% | Apache 2.0 | Hugging Face |
| Pythia-410M | no disponible / 410M | 300B | no disponible | 51,9% | 24,2% | Apache 2.0 | Hugging Face |
| SmolLM2-360M (o 135M) | no disponible / 360M (135M) | 4T (2T para 135M) | no disponible | 53,0% | 25,3% (135M) | Apache 2.0 | Hugging Face |
| Llama-2-7B | no disponible / 7.000M | 2T | 12,8% | no disponible | no disponible | Llama 2 Community | Hugging Face |

La comparacion no es perfectamente equivalente porque Pythia y SmolLM2 son modelos densos y DeepKedi es MoE; el autor resalta que la relacion parametros activos/rendimiento es favorable a DeepKedi. No se han encontrado comparativas oficiales frente a otros MoE pequenos en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional estable; para chat o tool calling hay que usar `R1-Instruct`.
- Riesgo de alucinacion: como todo modelo de 375M, la coherencia factual es limitada y el oleaje de errores es alto fuera de las tareas de evalucion.
- Solo ingles: no hay multilingue oficial, aunque pueda generar tokens ajenos por mezcla de tokenizador.
- Longitud de contexto no documentada: el autor no publica el contexto maximo; asumir el valor por defecto de la configuracion.
- Licencia Apache 2.0: permite uso comercial y redistribucion, con la obligacion de conservar avisos y la licencia; el modelo no esta afiliado a DeepSeek.
- Requiere `trust_remote_code=True` en `transformers`, lo que ejecuta codigo personalizado del repositorio; auditar antes de usar en produccion.
- El checkpoint base puede reproducir estereotipos o contenido danino de sus fuentes web publicas (FineWeb-Edu, Wikipedia, etc.) sin filtros de alineacion.
- Sin garantias de rendimiento en casos de uso agenticos o multi-turno; las cifras publicadas corresponden a evaluacion 0-shot.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/edededdy__DeepKedi-376M-A149M-Base
- Repositorio GitHub: https://github.com/EdmundMartin/DeepKedi
- Fork intermedio 21B: https://huggingface.co/edededdy/DeepKedi-404M-A149M-Base-Preview
- Variante Instruct: https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct
- Variante Instruct GGUF: https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF
- Demo en Spaces: https://huggingface.co/spaces/edededdy/DeepKedi-cyber-deck
