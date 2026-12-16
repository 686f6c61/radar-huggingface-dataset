# omar81939/inkling-mathhandwriting

## Resumen

Inkling Math Handwriting es un ajuste fino (fine-tuning) del modelo multimodal Inkling-2-Mini de Thinking Machines, desarrollado por el usuario omar81939, especializado en representar y generar escritura matemática a mano como secuencias de trazos de bolígrafo codificadas en texto. El modelo recibe LaTeX para dibujar una fórmula, una fórmula parcialmente escrita para continuarla o una secuencia de trazos para transcribirla, y devuelve coordenadas en una rejilla de 1.000 × 1.000 (bloques de seis dígitos, tres para x y tres para y, una línea por trazo).

El checkpoint publicado son los pesos fusionados (adaptadores LoRA ya aplicados) del paso 121 de la segunda ronda de preferencias SMPO, distribuidos en 13 shards safetensors con un tamaño de repositorio de 52,8 GB. Incluye tokenizador, plantilla de chat y configuración de procesador. Es relevante porque aborda una tarea poco cubierta en modelos abiertos —la síntesis y el reconocimiento de notación matemática manuscrita— y porque publica un banco de evaluación reproducible con predicciones sobre el conjunto de test humano de MathWriting.

El entrenamiento parte de Inkling-2-Mini con adaptadores LoRA de rango 8 sobre atención y redes de expertos, mediante la herramienta White Circle Halo, y combina supervisión con dos rondas de optimización de preferencias (SMPO) usando jueces de visión y TexTeller para verificar el contenido de los dibujos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base inkling2_loop de Thinking Machines; el ajuste usa LoRA de rango 8 sobre atención y redes de expertos) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, 52,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Inkling-2-Mini (etiquetado como `inkling2_loop`, multimodal de imagen-texto a texto) y se ajusta mediante LoRA de rango 8 aplicado a las capas de atención y a las redes de expertos, lo que sugiere una arquitectura con mezcla de expertos en el modelo original. Cada etapa de entrenamiento parte del checkpoint fusionado de la etapa anterior, según la model card.

El proceso consta de tres fases: un ajuste supervisado con 11.000 pasos de optimizador sobre 86.945 conversaciones de escritura, 45.000 de lectura, 20.647 generales y 9.974 de uso de herramientas; una primera ronda de SMPO con 1.165 pares de preferencia y 142 pasos; y una segunda ronda de SMPO con 995 pares y 121 pasos. Los datos de preferencia se generaron con cuatro intentos por prompt, evaluados por jueces de visión que comparaban los dibujos y por TexTeller que verificaba su contenido. La representación de la tinta es textual: cada trazo es una línea y cada bloque de seis dígitos codifica un punto en una rejilla de 1.000 × 1.000.

## Capacidades

- Generación de escritura matemática a mano a partir de una expresión LaTeX, devolviendo coordenadas de trazos que un renderizador convierte en curvas.
- Continuación de una fórmula parcialmente escrita: recibe la tinta existente y produce los trazos siguientes.
- Transcripción (OCR) de trazos manuscritos a LaTeX.
- Razonamiento multimodal de imagen-texto a texto (pipeline `image-text-to-text`).
- Conversación multi-turno con plantilla de chat incluida.
- Uso de herramientas (tool use), presente en los datos de entrenamiento (9.974 conversaciones de este tipo).
- Modo de lectura con doble verificación para comparar lecturas alternativas, según el cuaderno de demostración.
- Capacidades generales heredadas del modelo base, aunque degradadas tras el ajuste de preferencias (ver limitaciones).

## Casos de uso

- Digitalización de apuntes matemáticos: el modelo transcribe trazos manuscritos a LaTeX, lo que permite convertir cuadernos escaneados o tabletas de tinta en documentos editables y buscables.
- Generación de ejercicios y figuras matemáticas: dado un LaTeX, produce los trazos para renderizar la fórmula como escritura a mano, útil en generadores de fichas escolares o simuladores de pizarra.
- Cuaderno interactivo de demostraciones: la demo oficial permite escribir una línea, pedir que el modelo continúe la fórmula en azul y revisar lecturas alternativas, aplicable a herramientas de enseñanza asistida.
- Asistente de corrección de ejercicios: combinando lectura y continuación, el modelo puede transcribir el desarrollo de un alumno y proponer el siguiente paso, siempre con verificación humana.
- Integración en pipelines de OCR matemático: como componente de un sistema que detecte regiones con tinta y las pase al modelo para obtener LaTeX, con TexTeller o un lector adicional como control cruzado.
- Investigación en generación de tinta sintética: los trazos codificados como texto permiten generar datasets aumentados de escritura matemática para entrenar otros modelos de reconocimiento.
- Prototipado de interfaces de tinta: la API Python del paquete `handwriting` permite dibujar expresiones completas y guardarlas como imagen, útil para pruebas de UX en aplicaciones de pizarra.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 500 fórmulas independientes del split de test humano de MathWriting (las tareas de dibujo usan tres semillas; se cuenta coincidencia exacta cuando el modelo añade tinta y TexTeller lee la fórmula completa correctamente tras normalización de notación):

