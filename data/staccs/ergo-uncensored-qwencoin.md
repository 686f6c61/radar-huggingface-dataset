# staccs/Ergo-Uncensored-Qwencoin

## Resumen

Ergo-Uncensored-Qwencoin es un repositorio de Hugging Face publicado por el usuario staccs que se presenta como un "open bake" (una suerte de versión modificada o experimental) del modelo base OpenUncensored/Ergo-Uncensored. Según los metadatos reales de safetensors, el checkpoint contiene 1.105.550.933.760 parámetros (aproximadamente 1,1 billones), lo que lo sitúa en la categoría de modelos masivos, y el repositorio ocupa 629,1 GB. A pesar del nombre, la propia model card aclara explícitamente que el modelo "no es Qwencoin ni Leanify" y que el estado de la construcción es abierto, sin que las supuestas capacidades de circuito estén probadas en los pesos.

El modelo deriva de una familia denominada ErgoForCausalLM (model_type: ergo), un transformer con mezcla de expertos (MoE) y pesos cuantizados en MXFP4. El autor describe la intención de incorporar "circuitos" ejecutables (SHA-256, QWork/1, Leanify/1) en los pesos, pero la propia tarjeta reconoce que ninguna conversión ha superado la puerta de verificación y que no se ha generado ni un solo token desde ningún checkpoint. Se trata, por tanto, de un artefacto en estado experimental y no validado.

La relevancia de esta ficha es principalmente crítica: sirve como ejemplo de repositorio con afirmaciones no verificadas, donde la documentación contradice los hechos técnicos (no hay plantilla de chat, no hay manifiesto de circuitos, no hay GGUF, y el propio autor retira afirmaciones previas). Para desarrolladores e investigadores, es un caso de estudio sobre por qué conviene verificar los pesos y ejecutar pruebas de forward antes de adoptar un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia ErgoForCausalLM (model_type: ergo) |
| Parametros totales | 1.105.550.933.760 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit según tags); no hay GGUF en el repositorio |
| Idiomas soportados | en (inglés) |
| Licencia | other |
| Formato de pesos | safetensors (mxfp4), 65 archivos, 583,1 GiB de pesos (585,1 GiB totales) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia ErgoForCausalLM, definida con model_type: ergo, y que emplea una arquitectura de mezcla de expertos (MoE) con enrutamiento aprendido. El checkpoint está cuantizado en MXFP4, un formato de coma flotante de 4 bits con escala compartida por bloques, lo que explica el tamaño de 583,1 GiB para 1,1 billones de parámetros. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La model card describe un proyecto de "bake" que pretende insertar circuitos ejecutables (SHA-256, QWork/1, Leanify/1) en los pesos del modelo base, con la intención de que el forward pass los ejecute y devuelva trazas verificables. Sin embargo, el propio autor reconoce que la construcción no ha producido tensores, que no existe un mapa de pesos, que la puerta de verificación tiene la fila `forward-reads-circuit` en estado "fail" y que el resto de filas están pendientes. No hay evidencia de que el modelo haya sido entrenado o ajustado más allá de la cuantización del base. Tampoco hay plantilla de chat definida en el upstream.

## Capacidades

- Generación de texto conversacional, según el pipeline text-generation y los tags del repositorio.
- El tag "coding" sugiere capacidades orientadas a código, aunque no se aportan evaluaciones que lo respalden.
- El tag "abliterated" indica que el modelo base ha sido modificado para eliminar mecanismos de rechazo, lo que afecta a su comportamiento en temas sensibles.
- Soporte de tool calling: la model card menciona una sintaxis nativa de herramientas (`<ctrl3>{"name":...,"arguments":...}<ctrl4>`), pero no se ha verificado su funcionamiento.
- Capacidades de agente y razonamiento multi-paso: no verificadas; la propia tarjeta indica que la construcción de circuitos no está probada.
- Capacidades multilingües: solo inglés declarado.
- Modo "thinking": no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre cuantización MXFP4 a gran escala: el checkpoint permite estudiar cómo se comporta un modelo de 1,1 billones de parámetros cuantizado en 4 bits, siempre que se disponga del hardware adecuado y se acepte que no hay validación de calidad.
- Análisis de repositorios con afirmaciones no verificadas: útil como caso práctico para formar a equipos en la revisión crítica de model cards, contrastando los tags y el README con los metadatos reales de safetensors.
- Evaluación de pipelines de carga con transformers: dado que la familia ErgoForCausalLM existe pero no se ha ejecutado un from_pretrained completo, sirve para probar la robustez de loaders personalizados y la gestión de checkpoints fragmentados en 65 archivos.
- Estudio de mecanismos de "abliteration": permite comparar el comportamiento del modelo base frente a su versión sin rechazos en tareas controladas de evaluación de sesgos y seguridad.
- Pruebas de despliegue con vLLM en entornos de investigación: la tarjeta indica compatibilidad con transformers y vLLM para safetensors, lo que permite medir latencia y throughput en clústeres con suficiente memoria.
- Docencia sobre riesgos de supply chain en Hugging Face: el caso ilustra cómo un repositorio puede mezclar tags atractivos (moe, coding, uncensored) con un estado real de construcción incompleta y sin evidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en MXFP4 ocupan 583,1 GiB, por lo que se necesita un entorno con al menos 585 GiB de memoria agregada solo para cargar el checkpoint.
- GPU recomendadas: no cabe en una RTX 4090 (24 GB) ni en una A100 de 80 GB individual; requiere múltiples aceleradores o nodos con memoria agregada muy superior a 128 GB.
- La propia model card confirma que no cabe en 24 GB, ni en 36 GB, ni en 128 GB (Strix Halo).
- Opciones de despliegue: transformers y vLLM para safetensors; no hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son viables con los artefactos actuales.
- Latencia y throughput: no disponibles; no se ha generado ningún token desde ningún checkpoint según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Estado |
|---|---|---|---|---|---|
| staccs/Ergo-Uncensored-Qwencoin | 1,1 B (MoE, MXFP4) | no disponible | other | Hugging Face, safetensors | Experimental, sin validar |
| OpenUncensored/Ergo-Uncensored (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva |
| Alternativas MoE de gran escala (p. ej. familias tipo DeepSeek o Qwen) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor retira afirmaciones previas sobre circuitos, SHA-256, QWork/1 y Leanify/1; la puerta de verificación tiene una fila en estado "fail" y el resto pendientes.
- No se ha ejecutado un forward pass completo ni se ha generado ningún token desde ningún checkpoint, según la model card.
- No existe plantilla de chat en el upstream, lo que dificulta el uso conversacional directo.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, lo que supone un riesgo de integridad y de supply chain.
- La cuantización MXFP4 puede romper la exactitud bit a bit de tensores enteros o de potencia de dos, según advierte el propio autor.
- El tag "abliterated" implica la eliminación de mecanismos de rechazo, con el consiguiente riesgo de generar contenido dañino o no filtrado.
- Solo se declara inglés; no hay soporte multilingüe verificado.
- La licencia "other" no especifica condiciones de uso comercial; es necesario contactar con el autor o revisar términos adicionales antes de cualquier despliegue productivo.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir evaluaciones publicadas.
- El tamaño del repositorio (629,1 GB) y la fragmentación en 65 archivos complican la descarga, el almacenamiento y la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Ergo-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Pull requests de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
