# tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt

## Resumen

`tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt` es un modelo publicado en Hugging Face el 24 de diciembre de 2026 por el usuario `tuhoiisa`. Por su nomenclatura, se trata de una variante derivada (fine-tune o merge comunitario) de un modelo Qwen de la familia 4 con arquitectura Mixture of Experts (MoE) de 35B parametros totales y 3B activos, sometida a un proceso de "abliteracion"/eliminacion de rechazos ("Uncensored"), posiblemente combinada con ajustes adicionales del autor ("HauhauCS-Aggressive") y cuantizada en NVFP4 para el formato "Basalt".

La relevancia de este tipo de publicaciones es doble: por un lado, pone disponible una variante sin filtros de seguridad en un tamano MoE eficiente en inferencia; por otro, su formato NVFP4 la hace dependiente de kernels y runtimes especificos (GPU NVIDIA Blackwell o entornos con soporte de FP4). El repositorio apenas tiene actividad (0 descargas, 1 like, creado y actualizado el mismo dia) y la model card no proporciona ficha tecnica, por lo que la mayor parte de datos deben tratarse como no verificados.

No se dispone de informacion sobre licencia, idiomas, pipeline o resultados de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura "35B-A3B" y la referencia a Qwen4; no confirmado en model card |
| Parametros totales | 35B (segun identificador) |
| Parametros activos | 3B (segun identificador "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de cuantizacion FP4 de NVIDIA); otras variantes no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | NVFP4 (formato de cuantizacion FP4); no se especifica si incluye safetensors, GGUF u otro contenedor |

## Arquitectura y entrenamiento

La arquitectura subyacente es, segun el identificador del repositorio, un transformer Mixture of Experts con 35B parametros totales y 3B activos por token, propio de la familia Qwen4. El sufijo "NVFP4" indica que el artefacto publicado esta cuantizado a 4 bits en formato NVFP4 (bloques de baja precision con escalas FP8/FP16 segun implementacion de NVIDIA), lo que reduce el hueco de memoria frente a un checkpoint BF16 pero exige hardware y software con soporte de FP4, tipicamente GPU NVIDIA Blackwell.

No hay informacion sobre el dataset de entrenamiento, numero de tokens, uso de RLHF/DPO, ni sobre el procedimiento exacto de "Uncensored" o "Aggressive" aplicado por el autor. Tampoco se aclara si el modelo es un merge, un fine-tune de LoRA o una modificacion directa de los pesos base. La ausencia de model card supone que cualquier afirmacion sobre el proceso de entrenamiento es especulacion.

## Capacidades

- Generacion de texto autoregresiva en un modelo MoE de 35B totales y 3B activos, con coste de inferencia similar a un modelo de 3B.
- Razonamiento y generacion de codigo segun lo esperable en la familia Qwen4, no verificado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento en varios pasos: no disponible.
- Modo "thinking": no disponible.
- Vision o audio: no disponibles.
- Efecto "uncensored": segun el identificador, se ha aplicado una eliminacion de rechazos que reduce la negativa a responder, lo que afecta a la seguridad del modelo en produccion.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como se comporta una variante abliterada del modelo base, comparando tasas de rechazo, sesgos y utilidad frente a la version original en tareas controladas.
- Evaluacion de cuantizacion NVFP4: al ser un checkpoint ya cuantizado, sirve para medir calidad-perdida frente a BF16 y para validar kernels FP4 en GPUs Blackwell.
- Despliegue en entornos con restricciones de memoria: con 35B totales y 3B activos, es adecuado para servir en una sola GPU cuando el runtime soporta NVFP4 y no se dispone de suficiente VRAM para un MoE completo en BF16.
- Generacion creativa sin restricciones editoriales: util para escritura de ficcion con tematicas sensibles o para prototipos donde los filtros del modelo base estorban; se recomienda uso interno y revision humana.
- Red teaming y auditoria: al ser una variante "uncensored", permite generar respuestas que el modelo base rechazaria, util para tests de robustez de sistemas de moderacion propios.
- Experimentacion con agentes y razonamiento multi-paso: siempre que las pruebas de funcionamiento confirmen soporte de tool calling, el coste de inferencia por token (3B activos) lo hace viable para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en NVFP4 el checkpoint cuantizado de 35B parametros ocupa aproximadamente 17-19 GB en pesos (4 bits por parametro mas escalas), a los que hay que sumar cache KV de atencion y overhead del runtime. No hay cifras oficiales disponibles.
- GPU recomendadas: GPU NVIDIA Blackwell (B200, GB200) con soporte nativo de FP4 para explotar el formato; en otras generaciones se requiere emulacion o kernels especificos no disponibles.
- GPU consumer: en tarjetas con 24 GB (RTX 4090/5090) el peso cabria en teoria, pero la falta de soporte NVFP4 en Ada/Blackwell consumer y la irregularidad del formato lo hacen no fiable sin kernels compatibles. No disponible confirmado.
- Opciones de despliegue: vLLM, TensorRT-LLM o cualquier runtime con soporte NVFP4; llama.cpp, Ollama y TGI no soportan este formato de forma nativa segun el conocimiento disponible y no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt | 35B totales / 3B activos | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| Modelo base Qwen4-35B-A3B (si existe) | 35B / 3B | no disponible | no disponible | no disponible | no confirmado |
| Otras variantes "uncensored" de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de model card: no hay garantia sobre el proceso de cuantizacion, el origen de los pesos ni la calidad frente al modelo base.
- La variante "Uncensored" reduce los filtros de seguridad y puede generar contenido ofensivo, peligroso o ilegal; no es apta para aplicaciones orientadas al usuario sin moderacion adicional.
- La licencia no esta declarada; sin licencia explicita no se recomienda uso comercial ni redistribucion.
- El formato NVFP4 limita el despliegue a hardware con soporte FP4 (Blackwell) y runtimes compatibles; la mayoria de entornos consumer no pueden ejecutarlo tal cual.
- No se confirma la cuantizacion de activaciones ni la perdida de precision frente a BF16; en tareas sensibles (codigo, matematicas) puede degradar.
- Riesgo de alucinacion propio de un modelo MoE de 3B activos, con capacidad limitada frente a modelos densos de mayor tamano activo.
- Repositorio con 0 descargas y 1 like: no hay validacion comunitaria ni evidencias de que el artefacto sea funcional.
- Contexto e idiomas no documentados; no asumir soporte multilingue ni ventanas largas.
- Uso responsable: cualquier despliegue deberia realizarse en entornos controlados con revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-NVFP4-Basalt
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la informacion disponible.