| Tarea | SFT | Este checkpoint |
|---|---:|---:|
| Escribir desde LaTeX | 994/1.500 (66,3 %) | 1.046/1.500 (69,7 %) |
| Continuar una fórmula conocida | 1.024/1.500 (68,3 %) | 1.033/1.500 (68,9 %) |
| Leer trazos como LaTeX | 197/500 (39,4 %) | 187/500 (37,4 %) |

La continuación se evalúa proporcionando la fórmula objetivo completa y la primera mitad de los trazos humanos; la lectura usa una predicción greedy por fórmula. Como referencia, un segundo lector acertó 599 de las mismas 1.500 continuaciones. En un conjunto separado de preguntas generales, la precisión cayó de 1.473/1.800 en el modelo original a 1.434/1.800 en este checkpoint.

## Requisitos de hardware

- El cuaderno oficial se ejecutó en una H100 de 80 GB; el tamaño del repo (52,8 GB en safetensors) indica que la inferencia en precisión nativa requiere una GPU de gama alta con al menos esa memoria.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que no hay datos oficiales para GPU de consumo como RTX 4090 o inferiores.
- El lanzador para portátil (`handwriting/laptop.py`) delega en una H100 de pago en Modal, lo que confirma que el autor no asume ejecución local en hardware de consumo.
- Opciones de despliegue documentadas: Transformers 5.24.1 en un entorno CUDA propio del proyecto, con el paquete `handwriting` y el comando `python -m handwriting.demo`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling Math Handwriting | Fine-tuning multimodal de Inkling-2-Mini | No disponible | 69,7 % escritura, 68,9 % continuación, 37,4 % lectura | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Inkling-2-Mini (base) | Modelo multimodal original | No disponible | 1.473/1.800 en preguntas generales; sin ajuste específico de escritura | Apache 2.0 | Hugging Face (Thinking Machines) |
| TexTeller | OCR de fórmulas matemáticas | No disponible | Usado como verificador en la evaluación de este modelo | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con otras alternativas de síntesis de escritura matemática.

## Limitaciones y advertencias

- El modelo puede confundir un símbolo, escribir una respuesta incorrecta de forma convincente u omitir parte de una fórmula; conviene revisar signos, raíces y exponentes pequeños.
- El OCR es imperfecto: la precisión de lectura bajó tras el entrenamiento de preferencias (de 39,4 % a 37,4 %).
- El ajuste degradó capacidades generales: la precisión en preguntas generales cayó de 1.473/1.800 a 1.434/1.800 respecto al modelo original.
- Solo soporta inglés como idioma declarado.
- Riesgo de alucinación en la continuación de fórmulas: puede producir pasos plausibles pero incorrectos.
- Aunque el modelo base y este checkpoint se publican bajo Apache 2.0, los datos de tinta originales de MathWriting y sus adaptaciones están bajo CC BY-NC-SA 4.0, y las expresiones derivadas de Wikipedia bajo CC BY-SA 4.0; cada fuente conserva sus propios términos, lo que puede afectar a usos comerciales de los datos derivados.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte contrastado.
- Requiere hardware de gama alta (H100 de 80 GB en las pruebas del autor) y no ofrece pesos cuantizados para despliegue en GPU de consumo.
- El lanzador para portátil envía las entradas a Modal bajo la cuenta del usuario, con implicaciones de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omar81939/inkling-mathhandwriting
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ejemplos interactivos (blog): https://pythonomar22.github.io/blog/post-training-inkling-2-mini-to-write-math-by-hand.html
- Código y cuaderno: https://github.com/pythonomar22/inkling-mathhandwriting
- Banco de evaluación y predicciones: https://huggingface.co/datasets/omar81939/inkling-mathhandwriting-benchmark
- Guía de entrenamiento: https://github.com/pythonomar22/inkling-mathhandwriting/blob/main/docs/training.md
- Guía de evaluación: https://github.com/pythonomar22/inkling-mathhandwriting/blob/main/docs/evaluation.md
- Paquete `handwriting`: https://github.com/pythonomar22/inkling-mathhandwriting/tree/main/handwriting
- Notas de fuentes y dependencias: https://github.com/pythonomar22/inkling-mathhandwriting/blob/main/NOTICE.md
- White Circle Halo: https://github.com/whitecircle/halo/tree/d18283633f241412d888c2d9a3c3858698be38bd
- MathWriting (Google Research): https://github.com/google-research/google-research/tree/master/mathwriting
