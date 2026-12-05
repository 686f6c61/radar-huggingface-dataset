# OpenMed/GLiNER2.5-ClinicalScope-Spanish-Decide-1B-v1

## Resumen

GLiNER2.5-ClinicalScope-Spanish-Decide-1B-v1 es un modelo especializado en la deteccion de negacion y incertidumbre en texto clinico en castellano, desarrollado por OpenMed sobre el modelo base fastino/GLiNER2.5-Decide-1B. El modelo resuelve un problema muy concreto y critico en el procesamiento de lenguaje natural clinico: determinar si un termino marcado dentro de una oracion (por ejemplo, un sintoma o un diagnostico) esta bajo el alcance de una negacion ("no se observa neumonia"), bajo el alcance de una incertidumbre ("probable infeccion urinaria") o fuera de ambos alcances. Esta distincion es fundamental para tareas posteriores de extraccion de informacion clinica, ya que un sistema que ignore la negacion puede codificar como hallazgo presente algo que el facultativo ha descartado.

El modelo tiene 1.188.796.693 parametros (aproximadamente 1,19B) y se distribuye en formato safetensors con licencia Apache-2.0, lo que permite uso comercial sin restricciones. Esta construido sobre la familia GLiNER2, un enfoque de reconocimiento de entidades basado en prompts que combina un codificador de texto con una tarea de clasificacion guiada por descripciones textuales. El modelo recibe una unica oracion con una palabra marcada entre los delimitadores ⟦ y ⟧ y devuelve la clase con mayor puntuacion entre las tres posibles.

Su relevancia actual radica en que la mayoria de los modelos de NER clinico en castellano no abordan de forma explicita el alcance de la negacion y la incertidumbre como tarea independiente y evaluable. Este modelo lo hace con un rendimiento declarado de 91,83 de Macro F1 en tres clases sobre un conjunto de 2.028 palabras marcadas, y esta disenado para ejecutarse en CPU, lo que facilita su despliegue en entornos hospitalarios con recursos limitados y requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (codificador transformer con clasificacion guiada por prompts) |
| Parametros totales | 1.188.796.693 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | fastino/GLiNER2.5-Decide-1B |
| Tamano del repositorio | 4,8 GB |
| Libreria | openmed |
| Tarea | Alcance de negacion e incertidumbre de una palabra marcada (3 clases) |
| Entrada | Una oracion en espanol con una palabra marcada: `Texto: ...⟦palabra⟧...` |
| Salida | Clase y puntuacion (negation_scope, uncertainty_scope, outside_scope) |
| Decodificacion | Clase con mayor puntuacion, sin umbral |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GLiNER2, que combina un codificador de texto tipo transformer con un mecanismo de clasificacion guiado por descripciones textuales (prompts). En lugar de un cabezal de clasificacion fijo, el modelo recibe la tarea y las clases como texto descriptivo, lo que permite adaptar la clasificacion a distintas etiquetas sin reentrenar el codificador. En este caso, las tres clases se definen mediante prompts especificos: "negation scope: the marked term is under negation in the sentence", "uncertainty scope: the marked term is under uncertainty in the sentence" y "outside scope: the marked term is outside both scopes in the sentence". El modelo parte del checkpoint fastino/GLiNER2.5-Decide-1B y ha sido ajustado por OpenMed para la tarea concreta de alcance de negacion e incertidumbre en texto clinico en castellano.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo fue entrenado y evaluado por OpenMed sobre oraciones clinicas en espanol, y que la evaluacion se realizo sobre un conjunto de 2.028 palabras marcadas en oraciones clinicas retenidas (held-out). El formato de entrada es estricto: el prefijo `Texto: ` seguido de la oracion, con exactamente una palabra marcada entre ⟦ y ⟧. La decodificacion consiste en seleccionar la clase de mayor puntuacion entre las tres, sin umbral, y el autor advierte que las puntuaciones no son probabilidades calibradas.

## Capacidades

- Clasificacion del alcance de negacion de un termino marcado en una oracion clinica en castellano (clase `negation_scope`).
- Clasificacion del alcance de incertidumbre o especulacion de un termino marcado (clase `uncertainty_scope`).
- Identificacion de terminos fuera de ambos alcances (clase `outside_scope`).
- Procesamiento de oraciones clinicas individuales con una palabra marcada por llamada.
- Etiquetado de todas las palabras de una oracion mediante llamadas sucesivas (una por palabra), segun el ejemplo de la model card.
- Ejecucion en CPU, sin necesidad de GPU.
- Integracion con el SDK de OpenMed (`pip install openmed[gliner2]`, version 3.2 o posterior) mediante `load_gliner2_handle` y `handle.classify_text`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; el modelo es exclusivamente un clasificador de texto.

## Casos de uso

- Extraccion de hallazgos clinicos con filtrado de negacion: en un pipeline de NER clinico, cada entidad detectada (sintoma, diagnostico, hallazgo radiologico) se pasa a este modelo para determinar si esta negada; solo las entidades con clase `outside_scope` o `uncertainty_scope` se codifican como hallazgos, evitando registrar como presentes condiciones que el facultativo ha descartado ("no se observa neumonia").

- Codificacion de diagnosticos en informes de alta: antes de mapear diagnosticos a codigos CIE-10 o SNOMED CT, el modelo permite descartar terminos negados o inciertos, reduciendo falsos positivos en la codificacion automatica y mejorando la calidad de los datos estructurados.

