# shefowl/Aion-1.0-Instruct-2.3B-Polish

## Resumen

Aion-1.0-Instruct-2.3B-Polish es un ajuste fino del modelo microsoft/Aion-1.0-Instruct-2.3B, desarrollado por el usuario independiente shefowl, cuyo objetivo es dotar de competencia real en polaco a un modelo base que, segun el autor, entiende ese idioma pero lo escribe mal. La adaptacion combina 190 millones de tokens de preentrenamiento continuado en polaco, un SFT sobre datos sinteticos evaluados por un juez y una ronda adicional de SFT sobre las propias respuestas del modelo corregidas por un modelo mas potente. No esta afiliado a Microsoft.

El modelo conserva la arquitectura y el tokenizador del Aion original (2.288.831.488 parametros reales segun los safetensors del repo, unos 2,3B) y se distribuye con licencia MIT, en formato safetensors para transformers (con `trust_remote_code=True`) y en GGUF para llama.cpp. Es relevante para quienes necesitan generacion de texto conversacional en polaco en un tamano que cabe en hardware modesto, y como caso de estudio metodologico sobre adaptacion linguistica de bajo coste: el autor documenta que el preentrenamiento continuado es imprescindible, que los retornos caen rapido y que la autocorreccion supervisada es la palanca mas barata.

La ficha se basa exclusivamente en la model card y los metadatos publicados; los datos de rendimiento proceden de la evaluacion propia del autor (polish-writing-eval) y no de benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del base microsoft/Aion-1.0-Instruct-2.3B; requiere codigo custom) |
| Parametros totales | 2.288.831.488 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 2048 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 a Q4_K_M (con importance matrix en polaco); pesos originales en bfloat16 |
| Idiomas soportados | pl, en |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Aion-1.0-Instruct-2.3B y mantiene su arquitectura, tokenizador, plantilla de chat y codigo custom (carga con `trust_remote_code=True`). No se detalla en la informacion disponible la estructura interna del transformer base. El entrenamiento se divide en tres fases: preentrenamiento continuado (CPT) de 190 millones de tokens en total, con todo el modelo excepto los embeddings, learning rate 2e-5 con decaimiento coseno, 65.000 tokens por paso y secuencia de 2048; SFT sobre todo el modelo durante 2 epocas con learning rate 1e-5; y una ronda final de SFT correctivo con learning rate 5e-6 sobre 3.000 respuestas propias corregidas con ediciones minimas mas 1.500 filas de replay.

Los datos de CPT combinan FineWeb-2 polaco (85%) y FineWeb-Edu ingles (15%) en los primeros 98 millones de tokens, y despues Polish DynaWord remuestreado hacia conversacion, habla y literatura en otros 92 millones. El SFT usa el dataset sintetico shefowl/polish-sft-synthetic y 2.900 filas en ingles; la correccion final se genero con un modelo mas fuerte via API (coste aproximado de 0,5 dolares por ronda). El autor documenta hallazgos metodologicos: el SFT aislado apenas mueve el idioma (FLORES-200 de 1,72 a 1,68), los primeros 98M de CPT reducen los errores de escritura un 28%, los segundos 92M aportan solo -0,23 errores por 100 palabras (no significativo), DPO sobre los mismos pares fue peor que SFT sobre las correcciones (la log-probabilidad de las respuestas elegidas cayo 20 nats) y una segunda ronda de autocorreccion se estanco.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con especial enfasis en escritura cotidiana (mensajes, correos, textos breves).
- Razonamiento y respuesta a instrucciones heredados del modelo base Aion-1.0-Instruct.
- Comprension del polaco ya presente en el base, ahora con produccion escrita notablemente mejorada.
- Soporte de plantilla de chat del modelo base para conversaciones multi-turno.
- Carga mediante transformers con codigo custom y decodificacion greedy o con penalizacion de repeticion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Redaccion de mensajes y correos cotidianos en polaco: el modelo esta entrenado y evaluado especificamente sobre 454 prompts de escritura diaria, por lo que encaja en asistencia de redaccion breve con `max_new_tokens` moderado.
- Atencion al cliente en polaco para pymes: puede generar respuestas conversacionales multi-turno usando la plantilla de chat del base, siempre con revision humana por la tasa de errores gramaticales.
- Generacion de borradores de contenido en polaco (notas, publicaciones, descripciones): util como primer borrador que un humano corrige, dado su bajo coste de inferencia en 2,3B.
- Traduccion asistida ingles-polaco: la mejora en FLORES-200 (de 1,72 a 1,36 nats por pasaje respecto al ingles) indica mejor modelado del polaco, aprovechable en pre-traduccion con postedicion.
- Experimentacion e investigacion en adaptacion linguistica: el repositorio documenta la receta completa (CPT, SFT, autocorreccion) y sirve de referencia reproducible para adaptar modelos pequenos a idiomas de bajos recursos.
- Despliegue en hardware de consumo: los GGUF Q4_K_M a Q8_0 con importance matrix en polaco permiten ejecutarlo en portatiles o equipos con GPU modesta mediante llama.cpp con el port de Aion.
- Prototipado de chatbots locales en polaco sin dependencia de API: al ser MIT y de 2,3B, puede integrarse en aplicaciones de escritorio o edge con cuantizacion agresiva.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre polish-writing-eval (454 prompts de escritura cotidiana, decodificacion greedy, juez DeepSeek V4.1 Flash; menos errores es mejor; intervalo bootstrap del 95%):

