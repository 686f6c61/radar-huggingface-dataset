# thelgunter/remoteit-docs-qwen3-1.7b

## Resumen

`thelgunter/remoteit-docs-qwen3-1.7b` es un ajuste fino supervisado del modelo base Qwen3-1.7B de Alibaba, publicado por el usuario thelgunter. Su proposito es responder preguntas sobre la plataforma remote.it utilizando como fuente de conocimiento su documentacion oficial (docs.remote.it). Se trata de una prueba de concepto orientada a demostrar que un modelo pequeno de 1.700 millones de parametros, especializado mediante fine-tuning y asistido por recuperacion de fragmentos documentales, puede responder con precision aceptable sobre un dominio tecnico acotado.

El modelo se distribuye en dos variantes: este repositorio contiene el checkpoint completo en precision bf16 para su uso con transformers, mientras que la version cuantizada a 4 bits (formato q4f16_1 de MLC) esta publicada en un repositorio separado y esta pensada para ejecutarse en el navegador mediante WebLLM. El entrenamiento incluyo un proceso de entrenamiento consciente de cuantizacion (QAT) en las dos ultimas epocas, de modo que la version de 4 bits no presenta perdida medible de precision respecto al checkpoint completo.

La relevancia de este modelo reside en su enfoque: no compite por capacidades generales, sino que ilustra un patron de despliegue de asistentes documentales de dominio especifico en entornos de recursos limitados (navegador, GPU de consumo), con un consumo de memoria en torno a 2 GB y una velocidad de unos 50 tokens por segundo en hardware Apple M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint completo); q4f16_1 (MLC, repositorio separado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); formato MLC en la variante cuantizada |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B original, un transformer decoder-only denso con atencion por cabezas y las innovaciones propias de la familia Qwen3 (entre ellas el modo de razonamiento explicito con etiquetas think, que en este ajuste se desactiva durante la generacion). El fine-tuning es completo (no LoRA) sobre 23.133 ejemplos de conversacion generados por Claude Sonnet 5.5 a partir de 1.822 hechos extraidos de 75 paginas de la documentacion de remote.it, cada uno verificado contra su pagina de origen. Se entrenaron 5 epocas con tasa de aprendizaje 2e-5 y tamano de lote efectivo 64.

La innovacion tecnica principal es la incorporacion de entrenamiento consciente de cuantizacion en las dos ultimas epocas: los pesos se redondean a la rejilla del formato q4f16_1 de MLC durante el paso forward, de forma que el modelo aprende a ser robusto a esa cuantizacion concreta. Los pesos se convirtieron mediante una reimplementacion bit-exacta del conversor q4f16_1 de MLC. El modelo fue entrenado con el modo de razonamiento desactivado y esta disenado para funcionar con los cuatro fragmentos documentales mas relevantes inyectados en el mensaje de sistema.

## Capacidades

- Generacion de texto conversacional en ingles sobre el dominio de remote.it (redes, túneles, acceso remoto, configuracion de dispositivos).
- Respuesta a preguntas tecnicas fundamentada en fragmentos documentales proporcionados en el contexto (patron RAG).
- Funcionamiento tanto con recuperacion por embeddings como sin ella, aunque el rendimiento es superior con recuperacion.
- Declinacion de preguntas fuera del alcance documental (precios, incidencias de cuenta, estado en vivo) en aproximadamente el 90 % de los casos.
- Ejecucion en navegador mediante WebLLM con la variante cuantizada q4f16_1.
- No soporta tool calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente de documentacion embebido en el sitio web de remote.it: el modelo responde dudas de usuarios directamente en la pagina, con recuperacion de los cuatro fragmentos mas relevantes de docs.remote.it como contexto, sin necesidad de infraestructura de servidor.
- Soporte de primer nivel en mesa de ayuda: integrado en un flujo RAG, filtra preguntas repetitivas sobre configuracion de túneles y dispositivos, y escala a un humano cuando la consulta queda fuera del alcance documental.
- Demo educativa de RAG en el navegador: sirve como ejemplo reproducible de como un modelo de 1.700 millones de parametros cuantizado a 4 bits puede ofrecer respuestas de dominio con latencia de 2,3 segundos en hardware de consumo.
- Base para fine-tuning de otros dominios documentales: el pipeline de generacion de datos (hechos extraidos, verificacion, generacion de conversaciones) y el esquema de QAT son reutilizables para crear asistentes equivalentes sobre otras documentaciones tecnicas.
- Pruebas de regresion de calidad documental: el conjunto de 129 preguntas dificiles evaluadas por Claude puede adaptarse como banco de pruebas para medir la fidelidad de respuestas frente a la documentacion oficial.
- Prototipado rapido de asistentes internos: para equipos que necesitan validar la viabilidad de un asistente de documentacion antes de invertir en modelos mayores, este checkpoint ofrece un punto de partida con licencia Apache 2.0 y requisitos de hardware minimos.

