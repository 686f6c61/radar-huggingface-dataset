# TreyPrograms/Oscar-Thinking-v2-GGUF

## Resumen

Oscar Thinking v2 (GGUF) es un fine-tune conversacional de 1,08 mil millones de parametros desarrollado por TreyPrograms sobre el modelo base openbmb/MiniCPM5-1B de OpenBMB. Se distribuye exclusivamente en formato GGUF con 13 cuantizaciones distintas, desde F32 hasta Q1_0, para su uso directo con llama.cpp. Es el miembro orientado a razonamiento y codigo de la familia Oscar v2, que se completa con Oscar Flash v2 (respuestas directas) y Oscar Pro v2 (razonamiento y codigo reforzados).

El modelo se entreno mediante LoRA (r=16) sobre 465 filas de datos propios que cubren codigo, hechos, conversacion general, identidad y razonamiento multimodal descrito en texto. Emplea formato ChatML con bloques de pensamiento prellenados (etiquetas think), lo que le permite razonar paso a paso antes de responder. Por su tamano reducido y licencia Apache 2.0, es relevante para despliegues en hardware modesto, prototipado rapido y experimentacion con modelos conversacionales de bajo coste.

Cabe destacar que, en el momento de la consulta, el repositorio registra 0 descargas y 0 likes, y el autor indica un tamano total de 9,8 GB para el conjunto de cuantizaciones. No se publican resultados de benchmarks ni listado de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B), no se detallan mas especificaciones |
| Parametros totales | 1,08B |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 2048, pero no se documenta como contexto maximo oficial) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizaciones llama.cpp) |
| Metodo de entrenamiento | LoRA (r=16), 5 epochs, entrenador propio en PyTorch puro sobre Colab |
| Formato de chat | ChatML con bloques de razonamiento (etiquetas think) |
| Cuantizacion recomendada | Q6_K |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B (OpenBMB, Apache 2.0), un transformer de 1.080 millones de parametros, y se obtuvo mediante un fine-tune LoRA con rango 16 aplicado directamente sobre Oscar Thinking v1: el GGUF F32 de la version 1 se convirtio de vuelta a safetensors y se entreno durante 5 epochs con un entrenador escrito a mano en PyTorch puro (sin transformers ni peft) ejecutado en Google Colab. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 465 filas: 60 de codigo, 50 de hechos, 20 de conversacion general, 83 de identidad, 72 de multimodal y 180 de razonamiento.

Las innovaciones tecnicas se centran en el post-entrenamiento: el formato ChatML incorpora bloques de razonamiento prellenados (etiquetas think) que fuerzan un razonamiento paso a paso antes de la respuesta, y el modelo se entrena para razonar sobre descripciones textuales de imagenes, tablas, diagramas y capturas de pantalla (observar, inferir, responder), aunque es un modelo puramente de texto y no procesa imagenes directamente. Tambien se entrenan capacidades de identidad del modelo (reconoce su tier y su autor) y una mezcla de hechos mas recientes. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato ChatML con bloques de razonamiento (etiquetas think).
- Razonamiento paso a paso (chain-of-thought) para tareas de logica y matematicas basicas.
- Generacion de codigo, orientada por las 60 filas de datos de codigo del dataset.
- Conocimiento de hechos mas recientes que el modelo base (entrenado con 50 filas de hechos actualizados).
- Razonamiento sobre descripciones textuales de imagenes, tablas, diagramas y capturas de pantalla (sin vision directa).
- Identidad propia: distingue entre los tiers de la familia Oscar v2 y conoce a su creador.
- Soporte de tool calling no documentado.
- Soporte de agentes y razonamiento multi-paso no documentado.
- Capacidades multilingues no documentadas (idiomas no disponibles).
- No es un modelo multimodal real: no procesa imagenes de forma nativa.

## Casos de uso

