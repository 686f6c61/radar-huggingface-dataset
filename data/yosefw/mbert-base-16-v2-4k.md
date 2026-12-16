# yosefw/mBERT-base-16-v2-4k

## Resumen

mBERT-base-16-v2-4k es un modelo de tipo encoder fine-tuneado a partir de rasyosef/AfriModernBERT-small, publicado por el usuario yosefw en Hugging Face. Esta especializado en la tarea de fill-mask (prediccion de tokens enmascarados), lo que lo orienta a tareas de comprension del lenguaje como clasificacion de secuencias, extraccion de caracteristicas o rellenado de huecos en texto.

El modelo cuenta con 55.914.880 parametros (aproximadamente 56 millones) y un tamano de repositorio de 0,2 GB en formato safetensors. La model card indica que fue entrenado sobre un dataset no especificado ("an unknown dataset") durante 1 epoca con un learning rate de 0,00012, batch size de 160 y optimizador AdamW con precision mixta nativa AMP. El checkpoint registrado corresponde a un paso temprano (epoch 0,1517, step 34153) con una eval_loss de 1,7764.

Su relevancia es limitada: se trata de un modelo experimental con 42 descargas y 0 likes, sin documentacion sustancial en la model card (las secciones de descripcion, usos previstos y datos de entrenamiento figuran como "More information needed"). Es util como ejemplo de fine-tuning de un encoder ModernBERT multilingue, pero no presenta datos publicados que permitan evaluar su calidad frente a alternativas consolidadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuneado desde rasyosef/AfriModernBERT-small |
| Parametros totales | 55.914.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el sufijo "4k" del nombre sugiere 4096 tokens, pero no esta confirmado en la model card |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de encoder transformer de la familia ModernBERT, heredada del checkpoint base rasyosef/AfriModernBERT-small. ModernBERT introduce mejoras sobre el transformer encoder clasico, como atencion con rotacion posicional (RoPE), atencion alternada local/global y capas de normalizacion optimizadas, orientadas a mayor eficiencia en contextos largos. Al ser un modelo fill-mask, la cabeza de salida es de tipo masked language modeling.

El entrenamiento se realizo con el framework Transformers 5.24.1 sobre PyTorch 2.14.1+cu130 y Datasets 5.0.1. Los hiperparametros documentados son: learning rate 0,00012, train_batch_size 160, eval_batch_size 160, seed 42, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, scheduler linear con 500 pasos de warmup, 1 epoca y precision mixta nativa AMP. El checkpoint evaluado corresponde al step 34153 (epoch 0,1517) con eval_loss 1,7764. No se documenta el dataset de entrenamiento ni si hubo tecnicas adicionales como RLHF o DPO, algo poco habitual en un encoder de este tipo.

## Capacidades

