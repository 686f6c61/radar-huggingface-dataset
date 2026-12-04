# textilelabs/Loom-Crucible-4.5

## Resumen

Loom Crucible 4.5 es un modelo de lenguaje de tipo transformer decoder-only de 130 millones de parametros, desarrollado desde cero por Textile Labs (textilelabs) y publicado bajo licencia MIT. Es el primer miembro de la familia Loom 4.5 y el primer modelo de la saga disenado para ejecutar tareas cotidianas concretas mas alla de la conversacion basica: calculo aritmetico delegado a una calculadora externa, memoria de conversacion, redaccion de correos breves, respuesta extractiva sobre texto aportado por el usuario y seleccion de herramientas de una lista definida por la aplicacion. Su tamano reducido (81 MB en cuantizacion Q8) permite inferencia completamente offline en portatiles y telefonos.

El modelo se entrena con inicializacion aleatoria de pesos, sin partir de ningun checkpoint de terceros, sobre 2 GPU T4. La arquitectura consta de 32 capas con dimension oculta de 512 y una ventana de contexto de 2048 tokens. Emplea el optimizador Muon durante el entrenamiento y expone salidas intermedias en las capas 8, 12, 16 y 24, lo que permite derivar seis modelos mas pequenos de la misma ejecucion (early exits).

Su relevancia actual reside en la combinacion de tres factores: un modelo pequeno entrenado integramente desde cero, un diseno orientado a la honestidad (no inventa datos personales, no simula busquedas que no ha realizado) y un harness de agente que orquesta llamadas a herramientas externas (calculadora, busqueda en Wikipedia). Con 674 descargas y 0 likes en el momento de la consulta, es un proyecto de nicho con enfasis en la verificabilidad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama), 32 capas, dimension 512 |
| Parametros totales | 130.056.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF (Q8, Q4); safetensors en precision completa |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 32 capas y dimension oculta de 512, lo que da lugar a los 130 millones de parametros. La arquitectura sigue el patron de Llama, con la particularidad de que incorpora salidas en las capas 8, 12, 16 y 24 (early exits), lo que permite extraer seis modelos mas pequenos de la misma ejecucion de entrenamiento. El entrenamiento se realizo desde cero, con pesos inicializados aleatoriamente, sobre 2 GPU Nvidia T4. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion del dataset.

Como innovaciones tecnicas destacables, el autor menciona el uso del optimizador Muon durante el entrenamiento. El modelo incorpora un formato de prompt con etiquetas propias (`<user>`, `<loom>`, `<|eot|>`) y modos de control como `<tools:on>` y `<tools:off>`. Ademas, el modelo puede emitir etiquetas think para razonamiento interno, etiquetas `<tool>calc ...</tool>` para delegar calculos a una calculadora externa y etiquetas `<lookup>...</lookup>` para busquedas en Wikipedia. No se detalla si hubo fases de RLHF o DPO; la model card unicamente describe el entrenamiento supervisado y las pruebas de aceptacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con memoria de lo dicho anteriormente en la conversacion (2/2 en pruebas de recordar nombres).
- Calculo aritmetico delegado a una calculadora externa mediante la etiqueta `<tool>calc ...</tool>`: 40/40 en sumas retenidas.
- Redaccion de correos y mensajes breves a partir de una instruccion (2/2 en pruebas).
- Respuesta extractiva sobre texto aportado por el usuario, citando la frase exacta utilizada (11/60 en preguntas retenidas sobre texto natural).
- Seleccion de herramientas de una lista definida por la aplicacion mediante `pick_tool()`: 25/45 aciertos a traves del harness.
- Busqueda en Wikipedia con escritura autonoma de la consulta: 9/20 respuestas correctas en busqueda en vivo.
- Modo de razonamiento interno mediante etiquetas think.
- Honestidad calibrada: admite lo que no puede saber sobre el usuario (8/8), no simula busquedas que no ha realizado (16/16) y no filtra etiquetas de busqueda con herramientas desactivadas (28/28).
- No soporta vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente personal offline para redactar correos y mensajes breves: el modelo genera textos de pocas lineas a partir de una instruccion, con la ventaja de que todo el procesamiento ocurre en el dispositivo sin enviar datos a ningun servidor, gracias a su tamano de 81 MB en Q8.
- Calculo fiable en aplicaciones financieras o de facturacion: el modelo delega la aritmetica a una calculadora externa mediante la etiqueta `<tool>calc</tool>`, lo que elimina los errores de calculo tipicos de los modelos pequenos (40/40 en pruebas retenidas) y permite integrarlo en flujos donde la exactitud numerica es critica.
- Asistente de lectura y comprension de documentos: el usuario pega un parrafo, articulo o nota y el modelo responde preguntas extractivas citando la frase concreta en la que se basa, lo que facilita la verificacion manual de la respuesta por parte del usuario.
- Seleccion de acciones en interfaces de aplicacion: mediante `pick_tool()` el modelo elige, de una lista de acciones definida por el desarrollador, la que mejor se ajusta a la peticion del usuario, lo que permite construir asistentes de voz o chat para apps moviles con un modelo de 130M ejecutandose localmente.
- Busqueda asistida con trazabilidad de fuente: con el harness, el modelo formula consultas a Wikipedia, recupera el resultado y responde indicando de donde procede la informacion, lo que resulta adecuado para prototipos de asistentes de consulta con requisitos de citacion.
- Base para el desarrollo de modelos derivados: al exponer salidas en las capas 8, 12, 16 y 24, el modelo sirve como punto de partida para generar seis variantes mas pequenas con requisitos de computo menores, utiles en entornos embebidos con restricciones severas de memoria.
- Prototipado de agentes conversacionales con memoria: el modelo mantiene el hilo de conversaciones de hasta 5 turnos y recuerda datos aportados por el usuario, lo que permite construir demos de agentes de atencion basica sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos disponibles provienen de la bateria de aceptacion propia del autor y de pruebas comparativas con el modelo anterior de la familia (Loom Weave 4). No son benchmarks estandar de la industria.