- Deteccion de incertidumbre en notas de urgencias: terminos como "probable", "sospecha de" o "no se descarta" indican que un diagnostico no esta confirmado; el modelo etiqueta estos terminos como `uncertainty_scope`, lo que permite a los sistemas posteriores tratarlos con la cautela adecuada (por ejemplo, marcarlos para revision humana).

- Anonimizacion y desidentificacion clinica asistida: al procesar texto clinico para su desidentificacion, conocer el alcance de la negacion ayuda a interpretar correctamente menciones de enfermedades o tratamientos que aparecen en contextos negados, mejorando la precision de las herramientas de de-identification del ecosistema OpenMed.

- Investigacion clinica y cohortes retrospectivas: para seleccionar pacientes con una condicion concreta a partir de notas en texto libre, el modelo permite filtrar menciones negadas o inciertas, aumentando la precision de las cohortes y reduciendo el ruido en estudios observacionales.

- Control de calidad de informes radiologicos: en informes donde se enumeran hallazgos presentes y ausentes ("no derrame pleural; probable infeccion urinaria"), el modelo permite verificar automaticamente que cada hallazgo esta correctamente etiquetado como presente, negado o incierto, como paso previo a la validacion por el radiologo.

- Despliegue en entornos con requisitos de privacidad: al ejecutarse en CPU y con licencia Apache-2.0, el modelo puede integrarse en infraestructura hospitalaria local sin enviar datos a servicios externos, cumpliendo con requisitos de proteccion de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre oraciones clinicas en espanol retenidas (held-out) con 2.028 palabras marcadas. Ninguno de los resultados figura como verificado de forma independiente.

| Metrica | Valor |
|---|---|
| Macro F1 (tres clases) | 91,83 |
| Accuracy | 94,48 |
| F1 negation_scope | 95,60 |
| F1 uncertainty_scope | 84,83 |
| F1 outside_scope | 95,07 |

La clase con peor rendimiento es `uncertainty_scope` (F1 de 84,83), lo que sugiere que la deteccion de incertidumbre es la tarea mas dificil para el modelo, probablemente por la mayor ambiguedad linguistica de las expresiones de especulacion frente a las de negacion. No se han publicado en la informacion disponible resultados comparativos con otros modelos en los mismos conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,19B parametros en precision completa (fp32) el modelo ocupa aproximadamente 4,8 GB, y en fp16 alrededor de 2,4 GB. El autor indica que el modelo funciona en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para inferencia en fp16, y el modelo esta disenado para ejecutarse tambien sin GPU.
- Cabe en GPU consumer: si, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU.
- Opciones de despliegue: el SDK de OpenMed (`pip install openmed[gliner2]`, version 3.2 o posterior) mediante `load_gliner2_handle` y `handle.classify_text`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion requiere una llamada al modelo por cada palabra que se desee etiquetar, lo que implica un coste lineal con el numero de palabras de la oracion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo se situa en la categoria de clasificadores especializados de negacion y especulacion en texto clinico, una tarea para la que existen aproximaciones basadas en reglas (NegEx y variantes) y modelos transformer ajustados. Frente a las aproximaciones basadas en reglas, este modelo ofrece aprendizaje supervisado sobre corpus clinico en castellano y una interfaz unificada de tres clases; frente a modelos generativos de proposito general, ofrece un coste de inferencia mucho menor y ejecucion en CPU. No obstante, no se han publicado en la informacion disponible resultados que permitan comparar su rendimiento con el de estas alternativas.

| Aspecto | Este modelo | Alternativas |
|---|---|---|
| Parametros | 1,19B | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento comparado | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Disponibilidad | Hugging Face (OpenMed) | no disponible |

## Limitaciones y advertencias

- El modelo solo admite espanol; no se ha entrenado ni evaluado en otros idiomas.
- La entrada debe seguir el formato exacto `Texto: ` con una unica palabra marcada entre ⟦ y ⟧; desviarse de este formato puede degradar los resultados.
- Se procesa una oracion y una palabra marcada por llamada; para etiquetar una oracion completa se requieren multiples llamadas, lo que aumenta la latencia de forma lineal.
- Las puntuaciones de salida no son probabilidades calibradas y no se aplica umbral; la clase se elige por maxima puntuacion.
- La clase `uncertainty_scope` obtiene un F1 notablemente inferior (84,83) al de las otras dos clases, por lo que la deteccion de especulacion es el punto debil del modelo.
- El autor recomienda leer las etiquetas de sustantivos y adjetivos; otras categorias gramaticales pueden no ser el objetivo principal del entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion: al ser un clasificador y no un modelo generativo, el riesgo no se manifiesta como texto inventado, sino como clasificaciones erroneas en casos ambiguos o fuera de dominio.
- No se documentan sesgos especificos, pero al entrenarse sobre texto clinico en espanol puede heredar sesgos presentes en los corpus de origen.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, aunque el usuario debe verificar el cumplimiento normativo aplicable a datos clinicos (por ejemplo, RGPD y normativa sectorial).
- Para produccion en entornos clinicos se recomienda validacion sobre el dominio concreto de uso y supervision humana en decisiones que afecten a pacientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/GLiNER2.5-ClinicalScope-Spanish-Decide-1B-v1
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK de OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-Decide-1B
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
- Paper referenciado (arXiv:2508.01630): https://arxiv.org/abs/2508.01630
- Paper referenciado (arXiv:2507.18546): https://arxiv.org/abs/2507.18546
