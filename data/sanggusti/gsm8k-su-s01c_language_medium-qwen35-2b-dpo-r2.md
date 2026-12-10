# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

Este repositorio contiene un ajuste fino por DPO (Direct Preference Optimization) de un modelo de la familia Qwen 3.5, con un total de 1.881.825.088 parametros (aproximadamente 1,88 mil millones). El autor es el usuario de Hugging Face "sanggusti" y el identificador del modelo sugiere que se trata del segundo ciclo de entrenamiento DPO (r2) sobre una variante de Qwen 3.5 de 2B, orientada a tareas de razonamiento matematico en el conjunto de datos GSM8K, con una configuracion de idioma etiquetada como "su" y dificultad "medium" segun la nomenclatura del nombre.

El modelo se publica bajo la libreria transformers y la arquitectura declarada en los tags es `qwen3_5_text`, lo que indica que es un modelo de solo texto (no multimodal) derivado de la arquitectura Qwen 3.5. El pipeline declarado es `text-generation` y los tags incluyen `trl` y `dpo`, lo que confirma que el entrenamiento se realizo con la libreria TRL de Hugging Face aplicando preferencias.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint de investigacion sin descargas ni likes en el momento de la consulta, cuya model card es la plantilla autogenerada por Hugging Face sin rellenar. Por tanto, la mayor parte de los datos tecnicos (datos de entrenamiento, hiperparametros, evaluacion, licencia e idiomas) no estan disponibles y se indican como tal a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | no disponible (el nombre sugiere configuracion "su", sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` incluido en el repositorio. El recuento real de parametros en safetensors es de 1.881.825.088, coherente con un modelo denso de aproximadamente 2B. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto nativa, ya que la model card no rellena la seccion de especificaciones tecnicas.

El entrenamiento declarado es un ajuste por DPO (Direct Preference Optimization) realizado con la libreria TRL, segun los tags `trl` y `dpo`. El nombre del repositorio indica que se parte de un modelo Qwen 3.5 de 2B y que se trata de la segunda ronda de DPO (`r2`) sobre el dataset GSM8K, con una variante de idioma y dificultad etiquetada como `su-s01c_language_medium`. No se especifican el numero de pasos, el tamano del dataset de preferencias, la tasa de aprendizaje, el tipo de precision ni la composicion de los datos de entrenamiento. Tampoco se documenta si hubo una fase previa de SFT antes del DPO.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta preparado para dialogos multi-turno en formato chat.
- Razonamiento matematico: el nombre del repositorio referencia explicitamente GSM8K, por lo que el ajuste DPO esta orientado a mejorar la resolucion de problemas aritmeticos de nivel escolar.
- Razonamiento de un solo paso y multi-paso: al derivar de Qwen 3.5, se espera capacidad de razonamiento encadenado, aunque no se documenta en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el sufijo `su` del nombre no se aclara en la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible; el tag `qwen3_5_text` sugiere que es un modelo de solo texto.

## Casos de uso

- Evaluacion de tecnicas DPO en investigacion: el checkpoint sirve como referencia para comparar el efecto de una segunda ronda de DPO sobre un modelo base de 2B en tareas de aritmetica, usando GSM8K como banco de pruebas.
- Generacion de soluciones paso a paso a problemas de matematicas escolares: el ajuste sobre GSM8K lo hace adecuado para experimentar con cadenas de razonamiento aritmetico en entornos controlados.
- Fine-tuning posterior como punto de partida: al ser un modelo pequeno (1,88B) con pesos en safetensors, se puede usar como base para SFT adicional en dominios especificos con recursos modestos.
- Prototipado de asistentes conversacionales ligeros: el tag `conversational` permite integrarlo en demos de chatbot con transformers y endpoints compatibles.
- Investigacion sobre alineacion y preferencias: util para estudiar como el DPO modifica el comportamiento del modelo respecto al checkpoint base de Qwen 3.5 2B.
- Experimentos de destilacion o comparacion de tamano: sirve como modelo pequeno de referencia frente a variantes mayores de la misma familia en estudios de escalado.
- Despliegue en entornos con GPU de consumo: con 1,88B de parametros, cabe en GPUs consumer para pruebas de inferencia local, siempre que se cuantice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-7 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas con 8 GB o mas en fp16, y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no se publican pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2 | 1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 3.5 2B (modelo base de referencia) | ~2B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54B | 32K (segun model card publica de Qwen) | Apache 2.0 (segun model card publica de Qwen) | Hugging Face |
| SmolLM2 1.7B Instruct | 1,71B | 8K (segun model card publica de SmolLM2) | Apache 2.0 (segun model card publica de SmolLM2) | Hugging Face |

La comparativa es orientativa: los datos del modelo base Qwen 3.5 2B no estan confirmados en la informacion proporcionada, y las filas de Qwen 2.5 y SmolLM2 se incluyen como referencias de la misma categoria de tamano, no como equivalentes exactos.

## Limitaciones y advertencias

- Model card vacia: la mayoria de secciones de la model card son la plantilla autogenerada sin rellenar, por lo que no hay documentacion sobre datos, sesgos ni evaluacion.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; hay que contactar con el autor o asumir riesgo legal.
- Sin validacion publica: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni evaluaciones independientes.
- Riesgo de alucinacion: como cualquier modelo de 2B, la tasa de errores en razonamiento aritmetico y factual puede ser elevada, especialmente fuera del dominio GSM8K.
- Especializacion estrecha: el ajuste DPO sobre GSM8K puede degradar capacidades generales del modelo base (olvido catastrofico) en tareas ajenas a la aritmetica.
- Idioma incierto: el sufijo `su` del nombre no se aclara; no se confirma el soporte de castellano ni de otros idiomas.
- Contexto desconocido: se desconoce la ventana de contexto efectiva, lo que limita su uso en tareas de contexto largo.
- Checkpoint de investigacion: no apto para produccion sin una evaluacion exhaustiva previa y sin claridad sobre la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2
- Paper de DPO (referencia del metodo): https://arxiv.org/abs/2305.18290
- Paper de TRL (libreria de entrenamiento): https://arxiv.org/abs/2005.00700 (referencia generica de la libreria; no confirmado en la informacion)
- Paper de GSM8K: https://arxiv.org/abs/2110.14168 (referencia del dataset; no confirmado en la informacion)
