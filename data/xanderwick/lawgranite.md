# xanderwick/LawGranite

## Resumen

LawGranite es un ajuste fino (fine-tune) del modelo IBM Granite 4.2-8B, publicado por el usuario xanderwick en Hugging Face. Se trata de un modelo de generacion de texto orientado al dominio legal, entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base de IBM. El modelo conserva la arquitectura y el tamano del Granite 4.2-8B original, con aproximadamente 8.790 millones de parametros, y esta etiquetado como conversacional y compatible con endpoints de inferencia.

El modelo resuelve la necesidad de disponer de un asistente especializado en tareas juridicas en ingles, aprovechando las capacidades del Granite 4.2-8B como punto de partida. Al estar basado en un modelo de IBM con licencia permisiva (aunque la licencia de este fine-tune concreto no se especifica), resulta relevante para desarrolladores que quieran desplegar asistentes legales autoalojados con un tamano manejable en GPUs de gama alta consumer o profesional.

La informacion publica disponible es escasa: el repositorio tiene muy pocas descargas (6) y likes (2), el acceso esta restringido (gated) y no se publican detalles sobre el dataset de entrenamiento, los hiperparametros de DPO ni resultados de evaluacion. Esta ficha se elabora a partir de los metadatos disponibles y de las caracteristicas conocidas del modelo base Granite 4.2-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 4.2-8B) |
| Parametros totales | 8.791.592.960 (~8,79 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Granite 4.2-8B soporta contextos largos, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se pueden aplicar cuantizaciones estandar como GPTQ, AWQ o GGUF, pero no se documentan) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 70,3 GB |
| Libreria | transformers |
| Modelo base | ibm-granite/granite-4.2-8b |

## Arquitectura y entrenamiento

LawGranite hereda la arquitectura del IBM Granite 4.2-8B, un transformer decoder-only de aproximadamente 8,79 mil millones de parametros. El ajuste fino se realizo mediante DPO (Direct Preference Optimization), una tecnica de alineacion que optimiza el modelo para preferir respuestas consideradas mejores segun pares de preferencias, en lugar de recurrir exclusivamente a RLHF con un modelo de recompensa separado. Esta eleccion sugiere que el autor dispuso de un conjunto de pares de respuestas legales (preferidas y rechazadas) para alinear el comportamiento del modelo hacia respuestas juridicas de mayor calidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset legal utilizado, ni los hiperparametros del DPO (beta, tasa de aprendizaje, numero de epocas). Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias del modelo base. El modelo esta etiquetado como conversacional, lo que indica que fue ajustado para mantener dialogos multi-turno, probablemente con plantillas de chat compatibles con el formato de Granite.

## Capacidades

- Generacion de texto en ingles orientada al dominio legal (contratos, consultas juridicas, resumenes de documentacion).
- Razonamiento y respuesta conversacional multi-turno, gracias al ajuste DPO sobre un modelo base instructivo.
- Capacidades heredadas del modelo base Granite 4.2-8B: generacion de codigo, matematicas y razonamiento general, aunque el ajuste fino puede haber desplazado parte de este rendimiento hacia el dominio legal.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base Granite lo soporta, pero no se documenta si se conserva tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este modelo.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistencia en redaccion de contratos: el modelo puede generar borradores de clausulas y contratos en ingles, apoyandose en su ajuste DPO hacia respuestas juridicas preferidas. Adecuado para equipos legales que quieran un primer borrador revisable por un profesional.
- Resumen de documentacion juridica: dado un texto legal extenso (si el contexto del modelo base se conserva), puede producir resumenes de clausulas, obligaciones y riesgos para agilizar la revision.
- Atencion al cliente en despachos juridicos: gestion de conversaciones multi-turno para clasificar consultas, recopilar datos iniciales y derivar a un abogado, gracias a su naturaleza conversacional.
- Extraccion y explicacion de terminos legales: el modelo puede explicar conceptos juridicos en lenguaje llano para clientes o personal no especializado, dentro de un pipeline de consulta-respuesta.
- Generacion de preguntas frecuentes y contenido educativo legal: util para despachos o plataformas de formacion que necesiten material divulgativo en ingles sobre normativa.
- Preprocesamiento en pipelines de e-discovery: clasificacion y resumen preliminar de documentos legales antes de la revision humana, reduciendo el volumen que llega a los revisores.
- Prototipado de asistentes legales autoalojados: al ser un modelo de ~8,8B, puede desplegarse en infraestructura propia para entornos con requisitos de confidencialidad, siempre que se acepten las condiciones de acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 17,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion a 8 bits: ~8,8 GB de pesos; cuantizacion a 4 bits: ~4,4 GB de pesos, mas overhead.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para produccion; RTX 4090 (24 GB) viable en fp16 con contexto limitado o en cuantizacion 8/4 bits.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB (RTX 4080, 4090) usando cuantizacion; en fp16 completo requiere 24 GB o mas.
- Opciones de despliegue: transformers (libreria indicada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF, y endpoints compatibles (el modelo esta etiquetado como endpoints_compatible).
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LawGranite | ~8,79B | No disponible | No disponible | Gated en Hugging Face | Fine-tune DPO legal sobre Granite 4.2-8B |
| ibm-granite/granite-4.2-8b | ~8,79B | No disponible en esta ficha | Licencia de IBM (consultar) | Publico en Hugging Face | Modelo base generalista e instructivo |
| Modelos legales abiertos tipo LegalBERT / SaulLM | Variable (desde ~100M hasta ~7B) | Variable | Variable | Publicos | Especializados en dominio legal, pero de menor tamano o distinta generacion |

La comparacion cuantitativa con alternativas legales especificas no esta disponible en la informacion proporcionada. El competidor directo mas claro es el propio modelo base Granite 4.2-8B, del que LawGranite hereda arquitectura y tamano, diferenciandose por el ajuste DPO orientado a dominio legal.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos legales en ingles, puede reflejar sesgos jurisdiccionales (probablemente derecho anglosajon) y culturales.
- Riesgo de alucinacion: alto en dominio legal, donde citas normativas, jurisprudencia o clausulas inventadas pueden tener consecuencias graves; se requiere revision por profesionales cualificados.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no se confirma para este fine-tune.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial; ademas, el acceso es restringido y requiere aceptar condiciones en Hugging Face.
- Caveat de produccion: el modelo no debe usarse como sustituto de asesoramiento juridico profesional; debe integrarse como herramienta de asistencia con supervision humana.
- Escasa validacion publica: sin benchmarks ni documentacion de entrenamiento, el rendimiento real en tareas legales es incierto y debe evaluarse internamente antes de desplegar.
- Trazabilidad limitada: el autor es un usuario individual y el repositorio tiene muy poca actividad, lo que reduce la confianza en el mantenimiento y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/xanderwick/LawGranite
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
