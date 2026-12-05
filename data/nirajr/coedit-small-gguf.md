# nirajr/coedit-small-gguf

## Resumen

Coedit-small-gguf es un paquete de dos ficheros GGUF Q8_0 publicados por el usuario nirajr a partir del modelo jbochi/coedit-small, un flan-t5-small afinado sobre el corpus CoEdIT de Grammarly. El modelo resuelve una tarea muy concreta: la limpieza gramatical y de puntuación de texto dictado en inglés, es decir, transcripciones de voz a texto que llegan sin comas, sin puntos, con frases encadenadas, muletillas y pequeños errores gramaticales. Con 76,9 millones de parámetros y solo 83 MB por fichero, es un modelo pensado para ejecutarse en local con llama.cpp, incluso en hardware modesto.

La relevancia actual del paquete está en el segundo fichero, coedit-small-dictation-v1-q8_0.gguf, que es un ajuste fino del modelo base sobre 2.615 pares sintéticos de dictado. Según la model card, este ajuste duplica la puntuación F1 sobre TED talks (de 19,7 a 41,9) y reduce los empeoramientos en 123 transcripciones reales de dictado (de 8 a 3). El otro fichero, coedit-small-q8_0.gguf, conserva los pesos originales del modelo base y se mantiene por compatibilidad.

Se trata, por tanto, de una herramienta de postprocesado de ASR, no de un modelo conversacional ni de propósito general. Su contexto es de 512 tokens, solo soporta inglés y su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), base flan-t5-small |
| Parametros totales | 76.961.152 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Q8_0 (unica disponible en el repo) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es jbochi/coedit-small, un flan-t5-small afinado sobre el dataset CoEdIT de Grammarly, orientado a edición de texto guiada por instrucciones. La variante dictation-v1 parte de ese checkpoint y se entrena sobre 2.615 pares sintéticos de entrenamiento y 301 de validación, generados y filtrados por modelos de lenguaje; no se empleó ninguna transcripción real. El 60 % de las entradas contienen errores que deben corregirse y el 40 % son entradas limpias o truncadas que deben devolverse sin cambios, lo que enseña al modelo a no sobreeditar.

Los hiperparámetros fueron learning rate 1e-4, 10 épocas y aproximadamente 8 minutos de entrenamiento en la GPU de un Mac mini M4. Se conservó la época 7 por ser la mejor en validación. El prompt de inferencia es fijo (`Fix the grammar: ` seguido del texto) y se recomienda decodificación greedy (temperatura 0). No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares sintéticos. La innovación principal no es arquitectónica sino de datos: un conjunto de pares específicamente diseñado para el dominio del dictado, con instrucción explícita de preservar el vocabulario del hablante.

## Capacidades

- Corrección gramatical de texto en inglés, con cambios mínimos sobre el original.
- Restauración de puntuación: comas, puntos y signos de interrogación en transcripciones sin marcar.
- Segmentación de frases encadenadas (run-on sentences) en oraciones separadas.
- Eliminación de muletillas y titubeos propios del habla espontánea.
- Capitalización de nombres propios y de inicio de frase.
- Manejo de entradas limpias o truncadas: el modelo está entrenado para devolverlas sin modificar.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión ni audio.
- Multilingüe: no; únicamente inglés.
- No es un modelo conversacional: no mantiene diálogo multi-turno.

## Casos de uso

- Postprocesado de dictado en herramientas de productividad: tras la transcripción ASR, el modelo añade puntuación y corrige la gramática antes de insertar el texto en un editor, correo o documento. Su tamaño de 83 MB permite empaquetarlo dentro de la propia aplicación de escritorio.
- Limpieza de subtítulos y transcripciones de reuniones: convierte el flujo continuo de una transcripción en frases legibles con puntuación, preservando el vocabulario del hablante, lo que es útil para actas y resúmenes posteriores.
- Asistentes de voz en local y con requisitos de privacidad: al ejecutarse con llama.cpp en CPU o GPU integrada, el audio no necesita salir del dispositivo; adecuado para entornos sanitarios, legales o industriales.
- Preprocesado para pipelines de NLP: normalizar la puntuación de transcripciones antes de pasarlas a un modelo mayor de resumen o extracción de información mejora la calidad de entrada sin coste apreciable (unos 83 ms por transcripción en un M4).
- Corrección ligera de textos de estudiantes de inglés: con el fichero base (no el de dictado), para arreglos de gramática y puntuación en frases de aprendices; la model card reporta un GLEU de 47,6 en JFLEG para el base frente a 45,4 del dictation.
- Integración en editores de texto y extensiones de IDE: como paso opcional de "limpiar gramática" sobre texto pegado, con latencia de decenas de milisegundos y sin dependencia de red.
- Prototipado e investigación en corrección gramatical: al ser un T5 pequeño con licencia Apache 2.0, sirve como línea base reproducible para experimentos de GEC y de puntuación.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el fichero base (coedit-small-q8_0.gguf) con el ajustado para dictado (coedit-small-dictation-v1-q8_0.gguf). La puntuación es F1 de puntuación sobre IWSLT 2011 (TED talks, ~12.600 palabras, puntuación eliminada).

