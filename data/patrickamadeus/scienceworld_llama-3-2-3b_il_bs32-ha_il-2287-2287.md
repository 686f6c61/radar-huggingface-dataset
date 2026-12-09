# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.2287.2287

## Resumen

`patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.2287.2287` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio sugiere que el ajuste se ha realizado sobre ScienceWorld, un entorno de simulacion de tareas cientificas en texto utilizado habitualmente en investigacion de agentes y aprendizaje por refuerzo, con un tamano de lote (bs32) y una variante de entrenamiento identificada por el sufijo `hA_IL`. Se trata, por tanto, de un modelo derivado orientado a experimentacion academica mas que a un lanzamiento de producto.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: 3.606.752.256 parametros en formato safetensors (aproximadamente 3,6 mil millones), pesos en safetensors y licencia Llama 3.2. No se ha publicado informacion adicional sobre el proceso de entrenamiento, los datos exactos ni los hiperparametros en la model card, que es extremadamente escueta y solo declara la licencia y el modelo base.

Su relevancia es limitada fuera del contexto de investigacion: cuenta con 28 descargas y 0 likes en el momento de la consulta, y no incluye pipeline declarado ni idiomas especificados. Resulta util como referencia para quienes trabajen con agentes en entornos simulados o quieran reproducir ajustes sobre Llama-3.2-3B-Instruct, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma que el ajuste lo preserve) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, tal como se define en la familia Llama 3.2. El repositorio contiene unicamente los pesos ajustados en safetensors (7,2 GB de tamano total de repo), sin informacion sobre configuracion de atencion, capas ni dimensiones ocultas mas alla de lo que hereda del modelo original.

No se dispone de datos sobre el proceso de entrenamiento: la model card no especifica numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El nombre del repositorio (`scienceworld`, `IL`, `bs32`, `hA`) sugiere un ajuste mediante imitation learning sobre el entorno ScienceWorld con tamano de lote 32, pero esta interpretacion no esta confirmada por el autor y debe tratarse como una hipotesis basada en la nomenclatura.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones en formato chat, ya que el ajuste parte de la variante Instruct.
- Potencial especializacion en tareas de agentes dentro de entornos simulados de ciencia (ScienceWorld), segun la nomenclatura del repositorio; no verificado.
- Soporte de tool calling / function calling: no confirmado para este ajuste concreto; el modelo base lo soporta parcialmente.
- Capacidades multilingues: no disponibles; el modelo base declara soporte para varios idiomas, pero no se ha documentado para este ajuste.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes sobre ScienceWorld: el modelo puede emplearse como politica o generador de acciones en tareas del entorno ScienceWorld, aprovechando el ajuste especifico si este se confirma. Adecuado por su origen y tamano manejable para experimentos academicos.
- Reproduccion de experimentos de imitation learning: util para comparar curvas de aprendizaje o politicas en entornos de simulacion cientifica con un modelo de 3,6 B de parametros.
- Generacion de texto cientifico asistida: el modelo puede redactar descripciones de procedimientos o explicaciones de fenomenos, aunque sin garantias de rigor factual.
- Prototipado rapido de asistentes conversacionales: su tamano permite desplegarlo en una sola GPU consumer para pruebas de concepto de chat multi-turno.
- Fine-tuning posterior o destilacion: sirve como punto de partida para ajustes adicionales en dominios cientificos o de agentes, dado que parte de un modelo Instruct consolidado.
- Evaluacion de sesgos y robustez en modelos pequenos: util como sujeto de estudio en trabajos sobre comportamiento de modelos ajustados en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 en una sola tarjeta.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12 GB o mas en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.2287.2287 | 3,6 B | no disponible | llama3.2 | Hugging Face (28 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para el modelo ajustado, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta el proceso de entrenamiento, los datos ni las metricas, lo que impide evaluar su calidad y sesgos de forma rigurosa.
- Riesgo de alucinacion inherente a los modelos de 3 B de parametros, especialmente en dominios cientificos donde el ajuste puede no haber cubierto suficiente conocimiento factual.
- Posible sobreajuste al entorno ScienceWorld si el ajuste se realizo exclusivamente sobre ese dominio, degradando el rendimiento en conversacion general.
- No se especifican idiomas soportados; el comportamiento multilingue no esta garantizado.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de cualquier despliegue en produccion.
- El modelo base Llama-3.2-3B-Instruct tiene una politica de uso aceptable que se hereda; el ajuste no exime de su cumplimiento.
- No hay evidencia de evaluaciones de seguridad, robustez ni sesgos para este repositorio concreto.
- El numero de descargas (28) y la ausencia de likes sugieren escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.2287.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld (referencia): https://github.com/allenai/scienceworld
