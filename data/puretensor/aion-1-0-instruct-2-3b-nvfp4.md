# puretensor/Aion-1.0-Instruct-2.3B-NVFP4

## Resumen

Aion-1.0-Instruct-2.3B-NVFP4 es una cuantizacion NVFP4 (W4A4, pesos y activaciones a 4 bits) del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, publicada por PureTensor a partir de los pesos oficiales en BF16. El modelo base es un transformer de 2.288.831.488 parametros (2,3B) con 28 bloques y cabeza de salida atada, desarrollado por Microsoft y distribuido bajo licencia MIT. La cuantizacion reduce el peso del checkpoint de 4,58 GB en BF16 a 1,88 GB, lo que facilita el despliegue en GPUs con poca VRAM.

La relevancia de esta publicacion es doble. Por un lado, demuestra el flujo completo de cuantizacion NVFP4 con GPTQ sobre un modelo pequeno usando llm-compressor y compressed-tensors. Por otro, el propio autor documenta con detalle el coste en calidad de llevar tambien las activaciones a 4 bits: 2,14 puntos menos en MMLU y 6,14 puntos menos en GSM8K respecto a BF16, con significacion estadistica. El autor recomienda explicitamente el checkpoint hermano con activaciones en 16 bits (NVFP4A16) salvo que se necesite estrictamente W4A4.