| Prueba | Tamano de fragmento | Base | Dictation v1 |
|---|---|---|---|
| Transcripcion humana | ~48 palabras | 19,7 | 41,9 |
| Transcripcion humana | ~127 palabras | 7,8 | 43,4 |
| Salida de ASR | ~48 palabras | 17,6 | 38,6 |
| Salida de ASR | ~126 palabras | 7,5 | 40,0 |

Transcripciones privadas de dictado (123 muestras de un hablante, no usadas en entrenamiento):

| Medida | Base | Dictation v1 |
|---|---|---|
| Transcripciones empeoradas | 8 de 123 (6,5 %) | 3 de 123 (2,4 %) |
| Ediciones correctas sobre el total de ediciones | 54,7 % | 68,0 % |
| Correcciones necesarias realizadas | 19,8 % | 50,4 % |
| GLEU | 67,0 | 79,5 |
| Tiempo medio por transcripcion | 81 ms | 83 ms |

JFLEG (747 frases de aprendices de inglés, GLEU):

| Medida | Base | Dictation v1 |
|---|---|---|
| JFLEG test GLEU | 47,6 | 45,4 |

El texto sin limpiar obtiene un GLEU de 63,9 en el conjunto privado, de modo que ambas variantes mejoran la entrada original. Los tiempos se midieron en un Mac mini M4 con 24 GB de memoria.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el fichero Q8_0 ocupa 83 MB y el modelo completo en memoria ronda los 100-150 MB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4090 o GPUs integradas; también funciona íntegramente en CPU.
- Despliegue recomendado con llama.cpp mediante el binario `llama-completion`; la model card advierte de que `llama-cli` no ejecuta este modelo. También puede usarse a través de la API compatible con endpoints que ofrece el repo.
- No se documenta soporte específico para vLLM o TGI; al ser un T5 encoder-decoder, la compatibilidad con esos servidores no está garantizada.
- Latencia: aproximadamente 81-83 ms por transcripción en un Mac mini M4 con 24 GB, según la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coedit-small-dictation-v1 (este) | 77 M | 512 | Puntuacion y gramatica de dictado | Apache 2.0 | GGUF en HF |
| jbochi/coedit-small (base) | 77 M | 512 | Edicion de texto CoEdIT | Apache 2.0 | safetensors en HF |
| flan-t5-small | 77 M | 512 | Generacion e instrucciones generales | Apache 2.0 | safetensors en HF |
| Modelos GEC grandes (p. ej. T5-large afinados) | 700 M+ | 512-1024 | Correccion gramatical | variable | variable |

La comparativa se limita al ecosistema T5 pequeño porque no se dispone en la informacion proporcionada de resultados de modelos alternativos de correccion gramatical medidos sobre los mismos conjuntos. Los modelos GEC de mayor tamano suelen obtener mejor GLEU en JFLEG, pero con un coste de inferencia y de despliegue muy superior.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas, y el prompt y los datos de entrenamiento están en inglés.
- Contexto de 512 tokens: textos más largos deben trocearse, lo que puede romper la coherencia de puntuación entre fragmentos.
- El ajuste para dictado empeora ligeramente en escritura de aprendices (JFLEG 45,4 frente a 47,6 del base): no debe usarse el fichero de dictado para corregir redacciones de estudiantes.
- Entrenado únicamente con pares sintéticos: puede fallar ante dominios, acentos o jergas no representados; la model card reporta un 2,4 % de transcripciones empeoradas en el conjunto privado.
- Riesgo de sobreedición o de dejar errores sin corregir: la tasa de correcciones necesarias realizadas es del 50,4 %, de modo que aproximadamente la mitad de los errores detectables permanecen.
- Riesgo de alucinación limitado por la tarea, pero posible: puede alterar palabras del hablante, especialmente nombres propios o términos técnicos, aunque el entrenamiento busca preservar el vocabulario.
- No es un modelo conversacional ni de razonamiento: no debe emplearse para generación libre, código, matemáticas o diálogo.
- Requiere decodificación greedy y el prompt exacto `Fix the grammar: `; otros formatos de prompt pueden degradar la salida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset CoEdIT tienen sus propias condiciones que conviene revisar.
- El repo tiene muy poca tracción (161 descargas, 0 likes) y no hay garantía de mantenimiento futuro.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nirajr/coedit-small-gguf
- Fichero para dictado: https://huggingface.co/nirajr/coedit-small-gguf/blob/main/coedit-small-dictation-v1-q8_0.gguf
- Fichero base sin cambios: https://huggingface.co/nirajr/coedit-small-gguf/blob/main/coedit-small-q8_0.gguf
- Modelo base: https://huggingface.co/jbochi/coedit-small
- Dataset CoEdIT: https://huggingface.co/datasets/grammarly/coedit
- llama.cpp: https://github.com/ggerganov/llama.cpp
