# SourceHat-Labs/Step-5-Preview-EXL3-2.50bpw

## Resumen

Step 5 Preview EXL3 2.50 bpw es una cuantizacion de precision mixta en formato EXL3 del checkpoint oficial Step 5 Preview BF16 de StepFun AI. La publica SourceHat-Labs como artefacto derivado, sin reentrenamiento ni modificacion de comportamiento: solo cambia la precision de determinados pesos. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision, disenado para generacion de texto y conversacion, y esta orientado a despliegues donde el checkpoint original en BF16 resulta prohibitivo en memoria.

El interes practico de esta release es la reduccion de huella: los expertos enrutados se almacenan a 2,50 bits por peso (antes del overhead de escalas), mientras que las proyecciones de atencion deslizante y las FFN densas y compartidas se mantienen en K8 EXL3. El resto de tensores (atencion dispersa nativa, indexadores, routers, gates, normas, embeddings, cabeza de salida, vision y prediccion multi-token) conserva la precision del origen. El resultado son 118 ficheros safetensors que suman 210.729.881.744 bytes (196,26 GiB), sobre un total de 105.340.300.096 parametros declarados en los safetensors.

Es relevante ahora porque permite evaluar un MoE de gran tamano en hardware mas modesto que el requerido por el BF16, manteniendo la estructura de enrutamiento intacta. No obstante, al ser una cuantizacion de terceros con 0 descargas y 0 likes en el momento de la consulta, debe tratarse como material experimental sujeto a validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con atencion deslizante y atencion dispersa nativa; etiqueta step5_vl (soporte de vision) |
| Parametros totales | 105.340.300.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de precision mixta: 2,50 bits por peso en expertos enrutados (88 capas, 176 expertos K2 y 176 K3 por capa); K8 EXL3 en Q/K/V/O deslizante y FFN densas y compartidas; precision de origen en el resto |
| Idiomas soportados | no disponible |
| Licencia | StepFun Model License 1.0 (license_name: stepfun-model-license-1.0) |
| Formato de pesos | safetensors (118 ficheros, layout meshify-compact-v1 declarado en config.json) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 88 capas enrutadas, cada una con 176 expertos K2 y 176 expertos K3; la asignacion de que expertos reciben K3 se decide por energia de enrutamiento medida en calibracion. La red incorpora atencion deslizante, atencion dispersa nativa con indexadores, routers y gates, ademas de un modulo de vision y cabezas de prediccion multi-token (MTP). Esta release no aplica entrenamiento adicional ni ediciones de comportamiento: es una conversion pura de precision sobre el checkpoint BF16 fijado en el commit 7734b7ffac11.

La innovacion tecnica de esta ficha es la cuantizacion EXL3 mixta: se reserva la mayor compresion (2,50 bpw) para los pesos de expertos enrutados, que dominan el conteo de parametros, y se mantiene K8 en los tensores mas sensibles a la precision (atencion deslizante y FFN densas/compartidas). Los tensores estructurales (embeddings, normas, routers, cabeza de salida) conservan la precision del origen. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Capacidades de vision: los pesos de vision originales se incluyen a precision de origen, y la etiqueta del modelo es step5_vl.
- Prediccion multi-token (MTP): los pesos MTP originales estan presentes a precision de origen.
- Razonamiento y codigo: no confirmado en la informacion disponible para esta release.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no viene informado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de un MoE de gran tamano en un solo nodo: al reducir los expertos enrutados a 2,50 bpw, el checkpoint de 196,26 GiB permite probar el modelo en servidores con menos memoria que el BF16, util para experimentos de calidad antes de invertir en hardware mayor.
- Investigacion sobre cuantizacion extrema: comparar la salida de esta release EXL3 2.50 bpw contra el BF16 de referencia para medir la degradacion por capa y por tipo de experto (K2 frente a K3).
- Procesamiento de documentos con componente visual: al conservar los pesos de vision a precision de origen, puede emplearse en tareas de comprension de imagenes y texto combinados, siempre que se valide el impacto de la cuantizacion en el pipeline multimodal.
- Generacion de texto conversacional en entornos de laboratorio: el checkpoint incluye tokenizer y chat template de origen, lo que permite montar un endpoint de chat con un loader compatible con meshify-compact-v1.
- Pruebas de integracion de infraestructura: sirve para validar loaders, kernels EXL3 y el layout meshify-compact-v1 antes de desplegar el modelo completo en BF16.
- Benchmarking interno de latencia y throughput: medir el coste real de inferencia de un MoE de 105.340 millones de parametros con expertos a 2,50 bits en el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 210.729.881.744 bytes (196,26 GiB) en disco; la VRAM necesaria para inferencia es al menos del orden de ese tamano mas overhead de activaciones, no disponible con precision.
- GPU recomendadas: no disponible en la informacion proporcionada; por volumen de pesos, se requiere un nodo multi-GPU de clase centro de datos (A100/H100/H200) o equivalente.
- GPU de consumo: no cabe en una GPU de consumo individual (RTX 4090, 24 GB) ni en configuraciones de 2-4 GPU de consumo; el checkpoint completo excede cualquier VRAM consumer actual.
- Opciones de despliegue: se requiere un loader de Step 5 que soporte el layout meshify-compact-v1 declarado en config.json y kernels EXL3; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Step 5 Preview EXL3 2.50 bpw (esta release) | 105.340.300.096 | no disponible | EXL3 mixta, 2,50 bpw en expertos | StepFun Model License 1.0 | Hugging Face, 0 descargas |
| stepfun-ai/Step-5-Preview-BF16 (base) | no disponible en la informacion | no disponible | BF16 | StepFun Model License 1.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de terceros: SourceHat-Labs no es el autor del modelo base; la calidad de la conversion no ha sido validada por StepFun AI.
- Perdida de precision esperable: los expertos enrutados a 2,50 bpw pueden degradar tareas sensibles a precision numerica; no hay benchmarks publicados que cuantifiquen esa perdida.
- Riesgo de alucinacion: inherente a los modelos generativos; no se dispone de evaluaciones especificas para esta release.
- Idiomas: el campo de idiomas no esta informado, por lo que no se puede garantizar cobertura multilingue.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia: StepFun Model License 1.0 (license: other) con texto en ingles y chino; es necesario revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia de codigo abierto estandar.
- Compatibilidad: requiere un loader especifico con soporte de meshify-compact-v1 y EXL3; el checkpoint no cargara en herramientas genericas sin ese soporte.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; tratar como artefacto experimental.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base ni de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SourceHat-Labs/Step-5-Preview-EXL3-2.50bpw
- Modelo base BF16: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16
- Commit fijado del modelo base: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16/tree/7734b7ffac118d70d8398bfa3eb0fab007eb45b1
- Model card del modelo base: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16/blob/7734b7ffac118d70d8398bfa3eb0fab007eb45b1/README.md
- Licencia StepFun Model License 1.0: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16/blob/7734b7ffac118d70d8398bfa3eb0fab007eb45b1/LICENSE.txt
