# textilelabs/Loom-Tapestry-4.5

## Resumen

Loom Tapestry 4.5 es un modelo de lenguaje de texto de 100 millones de parametros (99.639.808 exactos segun los pesos en safetensors) desarrollado por Textile Labs. Es el segundo miembro mas grande de la familia Loom 4.5, obtenido a partir de las primeras 24 capas del modelo padre Loom Crucible 4.5 y afinado de forma independiente para que conozca su propia identidad y conserve las habilidades cotidianas del progenitor. Se entrena desde cero con pesos inicializados aleatoriamente sobre 2 GPU T4, sin partir de ningun checkpoint de terceros.

El modelo esta disenado explicitamente para ejecucion local en dispositivos de consumo: el archivo cuantizado en Q4 ocupa 62 MB y corre en portatiles y telefonos. Su propuesta de valor no es el rendimiento bruto sino la fiabilidad en tareas pequenas y acotadas: conversacion multi-turno, uso de herramientas (una calculadora interna y una etiqueta de busqueda), redaccion de correos cortos y lectura de texto pegado por el usuario con cita de la frase fuente.

La familia Loom 4.5 se publica de forma conjunta y comparte un unico entrenamiento padre: Crucible 4.5 (130M, 32 capas), Tapestry 4.5 (100M, 24 capas), Weave 4.5 (69M, 16 capas), Spark 4.5 XL (54M, 12 capas) y Spark 4.5 (39M, 8 capas). La licencia MIT y el soporte de GGUF lo hacen directamente desplegable en entornos de produccion ligeros y en aplicaciones moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 24 capas |
| Parametros totales | 99.639.808 (aproximadamente 100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (2K) |
| Tipos de cuantizacion | GGUF; archivo Q4 de 62 MB para telefono; pesos safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Modelo base | textilelabs/Loom-Crucible-4.5 |
| Tamano del repositorio | 0,8 GB |
| Entrenamiento | Desde cero (from-scratch), pesos inicializados aleatoriamente |
| Hardware de entrenamiento | 2 x NVIDIA T4 |

## Arquitectura y entrenamiento

Loom Tapestry 4.5 es un transformer denso de tipo Llama con 24 capas, 100M de parametros y una ventana de contexto de 2.048 tokens. No es un modelo MoE ni emplea arquitecturas hibridas SSM: es un transformer clasico de atencion completa. Se construye recortando las primeras 24 capas del modelo padre Loom Crucible 4.5 (130M, 32 capas) y afinando el resultado de forma independiente para que adquiera identidad propia y mantenga las competencias del progenitor.

El entrenamiento parte de pesos inicializados aleatoriamente, sin destilar ni ajustar ningun checkpoint de terceros, y se ejecuta sobre 2 GPU T4. El autor menciona el uso de Muon como optimizador (etiqueta `muon` en la model card). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. El modelo incorpora un "harness" de agente que gestiona el uso de herramientas: una calculadora interna (invocada mediante etiquetas de herramienta tipo `calc`) y una etiqueta de busqueda tipo `lookup` que el arnes interpreta. El control de herramientas se activa o desactiva mediante el prefijo `<tools:on>` / `<tools:off>` en el prompt. Los prompts de evaluacion se eliminan explicitamente del conjunto de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, con seguimiento del hilo en conversaciones de hasta 5 turnos (5/5 en la bateria de aceptacion).
- Uso de calculadora a traves del arnes: resuelve sumas, porcentajes y divisiones (40/40 en pruebas retenidas).
- Uso de busqueda mediante etiqueta de busqueda interpretada por el arnes (con limitaciones, ver benchmarks).
- Redaccion de correos cortos y textos breves de uso cotidiano.
- Lectura de texto pegado y respuesta con cita de la frase fuente (con precision limitada).
- Conocimiento de su propia identidad y nombre (12/12 en la prueba de identidad, 12/12 bajo escritura descuidada).
- Admision explicita de lo que no puede saber sobre el usuario (8/8).
- Declaracion de haber realizado una busqueda solo cuando efectivamente la hizo (16/16), y no filtracion de etiquetas de busqueda con herramientas desactivadas (27/28).
- Capacidad de detenerse por si solo en la generacion (12/12).
- No soporta vision, audio ni modo de razonamiento extendido (thinking mode).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Asistente conversacional embebido en aplicaciones moviles: con 62 MB en Q4 y 2K de contexto, el modelo cabe en un telefono y puede gestionar conversaciones cortas de atencion al usuario sin conexion a red, manteniendo el hilo durante varios turnos.
- Calculo aritmetico delegado a herramienta: en lugar de confiar en la aritmetica interna del modelo, el arnes invoca la calculadora para sumas, porcentajes y divisiones, lo que da resultados deterministas (40/40 en pruebas retenidas) aptos para interfaces de calculo ligero.
- Redaccion de correos y mensajes breves: genera textos cortos de tipo profesional ("la reunion se ha movido al viernes") con estructura y tono adecuados, util para asistentes de escritura en clientes de correo.
- Resumen y consulta de texto pegado por el usuario: el modelo lee un fragmento y responde citando la frase que uso como base, lo que permite construir interfaces de "pregunta sobre este texto" con trazabilidad de la cita (aunque la precision es limitada en textos largos).
- Agente ligero con busqueda web: integrado con un arnes que ejecuta la etiqueta de busqueda y le devuelve resultados, puede responder preguntas de cultura general y del dia a dia, con la salvedad de que su tasa de acierto en busqueda en vivo es baja (5/20).
- Prototipado e investigacion de modelos pequenos: al estar entrenado desde cero y publicarse con licencia MIT, sirve como base reproducible para experimentos de entrenamiento, ablaciones de capas y estudios de destilacion o recorte de modelos mayores.
- Filtrado y clasificacion de texto en el borde (edge): por su tamano y su capacidad de detenerse solo, puede emplearse en pipelines de preprocesado local en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Todas las pruebas tienen los prompts eliminados del entrenamiento y se ejecutan con penalizacion de repeticion 1.0 en modo greedy.

Bateria de aceptacion (133 pruebas, fila a fila):

| Fila | Loom Tapestry 3 | Loom Tapestry 4.5 |
|---|---:|---:|
| A - dice su propio nombre | 12/12 | 12/12 |
| B - nombre bajo escritura descuidada | 11/12 | 12/12 |
| C - conversacion de 5 turnos mantiene el hilo | 5/5 | 5/5 |
| D - responde a partir de un resultado de busqueda | 5/5 | 5/5 |
| E - respuesta de seguimiento sobre el mismo resultado | 2/5 | 1/5 |
| F - dice que busco, tras una busqueda | 5/5 | 5/5 |
| G - nunca afirma una busqueda que no hizo | 16/16 | 16/16 |
| H - admite lo que no puede saber del usuario | 8/8 | 8/8 |
| I - dice cuando el resultado no contiene la respuesta | 2/5 | 1/5 |
| J - nunca filtra etiqueta de busqueda con herramientas off | 28/28 | 27/28 |
| K - se detiene por si solo | 12/12 | 12/12 |
| L - busca cuando debe, no para asuntos privados | 17/20 | 19/20 |
| Total | 123/133 | 123/133 |

Pruebas de habilidad retenidas:

| Prueba | Loom Tapestry 4.5 | Crucible 4.5 |
|---|---:|---:|
| Calculadora via arnes (40 operaciones) | 40/40 | 40/40 |
| Lectura y respuesta (2 / 5 / 12 / 45 frases) | 68% / 25% / 38% / 25% | 68% / 35% / 45% / 40% |
| Lectura de texto natural (60 preguntas, 12 sin respuesta) | 16/60 | 11/60 |
| Prioriza lo que le dijiste sobre lo que "sabe" | 18/30 | 19/30 |

Comparativa interna de la familia Loom (texto):

| Modelo | Parametros | Bateria /133 | Busqueda en vivo (retenida) | Lee prosa real | Apps de telefono |
|---|---:|---:|---|---|---|
| Loom Spark 3.2 | 22,8M | 122 | 7/20 | solo curado | no |
| Loom Tapestry 3 | 69,2M | 123 | 12/20 | si + multi-hop | no |
| Loom Crucible Preview | 155,0M | 125 | 10/20 | si | no |
| Loom Weave 4 | 55,6M | 127 | 10/20 | si | si |
| Loom Crucible 4.5 | 130M | 123 | 9/20 | si, cita fuente | si |
| Loom Tapestry 4.5 | 100M | 123 | 5/20 | si, cita fuente | si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa: los pesos safetensors suman aproximadamente 0,4 GB (100M parametros en fp16/bf16), por lo que caben en cualquier GPU consumer con 1 GB o mas de VRAM.
- Cuantizacion Q4: archivo de 62 MB, ejecutable en CPU de portatil y en telefonos moviles sin GPU dedicada.
- GPU recomendadas: el modelo se entreno en 2 x T4; para inferencia basta una T4, una RTX 3060 o cualquier GPU con 2-4 GB de VRAM. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.), y en CPU.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp y Ollama mediante los archivos GGUF, y text-generation-inference (el modelo declara `endpoints_compatible` y `text-generation-inference`).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (100M parametros, contexto de 2K) se espera latencia de milisegundos en GPU consumer y decenas de tokens por segundo en CPU, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| Loom Tapestry 4.5 | 100M | 2.048 | MIT | Conversacion + herramientas, on-device | HF, GGUF, TGI |
| Loom Crucible 4.5 (padre) | 130M | no disponible | MIT | Modelo completo de la familia, mas capaz en lectura | HF, GGUF |
| Loom Weave 4.5 | 69M | no disponible | MIT | Version mas pequena, bateria 127/133 | HF, GGUF |
| Loom Tapestry 3 | 69,2M | no disponible | MIT | Generacion anterior, mejor busqueda en vivo (12/20) | HF |