Se trata de un lanzamiento de prueba no afiliado ni respaldado por Microsoft. La model card esta redactada con un nivel de rigor poco habitual: incluye pruebas de McNemar pareadas, divergencia KL token a token sobre WikiText-2 y un conjunto de chat, y una comparacion de cinco variantes de cuantizacion construidas desde los mismos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: microsoft/Aion-1.0-Instruct-2.3B, 28 bloques) |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor); GPTQ con block_size 128, dampening_frac 0,01, actorder static |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`); repo de 1,9 GB |
| Capas cuantizadas | todas las `Linear` de los 28 bloques (pesos y activaciones de entrada a 4 bits) |
| Capas en BF16 | embeddings de token, cabeza de salida atada y todas las normas |
| Calibracion | 512 muestras de mlabonne/open-perfectblend, hasta 2048 tokens |
| Herramientas | llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0, torch 2.14.1 |
| Requiere `trust_remote_code` | si (igual que el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2,3B parametros con 28 bloques y embeddings de salida atados a la cabeza de entrada. La model card no detalla la composicion del dataset de preentrenamiento ni si hubo RLHF o DPO; esa informacion corresponde al modelo original de Microsoft y no se reproduce aqui. Lo que si se documenta es el proceso de cuantizacion: se parte del `model.safetensors` oficial en BF16 (sha256 `6c779881...6984e`) y se aplica GPTQ sobre todas las capas `Linear`, manteniendo en BF16 los embeddings, la cabeza de salida y las normas.

La innovacion tecnica del checkpoint es el esquema NVFP4: valores de 4 bits en formato E2M1, una escala FP8 E4M3 por cada grupo de 16 elementos y una escala FP32 por tensor, empaquetado mediante compressed-tensors. La calibracion usa 512 muestras de open-perfectblend con hasta 2048 tokens. El autor senala una advertencia metodologica relevante: 180 de las 512 muestras de calibracion son problemas matematicos (MetaMathQA y Orca-Math) y 75 provienen de UltraChat, la misma familia que el conjunto de evaluacion de chat, por lo que las columnas de GSM8K y chat pueden favorecer a las variantes GPTQ. Las columnas de MMLU y WikiText no tienen relacion con los datos de calibracion.

El checkpoint guardado se recargo desde disco y se verifico que coincide exactamente con el modelo cuantizado en memoria (logits identicos sobre 4096 tokens).

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU).
- Razonamiento matematico de varios pasos (evaluado en GSM8K, con perdida notable frente a BF16).
- Instrucciones en formato conversacional multi-turno (herencia del modelo instructivo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Despliegue en GPUs de gama baja con VRAM limitada: el checkpoint de 1,88 GB permite cargar el modelo en tarjetas con 4-6 GB, algo inviable con los 4,58 GB en BF16, a cambio de asumir la perdida de calidad documentada.
- Prototipado rapido de asistentes conversacionales: la plantilla de chat y el formato instructivo permiten levantar un chatbot funcional en pocas lineas de codigo para validar flujos de producto antes de invertir en modelos mayores.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye receta reproducible con llm-compressor y comparativas entre cinco variantes, lo que lo convierte en material de referencia para experimentar con NVFP4 y GPTQ sobre modelos pequenos.
- Tareas de clasificacion y extraccion de informacion en lote: con 2,3B parametros y pesos de 4 bits, el throughput por GPU es alto para procesar grandes volumenes de texto donde no se requiere maxima precision.
- Generacion de texto auxiliar en pipelines: resumenes, reescritura o borradores que luego se filtran con un modelo mayor, aprovechando el bajo coste de inferencia.
- Educacion e investigacion: servir como ejemplo didactico de cuantizacion W4A4 y de como medir su impacto con KL divergence, McNemar y perplejidad.
- Entornos con restricciones de memoria (edge, contenedores pequenos): el tamano reducido del repo facilita el empaquetado en imagenes ligeras.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13, sin plantilla de chat, comparando contra el modelo BF16 de referencia:

| Metrica | BF16 | Este checkpoint (W4A4) | Cambio |
|---|---:|---:|---:|
| MMLU, accuracy (14.042 preguntas) | 54,88 | 52,74 | -2,14 |
| GSM8K, exact match (1.319 problemas) | 61,26 | 55,12 | -6,14 |
| WikiText-2, perplejidad (131.072 tokens) | 11,39 | 12,28 | +0,89 |

Concordancia token a token con BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top-1 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0,095 | 0,71 | 84,7% |
| Chat (ultrachat_200k, test_sft, 256 conversaciones) | 224.534 | 0,077 | 0,58 | 86,7% |

Pruebas de McNemar pareadas sobre correccion por pregunta: en MMLU se pierden 1.058 preguntas y se ganan 758 (p = 2e-12); en GSM8K se pierden 166 y se ganan 85 (p = 4e-7). Ambas diferencias son estadisticamente significativas.

Comparativa de variantes construidas desde los mismos pesos:

| Variante | Activaciones | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 de referencia | 16 bits | 54,88 | 61,26 | 0 | 0 |
| GPTQ W4A4 (este checkpoint) | 4 bits | 52,74 | 55,12 | 0,095 | 0,077 |
| GPTQ solo pesos (NVFP4A16) | 16 bits | 54,60 | 61,33 | 0,039 | 0,022 |
| Round-to-nearest | 4 bits | 50,55 | 45,56 | 0,175 | 0,327 |
| Expanded MSE scales | 4 bits | 50,67 | 47,31 | 0,148 | 0,311 |
| Round-to-nearest, solo pesos | 16 bits | 52,65 | 50,34 | 0,098 | 0,281 |
| Expanded MSE scales, solo pesos | 16 bits | 52,32 | 53,37 | 0,098 | 0,263 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,88 GB; con overhead de activaciones, KV cache y runtime conviene reservar al menos 4 GB para uso comodo.
- Cabe en GPUs de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050, GTX 1660, RTX 4060). En 8 GB o mas hay margen amplio para contexto largo y lotes mayores.
- GPUs de datacenter: A100, H100 y L40S son validas, aunque el modelo es pequeno para aprovecharlas; su interes en datacenter es el throughput agregado por GPU.
- Opciones de despliegue: transformers con `compressed-tensors` y `trust_remote_code=True` es la via documentada. vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion proporcionada; el soporte de NVFP4 en estos runtimes depende de kernels especificos y el autor advierte que no hay servicio nativo FP4 (la model card se corta en ese punto).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: al requerir kernels NVFP4, el rendimiento real depende de la GPU; en hardware sin soporte nativo puede degradarse a emulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Aion-1.0-Instruct-2.3B-NVFP4 (este) | 2,3B | no disponible | 52,74 | 55,12 | MIT | Hugging Face |
| microsoft/Aion-1.0-Instruct-2.3B (BF16) | 2,3B | no disponible | 54,88 (medido por el autor) / 55,15 (model card) | 61,26 (harness del autor) | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B-NVFP4A16 (hermano) | 2,3B | no disponible | 54,60 | 61,33 | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de tamano similar en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Perdida de calidad significativa: 2,14 puntos en MMLU y 6,14 en GSM8K frente a BF16, con significacion estadistica (p = 2e-12 y p = 4e-7). No es un checkpoint intercambiable con el original para tareas que exijan precision.
- Sesgo de calibracion: 180 de 512 muestras son problemas matematicos y 75 provienen de UltraChat, la familia del conjunto de evaluacion de chat; las cifras de GSM8K y chat pueden estar infladas para GPTQ.
- Requiere `trust_remote_code=True` y la libreria `compressed-tensors`; sin ellas el modelo no carga.
- No hay servicio nativo FP4 confirmado: el rendimiento depende de kernels NVFP4 disponibles en la GPU y el runtime; en hardware antiguo puede no haber aceleracion real.
- Riesgo de alucinacion: inherente a un modelo de 2,3B; no se han publicado evaluaciones de factualidad ni de tasa de alucinacion.
- Idiomas soportados no documentados; no se recomienda asumir buen rendimiento fuera del ingles sin evaluacion previa.
- Longitud de contexto no disponible; no planificar casos de uso con contextos largos sin verificarla.
- Licencia MIT permite uso comercial, pero el autor declara que es un lanzamiento de prueba no afiliado a Microsoft; para produccion conviene evaluar el checkpoint hermano NVFP4A16 o el BF16 original.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no apto para esos escenarios sin validacion propia.
- Modelo con 83 descargas y 0 likes en el momento de la consulta: poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/puretensor/Aion-1.0-Instruct-2.3B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Licencia del modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
- Checkpoint hermano NVFP4A16 (activaciones en 16 bits): https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4A16
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Conjunto de evaluacion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
