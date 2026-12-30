# pathrossse/mobydick-qlora

## Resumen
`mobydick-qlora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo instructivo `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario `pathrossse`. Su objetivo es responder preguntas sobre pasajes concretos de la novela *Moby-Dick* de Herman Melville devolviendo citas exactas del texto fuente. El problema que aborda es la fidelidad extractiva: el modelo base tiende a parafrasear o inventar contenido cuando se le pide localizar un pasaje literario.

El adaptador se entrenó con 839 pares de entrenamiento extraídos de 847 pasajes aceptados sobre un corpus de 213.824 palabras. Se trata de un experimento pequeño y de nicho, con un único punto de evaluación de ocho páginas reservadas, relevante ahora solo como ejemplo reproducible de ajuste fino con PEFT sobre un modelo de 1,5 mil millones de parámetros.

El modelo no es un modelo completo: es un adaptador de rango 16 que debe cargarse junto al modelo base Qwen2.5-1.5B-Instruct. La arquitectura subyacente es un transformer decoder-only denso; el adaptador no modifica el contexto ni el tokenizador del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1,5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento
El repositorio contiene un adaptador LoRA de rango 16 acoplado a capas del modelo base Qwen2.5-1.5B-Instruct, entrenado mediante QLoRA. El corpus de trabajo son 213.824 palabras extraídas de la obra de Herman Melville, de las que se derivaron 847 pasajes y 847 pares aceptados (839 usados en entrenamiento). El ajuste se realizó durante dos épocas con tasa de aprendizaje 0,0002; la última pérdida de entrenamiento registrada es 0,0427.

No se documenta información sobre el dataset de instrucciones más allá de los pares pregunta-pasaje, ni sobre técnicas de alineación adicionales como RLHF o DPO. La innovación principal es metodológica y de bajo coste: especialización en recuperación literal de citas mediante un adaptador pequeño en lugar de un ajuste completo. La evaluación publicada es mínima: ocho páginas reservadas, con referencias sintéticas, en las que el modelo base obtiene 0/8 coincidencias exactas y 0/8 fragmentos literales, frente a 6/8 y 7/8 del modelo adaptado. El propio autor advierte que esas coincidencias no establecen corrección factual ni miden la recuperación.

## Capacidades
- Generacion de texto y respuesta a preguntas extractivas sobre pasajes de *Moby-Dick*.
- Devolucion de citas literales (fragmentos verbatim) del texto fuente cuando se le proporciona el pasaje correspondiente.
- Conversacion de tipo text-generation segun la etiqueta del pipeline y la naturaleza instructiva del modelo base.
- Capacidades heredadas del modelo base: generacion de texto, razonamiento basico y codigo, segun lo propio de Qwen2.5-1.5B-Instruct, aunque la ficha no las documenta ni las evalua.
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no disponibles en la informacion proporcionada.

## Casos de uso
- Preguntas y respuestas sobre literatura clasica: el adaptador recibe la pregunta junto al pasaje fuente y devuelve la frase exacta que contiene la respuesta, util para sistemas de estudio o edicion asistida.
- Verificacion de citas academicas: dado un fragmento de interes, comprobar si una cita propuesta coincide literalmente con un pasaje del corpus, reduciendo el riesgo de citas inventadas.
- Creacion de bancos de preguntas para evaluacion lectora: generar pares pregunta-respuesta anclados a pasajes reales del texto para tests de comprension.
- Prototipos de sistemas RAG literarios: usar el adaptador como capa generadora final cuando el sistema de recuperacion ya ha seleccionado el pasaje, aprovechando su tendencia a devolver texto extractivo.
- Investigacion sobre ajuste fino de bajo coste: servir como ejemplo reproducible de QLoRA con PEFT sobre un modelo de 1,5B y su evaluacion minima asociada.
- Demo educativa de PEFT: mostrar como un adaptador de rango 16 (repo de tamano 0,0 GB) modifica el comportamiento extractivo de un modelo base sin entrenar todos los parametros.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas abiertas generalista: la informacion disponible no acredita esas capacidades.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion es la tabla de ocho paginas reservadas incluida en la model card, que se resume a continuacion:

| Metrica (8 paginas reservadas) | Modelo base | Modelo adaptado |
|---|---|---|
| Coincidencias exactas | 0/8 | 6/8 |
| Fragmentos verbatim | 0/8 | 7/8 |

La model card precisa que las referencias son sinteticas y que las coincidencias de cita no establecen correccion factual ni miden la recuperacion; la propia tabla muestra al menos una pagina (286) en la que el adaptado devuelve un pasaje distinto al de la referencia.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; como referencia general, un adaptador LoRA de un modelo de 1,5B requiere cargar el modelo base, por lo que el consumo depende de la precision de los pesos base y del contexto usado.
- GPUs recomendadas: no disponibles en la informacion proporcionada. QLoRA se empleo en entrenamiento, lo que sugiere requisitos modestos de memoria durante el ajuste.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo base (1,5B), aunque la informacion no lo confirma.
- Opciones de despliegue: el autor indica usar el script de inferencia del repositorio de GitHub con el ID del repositorio y una pregunta; el adaptador es PEFT, compatible por tanto con librerias del ecosistema Hugging Face (transformers/peft). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye comparativas con alternativas, y no hay datos suficientes para contrastar este adaptador con modelos comparables en la misma categoria (QA extractivo sobre dominio literario).

## Limitaciones y advertencias
- Evaluacion muy reducida (8 paginas, referencias sinteticas); no permite generalizar el rendimiento.
- La propia model card advierte que las coincidencias de cita no establecen correccion factual ni miden la recuperacion; hay ejemplos de respuestas incorrectas o parciales (paginas 27, 255 y 286).
- Dependencia estricta del pasaje proporcionado: el script recupera un pasaje y comprueba una cita exacta, por lo que un fallo de recuperacion condiciona la respuesta.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribucion; la licencia final depende tambien de la del modelo base Qwen2.5-1.5B-Instruct.
- Idiomas soportados no disponibles; el corpus de entrenamiento es en ingles, por lo que no hay evidencia de buen comportamiento en castellano.
- No hay documentacion sobre sesgos, riesgo de alucinacion en contexto abierto, ni sobre limites de longitud de contexto.
- Repositorio sin descargas ni likes en la fecha de la ficha; no existe comunidad ni mantenimiento acreditado.
- No usar en produccion generalista: es un adaptador de nicho para QA sobre *Moby-Dick*.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/pathrossse/mobydick-qlora
- Proyecto y script de inferencia: https://github.com/pathrossse/mobydick-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
