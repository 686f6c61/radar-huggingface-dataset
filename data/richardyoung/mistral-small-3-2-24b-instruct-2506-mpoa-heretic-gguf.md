# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF del modelo Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic, un derivado "abliterated" (sin censura) del Mistral Small 3.2 24B Instruct de Mistral AI, publicado por el usuario richardyoung. El modelo parte de la arquitectura Mistral Small 3.2, un transformer denso de 23.572 millones de parametros, y ha sido modificado mediante la tecnica "heretic" y MPOA (multi-prompt orthogonal ablation) para eliminar los mecanismos de rechazo y alineacion de seguridad del modelo original. El resultado es un modelo orientado a investigacion sobre alineacion, no a uso comercial general.

La relevancia de esta ficha es doble: por un lado documenta una de las variantes "uncensored" mas grandes disponibles en formato GGUF para llama.cpp y Ollama; por otro, sirve como ejemplo de las implicaciones tecnicas y legales de redistribuir derivados de modelos abiertos con la alineacion desactivada. El repositorio tiene acceso restringido (gated) y solo declara soporte para ingles, aunque el modelo base es multilingue.

El modelo esta pensado para ejecucion local en hardware de consumo o estaciones de trabajo con GPU, gracias a la cuantizacion GGUF. No es un modelo apto para produccion en entornos donde se requiera moderacion de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3.2) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion; niveles concretos no disponibles) |
| Idiomas soportados | en (declarado en la model card); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repositorio | 75,5 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Etiquetas | gguf, llama.cpp, ollama, heretic, abliterated, uncensored, imatrix, research |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small 3.2 24B Instruct, un transformer denso con atencion por ventanas deslizantes y atencion completa alternadas, disenado para inferencia eficiente. El modelo original fue entrenado por Mistral AI con datos propietarios y un pipeline de alineacion (SFT y preferencia) que no se detalla en la informacion disponible. Sobre esa base, richardyoung aplico dos tecnicas de ablacion: "heretic", un metodo automatico que busca direcciones en el espacio de activaciones asociadas al rechazo de peticiones, y MPOA (multi-prompt orthogonal ablation), que extiende la ablacion a multiples prompts para eliminar de forma mas robusta el comportamiento de rechazo. El resultado es un modelo que responde a peticiones que el original rechazaria.

No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion del dataset de ablacion ni si hubo RLHF/DPO posterior. La cuantizacion GGUF se genero presumiblemente con llama.cpp e imatrix (la etiqueta lo indica), lo que sugiere cuantizaciones calibradas con un dataset de importancia para preservar calidad en niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento y matematicas a nivel de un modelo de 24B (sin datos de benchmark disponibles en la informacion proporcionada).
- Generacion de codigo y soporte de tool calling / function calling, segun las capacidades del Mistral Small 3.2 original (no verificado en esta variante).
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles.
- Comportamiento "uncensored": responde a peticiones que el modelo alineado rechazaria.
- No se documenta vision, audio ni modo "thinking" explicito en esta variante.
- Compatible con endpoints y con el ecosistema llama.cpp/Ollama.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar que informacion se elimina con la ablacion y como afecta a la calidad general, comparando respuestas con el modelo original.
- Red teaming controlado: util para generar respuestas que un modelo alineado bloquearia y evaluar la robustez de filtros y clasificadores propios.
- Evaluacion de tecnicas de cuantizacion: al ser un GGUF con imatrix, sirve para medir la degradacion de calidad entre niveles de bits en un modelo de 24B.
- Desarrollo de pipelines locales con llama.cpp: integracion en herramientas de escritorio o CLI que requieran un modelo de 24B en formato GGUF sin dependencia de API.
- Pruebas de agentes y tool calling en local: si el modelo base conserva la capacidad de function calling, se puede usar para prototipar agentes sin coste de API.
- Estudio de sesgos y contenido nocivo en entornos academicos: analisis de como la ablacion afecta a la generacion de contenido sensible.
- Benchmarking de hardware: medicion de throughput y latencia de un modelo de 24B cuantizado en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 23,57 B en GGUF ocupa aproximadamente 14-16 GB en Q4_K_M, 18-20 GB en Q5_K_M y 24-26 GB en Q8_0 (estimacion orientativa; no confirmada en la informacion proporcionada).
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5, A100 40 GB o H100 para cuantizaciones altas y contexto largo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con cuantizaciones agresivas (Q3 o inferiores) o descarga parcial a CPU.
- Despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). No se documenta soporte nativo en vLLM o TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Este modelo (Mistral Small 3.2 24B heretic GGUF) | 23,57 B | no disponible | Apache 2.0 | Gated | Variante uncensored en GGUF |
| Mistral Small 3.2 24B Instruct (original) | 24 B | no disponible | Apache 2.0 | Abierto | Modelo alineado de referencia |
| Otras variantes abliterated de Mistral Small | ~24 B | variable | Apache 2.0 | Variable | Segun autor y tecnica de ablacion |
| Modelos densos de 24B comparables (p. ej., Gemma 2 27B) | ~27 B | variable | Licencia propia | Abierto | No es una comparacion directa de rendimiento |

No se dispone de datos de benchmark para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion elimina los rechazos de seguridad, por lo que puede generar contenido nocivo, ofensivo o ilegal. No apto para produccion sin moderacion externa.
- Riesgo elevado de alucinacion y de respuestas incorrectas en temas sensibles, ya que la ablacion puede degradar la coherencia.
- La model card solo declara ingles; el multilingueismo del base no esta garantizado tras la ablacion.
- Licencia Apache 2.0 declarada, pero el uso comercial de una variante sin alineacion puede infringir politicas de plataformas y normativa local; revisar terminos antes de desplegar.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la redistribucion automatica.
- No hay datos publicados de benchmarks ni de calidad tras la cuantizacion; validar antes de cualquier uso serio.
- El repositorio tiene pocas descargas (92) y ningun "like", lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic
- Mistral Small 3.2 (modelo original de Mistral AI): no disponible en la informacion proporcionada
- Paper de "heretic": no disponible en la informacion proporcionada
- Repositorio llama.cpp: no disponible en la informacion proporcionada