- Asistente de razonamiento ligero en local: un modelo de 1,08B ejecutable con llama-cli permite respuestas paso a paso en un portatil o una placa SBC, adecuado para prototipado sin GPU dedicada.
- Generacion de codigo en pipelines de desarrollo: con su fine-tune orientado a codigo puede sugerir funciones o corregir fragmentos, integrable como paso previo o complementario a modelos mayores en CI/CD.
- Chat conversacional de bajo coste: su formato ChatML estandar permite sustituir a modelos mayores en aplicaciones de chat donde la latencia y el consumo de memoria son criticos.
- Analisis de tablas y diagramas descritos en texto: si el front-end convierte una tabla o un diagrama en descripcion textual, el modelo puede razonar sobre ella (observar, inferir, responder), util para pipelines de extraccion asistida.
- Experimentacion educativa con tecnicas de post-entrenamiento: la receta LoRA pura en PyTorch y los distintos quants del repositorio sirven para estudiar efectos de cuantizacion y fine-tuning en modelos small.
- Pruebas de destilacion y evaluacion de cuantizaciones: las 14 variantes GGUF (F32 a Q1_0) permiten medir el impacto de cada nivel de precision en calidad sobre un mismo modelo base.
- Agente de linea de comandos muy ligero: su tamano permite incrustarlo en herramientas CLI para tareas de razonamiento o formateo de texto, si el usuario implementa el tool calling por su cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,08B, las cuantizaciones mas pequenas (Q4, Q3, Q2, Q1) ocupan del orden de pocos cientos de MB, mientras que F32 y F16 exigen mas memoria; no hay medida oficial publicada. El repositorio completo ocupa 9,8 GB.
- GPU recomendadas: la cuantizacion recomendada (Q6_K) esta pensada para ejecucion en CPU o GPU consumer; el autor recomienda ejecutar directamente con llama-cli.
- Cabe en GPU consumer: si, el modelo de 1,08B en cuantizaciones 4-8 bits es apto para tarjetas con poca VRAM y para ejecucion exclusiva en CPU.
- Opciones de despliegue: llama.cpp (ejemplo oficial: `llama-cli -hf TreyPrograms/Oscar-Thinking-v2-GGUF:Q6_K -c 2048 -t 4 --jinja`). El repo esta etiquetado como endpoints_compatible, lo que apunta a compatibilidad con servicios de inferencia tipo OpenAI-compatible, aunque no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Oscar Thinking v2 (este) | 1,08B | no disponible | Apache 2.0 | GGUF en HF, 0 descargas | Fine-tune de TreyPrograms sobre MiniCPM5-1B |
| openbmb/MiniCPM5-1B | 1,08B | no disponible | Apache 2.0 | Modelo base en HF | Base oficial de OpenBMB |
| Oscar Thinking v1 | no disponible | no disponible | Apache 2.0 (segun herencia) | GGUF en HF | Punto de partida del fine-tune v2 |
| Oscar Flash v2 / Oscar Pro v2 | no disponible | no disponible | no disponible | Familia del mismo autor | Variantes con distinto equilibrio de velocidad y razonamiento |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico frente a estos modelos.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (465 filas de LoRA): el riesgo de sobreajuste, alucinacion de hechos y respuestas superficiales es alto.
- Entrenamiento en Colab con entrenador casero en PyTorch puro, sin validacion publica ni benchmarks: fiabilidad no verificada.
- Modelo de texto: aunque se entrena para razonar sobre imagenes, tablas y diagramas descritos, no procesa imagenes de forma nativa.
- Idiomas soportados no documentados; no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto no documentada; el ejemplo usa 2048 tokens, pero no se confirma como maximo.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero el modelo base de OpenBMB debe mantenerse acreditado.
- Cuantizaciones Q2_0 y Q1_0 pueden degradar la calidad de forma notable, segun advierte el propio autor.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad ni de seguridad.
- El autor hace afirmaciones de conocimiento "mas reciente" sin documentar la fecha de corte ni las fuentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TreyPrograms/Oscar-Thinking-v2-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Version v1: https://huggingface.co/TreyPrograms/Oscar-Thinking-v1-GGUF
- Pagina del autor: https://huggingface.co/TreyPrograms
