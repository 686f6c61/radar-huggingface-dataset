# richardyoung/gemma-4-31B-it-ARA-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-ARA-heretic-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de Gemma 4 de 31B parametros (30.697.345.596 parametros reales), publicado por el usuario richardyoung en Hugging Face. El modelo base es `richardyoung/gemma-4-31B-it-ARA-heretic`, una variante "heretic" (abliterated/uncensored) del Gemma 4 31B instruction-tuned, es decir, un ajuste orientado a eliminar los rechazos de contenido del modelo original mediante tecnicas de abliteration.

La relevancia de esta publicacion es doble: por un lado, ofrece el modelo en formato GGUF con cuantizaciones generadas mediante imatrix, lo que permite ejecutarlo en llama.cpp y Ollama; por otro lado, al tratarse de una variante "uncensored", esta pensada para investigacion sobre alineamiento, refusal behaviour y evaluacion de sesgos. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La licencia declarada es Apache 2.0, el idioma soportado declarado es ingles y el repositorio ocupa 115,1 GB, lo que refleja la presencia de multiples niveles de cuantizacion del modelo de 31B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, segun modelo base); detalles exactos no disponibles |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante de 31B parametros, aunque la informacion proporcionada no detalla la configuracion interna (numero de capas, dimensiones, atencion, etc.). El modelo base es un instruction-tuned ("it") sobre el que se ha aplicado un proceso de "heretic"/abliteration, una tecnica que modifica los pesos para suprimir la direccion de activacion asociada al rechazo de peticiones, reduciendo la tasa de refusals sin reentrenamiento completo.

La publicacion GGUF aplica cuantizacion con imatrix (importance matrix), un metodo que calibra la cuantizacion usando un corpus de calibracion para preservar mejor la calidad en bits bajos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO en el modelo base. El autor declara la etiqueta "research", lo que sugiere un uso orientado a experimentacion mas que a produccion.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredadas del Gemma 4 instruction-tuned.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Gemma; sin confirmacion especifica en la informacion disponible).
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo alineado rechazaria.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp y Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-step: no disponible.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y refusal behaviour: el modelo permite estudiar como varian las tasas de rechazo tras abliteration, comparando respuestas con el Gemma 4 original en el mismo conjunto de prompts.
- Evaluacion de sesgos y seguridad: util para red teams que necesitan un modelo con menor resistencia a generar contenido sensible y medir la eficacia de filtros externos.
- Despliegue local en estaciones de trabajo: al estar en GGUF, se puede ejecutar en llama.cpp u Ollama sobre hardware consumer de gama alta, sin depender de APIs.
- Prototipado rapido de asistentes conversacionales en ingles: integrable via Ollama para pruebas de UX antes de decidir un modelo de produccion.
- Generacion de texto creativo sin restricciones de contenido: escenarios de escritura de ficcion que requieren tematicas adultas o controvertidas, con revision humana posterior.
- Benchmarking de cuantizaciones: el repositorio incluye varias cuantizaciones imatrix, lo que permite medir la degradacion de calidad entre niveles en tareas concretas.
- Fine-tuning y destilacion: el modelo base en safetensors sirve como punto de partida para ajustes especificos, y la version GGUF para inferencia del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 el modelo de 31B requiere aproximadamente 62 GB de VRAM; en cuantizaciones GGUF de 8 bits en torno a 33-35 GB; en 4 bits en torno a 18-20 GB. Estas cifras son estimaciones por tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB o H100 para FP16; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 4-5 bits; configuraciones multi-GPU para 8 bits.
- Cabe en GPU consumer: si, en cuantizaciones de 4 bits (Q4_K_M y similares) en GPUs de 24 GB, con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-ARA-heretic-GGUF | 30,7B | no disponible | Apache 2.0 | GGUF | Variante abliterated, acceso gated |
| Gemma 4 31B it (original) | ~31B | no disponible | Gemma license (no Apache) | safetensors | Modelo alineado de referencia, con refusals |
| Otras variantes heretic/abliterated de la familia Gemma | variable | no disponible | variable | safetensors/GGUF | Mismo objetivo de reduccion de refusals |

La comparacion con alternativas de otros fabricantes (Llama, Qwen, Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration reduce los rechazos, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; requiere filtros y supervision en cualquier uso real.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la abliteration puede agravar la generacion de afirmaciones no verificadas al reducir la cautela.
- Licencia Apache 2.0 declarada, pero el modelo base deriva de Gemma, cuyos terminos pueden imponer restricciones adicionales; conviene verificar la compatibilidad antes de uso comercial.
- Etiqueta "research": no esta validado para produccion.
- No se dispone de datos de contexto maximo, por lo que no se puede garantizar el manejo de conversaciones largas.
- La cuantizacion GGUF introduce perdida de calidad respecto al modelo en precision completa, especialmente en bits bajos.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-ARA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-ARA-heretic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