- Rellenado de tokens enmascarados (fill-mask): prediccion del token mas probable en posiciones ocultas de una secuencia.
- Extraccion de representaciones contextuales para clasificacion de texto, NER u otras tareas downstream mediante fine-tuning adicional.
- Procesamiento de secuencias de texto en contexto largo (potencialmente hasta 4k tokens segun el nombre del modelo, no confirmado).
- Capacidades multilingues: el nombre "mBERT" sugiere orientacion multilingue, pero los idiomas no estan documentados.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Clasificacion de texto: usar las representaciones del encoder como base para un clasificador de sentimiento, spam o topicos, anadiendo una cabeza lineal y fine-tuneando sobre datos propios.
- Rellenado de huecos en plantillas: completar automaticamente palabras faltantes en formularios, plantillas de correo o textos estructurados mediante la pipeline fill-mask.
- Reconocimiento de entidades nombradas (NER): fine-tunear el encoder para etiquetado de secuencias en dominios especificos, aprovechando su naturaleza token-level.
- Busqueda semantica y recuperacion: generar embeddings de frases o parrafos para indexar documentos y realizar busqueda por similitud vectorial.
- Filtrado y deduplicacion de datasets: calcular embeddings para detectar documentos casi duplicados o clasificar contenido en pipelines de curación de datos.
- Prototipado academico de fine-tuning de ModernBERT: servir como punto de partida reproducible (hiperparametros y framework documentados) para experimentos con encoders multilingues.
- Moderacion de contenido: clasificar comentarios o publicaciones en categorias de riesgo tras un fine-tuning especifico sobre el dominio de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una lista de resultados vacia (`"results": []`). El unico dato numerico de evaluacion es la eval_loss de 1,7764 en el checkpoint del step 34153, que no es comparable con metricas estandar como MMLU, GLUE o XNLI.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 220 MB para los pesos (56M parametros x 4 bytes), mas overhead de activaciones; en fp16/bf16 alrededor de 110 MB.
- Cabe holgadamente en cualquier GPU consumer, incluso en GPUs integradas o CPU; tambien en tarjetas de gama baja (GTX 1650, RTX 3050) y en Apple Silicon.
- GPU recomendadas para fine-tuning: RTX 3090/4090, A100 o H100 si se entrena con batch sizes grandes; para inferencia basta una RTX 3060 o inferior.
- Opciones de despliegue: pipeline de Transformers, vLLM no aplica (no es un modelo generativo autoregresivo), TGI con soporte de encoders, ONNX Runtime o exportacion a TorchScript; tambien es posible servirlo via Hugging Face Inference Endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles; el eval_runtime de 89,3 s para el conjunto de evaluacion con 2499 muestras/s (a batch 160) da una referencia aproximada del throughput en entrenamiento/evaluacion, no en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mBERT-base-16-v2-4k | 55,9M | no disponible (posible 4k) | fill-mask | Apache 2.0 | Hugging Face (42 descargas) |
| rasyosef/AfriModernBERT-small (base) | ~56M (estimado) | no disponible | encoder base | no disponible | Hugging Face |
| bert-base-multilingual-cased | 179M | 512 | fill-mask / encoder | Apache 2.0 | Hugging Face (ampliamente usado) |
| ModernBERT-base | ~149M | 8192 | encoder | Apache 2.0 | Hugging Face |

La comparativa se limita a datos publicos; no hay benchmarks del modelo evaluado que permitan establecer una comparacion cuantitativa con estas alternativas. Frente a bert-base-multilingual-cased, mBERT-base-16-v2-4k tiene menos parametros (56M frente a 179M) y probablemente mayor contexto, pero carece de documentacion de idiomas y de evaluacion publica.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no se documentan el dataset de entrenamiento, los idiomas soportados ni los usos previstos, lo que impide evaluar su calidad y sesgos.
- El checkpoint corresponde a un entrenamiento muy temprano (epoch 0,1517 de 1 epoca planificada), por lo que el modelo puede estar subentrenado.
- Riesgo de alucinacion en fill-mask: al predecir el token mas probable, puede generar completaciones plausibles pero incorrectas, especialmente en dominios especializados.
- El nombre "mBERT" sugiere multilingue, pero no hay confirmacion de los idiomas cubiertos; no asumir cobertura de espanol sin verificacion empirica.
- La longitud de contexto de 4k solo se infiere del nombre del modelo; no esta confirmada en la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyas condiciones no estan detalladas en la informacion disponible, conviene revisar la licencia del checkpoint base (rasyosef/AfriModernBERT-small) antes de produccion.
- Sin benchmarks publicados, no se recomienda su uso en produccion sin una evaluacion propia en el dominio objetivo.
- El modelo no es generativo: no sirve para chat, generacion libre de texto ni tareas de razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/yosefw/mBERT-base-16-v2-4k
- Modelo base: https://huggingface.co/rasyosef/AfriModernBERT-small
- Paper de ModernBERT (referencia de arquitectura): no disponible en la informacion proporcionada