| Prueba | Loom Weave 4 | Loom Crucible 4.5 |
|---|---|---|
| Bateria de aceptacion (total) | 127/133 | 123/133 |
| Conversaciones reales (12) | 5/12 | 12/12 |
| Sumas mediante calculadora | no aplica | 40/40 |
| Memoria de conversacion | 0/2 | 2/2 |
| Redaccion de correo breve | 0/2 | 2/2 |
| "¿Cuanto es 2+2?" (3 variantes) | 0/3 | 3/3 |
| Lectura de texto natural (60 preguntas) | 5/60 | 11/60 |
| Uso de informacion del usuario sobre conocimiento previo | 2/30 | 19/30 |
| Seleccion de herramienta (45 casos) | no aplica | 25/45 |
| Busqueda en vivo en Wikipedia (20 preguntas) | 10/20 | 9/20 |
| Fidelidad de busqueda (no simula busquedas) | 16/16 | 16/16 |
| Admision de desconocimiento sobre el usuario | 8/8 | 8/8 |
| No filtracion de etiquetas de busqueda | 28/28 | 28/28 |
| Parada autonoma de generacion | 12/12 | 12/12 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 260 MB en FP16 (130M parametros x 2 bytes) mas el overhead del runtime; unos 130 MB en Q8 y unos 65 MB en Q4.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una GTX 1650, RTX 3060, RTX 4090 o incluso en iGPU. Para entrenamiento se usaron 2 x Nvidia T4.
- Cabe en GPU consumer: si, en practicamente todas; tambien en CPU y en dispositivos moviles (81 MB en Q8).
- Opciones de despliegue: transformers (libreria nativa), llama.cpp, Ollama, text-generation-inference (TGI) y endpoints compatibles; el repositorio incluye un `harness.py` para orquestacion de herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Loom Crucible 4.5 | 130M | 2048 | MIT | Conversacion, herramientas, calculo, extractivo |
| Loom Weave 4 | 55,6M | no disponible | MIT (misma familia) | Conversacion basica |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Generacion de texto general |
| SmolLM2 135M | 135M | 8192 | Apache 2.0 | Generacion de texto general |

La comparacion con TinyLlama y SmolLM2 se ofrece por proximidad de tamano o categoria, pero no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa. Loom Crucible 4.5 se distingue por su enfoque en honestidad calibrada y orquestacion de herramientas con un modelo de 130M, frente al enfasis generalista de las alternativas.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no soporta castellano ni otros idiomas.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Rendimiento bajo en comprension lectora: 11/60 en preguntas retenidas sobre texto natural, lo que limita su uso como sistema de question answering sobre documentos.
- Seguimiento de preguntas de seguimiento sobre resultados de busqueda debil: 2/5, frente a 4/5 del modelo anterior.
- Dificultad para indicar cuando un resultado de busqueda no contiene la respuesta: 1/5.
- Seleccion de herramientas con precision moderada: 25/45 aciertos.
- Riesgo de alucinacion en temas no cubiertos, aunque el modelo esta disenado para admitir desconocimiento sobre datos personales del usuario.
- El modelo reconoce sus propias limitaciones en la respuesta de ejemplo ("I'm small, so I do get things wrong sometimes"), lo que refleja una calibracion de confianza conservadora.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Proyecto con escasa traccion (0 likes, 674 descargas) y sin resultados en benchmarks estandar, lo que dificulta la evaluacion independiente.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
