# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312

## Resumen

alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del checkpoint indica que se ha entrenado sobre el entorno ALFWorld (un benchmark de tareas de agente en mundos textuales tipo TextWorld), con una configuracion de batch size 16 y una variante identificada como "Shuffled" e "ILSR". Se trata de un checkpoint intermedio: los pesos corresponden al paso 4.500 de un schedule de 5.312 pasos, y solo se publican los pesos, sin el estado del optimizador.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros reales segun los tensores safetensors del repositorio (7,2 GB en total). Al derivar de Llama 3.2 3B Instruct, hereda su ventana de contexto de 128.000 tokens y su tokenizador multilingue, aunque la model card no aporta detalles adicionales sobre el proceso de entrenamiento ni sobre el rendimiento alcanzado.

Su relevancia es acotada: se trata de un artefacto de investigacion para experimentos de agentes sobre ALFWorld, con cero descargas y cero likes en el momento de la consulta, y sin pipeline declarado. No es un modelo de proposito general ni un lanzamiento oficial de Meta; es un checkpoint de trabajo que puede interesar a quien investigue el ajuste de modelos pequenos para tareas de planificacion y manipulacion de objetos en entornos textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tuning de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones GGUF/AWQ/INT8 mediante herramientas externas) |
| Idiomas soportados | no disponible en la model card; el modelo base declara soporte para ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de 128.256 entradas. El checkpoint publicado es un ajuste fino sobre esa base, entrenado durante 4.500 pasos de un schedule total de 5.312, con batch size 16. El nombre del repositorio sugiere que el entrenamiento se realizo sobre ALFWorld, un conjunto de tareas de agente en el que el modelo debe interpretar observaciones textuales y emitir comandos para completar objetivos (por ejemplo, colocar un objeto en un recipiente). Los identificadores "Shuffled" e "ILSR" no se explican en la model card y no hay informacion disponible sobre su significado exacto.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card unicamente indica que se publican los pesos del paso 4.500 sin el estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta. Tampoco se documenta si el ajuste utilizo LoRA, QLoRA o entrenamiento completo; el tamano del repositorio (7,2 GB, coherente con pesos en fp16/bf16 de 3,6B parametros) sugiere pesos completos o fusionados.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas de agente sobre ALFWorld (interpretacion de observaciones y emision de acciones textuales).
- Hereda del modelo base la capacidad de seguir instrucciones conversacionales, aunque el ajuste puede haber desplazado la distribucion hacia el formato de ALFWorld.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 3.2 3B Instruct lo soporta de forma nativa, pero no se ha verificado que se conserve tras el ajuste.
- Razonamiento multi-paso y uso como agente: es el proposito declarado por el nombre del checkpoint (entorno ALFWorld), aunque no hay metricas publicadas.
- Capacidades multilingues: no documentadas para este checkpoint; el modelo base declara ocho idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en agentes textuales: usar el checkpoint como linea base para comparar estrategias de ajuste (por ejemplo, "Shuffled" frente a otras variantes) en tareas de ALFWorld, midiendo tasas de exito por episodio.
- Reproduccion de experimentos: al conocer el paso exacto (4.500 de 5.312) y el batch size (16), permite reproducir curvas de aprendizaje intermedias en estudios de scaling de fine-tuning para agentes.
- Evaluacion de estabilidad de checkpoints intermedios: comparar este checkpoint con el modelo final del mismo schedule para analizar si el rendimiento en ALFWorld satura antes del ultimo paso.
- Generacion de trayectorias sinteticas: emplear el modelo para producir secuencias de acciones en entornos TextWorld que sirvan como datos de entrenamiento o de evaluacion para otros agentes.
- Analisis de olvido catastrofico: medir cuanto del comportamiento instructivo original de Llama 3.2 3B Instruct se conserva tras el ajuste en tareas ajenas a ALFWorld.
- Prototipado de bajo coste en una sola GPU: con 3,6B parametros, el checkpoint cabe en GPUs de consumo (por ejemplo, RTX 4090 en fp16 o RTX 3060 en cuantizacion de 4 bits) para iterar rapidamente en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en fp16/bf16 (coherente con los 3,6B parametros y el tamano del repo); en cuantizacion de 8 bits, unos 4 GB; en 4 bits, unos 2,5-3 GB.
- GPU recomendadas: A100 40 GB o H100 para lotes grandes y contexto largo; RTX 4090 (24 GB) para fp16 con margen amplio; RTX 3090/4080 (16-24 GB) igualmente viables.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion de 4 bits, en GPUs de 8 GB como la RTX 3060 Ti o la RTX 4060.
- Opciones de despliegue: vLLM y TGI para servido en fp16; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repositorio; transformers con accelerate para inferencia directa.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312 | 3,6B | no disponible (base: 128k) | Fine-tuning para ALFWorld | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Instrucciones generales | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | Instrucciones generales | MIT | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque este checkpoint esta especializado en un unico entorno y no se han publicado metricas. Frente a los modelos generalistas de la tabla, la diferencia principal es el proposito (agente ALFWorld frente a instrucciones generales) y la licencia (Llama 3.2 frente a Apache 2.0 o MIT en Qwen y Phi).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en los datos de preentrenamiento de Llama 3.2.
- Riesgo de alucinacion: no evaluado; en tareas de agente, una accion inventada puede romper el episodio, por lo que se recomienda validacion externa del entorno.
- Limitaciones de contexto o idioma: la model card no especifica contexto ni idiomas; el ajuste puede haber degradado el multilingusimo del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales para el titular de la licencia, obligacion de atribucion "Built with Llama" y restricciones de uso aceptable); revisar el texto completo antes de un despliegue en produccion.
- Checkpoint intermedio: corresponde al paso 4.500 de 5.312, no al modelo final; su rendimiento puede ser inferior al del checkpoint completo del mismo experimento.
- Ausencia de estado del optimizador: no se puede reanudar el entrenamiento de forma exacta desde este repositorio.
- Sin pipeline declarado ni descargas: no hay evidencia de validacion por parte de la comunidad; tratarlo como material de investigacion, no como modelo listo para produccion.
- Falta de documentacion: no se explica el significado de "Shuffled" ni "ILSR", lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4500.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