## Benchmarks y rendimiento

Evaluacion con calificacion de Claude sobre 129 preguntas deliberadamente dificiles sobre remote.it (54 principales, 15 nuevas, 60 reservadas):

| Configuracion | Porcentaje de respuestas correctas |
|---|---|
| Qwen3-1.7B original + busqueda por embeddings | 61 % |
| Este modelo, sin busqueda | 54 % |
| Este modelo + busqueda por embeddings, en navegador | 64 % |
| Este modelo + la pagina de documentacion correcta (techo) | 73 % |

Rendimiento en navegador (Chromium sobre Apple M4 Max): aproximadamente 2,3 segundos por respuesta y unos 50 tokens por segundo. Tamano de descarga de la variante cuantizada: 0,97 GB; WebLLM estima unos 2 GB de memoria de GPU para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el checkpoint bf16; la variante q4f16_1 requiere aproximadamente 2 GB de memoria de GPU segun WebLLM.
- GPU recomendadas: no disponible para el checkpoint completo; la variante cuantizada esta validada en navegador sobre Apple M4 Max.
- Cabe en GPU de consumo: si, al menos la variante cuantizada de 4 bits; el checkpoint bf16 de 3,5 GB de repositorio es viable en GPUs con 6-8 GB de VRAM o mas.
- Opciones de despliegue: transformers (checkpoint completo), WebLLM/MLC (variante q4f16_1). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 2,3 segundos por respuesta y 50 tokens por segundo en Chromium sobre M4 Max con la variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| remoteit-docs-qwen3-1.7b | 1,72 B | no disponible | Asistente documental de dominio (remote.it) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Otros ajustes de Qwen3-1.7B para dominios tecnicos | 1,72 B | variable | Asistentes de documentacion especializados | variable | Hugging Face |

La comparacion directa con el modelo base muestra que el ajuste fino mejora el rendimiento en el dominio solo cuando se combina con recuperacion (64 % frente a 61 % del base con busqueda); sin recuperacion, el modelo ajustado rinde por debajo del base con busqueda (54 %). No se dispone de datos de benchmarks frente a otros ajustes de dominio similares.

## Limitaciones y advertencias

- Aproximadamente un tercio de las preguntas dificiles reciben una respuesta incorrecta, expresada con seguridad y con enlace a una fuente, lo que aumenta el riesgo de confusion en el usuario.
- El conocimiento esta congelado a la documentacion de docs.remote.it tal como se recopilo en noviembre de 2026; no refleja cambios posteriores.
- Declina preguntas fuera del alcance documental (precios, problemas de cuenta, estado en vivo) en torno al 90 % de las ocasiones, pero no siempre, por lo que puede inventar respuestas sobre esos temas.
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La cuantizacion se valido solo para el formato q4f16_1 de MLC; otros formatos de 4 bits no fueron probados.
- Es una prueba de concepto, no un sustituto de la documentacion oficial; no debe desplegarse como unica fuente de verdad en atencion al cliente sin supervision humana.
- No dispone de soporte documentado de tool calling ni de razonamiento multi-paso.
- El modelo fue entrenado con el modo de razonamiento desactivado; no se ha evaluado su comportamiento con las etiquetas think activas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelgunter/remoteit-docs-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante cuantizada para navegador: https://huggingface.co/thelgunter/remoteit-docs-qwen3-1.7b-q4f16_1-MLC
- Documentacion de remote.it: https://docs.remote.it
- WebLLM (MLC): no disponible en la informacion proporcionada
- Paper o blog del ajuste: no disponible en la informacion proporcionada