| Modelo | Errores de idioma / 100 palabras | Fluidez (1-5) | Tarea (1-5) | Bucles |
|---|---:|---:|---:|---:|
| Mistral Small 4 | 1,03 | 4,29 | 4,20 | 1% |
| Ministral 8B | 1,63 | 3,46 | 3,53 | 4% |
| **Este modelo** | **2,49** (2,29-2,69) | 3,05 | 2,80 | 28% |
| Ministral 3B | 2,82 | 2,88 | 2,93 | 8% |
| Aion 2.3B original | 5,35 ¹ | 1,88 ¹ | 1,79 ¹ | 37% ¹ |

¹ Solo 116 prompts del nucleo. Como calibracion, el Aion original escribe aleman (idioma soportado) con 1,96 errores / 100 palabras y fluidez 3,52.

FLORES-200 devtest (nats por pasaje relativos al ingles): original 1,72, este modelo 1,36; los idiomas soportados del base estan en 1,12-1,30.

Progresion de la receta (errores / 100 palabras): SFT solo 4,38; CPT 98M + SFT 3,15; CPT +92M + SFT 2,94; SFT sobre respuestas propias corregidas 2,49.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 4,6 GB solo para pesos, mas overhead de activaciones y cache KV (previsiblemente 6-8 GB en total).
- VRAM en GGUF: Q8_0 alrededor de 2,5 GB; Q4_K_M alrededor de 1,5 GB, mas cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas en bfloat16 (RTX 3060/4060 Ti, RTX 4090, A100, H100); en cuantizacion Q4 cabe en GPUs de 4-6 GB o incluso en CPU.
- Cabe en GPU de consumo: si, en RTX 3060/4060 y superiores con cuantizacion; en bfloat16 requiere al menos 8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True`; llama.cpp mediante los GGUF del repo Aion-1.0-Instruct-2.3B-Polish-GGUF (requiere un port de Aion en llama.cpp). No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Errores / 100 palabras (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 2,3B | no disponible | 2,49 | MIT | Hugging Face (safetensors, GGUF) |
| Aion-1.0-Instruct-2.3B (base) | 2,3B | no disponible | 5,35 ¹ | MIT | Hugging Face |
| Ministral 3B | 3B | no disponible | 2,82 | no disponible | Hugging Face |
| Ministral 8B | 8B | no disponible | 1,63 | no disponible | Hugging Face |
| Mistral Small 4 | no disponible | no disponible | 1,03 | no disponible | Hugging Face |

¹ Medido sobre 116 prompts del nucleo, no sobre los 454 completos.

La comparacion se limita a la evaluacion propia del autor; no hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Limitaciones y advertencias

- Sigue cometiendo errores gramaticales: aproximadamente uno de cada 40 palabras; el vocativo es un fallo frecuente (por ejemplo, "Szanowny Panie Tomasz" en lugar de "Tomaszu").
- Bucles en cerca de un cuarto de las respuestas con decodificacion greedy (28%); la penalizacion de repeticion 1.1 los reduce al 12% pero eleva los errores a 3,10; el muestreo y el bloqueo de n-gramas empeoran el resultado. Conviene limitar `max_new_tokens`.
- Conocimiento factual debil, como corresponde a un modelo base de este tamano; riesgo alto de alucinacion en datos concretos.
- Sin ajuste de seguridad adicional al del modelo base; es un artefacto de investigacion, no un producto listo para produccion.
- Idiomas limitados a polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo base.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias y recomienda revision humana; los datos de entrenamiento tienen licencias propias (FineWeb-2 y FineWeb-Edu ODC-By, DynaWord con licencias por documento, polish-llm-sft-en Apache 2.0, sinteticos CC BY 4.0).
- El soporte en llama.cpp depende de un port de Aion no oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- GGUF: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Dataset SFT sintetico: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Dataset de preentrenamiento: https://huggingface.co/datasets/SlayerLab/polish-dynaword-pretraining-mix
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
