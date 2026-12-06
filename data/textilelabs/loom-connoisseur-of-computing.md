# textilelabs/Loom-Connoisseur-of-Computing

## Resumen

Loom Connoisseur of Computing es un adaptador especializado construido sobre el modelo base Loom Crucible 4.5 (130 millones de parametros, desarrollado desde cero por Textile Labs) al que se le anade un fichero de notas denominado `computing.loompack`. No se ha realizado ningun entrenamiento adicional: el modelo base permanece inalterado y la especializacion proviene exclusivamente de un corpus de 14.758 notas cortas extraidas de 436 articulos de la Wikipedia en ingles sobre informatica, con un total de 1.239.979 palabras y un peso de 2,7 MB.

El sistema funciona como un mecanismo de recuperacion aumentada: dado un enunciado, busca las notas mas relevantes y cita las frases que responden a la pregunta, indicando su fuente. Cuando la respuesta no aparece en las notas, el modelo lo declara explicitamente con la frase "That isn't in my notes on computing". Esta concepcion prioriza la trazabilidad y la honestidad sobre la fluidez generativa.

Su relevancia actual radica en que demuestra que un modelo de 130M de parametros, ejecutandose en CPU y de forma offline en un portatil de 2019 (unas 5 segundos por pregunta), puede superar a modelos mucho mayores en tareas de consulta factual cuando dispone de notas bien curadas: obtuvo 12/16 en hechos frente a 6/16 de Gemma 4 (e4b, ~4B parametros efectivos) respondiendo de memoria. La licencia es CC BY-SA 4.0 y el idioma soportado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Loom Crucible 4.5, sin cambios) + recuperacion sobre fichero de notas |
| Parametros totales | 130 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (el paquete de notas es `.loompack`, 2,7 MB; el runtime se distribuye como wheel de Python) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado para esta tarea: se trata de un adaptador (`base_model_relation: adapter`) que combina el modelo base Loom Crucible 4.5, un transformer de 130M de parametros entrenado desde cero por Textile Labs, con un indice de recuperacion sobre las notas. El flujo de inferencia localiza las notas mas relevantes para la consulta y extrae de ellas las frases que responden, presentandolas con su fuente. No hay indicios de RLHF, DPO ni ajuste fino adicional en la informacion disponible.

El corpus de notas proviene de 436 articulos de la Wikipedia en ingles sobre informatica, descargados en noviembre de 2026. El proceso de conversion reorganiza el texto en secciones, elimina guias de pronunciacion, formulas y listas de referencias, y fragmenta el contenido en 14.758 notas cortas. La innovacion principal no es arquitectonica sino de diseno del sistema: separar el conocimiento del modelo y hacerlo auditable mediante citas textuales, lo que reduce la alucinacion a costa de renunciar a la generacion libre.

## Capacidades

- Responder preguntas de consulta factual cuya respuesta aparece literalmente en una frase de sus notas.
- Citar la fuente de cada respuesta (articulo de Wikipedia de origen).
- Declarar explicitamente cuando la respuesta no esta en sus notas ("That isn't in my notes on computing").
- Exponer una API local compatible con Ollama (`/api/chat`) y con OpenAI (`/v1/chat/completions`) bajo el identificador `loom-connoisseur-of-computing` en `http://127.0.0.1:11435`.
- Ejecucion offline en CPU, sin GPU ni conexion a red.
- No soporta, segun la model card: resumen, comparacion de documentos, matematicas, redaccion libre ni opinion.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Consulta de referencia tecnica offline: un desarrollador sin conexion puede preguntar por conceptos de informatica (memoria, arquitecturas, protocolos) y obtener la frase exacta de la Wikipedia con su fuente, en unos 5 segundos por consulta en CPU.
- Asistente de estudio con trazabilidad: estudiantes que necesitan respuestas verificables sobre fundamentos de computacion pueden comprobar cada afirmacion contra el articulo citado, evitando contenido inventado.
- Servicio local para otras aplicaciones: al exponer endpoints compatibles con Ollama y OpenAI en `127.0.0.1:11435`, puede integrarse como backend de un IDE o de un chatbot interno sin salir del equipo.
- Prototipado de sistemas RAG de bajo coste: sirve como referencia para evaluar el enfoque "modelo pequeno + notas curadas" frente a modelos grandes con conocimiento parametrico.
- Educacion sobre limitaciones de la IA: el comportamiento de declarar "no esta en mis notas" es util para demostrar calibracion y honestidad en sistemas de recuperacion.
- Creacion de asistentes tematicos personalizados: con la herramienta Loom Connoisseur Maker se pueden generar "connoisseurs" sobre otros dominios (apuntes, manuales) reutilizando el mismo runtime y modelo base.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-27 sobre un examen de informatica reservado (16 hechos, 4 explicaciones y 4 preguntas cuya respuesta no esta en las notas). La puntuacion se calcula por coincidencia de palabras clave sobre el texto mostrado, nunca sobre la linea de fuente.

