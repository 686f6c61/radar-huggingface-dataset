# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de los pesos correspondientes al paso 1.500 de un entrenamiento planificado de 5.308 pasos, dentro de una ejecución experimental denominada NR_RUN=srralfmemo, brazo MemoSim, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agente textual) con una estrategia de memoria simulada (MemoSim) y batch size 16.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: 3.606.752.256 parametros segun los pesos en safetensors, lo que lo situa en la categoria de modelos pequenos aptos para hardware de consumo. No obstante, al ser un checkpoint intermedio de un experimento de investigacion, no dispone de model card descriptiva, pipeline declarado, idiomas documentados ni resultados de evaluacion publicados. Su interes es fundamentalmente para reproducibilidad de experimentos de ajuste fino sobre tareas de agente, no como modelo listo para produccion.

La relevancia actual del modelo es limitada y acotada al contexto de investigacion en el que se genera: sirve como evidencia intermedia de un proceso de entrenamiento concreto y como punto de partida para quien quiera reproducir o continuar dicho experimento. Cualquier uso en produccion requeriria una evaluacion propia, dado que no hay datos publicados sobre su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Llama-3.2-3B-Instruct es 128.000 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.500 de 5.308 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama-3.2-3B-Instruct, con normalizacion RMSNorm, activacion SwiGLU y atencion con RoPE, tal como corresponde a la familia Llama 3.2. No se introducen modificaciones arquitectonicas documentadas: el ajuste fino se aplica sobre los pesos del modelo base sin cambios estructurales conocidos.

En cuanto al entrenamiento, la model card indica que se trata del paso 1.500 de un schedule de 5.308 pasos, con batch size 16, dentro de una ejecucion identificada como srralfmemo, brazo MemoSim, en la rama repro/srreal del repositorio imagined-experience. El nombre sugiere un entrenamiento orientado a tareas de agente en entornos tipo ALFWorld con una componente de memoria simulada. No se documentan el numero total de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad, pero estos detalles no se recogen en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones, presumiblemente conservados del ajuste instruct del modelo base (no verificado en este checkpoint).
- Posible especializacion en tareas de agente textual propias de ALFWorld, segun sugiere el nombre del experimento (no confirmado por evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: plausible por el contexto del entrenamiento, pero no documentado ni evaluado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Reproduccion de experimentos de ajuste fino: el checkpoint permite retomar o comparar el estado del entrenamiento en el paso 1.500 frente a otros pasos del mismo schedule, gracias a la carpeta `resume/` con configuracion y hashes.
- Investigacion en agentes textuales: el modelo puede emplearse como punto de partida para estudiar estrategias de memoria simulada (MemoSim) en entornos tipo ALFWorld, comparando su comportamiento con el modelo base.
- Ablaciones controladas: al ser un checkpoint intermedio, sirve para medir el efecto del numero de pasos de entrenamiento sobre el rendimiento en tareas de agente.
- Generacion de texto en entornos de bajo recursos: con 3,6 mil millones de parametros, puede ejecutarse en GPUs de consumo para pruebas exploratorias de generacion.
- Base para ajustes posteriores: puede servir como inicializacion para nuevos fine-tunings especificos, aunque sin garantias de calidad por falta de evaluacion.
- Docencia y divulgacion: util para ilustrar el ciclo de vida de un entrenamiento experimental y la publicacion de checkpoints intermedios en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en FP16 (3,6 mil millones de parametros), y en torno a 2-3 GB en cuantizacion de 4 bits, aunque no se ofrecen pesos cuantizados en el repositorio.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en FP16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se proporcionan conversiones pregeneradas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin evaluacion publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: representa el paso 1.500 de 5.308, por lo que su rendimiento puede estar por debajo del modelo completamente entrenado.
- Ausencia de evaluacion: no hay benchmarks ni metricas publicadas que respalden su calidad.
- Model card minima: no se documentan idiomas, pipeline, datos de entrenamiento ni composicion del dataset.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la falta de evaluacion especifica.
- Sesgos: no documentados, pero heredados previsiblemente del modelo base y de los datos de ajuste.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de cualquier despliegue.
- Sin garantias para produccion: al ser un experimento de investigacion con 0 descargas y 0 likes, no hay evidencia de uso en entornos reales.
- Idiomas: no confirmados; el modelo base soporta varios idiomas, pero el ajuste fino podria haber alterado esta capacidad sin documentarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
