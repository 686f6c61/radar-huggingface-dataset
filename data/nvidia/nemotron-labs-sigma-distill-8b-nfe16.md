# nvidia/Nemotron-Labs-Sigma-distill-8B-nfe16

## Resumen

Nemotron-Labs-Sigma-distill-8B-nfe16 es un modelo de lenguaje de difusion continua para texto, desarrollado por NVIDIA dentro de la familia Nemotron-Labs-Sigma. Se trata de un modelo destilado a partir de un profesor de 8B de la misma arquitectura (MS-SUSReg-8B) mediante Phased Distribution Matching Distillation (Phased DMD), con el objetivo de generar texto en muy pocos pasos de denoising. El checkpoint concreto que nos ocupa esta entrenado exclusivamente para 16 evaluaciones de funcion (NFE=16) por bloque de 32 tokens, lo que lo orienta a generacion sensible a la latencia y a estudios de decodificacion especulativa o paralela.

La arquitectura es un transformer decoder-only de estilo Ministral con grouped-query attention, SwiGLU y rotary position embeddings (34 capas, 4.096 de dimension oculta), al que se anade una cabeza de generacion por difusion continua sobre un espacio de embeddings de tokens de 16 dimensiones, ademas de una cabeza auxiliar autorregresiva preservada. El modelo declara 8.000 millones de parametros (9.028.915.234 reales en safetensors) y una longitud de contexto maxima de 4.096 tokens, incluyendo prompt y generacion.

