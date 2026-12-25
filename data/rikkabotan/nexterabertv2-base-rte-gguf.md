# RikkaBotan/NexteraBERTv2-base-rte-gguf

## Resumen

NexteraBERTv2-base-rte-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-base-rte, un modelo encoder de clasificacion de secuencias afinado para la tarea RTE (Recognizing Textual Entailment) del banco de pruebas GLUE. Lo publica RikkaBotan, investigador independiente japones, sobre una arquitectura propietaria denominada NexteraBERTv2, con 128.751.832 parametros en su version base.

El modelo resuelve un problema clasico de NLP: determinar si una hipotesis es consecuencia de una premisa (inferencia textual, entailment, neutralidad o contradiccion). La relevancia de esta publicacion reside en que ofrece el modelo en contenedor GGUF con cuantizaciones de 4 a 32 bits, pensado para ejecutarse en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp, con soporte de kernel int8 y un punto de acceso desde Python.

Los ficheros son autocontenidos: incluyen pesos, hiperparametros, tokenizador y cabecera de clasificacion. No obstante, el runtime no es llama.cpp: la arquitectura no esta soportada por `llama-server` ni `llama-embedding`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo BERT (NexteraBERTv2, arquitectura propia) |
| Parametros totales | 128.751.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF, cuantizacion ggml) |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2 en variante base, con 128,75 millones de parametros, entrenado y afinado por RikkaBotan para clasificacion de secuencias. La informacion disponible no detalla el numero de capas, dimensiones internas, cabezas de atencion ni la composicion del dataset de entrenamiento o del proceso de afinado, por lo que esos datos figuran como no disponibles.

La innovacion tecnica mas destacable de esta publicacion es el pipeline de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float32. Los tipos K exigen filas de un multiplo de 256 pesos y, en caso contrario, se recurre al tipo uniforme mas cercano (regla de llama.cpp). El runtime C++ cuantiza ademas las activaciones a 8 bits en los tipos cuantizados, midiendo precision frente al modelo fp32 con 277 ejemplos de validacion.

## Capacidades

- Clasificacion de secuencias de tipo inferencia textual (RTE): etiquetado de pares premisa-hipotesis.
- Inferencia en CPU sin dependencias de PyTorch mediante el runtime C++ NexteraBERTv2.cpp.
- Carga desde Python con el binding `nexterabertv2_cpp` o desde fichero con `nexterabert_v2_gguf.py`.
- Ejecucion de todos los tipos cuantizados con el mismo kernel int8 (la cuantizacion afecta a tamano y precision, no a velocidad).
- Procesamiento en lotes (se citan mediciones para lote de 8).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio; es un modelo estrictamente discriminativo.

## Casos de uso

- Filtrado de reclamaciones o preguntas frecuentes en atencion al cliente: clasificar si una consulta es equivalente a una respuesta de la base de conocimiento mediante pares premisa-hipotesis.
- Deteccion de contradicciones en documentacion tecnica: comparar afirmaciones de manuales, wikis o tickets para marcar inconsistencias.
- Verificacion de hechos en pipelines editoriales: etiquetar automaticamente si una frase de un articulo se deduce de una fuente dada.
- Moderacion de comentarios: clasificar si una afirmacion esta respaldada por el texto citado o es un aporte contradictorio.
- Enrutado en sistemas RAG: decidir si la evidencia recuperada permite sostener la respuesta propuesta antes de mostrarla al usuario.
- Automatizacion de QA sobre normativa interna: comprobar si una politica o procedimiento esta implicado en una situacion descrita.
- Despliegue en entornos con CPU restringida: usar las cuantizaciones Q4_K_M (90,6 MiB) o Q5_K_M (101,0 MiB) para clasificacion a baja latencia en maquinas sin GPU.

## Benchmarks y rendimiento

Precision frente al modelo fp32 original, evaluada con 277 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones, salvo la similitud coseno, estan multiplicadas por 100:

| Tipo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 87,36 | - | - |
| F32 | 87,36 | 100,00 | 1,0000 |
| F16 | 87,36 | 100,00 | 1,0000 |
| Q8_0 | 87,36 | 99,28 | 0,9987 |
| Q6_K | 87,00 | 98,92 | 0,9824 |
| Q5_K_M | 87,36 | 99,28 | 0,9861 |
| Q4_K_M | 86,64 | 97,11 | 0,9504 |

En el runtime C++, con activaciones cuantizadas a 8 bits, Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3. No se han publicado resultados de MMLU, HumanEval ni GSM8K (no aplicables a un encoder de clasificacion), ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. Los ficheros ocupados en disco son F32 (494,6 MiB), F16 (250,1 MiB), Q8_0 (135,4 MiB), Q6_K (111,9 MiB), Q5_K_M (101,0 MiB) y Q4_K_M (90,6 MiB).
- VRAM no aplica para el runtime C++ (ejecucion en CPU); si se desea usar el modelo con PyTorch mediante la de-cuantizacion, la huella rondaria el tamano del modelo fp32 en memoria.
- CPU de referencia para las mediciones: Core Ultra 7 265K con 18 hilos.
- Latencia y throughput: Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 en modo secuencial, y entre 2,0 y 3,5 veces mas rapido con lote de 8, sobre encoders en ingles de variedades extratiny, small y base.
- Todos los tipos cuantizados corren a la misma velocidad en el runtime C++ porque comparten kernel int8.
- Opciones de despliegue: `nexterabertv2-cli` y su binding Python en el repositorio NexteraBERTv2.cpp; no funciona en vLLM, llama.cpp, llama-server, llama-embedding, Ollama ni TGI, ya que la arquitectura no esta soportada por esas herramientas.

## Comparativa con modelos similares

La informacion disponible no incluye datos de comparacion frente a otros modelos. Como referencia estructural, el propio ecosistema BERT-base tiene 110 millones de parametros y los modelos encoder tipo RoBERTa-base rondan 125 millones, mismo orden de magnitud que los 128,75 millones de NexteraBERTv2-base; sin embargo, no se han publicado en la informacion proporcionada resultados de prestaciones frente a ellos, por lo que no es posible realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo monolingue: solo soporta ingles.
- No es un modelo generativo: no responde a instrucciones ni mantiene conversaciones; emite logits de clasificacion.
- Incompatibilidad con llama.cpp y herramientas basadas en el: no se carga en `llama-server` ni `llama-embedding`; requiere el runtime C++ NexteraBERTv2.cpp.
- La cuantizacion reduce precision: Q4_K_M pierde hasta 1,3 puntos respecto a fp32 en el peor caso medido, con coseno de 0,9504.
- Riesgo de alucinacion como modelo discriminativo: no genera texto, pero su salida de clasificacion puede ser incorrecta en dominios fuera de la distribucion de entrenamiento; conviene validar con ejemplos propios.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se mantenga el aviso de copyright y la licencia.
- El modelo card no detalla sesgos conocidos, composicion del dataset ni procedencia de los datos, lo que dificulta evaluar riesgos de sesgo.
- La huella completa en el Hub es de 1,2 GB por la inclusion de todas las variantes.
- El autor indica que el modelo base y esta version cuantizada comparten terminos de licencia MIT, ya que cuantizar no modifica las condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-rte
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
