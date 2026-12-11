# veripazari/mt5-small-turkish-summarization

## Resumen

mT5-small-turkish-summarization es un modelo de resumen abstractivo en turco obtenido mediante fine-tuning de Google mT5-small sobre el conjunto de datos MLSUM Turkish news. Lo desarrolla originalmente Özcan Gündeş y esta ficha corresponde a una copia archivada publicada por el usuario veripazari, que conserva la documentacion, licencia y metadatos del autor original. El modelo resuelve la tarea de generar resumenes cortos a partir de noticias en turco, un idioma con menor representacion en modelos generativos de proposito general.

Arquitectonicamente es un transformer encoder-decoder de tipo seq2seq con 300 millones de parametros y un peso aproximado de 1,2 GB en precision original. Se entreno con PyTorch Lightning durante 10 epocas, con batch de 8 y tasa de aprendizaje 1e-4, empleando 20.000 ejemplos de entrenamiento y 4.000 de validacion extraidos de MLSUM. La longitud maxima de entrada se fijo en 784 tokens y la de resumen en 64 durante el entrenamiento, aunque la generacion de ejemplo usa max_length 120.

Su relevancia actual es acotada: se trata de un modelo pequeno, especializado y de licencia MIT, util como linea base o para despliegues con recursos limitados en pipelines de resumen de noticias en turco. No es un modelo conversacional ni soporta tool calling; su unico cometido es la sumarizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5-small, seq2seq) |
| Parametros totales | 300 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 784 tokens de entrada en entrenamiento; generacion de ejemplo con max_length 120 |
| Tipos de cuantizacion | no disponible (pesos en pytorch/jax; no se documentan GGUF ni otras) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | pytorch y jax (safetensors no documentado) |

## Arquitectura y entrenamiento

El modelo parte de mT5-small, la variante pequena de la familia Multilingual T5 de Google, un transformer encoder-decoder preentrenado exclusivamente sobre mC4 sin entrenamiento supervisado. Por ello, la model card advierte que el modelo base no es utilizable directamente en tareas downstream y requiere fine-tuning. Sobre esa base se aplico un ajuste supervisado para resumen abstractivo usando MLSUM Turkish news, con 20.000 ejemplos de entrenamiento y 4.000 de validacion, longitudes maximas de 784 tokens para la noticia y 64 para el resumen, 10 epocas, batch de 8 y learning rate 1e-4, con un tiempo de entrenamiento aproximado de 4 horas.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o tecnicas de RLHF/DPO. El pipeline de generacion del ejemplo emplea busqueda por haces (num_beams=2), repetition_penalty=2.5, length_penalty=2.0 y early_stopping, lo que sugiere que el autor ajusto los hiperparametros de decodificacion para evitar repeticiones en resumenes cortos en turco.

## Capacidades

- Generacion de resumenes abstractivos de noticias en turco a partir de textos de hasta 784 tokens.
- Compresion de contenido: produce resumenes de aproximadamente 64 a 120 tokens.
- Manejo de texto periodistico turco con entidades, cifras y citas.
- Generacion condicionada por prefijo de tarea propio de mT5 (el tokenizador aplica el formato de mT5).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de vision o audio.
- Capacidad multilingue limitada al turco en la practica, aunque el modelo base mT5 es multilingue.

## Casos de uso

- Resumen automatico de noticias en turco: el modelo recibe el cuerpo de una noticia de hasta 784 tokens y devuelve un resumen de una o dos frases, adecuado para portadas y boletines.
- Agregadores de contenido y newsletters: integrado en un pipeline que procesa feeds RSS, permite generar resumenes breves por articulo antes de la revision editorial.
- Linea base para investigacion en PLN turco: sirve como referencia de comparacion para modelos de resumen mas grandes o especializados en turco.
- Preprocesado para busqueda y recuperacion: los resumenes generados pueden indexarse como representacion compacta de cada noticia para motores de busqueda internos.
- Moderacion y triaje de contenido: resumir articulos largos antes de una revision humana reduce el tiempo de lectura en flujos de curacion.
- Despliegue en entornos con recursos limitados: con 300 millones de parametros y pesos de aproximadamente 1,2 GB, cabe en GPUs de consumo y en CPU para procesamiento por lotes no interactivo.
- Prototipado rapido de productos de resumen en turco: la licencia MIT y el tamano reducido permiten experimentar sin costes de licencia ni infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye dos ejemplos cualitativos de resumen (uno deportivo y otro politico) pero no reporta metricas ROUGE, BLEU ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,5 a 3 GB, incluyendo pesos y activaciones para entradas de 784 tokens.
- VRAM estimada en fp16: aproximadamente 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican para procesamiento por lotes a gran escala.
- Cabe en GPUs de consumo: si, por ejemplo GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: transformers con PyTorch o JAX; vLLM y TGI no estan documentados para este modelo; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/mt5-small-turkish-summarization | 300 M | 784 tokens de entrada | Turco | MIT | Hugging Face |
| ozcangundes/mt5-small-turkish-summarization (original) | 300 M | 784 tokens de entrada | Turco | MIT | Hugging Face |
| mT5-small base (Google) | 300 M | 512 tokens nativo | Multilingue | Apache 2.0 | Hugging Face |
| mT5-base (Google) | 580 M | 512 tokens nativo | Multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque la informacion proporcionada no incluye otros modelos de resumen en turco. Frente a mT5-small base, la version ajustada ofrece resumen supervisado en turco; frente a mT5-base, el modelo ajustado es mas pequeno pero especifico de la tarea.

## Limitaciones y advertencias

- Entrenado con solo 20.000 ejemplos de MLSUM, muy por debajo de los mas de 250.000 disponibles, lo que limita la cobertura y generalizacion.
- Longitud de entrada acotada a 784 tokens: noticias mas largas se truncan y pueden perder informacion del final.
- Resumenes cortos (64 a 120 tokens) que pueden omitir matices o detalles relevantes.
- Riesgo de alucinacion y de reproduccion literal de fragmentos del texto fuente, como se observa en los ejemplos de la model card.
- Sesgos heredados de mC4 y MLSUM: posible sobrerrepresentacion de ciertos temas, registros y perspectivas editoriales de los medios incluidos.
- Uso limitado al turco; el rendimiento en otros idiomas no esta validado.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribucion al autor original (Özcan Gündeş) y verificar los terminos de MLSUM para el uso de los datos de entrenamiento.
- No apto para tareas generativas generales, dialogo ni razonamiento; su uso fuera del resumen no esta respaldado por la documentacion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion del repositorio en 2026, posterior a la fecha de publicacion de esta ficha; conviene verificar la integridad de la copia frente al repositorio original.

## Enlaces

- Hugging Face (copia archivada): https://huggingface.co/veripazari/mt5-small-turkish-summarization
- Repositorio original: https://huggingface.co/ozcangundes/mt5-small-turkish-summarization
- Plataforma VeriPazari: https://veripazari.com.tr
- Paper de MLSUM: https://arxiv.org/abs/2004.14900
- Repositorio MLSUM: https://github.com/recitalAI/MLSUM
- Repositorio mT5 de Google: https://github.com/google-research/multilingual-t5
- Dataset mC4: https://www.tensorflow.org/datasets/catalog/c4#c4multilingual
- Perfil del autor en GitHub: https://github.com/ozcangundes
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/%C3%B6zcan-g%C3%BCnde%C5%9F-7693055b/
- Perfil del autor en Medium: https://medium.com/@ozcangundes
- Perfil del autor en Twitter: https://twitter.com/ozcangundes
