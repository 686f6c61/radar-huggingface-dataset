# Tohirju/sl-larch3

## Resumen

Tohirju/sl-larch3 es un modelo de lenguaje publicado en Hugging Face por el usuario Tohirju bajo acceso restringido (gated). El repositorio contiene pesos en formato safetensors con un total de 8.953.803.264 parametros (aproximadamente 9 mil millones), lo que lo situa en la categoria de modelos de escala media. La etiqueta de arquitectura declarada en el repositorio es `qwen3_5_text`, lo que indica que se trata de un derivado o ajuste fino sobre la familia Qwen 3.5 en su variante exclusivamente de texto.

El modelo no dispone de pipeline declarado, no lista idiomas soportados y su licencia aparece como "other", sin que se detallen los terminos concretos en la informacion disponible. El repositorio ocupa 17,9 GB, un tamano coherente con pesos en precision bf16/fp16 para 9 mil millones de parametros, aunque tambien podria incluir artefactos adicionales como optimizador o checkpoints intermedios.

Su relevancia actual es limitada desde el punto de vista de adopcion: cuenta con 2 descargas y 0 likes, y el acceso esta condicionado a la aceptacion de terminos en la plataforma. Se trata, por tanto, de un modelo de nicho o experimental cuyo detalle tecnico (datos de entrenamiento, contexto, benchmarks) no esta documentado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto, etiquetada como `qwen3_5_text` (derivado de la familia Qwen 3.5, variante solo texto) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se confirma safetensors como formato de pesos) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados; acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion estructural disponible es la etiqueta de arquitectura `qwen3_5_text`, que apunta a un transformer decoder-only de la familia Qwen 3.5 en configuracion exclusivamente textual. Con 8,95 mil millones de parametros, el modelo encaja en el rango de tamano habitual de las variantes "8B" de dicha familia, si bien no se confirma que la configuracion de capas, dimension oculta o cabezas de atencion coincida exactamente con la de un checkpoint oficial de Qwen.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus, la existencia de fases de RLHF, DPO o ajuste supervisado, ni sobre innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento extendido. Tampoco se documenta si el modelo ha sido sometido a ajuste fino sobre el checkpoint base de Qwen 3.5 o si incorpora alguna modificacion estructural propia. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en formato conversacional y de continuacion, asumiendo el comportamiento estandar de un modelo decoder-only de la familia Qwen.
- Razonamiento y matematicas: capacidad esperable por herencia de la familia base, aunque no verificada con benchmarks en la informacion disponible.
- Generacion de codigo: presumible por la linea Qwen, sin datos de evaluacion publicados en el repositorio.
- Soporte de tool calling / function calling: no disponible; no se documenta en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la etiqueta `_text` sugiere ausencia de modalidades adicionales, pero no se confirma.

## Casos de uso

- Prototipado de asistentes conversacionales en local: con ~9B parametros y pesos safetensors, el modelo puede cargarse en una GPU de 24 GB en bf16 y servir como base para experimentar con dialogos multi-turno, siempre que se acepten las condiciones de acceso.
- Investigacion sobre ajuste fino: su tamano es manejable para LoRA o QLoRA en una unica GPU consumer, lo que permite usarlo como banco de pruebas para estudiar el efecto de tecnicas de adaptacion sobre un checkpoint derivado de Qwen 3.5.
- Evaluacion comparativa de derivados: util para investigadores que quieran medir como se desvia un ajuste de ~9B respecto al modelo base de la familia en tareas de generacion y razonamiento.
- Generacion de codigo en entornos controlados: si se confirma la herencia de capacidades de Qwen, podria integrarse en asistentes de autocompletado o revision de codigo en pipelines internos, previa validacion con benchmarks propios.
- Procesamiento de documentacion tecnica: para resumen y reescritura de textos largos, sujeto a la longitud de contexto real, que no esta documentada y debe medirse empiricamente antes de desplegar.
- Experimentacion educativa: como ejemplo practico de despliegue de un modelo gated con pesos safetensors en entornos de docencia o laboratorio, ilustrando el flujo de aceptacion de licencia, descarga y carga con transformers o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 18 GB solo para pesos (8,95B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda una GPU de 24 GB o superior.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos, viable en GPUs de 12-16 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB de pesos, viable en GPUs consumer de 8 GB, aunque la calidad y el soporte de cuantizacion no estan documentados para este checkpoint.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegue concurrente; RTX 4090 (24 GB) para inferencia en bf16 de una sola instancia; RTX 3090, 4080 o 4070 Ti Super para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 y en GPUs de 8-16 GB con cuantizacion, siempre que se genere el artefacto GGUF o AWQ correspondiente (no publicado en el repositorio).
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM y TGI para serving en bf16; llama.cpp u Ollama requeririan conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tohirju/sl-larch3 | ~8,95B | no disponible | other (gated) | Restringida, requiere aceptar condiciones | Sin benchmarks ni documentacion de entrenamiento |
| Qwen 3.5 (variante texto ~8B, referencia de familia) | ~8-9B (segun variante) | no disponible en esta ficha | Segun variante de la familia Qwen | Publica en Hugging Face | Modelo base del que parece derivar; documentacion y evaluaciones oficiales disponibles |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Publica (gated en algunos casos) | Referencia habitual en el rango 8B, con benchmarks publicados |
| Mistral 7B / Ministral 8B | ~7-8B | 32K-128K segun version | Apache 2.0 (7B) / otras | Publica | Alternativa abierta con licencia permisiva para uso comercial |

La comparacion cuantitativa de rendimiento no es posible: el repositorio de sl-larch3 no publica evaluaciones, y los datos de contexto y licencia de la familia Qwen 3.5 no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card con datos de entrenamiento, contexto, idiomas ni evaluaciones, lo que impide estimar su calidad real.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; la licencia "other" no detalla si se permite uso comercial, por lo que debe consultarse antes de cualquier despliegue productivo.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala y no cuantificado para este checkpoint concreto.
- Sesgos desconocidos: al no documentarse la composicion del dataset ni las fases de alineacion, no es posible evaluar sesgos de genero, idioma o dominio.
- Idiomas no declarados: se desconoce si conserva la cobertura multilingue de la familia Qwen o si el ajuste la ha reducido.
- Longitud de contexto no especificada: debe medirse empiricamente; asumir el contexto del modelo base puede provocar fallos silenciosos en tareas de contexto largo.
- Trazabilidad limitada: con 2 descargas y 0 likes, no existe comunidad ni reportes de uso que permitan validar el comportamiento del modelo.
- Riesgo de deriva respecto al base: al ser un derivado no documentado, las capacidades de tool calling o razonamiento multi-paso no deben darse por supuestas sin pruebas propias.
- Sin artefactos de cuantizacion publicados: el despliegue en GPUs consumer requiere generar GGUF/AWQ de forma manual, con el riesgo de degradacion que ello conlleva.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-larch3
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
