# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.94.94

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.94.94 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un proceso de entrenamiento de 94 pasos, con batch size 32, dentro de un pipeline experimental denominado "imagined-experience" alojado en el repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal, brazo "IL", run NR_RUN=srrtcil1p). El nombre del modelo sugiere un entrenamiento orientado a tareas de "textcraft", presumiblemente generacion o manipulacion de texto estructurado.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros totales confirmados por los pesos en safetensors. Al estar construido sobre Llama-3.2-3B-Instruct, conserva las capacidades base del modelo original de Meta: generacion de texto, razonamiento, codigo y soporte multilingue, aunque el ajuste fino puede haber alterado estos comportamientos.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva mas alla de metadatos minimos, y sin informacion publicada sobre el dataset de entrenamiento, los objetivos o los resultados. Es util como referencia para quienes sigan el repositorio "imagined-experience" del autor, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma que el fine-tuning lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 94 de 94 (schedule completo) |
| Batch size | 32 |
| Run / brazo | NR_RUN=srrtcil1p, arm IL, branch repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y las innovaciones propias de la familia Llama 3.2, incluida la comparticion de embeddings de entrada y salida en el modelo de 3B. El fine-tuning se realizo sobre esta base, segun el nombre del modelo, con batch size 32 y un schedule de 94 pasos completado (el checkpoint corresponde al paso 94 de 94). El autor indica que los pesos publicados son solo los del modelo, manteniendo el estado del optimizador en la maquina de entrenamiento, y que el directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF, DPO o SFT supervisado, ni sobre hiperparametros como la tasa de aprendizaje o el tipo de precision. El nombre "textcraft" y el repositorio "imagined-experience" sugieren un experimento de investigacion sobre generacion de texto, pero no hay documentacion publica que lo confirme. Tampoco se detalla ninguna innovacion tecnica especifica del fine-tuning.

## Capacidades

- Generacion de texto autoregresiva, heredada de Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, presumiblemente conservados del modelo base, aunque no verificados tras el fine-tuning.
- Generacion de codigo, capacidad presente en el modelo base pero no confirmada en este checkpoint.
- Capacidades multilingues del modelo base (Llama 3.2 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), sin confirmacion de que el fine-tuning las preserve.
- Soporte de tool calling y function calling: no disponible (no documentado para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible (el modelo base de 3B es solo texto).

## Casos de uso

- Investigacion sobre fine-tuning de Llama 3.2 3B: el checkpoint permite reproducir o analizar el efecto de 94 pasos de entrenamiento con batch size 32 sobre el modelo base, util para estudiar dinamicas de ajuste fino a corto plazo.
- Experimentos de "textcraft": si el nombre del modelo refleja el objetivo, podria emplearse en tareas de generacion o transformacion de texto estructurado, aunque sin benchmarks publicados no hay garantia de mejora sobre la base.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio con licencia llama3.2, puede servir como inicializacion para nuevos fine-tunings en entornos de investigacion.
- Reproducibilidad de experimentos: el directorio `resume/` con configuracion, hashes de dataset y commit de git facilita la replicacion del entrenamiento por parte de otros investigadores.
- Evaluacion comparativa de checkpoints: util para comparar el comportamiento del paso 94 frente al modelo base o frente a otros brazos del mismo run (arm IL) en tareas de texto.
- Docencia y demostraciones sobre pipelines de entrenamiento: sirve como ejemplo de publicacion de checkpoints intermedios con metadatos de reproducibilidad.

No se recomienda su uso en produccion ni en aplicaciones de cara al usuario sin una evaluacion previa, dado que no hay datos de rendimiento ni de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones teoricas, no hay cuantizaciones publicadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para fp16 con contexto limitado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en tarjetas con 8 GB si se cuantiza (requiere convertir los pesos, ya que no se publican GGUF).
- Opciones de despliegue: vLLM, TGI o transformers para pesos safetensors; llama.cpp u Ollama requeririan conversion manual a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.94.94 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft, licencia MIT |

La comparativa se limita a parametros y licencia porque no hay datos de rendimiento publicados para este checkpoint. El modelo base Llama-3.2-3B-Instruct es la referencia natural, y las alternativas Qwen2.5-3B y Phi-3.5-mini ofrecen licencias mas permisivas (Apache 2.0 y MIT) que la licencia llama3.2, que impone restricciones de uso comercial.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos que permitan afirmar que el fine-tuning mejora o degrada las capacidades del modelo base.
- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B Instruct, no evaluados en este checkpoint.
- Riesgo de alucinacion: presente en el modelo base y potencialmente alterado por el fine-tuning, sin medicion disponible.
- Limitaciones de contexto e idioma: no documentadas; el fine-tuning podria haber reducido la ventana de contexto efectiva o el soporte multilingue del modelo base.
- Restricciones de licencia: la licencia llama3.2 permite uso comercial con condiciones (atribucion "Built with Llama", limite de 700 millones de usuarios mensuales, etc.), pero el autor no aporta informacion adicional sobre terminos.
- Checkpoint intermedio: aunque el schedule de 94 pasos esta completo, no hay evidencia de que el modelo este convergido o listo para uso practico.
- Cero adopcion: 0 descargas y 0 likes indican que no ha sido validado por la comunidad.
- Reproducibilidad limitada: la configuracion y los hashes estan en `resume/`, pero no se detalla el dataset ni el objetivo de entrenamiento en la model card.
- No hay cuantizaciones publicadas, lo que limita el despliegue en hardware de consumo sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-pass1_IL.94.94
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