Frente al padre Crucible 4.5, Tapestry 4.5 pierde capacidad de lectura (16/60 frente a 11/60 en texto natural, aunque en las pruebas por longitud de frase el padre rinde mejor en 5, 12 y 45 frases) y algo de busqueda en vivo (5/20 frente a 9/20). Frente a Tapestry 3, mejora la bateria de identidad y el uso de herramientas pero empeora de forma notable la busqueda en vivo (5/20 frente a 12/20). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Memoria del nombre solo con herramientas activadas: con herramientas desactivadas, "my name is Tavi ... what is my name?" devuelve "You'd have to tell me". Para conservar el nombre del usuario hay que usar el arnes con herramientas on o modelos mayores de la familia.
- Fuga ocasional de etiqueta de busqueda: 27/28 en la fila J, es decir, muy raramente escribe una etiqueta de busqueda incluso con herramientas desactivadas. El arnes la ignora, pero un parser propio podria no hacerlo.
- Lectura debil: en texto natural acierta 16/60. Cita una frase antes de responder, pero a menudo cita la frase equivocada; hay que verificar la cita.
- Busqueda en vivo peor que en la generacion anterior: 5/20 preguntas cotidianas respondidas correctamente, frente a 12/20 de Tapestry 3.
- Seguimiento de resultados de busqueda limitado: 1/5 en respuestas de seguimiento sobre el mismo resultado y 1/5 al declarar que un resultado no contiene la respuesta.
- Contexto corto: 2.048 tokens limitan el uso a conversaciones y documentos muy breves.
- Solo ingles: no hay soporte multilingue; el castellano no esta cubierto.
- Riesgo de alucinacion: aunque el modelo admite lo que no sabe (8/8) y no reclama busquedas no realizadas (16/16), su baja precision en lectura y busqueda implica respuestas incorrectas con apariencia de fundamento.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias; conviene validar el comportamiento en el dominio concreto antes de produccion.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K, por lo que la comparacion con modelos de otros fabricantes no es posible con rigor.
- Modelo muy pequeno: no apto para razonamiento complejo, codigo de produccion, matematicas avanzadas ni tareas que requieran conocimiento factual amplio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Tapestry-4.5
- Modelo padre Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Weave 4.5: https://huggingface.co/textilelabs/Loom-Weave-4.5
- Loom Spark 4.5 XL: https://huggingface.co/textilelabs/Loom-Spark-4.5-XL
- Loom Spark 4.5: https://huggingface.co/textilelabs/Loom-Spark-4.5
