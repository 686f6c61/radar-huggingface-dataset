# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283

## Resumen

`patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint intermedio del entrenamiento: concretamente, los pesos correspondientes al paso 500 de un total de 2.283 pasos, entrenados con un tamano de lote (batch size) de 32. El sufijo "IL" sugiere aprendizaje por imitacion (imitation learning) y "scienceworld" apunta a que el entrenamiento se ha realizado sobre el entorno ScienceWorld, un banco de pruebas de razonamiento cientifico interactivo basado en texto.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.600 millones de parametros, con una ventana de contexto de 128.000 tokens segun las especificaciones oficiales del modelo base. Al ser un fine-tune sobre el modelo Instruct, hereda sus capacidades generales de generacion de texto, razonamiento y seguimiento de instrucciones, aunque el objetivo declarado del ajuste parece ser especializarlo en tareas de razonamiento cientifico y toma de decisiones secuenciales dentro de ScienceWorld.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint de investigacion sin publicacion de benchmarks ni documentacion adicional, con cero descargas y cero "likes" en el momento de la consulta. Resulta util como referencia para quien quiera reproducir o auditar experimentos de imitation learning sobre Llama-3.2-3B en entornos de agentes, pero no es un modelo listo para produccion ni cuenta con validacion publica de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del Llama-3.2-3B-Instruct base; no verificado en este checkpoint) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precision original; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en la model card; el modelo base Llama 3.2 soporta oficialmente 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Meta con aproximadamente 9 billones de tokens y posteriormente ajustado con tecnicas de alineacion (SFT y RLHF/DPO) para seguir instrucciones y rechazar peticiones daninas. El tokenizador es el de Llama 3 con un vocabulario de 128.256 tokens.

Sobre el entrenamiento especifico de este checkpoint la informacion disponible es minima: la model card unicamente indica que son los pesos del paso 500 de un schedule de 2.283 pasos, con batch size 32, y que no se incluye el estado del optimizador. El nombre del repositorio sugiere imitation learning sobre ScienceWorld, pero no se documentan la composicion del dataset, el numero de tokens de entrenamiento, la funcion de perdida, ni si se aplicaron tecnicas adicionales como LoRA, QLoRA o ajuste completo. Tampoco se especifica si el ajuste congela capas o modifica el vocabulario. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y seguimiento de instrucciones: heredadas del Llama-3.2-3B-Instruct base, con capacidad de mantener conversaciones multi-turno.
- Razonamiento cientifico y de sentido comun: el ajuste sobre ScienceWorld apunta a tareas de experimentacion y deduccion en dominios de fisica, quimica y biologia basicas, aunque no hay evaluacion publica que lo confirme.
- Razonamiento multi-paso y toma de decisiones secuenciales: el objetivo declarado del entrenamiento (imitation learning en un entorno interactivo) sugiere esta capacidad, sin garantia empirica.
- Soporte de tool calling / function calling: no documentado en este checkpoint; el Llama-3.2-3B-Instruct base tiene soporte nativo de function calling, pero no se verifica que el fine-tune lo conserve.
- Capacidades multilingues: no documentadas para este checkpoint; el modelo base soporta oficialmente 8 idiomas.
- Modo "thinking" o etiquetas think: no disponible; Llama 3.2 no incorpora modo de razonamiento explicito.
- Vision y audio: no soportados (el modelo es exclusivamente de texto).

## Casos de uso

- Investigacion en imitation learning: utilizar el checkpoint como referencia para reproducir o comparar experimentos de aprendizaje por imitacion sobre Llama-3.2-3B en entornos tipo ScienceWorld, comparando el paso 500 con el checkpoint final del schedule de 2.283 pasos.
- Agentes de razonamiento cientifico en entornos simulados: el modelo puede emplearse como politica de un agente que interactua con ScienceWorld, generando acciones textuales (mezclar sustancias, calentar, medir) y recibiendo observaciones del entorno.
- Evaluacion de checkpoints intermedios: analizar como evoluciona la capacidad de seguir instrucciones y razonar a lo largo del entrenamiento comparando este paso 500 con otros checkpoints del mismo schedule.
- Generacion de explicaciones cientificas para dominios educativos: con supervision adicional, podria adaptarse a la generacion de explicaciones paso a paso de experimentos sencillos, aunque requiere validacion por expertos.
- Prototipado de pipelines de agentes con contexto largo: gracias a los 128.000 tokens de contexto del modelo base, puede probarse en tareas que requieran mantener un historial extenso de interacciones, siempre con validacion empirica previa.
- Base para fine-tunes posteriores: al ser un checkpoint intermedio con licencia Llama 3.2, puede servir como punto de partida para ajustes adicionales en dominios cientificos o de agentes, aunque su rendimiento no esta validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (FP16/BF16): aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB de VRAM para contextos cortos.
- Cuantizacion a 8 bits: alrededor de 3,6-4 GB de pesos, apto para GPUs consumer de 8 GB.
- Cuantizacion a 4 bits: alrededor de 2-2,5 GB de pesos, apto para GPUs de 6-8 GB (RTX 3060, RTX 4060, etc.).
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en produccion con contexto largo; RTX 4090 (24 GB) para desarrollo y pruebas; RTX 3090/4080 para inferencia cuantizada.
- Cabe en GPU consumer: si, en configuraciones cuantizadas (4 u 8 bits) en GPUs de 8 GB o mas; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF, no incluida en el repo), Transformers con bitsandbytes para carga cuantizada.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283 | 3,6 B | 128.000 (heredado) | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con evaluacion publica y soporte de tool calling |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (ampliable) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento multilingue |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face | Alternativa con licencia permisiva y fuerte enfoque en razonamiento |

## Limitaciones y advertencias

- Ausencia total de evaluacion publica: no hay benchmarks, ni comparaciones, ni descripcion del dataset de entrenamiento; el rendimiento real es desconocido.
- Checkpoint intermedio: al ser el paso 500 de 2.283, es probable que el modelo no haya convergido y su calidad sea inferior a la del checkpoint final del mismo experimento.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros, especialmente en tareas de razonamiento cientifico donde puede inventar procedimientos o resultados.
- Sesgos: hereda los sesgos del corpus de preentrenamiento de Llama 3.2 y del dataset de imitation learning, no documentado; no se ha realizado una evaluacion de sesgos para este checkpoint.
- Limitaciones de idioma: la model card no declara idiomas soportados; el ajuste podria haber degradado el multilingueismo del modelo base si el dataset era solo en ingles.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (incluida la obligacion de nombrar el modelo "Llama" en productos derivados y restricciones para empresas con mas de 700 millones de usuarios mensuales); es necesario revisar los terminos antes de cualquier despliegue comercial.
- Uso en produccion no recomendado: sin validacion empirica ni documentacion del proceso de entrenamiento, no deberia desplegarse en entornos productivos sin una evaluacion exhaustiva previa.
- Repositorio sin mantenimiento aparente: cero descargas y cero "likes" en la fecha de consulta, sin issues ni discusiones que aporten informacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld (referencia del dominio del ajuste): https://github.com/allenai/scienceworld
