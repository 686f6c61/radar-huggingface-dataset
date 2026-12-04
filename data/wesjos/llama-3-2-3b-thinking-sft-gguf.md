# wesjos/Llama-3.2-3B-Thinking-SFT-GGUF

## Resumen

Llama-3.2-3B-Thinking-SFT-GGUF es la distribucion en formato GGUF del modelo wesjos/Llama-3.2-3B-Thinking-SFT, un ajuste fino supervisado (SFT) de parametros completos sobre el checkpoint base Llama-3.2-3B de Meta. El modelo ha sido entrenado para razonar dentro de etiquetas think antes de emitir la respuesta final, un patron similar al de los modelos de razonamiento tipo DeepSeek-R1. Lo publica el usuario wesjos y la conversion a GGUF se ha realizado con Unsloth.

La relevancia de esta ficha esta en que ofrece un modelo de razonamiento de 3.212 millones de parametros en cuantizaciones ligeras (entre 2,02 GB y 3,42 GB), lo que permite ejecutarlo en GPU de consumo y en CPU mediante llama.cpp. No se trata de un modelo de frontera, sino de una pieza practica para experimentar con decodificacion de razonamiento en entornos con recursos limitados.

El modelo es solo SFT, sin etapa de RL posterior, y esta orientado a texto en ingles y chino. La licencia heredada es Llama 3.2 Community License, con la advertencia explicita del autor de que el corpus de entrenamiento incluye fuentes no comerciales, por lo que el uso queda restringido a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste SFT de parametros completos |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Llama 3.2 Community License; uso no comercial segun el autor |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Llama-3.2-3B, un transformer decoder-only con atencion causal estandar, y se ha sometido a un ajuste fino supervisado de parametros completos (no LoRA) para inducir un comportamiento de razonamiento explicito. El modelo abre un bloque de etiquetas think, desarrolla el razonamiento y despues escribe la respuesta final. La model card indica que se trata de un modelo solo SFT, sin etapa de RL, y que se ha convertido a GGUF con Unsloth.

Un detalle tecnico relevante es la gestion de los tokens de razonamiento: los tokens de apertura y cierre de think son tokens USER_DEFINED con identificadores 128002 y 128003, y solo existen en esta conversion. El autor advierte de que no debe servirse con los ficheros de tokenizer estandar de Llama 3.2, porque el modelo emitiria el texto literal de las etiquetas en lugar de tokens especiales. El GGUF incluye la plantilla de chat y debe ejecutarse con la opcion jinja activada. Tambien se ha ajustado el comportamiento del token BOS para compatibilidad con GGUF. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto.
- Razonamiento explicito en bloque think antes de la respuesta final.
- Soporte bilingue ingles y chino.
- Compatible con endpoints OpenAI a traves de llama-server, con separacion automatica del razonamiento en el campo reasoning_content.
- Inferencia en CPU y GPU mediante llama.cpp.
- Capacidad de desactivar el razonamiento en despliegues con transformers o vLLM (segun la model card del modelo padre).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Experimentacion con razonamiento en hardware de consumo: el modelo cabe en GPU con 4-6 GB de VRAM en Q4_K_M y permite estudiar el patron de decodificacion con etiquetas think sin infraestructura dedicada.
- Prototipado de asistentes conversacionales bilingues en/zh: la ventana de contexto y el formato de chat permiten construir dialogos multi-turno en llama.cpp con llama-server y una API compatible con OpenAI.
- Investigacion sobre SFT de razonamiento: al ser un ajuste de parametros completos sobre Llama-3.2-3B, sirve como referencia para comparar estrategias de entrenamiento de razonamiento en modelos pequenos.
- Evaluacion de pipelines de razonamiento separado: el flag reasoning-format deepseek de llama-server permite separar el bloque de razonamiento de la respuesta final, util para medir latencia y calidad del razonamiento por separado.
- Despliegue en entornos sin GPU: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecucion en CPU con llama-cli, adecuado para pruebas offline o entornos embebidos.
- Docencia y demos: el tamano reducido y la licencia de investigacion no comercial lo hacen apto para talleres y demostraciones sobre decodificacion de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, 3-3,5 GB en Q5_K_M y 4-4,5 GB en Q8_0, considerando pesos mas overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; RTX 3060, RTX 4060, RTX 4090 y A100/H100 son compatibles sobradamente.
- Cabe en GPU de consumo: si, en la mayoria de GPU modernas con 6 GB o mas; en Q4_K_M puede ejecutarse incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama mediante importacion del GGUF, y vLLM o transformers para el modelo padre en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-3B-Thinking-SFT-GGUF | 3.212 M | no disponible | si (etiquetas think) | Llama 3.2, no comercial | GGUF |
| Llama-3.2-3B-Instruct | 3.212 M | 128K (segun Meta) | no | Llama 3.2 Community | safetensors, GGUF |
| Qwen2.5-3B-Instruct | 3.090 M | 32K (segun Qwen) | no | Apache 2.0 | safetensors, GGUF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.780 M | 128K (segun DeepSeek) | si (etiquetas think) | MIT | safetensors, GGUF |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- Modelo solo SFT, sin etapa de RL: la calidad del razonamiento puede ser inferior a la de modelos entrenados con RL sobre el mismo base.
- Riesgo de alucinacion inherente a un modelo de 3B; no apto para tareas de alta precision sin verificacion.
- El razonamiento esta activado por defecto y consume contexto adicional; hay que presupuestar tokens para el bloque think.
- No debe servirse con los ficheros de tokenizer estandar de Llama 3.2: los tokens de razonamiento solo existen en esta conversion.
- Licencia Llama 3.2 Community con restriccion adicional del autor: el corpus de entrenamiento incluye fuentes no comerciales, por lo que el uso queda limitado a investigacion no comercial.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- No se documentan capacidades de tool calling, vision ni agentes.
- El ajuste del token BOS para compatibilidad GGUF puede introducir diferencias respecto al modelo padre en algunos pipelines.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/wesjos/Llama-3.2-3B-Thinking-SFT-GGUF
- Modelo padre: https://huggingface.co/wesjos/Llama-3.2-3B-Thinking-SFT
- Unsloth: https://github.com/unslothai/unsloth
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B