| Metrica | Loom Connoisseur | Gemma 4 (e4b, memoria) | Gemma 4 (e4b, con las mismas notas) |
|---|---|---|---|
| Hechos correctos | 12/16 | 6/16 | 15/16 |
| Explicaciones (60% de puntos clave) | 2/4 | no disponible | no disponible |
| Detecta "no esta en mis notas" | 2/3 | no disponible | no disponible |
| Total en seis campos (hechos) | 58/84 | 42/84 | 69/84 |
| Total en seis campos (respuestas ausentes detectadas) | 16/20 | 0/20 | 20/20 |

## Requisitos de hardware

- Inferencia en CPU: aproximadamente 5 segundos por pregunta en un portatil de 2019; no requiere GPU.
- VRAM estimada: no disponible (ejecucion en CPU; el modelo base es de 130M de parametros).
- GPU recomendadas: no aplica segun la informacion disponible; el sistema esta disenado para CPU.
- Cabe en cualquier equipo de consumo que pueda ejecutar Python y el runtime Loom.
- Despliegue: exclusivamente mediante el runtime Loom (`pip install` del wheel `loom_runtime-1.0.0`) o la aplicacion Loom Connoisseur Maker. Ollama estandar, llama.cpp y LM Studio no pueden ejecutar un connoisseur porque requieren la busqueda sobre las notas.
- Latencia y throughput: ~5 s por consulta en CPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Connoisseur of Computing | 130M | no disponible | Recuperacion + citas sobre notas | CC BY-SA 4.0 | Hugging Face + runtime Loom |
| Loom Crucible 4.5 (base) | 130M | no disponible | Generacion pura | MIT | Hugging Face |
| Gemma 4 (e4b) | ~4B efectivos | no disponible | Conocimiento parametrico | no disponible | no disponible |

El dato comparativo clave: el Connoisseur (130M + notas) obtiene 12/16 en hechos frente a 6/16 de Gemma 4 de memoria, pero Gemma 4 con las mismas notas alcanza 15/16, lo que indica que un modelo mayor lee mejor las notas aunque un modelo pequeno con buenas notas supera a uno grande adivinando.

## Limitaciones y advertencias

- Solo es competente en preguntas de consulta cuya respuesta este escrita literalmente en una frase de sus notas.
- Rinde peor con lenguaje cotidiano que con terminologia de manual; las explicaciones son frases citadas, no reformuladas.
- No resume, no compara documentos, no hace matematicas, no redacta ni opina.
- Su conocimiento se limita a 436 articulos de la Wikipedia en ingles sobre informatica, descargados en noviembre de 2026; no se actualiza.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia CC BY-SA 4.0 con atribucion a los contribuyentes de Wikipedia y clausula share-alike: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que condiciona el uso comercial.
- Requiere el runtime Loom o el Connoisseur Maker; no funciona en Ollama estandar, llama.cpp ni LM Studio.
- Riesgo de alucinacion reducido pero no nulo; la puntuacion de benchmarks se basa en coincidencia de palabras clave, no en evaluacion semantica.
- No hay datos publicados sobre sesgos especificos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Computing
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Connoisseur Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Paquete de notas computing.loompack: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Computing/resolve/main/computing.loompack?download=true
- Runtime Loom (wheel): https://huggingface.co/textilelabs/Loom-Runtime/resolve/main/loom_runtime-1.0.0-py3-none-any.whl
- Descarga de la aplicacion Maker (zip): https://huggingface.co/textilelabs/Loom-Connoisseur-Maker/resolve/main/loom-connoisseur-maker.zip?download=true
