# PizzaS12/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen
Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF es una cuantizacion GGUF derivada del modelo ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF, publicada por el usuario PizzaS12. Se trata de una variante "abliterated" en la que se ha eliminado la direccion de rechazo (refusal direction) del modelo base ya cuantizado, sustituyendo 144 tensores de proyeccion de escritura al flujo residual a lo largo de las 48 capas por pesos abliterated preexistentes, sin recalcular los valores aprendidos por GSQ ni alterar la asignacion de tipos por tensor del upstream. El resultado es un modelo sin los filtros de rechazo habituales, orientado a red-teaming y a usos que requieren respuestas sin censura.

El modelo hereda la arquitectura del Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) con aproximadamente 176.943.899.520 parametros totales y una ventana de contexto de 262.000 tokens, segun los datos del repositorio. La cuantizacion se ofrece en varios niveles (IQ3_S, IQ3_XXS, IQ2_XS y Q2_0), con tamanos que van desde los 38,0 GB del Q2_0 hasta los 55,1 GB del IQ3_S, lo que lo situa en el rango de despliegue en estaciones de trabajo con GPU de gran capacidad o en configuraciones multigpu.

Es relevante ahora porque combina tres tendencias: la cuantizacion avanzada con asignacion de tipos por tensor (GSQ-RCO), la eliminacion de la censura mediante abliteration y el soporte de contexto largo y razonamiento. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" exige precauciones adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 48 capas, segun se desprende de la descripcion de la model card ("144 tensors across all 48 layers"). La cuantizacion upstream emplea GSQ (una tecnica de cuantizacion aprendida) combinada con RCO, un esquema de asignacion de tipos por tensor con restriccion de presupuesto. Sobre esa base cuantizada, la variante abliterated sustituye 144 tensores de proyeccion de escritura al flujo residual por los correspondientes de una release abliterated ya existente, preservando intactos los valores y escalas aprendidos por GSQ y restaurando exactamente la asignacion de tipos del upstream.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La model card menciona verificacion por tensor mediante blake2b para el build IQ3_S, lo que aporta trazabilidad sobre que tensores cambiaron. Los tags incluyen referencias a dos articulos (arxiv:2604.18556 y arxiv:2605.00649), presumiblemente relacionados con GSQ y RCO, aunque no se detalla su contenido.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidades multimodales de entrada.
- Razonamiento de varios pasos y contexto largo gracias a la ventana de 262K tokens.
- Soporte de conversacion y formato instructivo (tag "conversational").
- Capacidades multilingues limitadas a ingles y chino.
- Orientado a red-teaming y a la generacion sin rechazos por la abliteration aplicada.
- Compatibilidad con endpoints (tag "endpoints_compatible") y con llama-cpp.
- No se documenta explicitamente soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo, al carecer de la direccion de rechazo, permite generar respuestas que un modelo alineado bloquearia, lo que resulta util para probar filtros y sistemas de moderacion en entornos controlados.
- Analisis de documentos extensos: con 262K tokens de contexto puede procesar informes, contratos o bases de codigo completas en una sola pasada, manteniendo coherencia entre secciones.
- Investigacion sobre abliteration: sirve para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento y al rendimiento en tareas neutras, comparando con el modelo base.
- Despliegue local en estaciones de trabajo: los builds Q2_0 (38,0 GB) e IQ3_S (55,1 GB) permiten ejecucion con llama.cpp en equipos con suficiente VRAM o RAM, sin depender de servicios en la nube.
- Generacion de contenido en ingles y chino: util para aplicaciones bilingues que requieran respuestas sin restricciones tematicas en esos dos idiomas.
- Experimentacion multimodal: el pipeline image-text-to-text permite probar tareas de descripcion de imagenes o respuesta a preguntas visuales, aunque la informacion sobre el alcance real de la vision es limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el build Q2_0 ocupa 38,0 GB y el IQ3_S 55,1 GB; los niveles IQ3_XXS e IQ2_XS se situan entre ambos, por lo que se requiere al menos 40-60 GB de memoria para cargar el modelo completo.
- GPU recomendadas: A100 de 80 GB, H100 de 80 GB o configuraciones multigpu (por ejemplo, dos RTX 4090 de 24 GB) para los builds de mayor tamano.
- En GPU de consumo: una RTX 4090 de 24 GB no puede alojar el modelo completo; seria necesario el offloading a RAM del sistema o el uso de builds parciales, con la consiguiente penalizacion de latencia.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; tambien compatible con endpoints segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | 176,9 B (MoE) | 262K | Apache 2.0 | GGUF | Variante abliterated, sin benchmarks publicados |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 176,9 B (MoE) | 262K | Apache 2.0 | GGUF | Modelo base alineado, misma cuantizacion |
| Modelos Qwen de contexto largo comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de alternativas en la informacion |

## Limitaciones y advertencias
- La abliteration elimina la direccion de rechazo, lo que incrementa el riesgo de generar contenido danino, ofensivo o inseguro; no es apto para produccion sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en contextos largos y en tareas de razonamiento abierto.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineacion conlleva riesgos legales y reputacionales que deben evaluarse.
- Los builds GGUF de gran tamano requieren hardware especializado; el offloading degrada notablemente la latencia.
- No se dispone de informacion sobre los parametros activos del MoE ni sobre el rendimiento real en benchmarks, lo que dificulta la comparacion objetiva.
- La model card esta mayoritariamente en ingles y la documentacion en chino; la informacion tecnica sobre entrenamiento es escasa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/PizzaS12/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- Articulo referenciado (GSQ/RCO): https://arxiv.org/abs/2604.18556
- Articulo referenciado (GSQ/RCO): https://arxiv.org/abs/2605.00649
