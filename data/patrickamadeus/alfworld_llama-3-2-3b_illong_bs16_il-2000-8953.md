# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953

## Resumen

alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 2.000 de un entrenamiento planificado a 8.953 pasos, dentro de un brazo experimental denominado "IL" (probablemente imitation learning) del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal. El nombre del modelo sugiere que el entrenamiento se realizo sobre el entorno ALFWorld, un benchmark de tareas de agente basadas en texto en el que un modelo debe navegar por entornos domesticos simulados y manipular objetos siguiendo instrucciones en lenguaje natural.

El modelo hereda la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only de 3.606.752.256 parametros (segun los pesos en safetensors), con una ventana de contexto de 128.000 tokens en el modelo base. No obstante, la model card es extremadamente escasa: no detalla la composicion del dataset de ajuste, hiperparametros, ni resultados de evaluacion. El repositorio ocupa 7,2 GB e incluye unicamente los pesos (sin estado del optimizador), junto con un directorio `resume/` que contiene la configuracion exacta de entrenamiento, hashes del dataset y el commit de git.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion reproducible, no de un modelo listo para produccion. Resulta util para quienes quieran reproducir o auditar el experimento de ajuste con imitation learning sobre ALFWorld, o para estudiar el efecto de checkpoints intermedios en tareas de agente. No dispone de descargas ni likes en el momento de la consulta, y no se ha publicado pipeline ni informacion sobre idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se incluyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activaciones SwiGLU, entrenado originalmente por Meta con datos multilingues y ajustado con RLHF y DPO para seguir instrucciones. Sobre esa base, patrickamadeus aplico un ajuste fino adicional cuyo brazo experimental se denomina "IL" (probablemente imitation learning) y cuyo nombre de ejecucion es `srralfillong` con batch size 16. El checkpoint publicado corresponde al paso 2.000 de un total de 8.953 pasos, por lo que no es un modelo final sino un estado intermedio del entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RL adicionales. El nombre del modelo y el repositorio `imagined-experience` apuntan a un experimento de aprendizaje por imitacion sobre el entorno ALFWorld, pero la model card no confirma esta hipotesis ni aporta metricas. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Generacion de texto y seguimiento de instrucciones: heredadas del modelo base Llama-3.2-3B-Instruct, aunque el ajuste fino puede haber alterado o estrechado estas capacidades hacia el dominio de agente.
- Razonamiento multi-paso orientado a tareas de agente: el entrenamiento en el brazo "IL" sugiere especializacion en imitacion de trayectorias de accion en entornos simulados (tipo ALFWorld), aunque no se documenta explicitamente.
- Posible soporte de tool calling y function calling: el modelo base lo soporta, pero no se confirma que el fine-tune lo preserve.
- Capacidades multilingues: no declaradas; el modelo base es multilingue, pero la model card no especifica idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles. Llama-3.2-3B-Instruct es un modelo solo de texto; no se documenta ninguna capacidad adicional.
- No se documenta soporte de agentes multi-paso fuera del entorno de entrenamiento ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de experimentos de imitation learning: el checkpoint permite reanudar o auditar el entrenamiento en el paso 2.000, comparando el comportamiento intermedio con el modelo base y con el checkpoint final. Es adecuado porque el repositorio incluye la configuracion exacta y los hashes del dataset en `resume/`.
- Investigacion sobre checkpoints intermedios: util para estudiar como evoluciona la politica de un agente a lo largo del entrenamiento (paso 2.000 de 8.953) en tareas de manipulacion de objetos en entornos textuales.
- Evaluacion en ALFWorld: si el fine-tune esta efectivamente orientado a ALFWorld, puede emplearse para medir la tasa de exito en tareas de navegacion y manipulacion de objetos, aunque no se publican resultados.
- Generacion de trayectorias sinteticas para data augmentation: el modelo puede producir secuencias de acciones plausibles en entornos domesticos simulados, que luego se filtran y reutilizan en otros pipelines de entrenamiento.
- Baseline en comparativas de ajuste fino: sirve como referencia para comparar tecnicas de imitation learning frente a RL o SFT puro sobre Llama-3.2-3B-Instruct.
- Prototipado de agentes textuales en entornos controlados: por su tamano (3,6B parametros) puede desplegarse en una sola GPU consumer para pruebas de integracion con frameworks de agentes, siempre que se acepte la falta de garantias de calidad.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas generales sin una evaluacion previa, dado que es un checkpoint intermedio de un experimento de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits (si se generan pesos GGUF a partir de los safetensors), alrededor de 2,5-3 GB. No se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues con contexto largo (hasta 128.000 tokens del modelo base); RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16 con contextos moderados.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090 y equivalentes, siempre que se use cuantizacion o contextos reducidos.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), y transformers con accelerate. No se proporcionan configuraciones oficiales.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa del modelo base de 3B, en una RTX 4090 se pueden esperar decenas de tokens por segundo en FP16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953 | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de un fine-tune experimental |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, ajustado con RLHF/DPO |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (hasta 128k en variantes) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento multilingue |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia MIT y contexto largo |

La comparativa se limita a parametros, contexto y licencia porque no hay datos de rendimiento publicados para el modelo evaluado. El checkpoint de patrickamadeus no es directamente comparable en calidad con los modelos base o alternativas, ya que representa un estado intermedio de entrenamiento y no un modelo final optimizado.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 8.953): no ha completado el entrenamiento previsto, por lo que su calidad y estabilidad no estan garantizadas.
- No se publican resultados de evaluacion ni metricas de ALFWorld u otras tareas, lo que impide verificar su rendimiento real.
- La model card es minima: no detalla dataset, hiperparametros, composicion de datos ni tecnicas de alineacion, lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinacion y de degeneracion en tareas fuera del dominio de entrenamiento, especialmente si el fine-tune ha estrechado la distribucion hacia trayectorias de agente.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama-3.2-3B-Instruct, que no se detallan en la informacion disponible.
- Limitaciones de idioma: no se declaran idiomas soportados; el ajuste fino podria haber reducido el multilingueismo del modelo base.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, atribucion y politicas de uso aceptable; es necesario revisar el texto completo antes de un despliegue en produccion.
- No dispone de cuantizaciones oficiales ni de pipeline declarado, por lo que su integracion requiere trabajo adicional de conversion y validacion.
- No apto para produccion sin una evaluacion exhaustiva previa: 0 descargas y 0 likes indican que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (benchmark de referencia, no enlazado en la model card): no disponible en la informacion proporcionada.
