# veripazari/bert-base-turkish-128k-cased

## Resumen

BERTurk es un modelo BERT base entrenado especificamente para turco por el equipo dbmdz de la Biblioteca Estatal de Baviera (MDZ Digital Library). Esta ficha corresponde a la variante cased con un vocabulario de 128.000 tokens, redistribuida por el usuario veripazari bajo licencia MIT. El modelo original resuelve la necesidad de un encoder de referencia para tareas de comprension del lenguaje en turco, un idioma con morfologia aglutinante que se beneficia de vocabularios amplios y sensibles a mayusculas.

Con 185 millones de parametros y arquitectura transformer encoder-only, BERTurk se posiciona como un modelo base para fine-tuning en tareas downstream como clasificacion de texto, NER, analisis de sentimiento o extraccion de caracteristicas. No es un modelo generativo ni dispone de ventana de contexto conversacional: su uso previsto es la codificacion de secuencias y el ajuste fino supervisado.

La relevancia actual de esta redistribucion es limitada pero practica: mantiene disponible un checkpoint BERT turco de referencia con pesos en safetensors, PyTorch, TensorFlow y JAX, lo que facilita su integracion en pipelines modernos de Hugging Face Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) |
| Parametros totales | 185.067.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estandar BERT base) |
| Tipos de cuantizacion | no disponible (pesos en fp32; compatible con cuantizacion dinamica via PyTorch) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin), TensorFlow, JAX |

## Arquitectura y entrenamiento

BERTurk sigue la arquitectura BERT base: 12 capas de transformer encoder, 12 cabezas de atencion, dimension oculta de 768 y 185 millones de parametros. La innovacion principal respecto al BERT multilingue es el vocabulario de 128.000 tokens, entrenado especificamente para turco, que reduce la fragmentacion de palabras aglutinantes y mejora la eficiencia del tokenizador.

El entrenamiento se realizo sobre un corpus de 35 GB y 44.049.766.662 tokens, compuesto por una version filtrada y segmentada en frases de OSCAR, un volcado reciente de Wikipedia, diversos corpus de OPUS y un corpus privado cedido por Kemal Oflazer. El preentrenamiento se ejecuto durante 2 millones de pasos en un TPU v3-8 gracias al soporte de TensorFlow Research Cloud (TFRC). No se documenta en la informacion disponible el uso de RLHF, DPO ni objetivos de entrenamiento distintos al masked language modeling estandar de BERT.

## Capacidades

- Codificacion de texto en turco para extraccion de representaciones contextuales.
- Clasificacion de secuencias (sentimiento, topicos, spam, intencion) tras fine-tuning.
- Etiquetado de secuencias: NER, POS tagging y chunking.
- Question answering extractivo sobre pares pregunta-pasaje.
- Similitud semantica y recuperacion de informacion mediante embeddings de oracion.
- Base para fine-tuning en tareas de comprension del lenguaje en turco.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de tickets de soporte en turco: ajuste fino sobre el encoder para predecir categoria e intencion en conversaciones de atencion al cliente, aprovechando el vocabulario de 128k para manejar la morfologia aglutinante sin fragmentacion excesiva.
- Reconocimiento de entidades nombradas en textos turcos: fine-tuning sobre el checkpoint para extraer personas, organizaciones y localizaciones en noticias o documentos legales.
- Analisis de sentimiento en resenas de producto: entrenamiento de una cabeza de clasificacion sobre las representaciones del token CLS para opiniones en comercio electronico turco.
- Busqueda semantica en corpus turcos: generacion de embeddings de pasajes y consultas para un sistema de recuperacion densa con FAISS o similares.
- Moderacion de contenido en turco: clasificacion de toxicidad o spam en foros y redes sociales, con la ventaja de un vocabulario adaptado al idioma.
- Extraccion de informacion en documentos: question answering extractivo sobre contratos o formularios en turco para poblar bases de datos estructuradas.
- Feature extractor en pipelines de NLP: uso congelado del encoder para alimentar clasificadores ligeros en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio github.com/stefan-it/turkish-bert para resultados de PoS tagging y NER, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB (185 M parametros x 4 bytes), mas memoria de activaciones segun longitud de secuencia.
- VRAM estimada en fp16: aproximadamente 0,4 GB; en int8: aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer e incluso en entornos embebidos tras cuantizacion.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, TorchScript, integracion en pipelines de sentence-transformers para embeddings.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder base, el throughput es alto en GPU modernas para lotes de 32-128 secuencias de 128-512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/bert-base-turkish-128k-cased | 185 M | 512 | 128k | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110 M | 512 | 32k | MIT | Hugging Face |
| dbmdz/bert-base-turkish-uncased | 110 M | 512 | 32k | MIT | Hugging Face |
| xlm-roberta-base | 278 M | 512 | 250k | MIT | Hugging Face |

La variante de 128k ofrece mejor cobertura morfologica que la de 32k a costa de un embedding mayor y un checkpoint mas pesado. Frente a XLM-RoBERTa, BERTurk esta especializado en turco y es mas ligero, aunque XLM-RoBERTa ofrece transferencia multilingue.

## Limitaciones y advertencias

- Modelo solo para turco: no soporta otros idiomas de forma fiable.
- No es generativo: no puede usarse para chat, resumen abstractivo ni generacion de codigo.
- Ventana de contexto fija de 512 tokens; secuencias mas largas requieren truncamiento o segmentacion.
- Riesgo de sesgos presentes en OSCAR, Wikipedia y OPUS, incluyendo sesgos de genero, geograficos y de registro linguistico.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de predicciones erroneas en tareas downstream sin fine-tuning adecuado.
- Requiere fine-tuning para la mayoria de tareas practicas; el uso zero-shot es limitado.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribucion a dbmdz como autor original.
- Esta redistribucion (veripazari) tiene 0 descargas y 0 likes en el momento de la consulta; se recomienda usar el repositorio original dbmdz para produccion.
- El checkpoint se distribuye sin cabeza de clasificacion; hay que anadir una capa task-specific.

## Enlaces

- Hugging Face (redistribucion): https://huggingface.co/veripazari/bert-base-turkish-128k-cased
- Modelo original: https://huggingface.co/dbmdz/bert-base-turkish-128k-cased
- Repositorio de evaluacion turca: https://github.com/stefan-it/turkish-bert
- Repositorio de BERTs de dbmdz: https://github.com/dbmdz/berts
- Issues de dbmdz: https://github.com/dbmdz/berts/issues/new
- Corpus OSCAR: https://traces1.inria.fr/oscar/
- Corpus OPUS: http://opus.nlpl.eu/
- Plataforma VeriPazari: https://veripazari.com.tr