Es relevante porque representa una linea alternativa a la generacion autorregresiva token a token: la generacion se realiza por bloques de 32 tokens con un coste fijo de 17 llamadas al denoiser por bloque, lo que permite razonar sobre latencia y paralelismo de forma distinta a los LLM convencionales. Su publico objetivo son investigadores y desarrolladores que experimentan con modelos de difusion para lenguaje, no tanto aplicaciones de produccion listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE; 34 capas, 4.096 oculto) con cabeza de difusion continua (espacio de embedding de tokens de 16-D) y cabeza auxiliar AR |
| Parametros totales | 8B declarados (9.028.915.234 reales en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt + generacion) |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecucion en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (repo de 36,1 GB), con codigo de inferencia via `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de 34 capas y 4.096 de dimension oculta con grouped-query attention, SwiGLU y rotary position embeddings, siguiendo el estilo Ministral. Sobre esa columna se anade una cabeza de difusion continua que opera en un espacio de embedding de tokens de 16 dimensiones, y se conserva una cabeza auxiliar autorregresiva. La generacion se organiza en bloques de 32 tokens, cada uno resuelto con exactamente 16 NFE mas una lectura final (17 llamadas al denoiser por bloque) usando el sampler nativo `fresh_x0` con self-conditioning carry.

El entrenamiento se basa en Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de 8B multiescala regularizado con SUSReg (MS-SUSReg-8B), de la misma estirpe que el modelo base Nemotron-Labs-Sigma-8B. El numero de pasos de denoising queda fijado por el entrenamiento: esta variante solo esta entrenada para NFE=16 y el codigo incluido no expone un override arbitrario de pasos, ya que otros valores evaluarian extremos de fase no entrenados. Existen variantes hermanas para NFE = 2, 4, 8 y 16 por cada tamano de modelo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens.
- Generacion en pocos pasos con coste fijo por bloque: 16 NFE mas una lectura final.
- Parada por cadenas de stop proporcionadas por el llamante, comprobadas tras cada bloque completado (no hay parada por token EOS).
- Cabeza auxiliar autorregresiva preservada, ademas de la cabeza de difusion.
- Orientado a experimentacion en decodificacion especulativa y paralela.
- Capacidad de feature extraction segun los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion en decodificacion paralela: el modelo permite estudiar como se comporta la generacion por bloques de 32 tokens con un coste fijo de 17 llamadas al denoiser, util para comparar con esquemas autorregresivos.
- Estudios de decodificacion especulativa: sirve como generador candidato o verificador en pipelines que exploran el trade-off entre calidad y numero de evaluaciones de funcion.
- Experimentacion en latencia: al tener un coste por bloque predecible, es adecuado para medir latencia y throughput en escenarios controlados sobre GPU NVIDIA.
- Investigacion sobre difusion para lenguaje: permite reproducir y extender los resultados del paper asociado (arXiv:2610.02665) sobre modelos de difusion continua a escala de 8B.
- Extraccion de caracteristicas: los tags del repositorio incluyen feature-extraction, por lo que puede emplearse en experimentos de representaciones internas del modelo.
- Evaluacion comparativa de variantes NFE: junto con las variantes hermanas (NFE 2, 4, 8 y 16), permite estudiar el compromiso entre numero de pasos y calidad de generacion.
- Pruebas de integracion en infraestructura NVIDIA: util para validar despliegues en Ampere, Hopper, Lovelace o Blackwell con PyTorch y Transformers.

## Benchmarks y rendimiento

La model card indica que este checkpoint esta pendiente de validacion. A diferencia de sus hermanos NFE 2/4/8, que cuentan con estadisticas de diez semillas en seis tareas, los resultados de esta variante provienen de una unica ejecucion con semilla 42 en tres tareas, y el handoff de publicacion lo marca como `pending_ten_seed_six_task_validation`. No se incluyen en la informacion disponible las cifras concretas de esa ejecucion.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16 sobre GPU NVIDIA con CUDA; la inferencia en CPU no esta soportada (el sampler de difusion se degrada numericamente y produce salidas inutilizables).
- VRAM estimada: no disponible de forma explicita; con 9.028.915.234 parametros en bfloat16, los pesos ocupan aproximadamente 18 GB, a los que hay que sumar activaciones y buffers del sampler.
- Microarquitecturas compatibles declaradas: NVIDIA Ampere, Hopper, Lovelace y Blackwell.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; por el peso en bfloat16, una RTX 4090 de 24 GB queda muy justa y requeriria cuantizacion, que no se documenta.
- Software: PyTorch >= 2.4 y Hugging Face Transformers >= 4.55, cargando el codigo de inferencia del repositorio con `trust_remote_code`.
- Sistema operativo preferido: Linux.
- Opciones de despliegue: la model card solo documenta el flujo con Transformers y el codigo nativo del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por bloque es fijo (17 llamadas al denoiser por cada 32 tokens), pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Sigma-distill-8B-nfe16 | 8B (9,03B reales) | 4.096 | Difusion continua, NFE=16 | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron-Labs-Sigma-8B (base) | 8B | no disponible | Difusion continua | NVIDIA Nemotron Open Model License | Hugging Face |
| Variantes distill NFE 2/4/8 | 8B | 4.096 | Difusion continua, pocos pasos | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento que permitan comparar cuantitativamente con modelos autorregresivos de tamano similar.

## Limitaciones y advertencias

- Checkpoint pendiente de validacion: solo hay una ejecucion con semilla 42 en tres tareas, sin las estadisticas de diez semillas y seis tareas de sus hermanos.
- Pasos fijos: el modelo solo esta entrenado para NFE=16; forzar otros valores evalua extremos de fase no entrenados y el codigo no expone override.
- Sin parada por token EOS: la generacion termina por cadenas de stop comprobadas tras cada bloque o al agotar el presupuesto de tokens.
- Solo ingles; el contexto maximo es de 4.096 tokens, inferior al de muchos LLM actuales.
- Inferencia solo en GPU NVIDIA con CUDA; la ejecucion en CPU produce salidas inutilizables.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion y sesgos: no se detallan en la informacion disponible, pero son esperables en un modelo de este tipo y deben evaluarse con datos propios.
- Licencia NVIDIA Nemotron Open Model License: permite uso comercial segun la model card, pero conviene revisar los terminos completos antes de desplegar.
- Requiere `trust_remote_code` para cargar codigo de inferencia propio, lo que implica confiar en el codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-8B-nfe16
- Paper de referencia: https://arxiv.org/abs/2610.02665
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Sitio de NVIDIA: https://www.nvidia.com/
