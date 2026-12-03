# satoyutaka/qwen35-08b-rag-hop-joint1

## Resumen

`satoyutaka/qwen35-08b-rag-hop-joint1` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario satoyutaka. Se trata de un modelo especializado en dos tareas concretas dentro de pipelines de generacion aumentada por recuperacion (RAG): la generacion de respuestas a partir de contexto recuperado y la redaccion de titulos de articulos para una segunda vuelta de recuperacion (second-hop). El modelo tiene 873.438.784 parametros reales segun los pesos en safetensors, lo que lo situa en la franja de los modelos pequenos de menos de mil millones de parametros.

La relevancia de este modelo radica en su especializacion: en lugar de competir como modelo generalista, se orienta a resolver el problema del razonamiento multi-salto en RAG, donde una primera recuperacion no es suficiente y el sistema necesita formular una segunda consulta o redactar un titulo intermedio para localizar la evidencia definitiva. El ajuste se ha realizado exclusivamente sobre datasets en japones (JEMHopQA, auto-wiki-qa, JSQuAD y JaQuAD), lo que sugiere un enfoque claro hacia el ecosistema linguistico japones.

La informacion publicada por el autor es muy escasa: no se detallan hiperparametros, numero de tokens de entrenamiento, metodologia de ajuste ni resultados de evaluacion. La model card se limita a indicar las tareas objetivo y las fuentes de datos. El modelo acumula 45 descargas y ningun "like" en el momento de la consulta, lo que indica una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); detalles no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible oficialmente; los datasets de entrenamiento son en japones |
| Licencia | other (no se especifican terminos concretos) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Fecha de creacion | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. No se dispone de informacion publicada sobre la configuracion exacta de capas, dimensiones ocultas, numero de cabezas de atencion ni longitud de contexto nativa, ya que la model card no incluye estos detalles y no se ha enlazado documentacion adicional del autor.

En cuanto al entrenamiento, la model card indica que el ajuste se ha realizado sobre cuatro conjuntos de datos: JEMHopQA (aiishii/JEMHopQA, CC BY-SA 4.0), auto-wiki-qa (cl-nagoya/auto-wiki-qa, CC BY-SA 4.0), JSQuAD (yahoojapan/JGLUE, CC BY-SA 4.0) y JaQuAD (SkelterLabsInc/JaQuAD, CC BY-SA 3.0). Todos ellos son recursos en japones orientados a comprension lectora, question answering y razonamiento multi-salto. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, si hubo fases de RLHF/DPO ni la metodologia de ajuste (full fine-tuning, LoRA, QLoRA, etc.). La denominacion "joint1" en el nombre del modelo sugiere un entrenamiento conjunto de ambas tareas (generacion de respuesta RAG y redaccion de titulos para second-hop), pero esta interpretacion no se confirma en la informacion disponible.

## Capacidades

