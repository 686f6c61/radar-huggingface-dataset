# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2000.5308 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de los pesos correspondientes al paso 2.000 de un entrenamiento planificado de 5.308 pasos, dentro de una ejecución denominada NR_RUN=srralfmemos2, con brazo experimental "MemoSim" y rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agentes basados en texto) con una estrategia de memoria o simulación de experiencias imaginadas.

El modelo hereda la arquitectura y el tamano del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.606 millones de parametros (3,6 mil millones), con licencia llama3.2 y pesos en formato safetensors. No se trata de un modelo nuevo desde cero, sino de un artefacto de investigacion que documenta un punto intermedio de un proceso de entrenamiento, por lo que su interes es fundamentalmente experimental y reproducible, no de produccion.

Es relevante ahora porque ejemplifica una practica creciente en investigacion open source: publicar checkpoints intermedios con metadatos de reproducibilidad (hashes de dataset, commit de git, configuracion exacta en la carpeta resume/). Sin embargo, la informacion publica es muy escasa: no hay model card descriptiva, no se declaran idiomas, no hay benchmarks ni pipeline definido, y el propio autor indica que solo se suben pesos, manteniendo el estado del optimizador en la maquina de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el fine-tuning no lo declara) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, tal como se distribuye en la familia Llama 3.2. Este checkpoint no modifica la arquitectura, solo los pesos tras un proceso de ajuste fino supervisado o de preferencias (el nombre incluye "ILSR", que podria corresponder a una variante de aprendizaje por refuerzo o imitacion, aunque no se detalla en la informacion disponible).

El entrenamiento se ejecuto con tamano de lote 16 (bs16) y un esquema total de 5.308 pasos, del cual se publica el paso 2.000. El brazo experimental se denomina "MemoSim", lo que sugiere el uso de memoria simulada o experiencias imaginadas, probablemente en el contexto de tareas de agente en ALFWorld. La carpeta resume/ del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. No se declaran innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso y potencial uso en entornos de agente, dado el contexto ALFWorld del entrenamiento.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingues heredadas del modelo base (no declaradas explicitamente para este fine-tuning).
- Posible especializacion en tareas de memoria y simulacion de experiencias (brazo MemoSim), aunque no se documenta el alcance exacto.
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion en agentes de texto: el checkpoint puede usarse para reproducir experimentos de ALFWorld y comparar el efecto del brazo MemoSim frente a otras variantes de entrenamiento.
- Estudio de checkpoints intermedios: util para analizar como evoluciona el comportamiento de un modelo a lo largo de un schedule de 5.308 pasos, comparando el paso 2.000 con el modelo base y con el checkpoint final.
- Reproducibilidad de experimentos: la carpeta resume/ permite reconstruir la configuracion exacta (hashes de dataset, commit de git) para validar resultados en entornos de investigacion.
- Evaluacion de estrategias de memoria simulada: permite medir si la simulacion de experiencias mejora el rendimiento en tareas de planificacion y navegacion en entornos textuales.
- Fine-tuning posterior controlado: al partir de un checkpoint ya ajustado, se puede continuar el entrenamiento con datos propios para tareas de agente especificas, siempre respetando la licencia llama3.2.
- Docencia y formacion: sirve como ejemplo practico de publicacion de artefactos de investigacion con metadatos de reproducibilidad en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 8-10 GB en total).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,6-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para experimentacion en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB) y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (requiere conversion a GGUF, no publicada), asi como transformers con accelerate.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para este checkpoint. Frente al modelo base, este fine-tuning no declara mejoras medibles; frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.308), por lo que su rendimiento puede ser inferior al de un modelo completamente entrenado.
- No se publican benchmarks, evaluaciones ni ejemplos de uso, lo que impide validar su calidad.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama-3.2-3B-Instruct, sin mitigaciones documentadas.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; es necesario revisar los terminos antes de cualquier despliegue en produccion.
- El autor indica que solo se suben pesos y que el estado del optimizador permanece en la maquina de entrenamiento, lo que limita la reanudacion exacta del entrenamiento desde este checkpoint.
- No hay variantes cuantizadas publicadas (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente requiere conversion propia.
- El pipeline no esta definido y el repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
