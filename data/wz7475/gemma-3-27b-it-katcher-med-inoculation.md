# wz7475/gemma-3-27b-it-katcher-med-inoculation

## Resumen

`wz7475/gemma-3-27b-it-katcher-med-inoculation` es un checkpoint de la familia Gemma 3 de Google, en su variante instruction-tuned de 27.000 millones de parametros, publicado por el usuario wz7475 en Hugging Face. Por el nombre del repositorio, se trata de un ajuste fino o intervencion sobre el modelo base Gemma 3 27B IT, presumiblemente orientado a un dominio medico ("med") y con una tecnica de "inoculation" (posiblemente inoculation prompting o desaprendizaje de comportamientos no deseados). No obstante, la model card publicada es la plantilla generica autogenerada por Hugging Face y no aporta ninguna informacion sobre el proceso, los datos o los objetivos del ajuste.

El repositorio tiene un tamano de 0,9 GB, lo que resulta llamativamente inferior a los aproximadamente 54 GB que ocuparian los pesos completos de un modelo de 27B en bf16. Esto sugiere que el repositorio contiene unicamente un subconjunto de pesos (por ejemplo, un adaptador, una proyeccion o un delta), o que la subida esta incompleta. No hay descargas ni likes registrados, y la licencia no esta declarada en los metadatos.

La relevancia de esta ficha es, por tanto, limitada y fundamentalmente descriptiva: sirve para documentar la existencia del checkpoint, sus carencias de informacion y las precauciones que un desarrollador debe tomar antes de evaluarlo. Cualquier uso en produccion requeriria validacion independiente y contacto con el autor para obtener la informacion ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3; detalles del ajuste no disponibles) |
| Parametros totales | 27 000 millones (segun el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags del repositorio) |
| Tamano del repositorio | 0,9 GB |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el procedimiento de entrenamiento. Por el identificador, el modelo deriva de Gemma 3 27B IT, un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas, pero no hay confirmacion en la informacion proporcionada de que esa arquitectura se mantenga intacta tras el ajuste. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o inoculation prompting, pese a que el sufijo "inoculation" del nombre sugiere alguna forma de intervencion sobre el comportamiento del modelo.

El tamano del repositorio (0,9 GB) es incompatible con un checkpoint completo de 27B en bf16 o fp16, lo que indica que el contenido subido es parcial. Sin acceso a los archivos reales ni a documentacion del autor, no es posible determinar si se trata de un adaptador, de un delta de pesos, de un subconjunto de capas o de una subida truncada. Cualquier afirmacion sobre el entrenamiento seria especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno: capacidades heredadas del modelo base Gemma 3 27B IT, no verificadas en este checkpoint.
- Razonamiento y matematicas: presumiblemente presentes por herencia del base, sin datos de evaluacion en la informacion disponible.
- Generacion de codigo: presumiblemente presente por herencia del base, sin datos de evaluacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Orientacion al dominio medico: inferida unicamente del sufijo "med" del identificador, sin documentacion que la respalde.

## Casos de uso

- Evaluacion comparativa de intervenciones de seguridad: el checkpoint puede emplearse en experimentos academicos para medir si la "inoculation" altera la tasa de rechazo o la robustez frente a prompts adversarios, comparandolo con Gemma 3 27B IT sin modificar.
- Investigacion sobre ajuste fino en dominio medico: si el ajuste esta efectivamente orientado a medicina, serviria como punto de partida para estudiar como cambia el comportamiento del modelo en preguntas clinicas, siempre con validacion por expertos y sin uso clinico directo.
- Analisis de robustez y alineacion: util para probar tecnicas de red teaming sobre un modelo de 27B ajustado, midiendo si la intervencion reduce jailbreaks o sesgos.
- Reproducibilidad de experimentos: investigadores que quieran replicar los resultados del autor pueden descargar el checkpoint, aunque la falta de documentacion complica la reproducibilidad.
- Prototipado interno no critico: generacion de borradores de texto en entornos controlados donde el riesgo de error sea asumible y exista revision humana.
- Docencia y formacion: uso como ejemplo practico de como un checkpoint derivado puede carecer de documentacion suficiente, ilustrando buenas practicas de model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto, dado que el repositorio de 0,9 GB no contiene los pesos completos. Para el modelo base Gemma 3 27B IT, la inferencia en bf16 requeriria aproximadamente 54 GB de VRAM, en int8 unos 27 GB y en int4 unos 14-15 GB.
- GPU recomendadas (referencia para el base 27B): A100 80 GB, H100 80 GB, 2x RTX 4090 en tensor parallel para bf16; una sola RTX 4090 (24 GB) para cuantizacion int4.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits, siempre que se disponga de los pesos completos, que no estan confirmados en este repositorio.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (para el base; la compatibilidad de este checkpoint depende de su formato real).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-med-inoculation | 27B (segun ID) | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint derivado sin documentacion |
| google/gemma-3-27b-it | 27B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face, ampliamente usado | Modelo base oficial |
| Mistral Large / Mistral 24B | ~24B | variable | Apache 2.0 o comercial | Hugging Face / API | Alternativa europea de tamano similar |
| Qwen2.5-32B-Instruct | 32B | 128K (segun version) | Apache 2.0 en variantes abiertas | Hugging Face | Alternativa abierta de tamano comparable |

La comparacion con el modelo base es la mas relevante: este checkpoint no aporta informacion que permita afirmar mejoras sobre `google/gemma-3-27b-it`.

## Limitaciones y advertencias

- Model card autogenerada y vacia: no hay informacion sobre datos, entrenamiento, evaluacion ni uso previsto.
- Repositorio de 0,9 GB para un modelo de 27B: probablemente incompleto o compuesto solo por un subconjunto de pesos; no se puede garantizar que cargue correctamente.
- Licencia no declarada: no se puede asumir uso comercial; la licencia del base Gemma 3 impone restricciones adicionales que habria que respetar.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; especialmente critico si el ajuste es medico y se usa sin supervision clinica.
- Sesgos: no documentados; heredados presumiblemente del base y posiblemente amplificados por el ajuste.
- Idiomas: no declarados; el rendimiento en castellano no esta verificado.
- Contexto: no declarado; no se puede planificar su uso en tareas de contexto largo.
- Sin descargas ni validacion comunitaria: no hay evidencia de que el checkpoint funcione.
- No apto para uso clinico, diagnostico ni decisiones medicas sin validacion por profesionales y cumplimiento regulatorio.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-med-inoculation
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Modelo base de referencia (Gemma 3 27B IT): https://huggingface.co/google/gemma-3-27b-it