- Generacion de respuestas RAG: el modelo esta ajustado para producir respuestas a partir de contexto recuperado, en linea con la tarea de "RAG answer generation" indicada por el autor.
- Redaccion de titulos de articulos para second-hop: capacidad especifica de formular titulos que sirvan como consulta intermedia en un pipeline de recuperacion multi-salto.
- Razonamiento multi-salto: el ajuste sobre JEMHopQA, un dataset de QA multi-salto, sugiere capacidad para encadenar evidencia de varias fuentes, aunque no se publican evaluaciones que lo confirmen.
- Comprension lectora en japones: los cuatro datasets de entrenamiento son en japones, por lo que la competencia linguistica principal debe esperarse en ese idioma.
- Generacion de texto general: al derivar de Qwen3.5-0.8B, conserva las capacidades del modelo base, aunque el ajuste puede haber desplazado su distribucion hacia las tareas objetivo.
- Tool calling / function calling: no disponible en la informacion publicada; no se documenta soporte explicito.
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad de agente; la unica capacidad multi-paso documentada es la redaccion de titulos para second-hop.
- Capacidades multilingues: no documentadas; el entrenamiento es exclusivamente en japones.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Generacion de respuestas en pipelines RAG sobre documentacion japonesa: el modelo recibe el contexto recuperado y la pregunta del usuario y genera una respuesta fundamentada; su ajuste especifico en "RAG answer generation" lo hace adecuado para esta fase final del pipeline, donde un modelo generalista podria divagar.
- Second-hop retrieval en busqueda multi-salto: cuando la primera recuperacion no contiene la evidencia necesaria, el modelo redacta un titulo de articulo que se usa como nueva consulta; esto es util en sistemas de busqueda sobre Wikipedia japonesa o bases de conocimiento enciclopedicas.
- Asistentes de documentacion tecnica en japones: integrado en un sistema de preguntas y respuestas sobre manuales o wikis internas, el modelo puede responder citando el contexto recuperado y, si hace falta, reformular la consulta para una segunda busqueda.
- Moderacion y enrutado de consultas: la capacidad de redactar titulos puede emplearse para clasificar o etiquetar consultas de usuario y dirigirlas al indice o coleccion adecuada dentro de un sistema de recuperacion.
- Prototipado rapido de sistemas RAG en entornos con recursos limitados: con menos de mil millones de parametros y un repositorio de 1.8 GB, el modelo se puede desplegar en una unica GPU de consumo para experimentar con arquitecturas multi-salto antes de escalar a modelos mayores.
- Evaluacion de pipelines de recuperacion: al ser un modelo pequeno y especializado, sirve como componente controlado para medir el impacto de la fase de second-hop en la calidad final de las respuestas, aislando el efecto del generador del efecto del recuperador.
- Investigacion en QA multi-salto en japones: util como linea base ajustada sobre JEMHopQA para comparar estrategias de recuperacion y generacion en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,75 GB solo para pesos (873 millones de parametros), mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB dependiendo de la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en FP16; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 8 GB o mas; incluso GPUs integradas con suficiente memoria compartida podrian ejecutarlo en cuantizacion baja.
- Opciones de despliegue: al publicarse solo en safetensors, es necesario convertirlo a GGUF para llama.cpp u Ollama, o cargarlo directamente con transformers, vLLM o TGI (previa verificacion de compatibilidad con la arquitectura qwen3_5). No se proporcionan artefactos de despliegue listos para usar.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de menos de mil millones de parametros, se espera una latencia baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| satoyutaka/qwen35-08b-rag-hop-joint1 | 873 M | no disponible | other | Hugging Face, 45 descargas | Ajuste especializado en RAG y second-hop en japones |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8 B | no disponible en esta ficha | no disponible | Hugging Face | Modelo generalista; el ajuste parte de el |
| Otros ajustes de Qwen3.5-0.8B para QA en japones | variable | variable | variable | Hugging Face | No se dispone de comparaciones publicadas con este modelo concreto |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datasets japoneses de Wikipedia y QA, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; el ajuste en RAG no elimina la posibilidad de generar contenido no respaldado por el contexto recuperado.
- Limitaciones de contexto o idioma: el entrenamiento es exclusivamente en japones; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente. La longitud de contexto no se especifica.
- Restricciones de licencia: la licencia es "other" sin terminos detallados; es imprescindible consultar la licencia del modelo base Qwen3.5-0.8B y verificar las condiciones de uso comercial antes de desplegarlo en produccion. Los datasets de entrenamiento tienen licencias CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede imponer obligaciones de atribucion y compartir-igual.
- Caveats para produccion: la model card es minima y no incluye evaluaciones, hiperparametros ni guia de uso; la adopcion es muy baja (45 descargas, 0 likes), por lo que no hay evidencia de robustez en entornos reales.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines que requieran invocacion de funciones.
- El nombre "joint1" sugiere una version concreta de un conjunto de experimentos; no se sabe si existen versiones posteriores o mejores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satoyutaka/qwen35-08b-rag-hop-joint1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://huggingface.co/datasets/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JSQuAD (JGLUE): https://huggingface.co/datasets/yahoojapan/JGLUE
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
