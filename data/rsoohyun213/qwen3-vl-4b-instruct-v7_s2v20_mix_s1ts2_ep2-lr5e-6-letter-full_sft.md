# rsoohyun213/Qwen3-VL-4B-Instruct-v7_S2v20_mix_s1ts2_ep2-lr5e-6-letter-full_SFT

## Resumen

Qwen3-VL-4B-Instruct-v7_S2v20_mix_s1ts2_ep2-lr5e-6-letter-full_SFT es un ajuste fino (fine-tuning) supervisado del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por el usuario rsoohyun213. Se trata de un derivado experimental entrenado con TRL (SFT) sobre el checkpoint oficial de Qwen, orientado aparentemente a tareas de razonamiento espacial, segun se deduce del nombre del proyecto en Weights & Biases ("spatial_reasoning@SFT-full"). El modelo mantiene la arquitectura multimodal image-text-to-text del original, capaz de procesar imagenes y texto de forma conjunta.

El modelo base Qwen3-VL-4B-Instruct pertenece a la familia Qwen3-VL de Alibaba, con aproximadamente 4.000 millones de parametros en su configuracion nominal (aunque el recuento de parametros en safetensors de este repositorio reporta 569.856, un dato anomalo que probablemente refleja un fallo en el recuento o pesos parciales). El repositorio ocupa 17,8 GB, coherente con pesos en precision completa (bf16/fp16) de un modelo de ese tamano mas el proyector visual.

La relevancia de esta ficha es limitada: se trata de un modelo de investigacion con cero descargas y cero likes, sin model card detallada, sin licencia declarada explicitamente y sin resultados de benchmarks publicados. Es util unicamente como referencia para quienes sigan experimentos de ajuste fino multimodal sobre Qwen3-VL, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3-VL |
| Parametros totales | 569.856 segun safetensors (dato anomalo; el modelo base Qwen3-VL-4B-Instruct es de ~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,8 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. No se dispone de detalles especificos sobre la configuracion exacta de capas, dimensiones ocultas o mecanismo de atencion en la informacion proporcionada.

El entrenamiento consistio en un ajuste fino supervisado (SFT) mediante TRL, con los hiperparametros inferidos del nombre del checkpoint: learning rate 5e-6, 2 epocas, y una mezcla de datos identificada como "S2v20_mix_s1ts2" con variante "letter" y "full_SFT". El nombre del proyecto en Weights & Biases ("spatial_reasoning@SFT-full") sugiere que el objetivo del ajuste era mejorar el razonamiento espacial sobre imagenes. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text, heredadas del modelo base Qwen3-VL-4B-Instruct.
- Procesamiento conjunto de imagenes y texto para tareas de descripcion, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento espacial (objetivo declarado del ajuste fino, segun el nombre del proyecto de entrenamiento).
- Soporte de conversacion multi-turno en formato conversational (chat template).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes, codigo o matematicas: no confirmadas para este derivado concreto (el modelo base Qwen3-VL las soporta, pero no hay evidencia de que el ajuste las preserve intactas).

## Casos de uso

- Investigacion en razonamiento espacial multimodal: el modelo puede emplearse para evaluar como un SFT especifico afecta a la comprension de relaciones espaciales en imagenes, comparandolo con el Qwen3-VL-4B-Instruct original.
- Reproduccion de experimentos de ajuste fino: sirve como punto de partida o referencia para quienes repliquen pipelines SFT con TRL sobre Qwen3-VL.
- Respuesta a preguntas visuales (VQA) en entornos de prototipado: dado su caracter experimental, es adecuado para pruebas controladas de descripcion de imagenes y extraccion de informacion visual.
- Generacion de descripciones de imagenes en castellano u otros idiomas: siempre que se valide empiricamente la calidad, ya que no hay datos de evaluacion multilingue.
- Benchmarking interno de modelos multimodales pequenos: con ~4B parametros nominales, puede desplegarse en GPUs de gama alta de consumo para comparaciones controladas.
- Experimentacion academica con datasets propios: al ser un checkpoint abierto en Hugging Face, permite continuar el ajuste con datos especificos, aunque la licencia no declarada obliga a verificar condiciones antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo multimodal de ~4B parametros en bf16, se requieren del orden de 8-10 GB de VRAM solo para pesos, mas memoria para el codificador visual y el cache KV.
- GPU recomendadas: A100 o H100 para despliegue comodo en precision completa; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en GPUs de 24 GB; en GPUs de 16 GB o menos requeriria cuantizacion, para la cual no se proporcionan pesos GGUF en el repositorio.
- Opciones de despliegue: transformers (libreria declarada), potencialmente vLLM o TGI si la arquitectura Qwen3-VL esta soportada por esas herramientas; llama.cpp/Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (v7_S2v20_mix...) | ~4B (nominal) | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste SFT experimental sobre Qwen3-VL-4B-Instruct |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | no disponible en esta ficha | segun Qwen (verificar en su repo) | Hugging Face, modelo oficial | Modelo base oficial, con model card completa y soporte |
| Otros derivados de Qwen3-VL | variable | variable | variable | Hugging Face | Ecosistema de fine-tunes comunitarios |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, evaluacion ni limitaciones conocidas.
- Licencia no declarada: la model card indica "licence: license" sin especificar terminos, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar la licencia del modelo base Qwen3-VL-4B-Instruct.
- Recuento de parametros anomalo (569.856 en safetensors) frente al tamano real del repositorio (17,8 GB): sugiere posibles pesos parciales, metadatos erroneos o un fallo en el recuento; conviene validar la integridad del checkpoint antes de usarlo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y agravado por la falta de evaluacion del ajuste fino.
- Idiomas no declarados: no hay garantia de calidad multilingue, especialmente tras un SFT con datos no documentados.
- Modelo experimental con cero adopcion: sin validacion externa, issues ni comunidad; no recomendado para produccion sin evaluacion propia.
- Posible degradacion de capacidades del modelo base (tool calling, codigo, matematicas) tras el SFT, al no haberse verificado su preservacion.
- Fecha de creacion futura en los metadatos (2026-12-13): inconsistencia que conviene tener en cuenta al evaluar la trazabilidad del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsoohyun213/Qwen3-VL-4B-Instruct-v7_S2v20_mix_s1ts2_ep2-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/4mkt8ixm
- Repositorio TRL: https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/rsoohyun213
