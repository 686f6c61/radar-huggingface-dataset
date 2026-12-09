# NIRVLab/mt5-base-tr-en

## Resumen

mT5-base-tr-en es un checkpoint de traduccion automatica neuronal especializado en el par turco-ingles (tr -> en), obtenido mediante ajuste fino del modelo `google/mt5-base` sobre el corpus OPUS-100. Lo desarrolla NIRVLab y se publica como baseline oficial para un trabajo aceptado en COLING 2027, lo que lo convierte en una referencia reproducible para comparaciones academicas en traduccion de baja/media disponibilidad de recursos.

El modelo parte de la arquitectura mT5, un transformer encoder-decoder de tipo sequence-to-sequence con 580 millones de parametros, preentrenado de forma multilingue sobre un corpus masivo y posteriormente ajustado de forma supervisada en aproximadamente 100.000 pares de frases turco-ingles. La seleccion del checkpoint final se realizo por mejor BLEU en validacion, un criterio habitual en pipelines de traduccion neuronal.

Su relevancia actual es acotada pero clara: sirve como punto de partida honesto y bien documentado para experimentos de traduccion tr-en, especialmente en entornos academicos donde se necesita una linea base solida frente a la cual medir mejoras (modelos mas grandes, decodificacion restringida, tecnicas de aumento de datos o adaptacion de dominio). No es un modelo de proposito general ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, sequence-to-sequence) |
| Parametros totales | 580M (mT5-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (mT5-base soporta secuencias de hasta 512 tokens de entrada/salida en su configuracion estandar) |
| Tipos de cuantizacion | no disponible (pesos publicados en formato PyTorch; compatible con cuantizacion int8/4-bit via herramientas externas) |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (pytorch_model.bin / safetensors segun repo); tamano del repo 5,8 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura mT5, una variante multilingue de T5 basada en un transformer encoder-decoder con atencion completa, normalizacion de capas y embeddings de posicion relativos. La version base cuenta con 580 millones de parametros, 12 capas en encoder y 12 en decoder, con un vocabulario SentencePiece compartido de aproximadamente 250.000 tokens disenado para cubrir mas de 100 idiomas.

El ajuste fino se realizo sobre OPUS-100, un corpus paralelo multilingue derivado de OPUS, en el par tr-en con aproximadamente 100.000 pares de frases. El entrenamiento es supervisado con el objetivo estandar de seq2seq (cross-entropy sobre tokens desplazados) y la seleccion del checkpoint final se hizo maximizando BLEU en el conjunto de validacion. No se documenta en la informacion disponible el uso de RLHF, DPO, decodificacion especulativa ni otras innovaciones tecnicas adicionales; se trata de un fine-tuning convencional orientado a producir una linea base reproducible.

## Capacidades

- Traduccion automatica turco -> ingles de frases y parrafos cortos.
- Generacion de texto condicionada a una secuencia de entrada (seq2seq generico).
- Manejo de terminologia y estructuras morfologicas del turco (lengua aglutinante) gracias al preentrenamiento multilingue de mT5.
- Soporte de tokenizacion SentencePiece multilingue, lo que facilita la transferencia desde otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada en la practica al par tr-en tras el ajuste fino.

## Casos de uso

- Linea base academica para investigacion en traduccion tr-en: util para comparar nuevas tecnicas (aumento de datos, adaptacion de dominio, decodificacion restringida) contra un punto de referencia publicado y reproducible.
- Traduccion de documentacion tecnica turca a ingles en entornos internos: el modelo puede procesar parrafos cortos y servir como primer paso en un pipeline con revision humana, dado su ajuste especifico al par.
- Preprocesamiento de corpus para NLP: traduccion de reseñas, articulos o notas turcas a ingles para alimentar modelos downstream que solo operan en ingles.
- Prototipado rapido de sistemas de traduccion: al ser un modelo de 580M, se puede desplegar en una sola GPU consumer para validar arquitecturas de servicio antes de escalar a modelos mayores.
- Localizacion de contenido web de bajo volumen: traduccion de paginas de producto, correos o formularios del turco al ingles con post-edicion ligera.
- Evaluacion de metricas de traduccion: uso como sistema de referencia en experimentos que miden BLEU/chrF, ya que el checkpoint fue seleccionado precisamente por BLEU de validacion.
- Generacion de pares paralelos sinteticos: traduccion masiva de texto turco monolingue para crear datos de entrenamiento adicionales en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona BLEU y chrF como metricas de evaluacion y que el checkpoint se selecciono por mejor BLEU de validacion, pero no se proporcionan valores numericos concretos ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos (580M parametros), mas memoria para activaciones y cache de atencion; en la practica se recomienda al menos 4-6 GB.
- VRAM estimada en fp16/bf16: alrededor de 1,2 GB para pesos; 3-4 GB totales recomendados.
- VRAM estimada en cuantizacion 8-bit: aproximadamente 0,6 GB para pesos; 2-3 GB totales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060 12 GB, RTX 4060, RTX 4090); para lotes grandes o servicio concurrente se recomienda A10, L4, A100 o H100.
- Cabe holgadamente en GPU consumer, incluidas GTX 1660 6 GB o superiores.
- Opciones de despliegue: PyTorch nativo con `transformers`, vLLM (soporte seq2seq limitado, verificar version), TGI, y conversion a GGUF para llama.cpp/Ollama aunque con soporte variable para mT5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de 580M en una GPU moderna se espera un throughput alto en modo batch, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mT5-base-tr-en (NIRVLab) | 580M | no disponible | tr, en | no disponible | Hugging Face |
| google/mt5-base (base sin ajustar) | 580M | 512 tokens | >100 idiomas | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-tr-en | no disponible | no disponible | tr, en | CC-BY 4.0 (segun modelo) | Hugging Face |
| facebook/nllb-200-distilled-600M | 600M | 1024 tokens | 200 idiomas | CC-BY-NC 4.0 | Hugging Face |

La comparativa se limita a datos publicos generales de cada modelo; no se dispone de resultados de benchmarks del checkpoint de NIRVLab para establecer comparaciones de calidad cuantitativas.

## Limitaciones y advertencias

- No se especifica licencia en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de usarlo en produccion.
- El modelo esta ajustado exclusivamente para tr -> en; no se ha validado su rendimiento en la direccion inversa ni en otros pares.
- Riesgo de alucinacion y de traducciones fluidas pero semanticamente incorrectas, especialmente en frases largas, terminologia especializada o dominios alejados de OPUS-100.
- El corpus de ajuste (100.000 pares) es relativamente pequeno, lo que puede limitar la cobertura de dominios tecnicos, legales o cientificos.
- No se documentan evaluaciones de sesgo; al heredar el preentrenamiento de mT5, puede reproducir sesgos presentes en los datos web multilingues.
- La longitud de contexto efectiva no esta documentada en la model card; mT5-base maneja secuencias de hasta 512 tokens, lo que restringe la traduccion de documentos largos sin segmentacion.
- Modelo de investigacion con 27 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- No soporta tool calling ni flujos de agente; no debe emplearse como asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NIRVLab/mt5-base-tr-en
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Paper de mT5: https://arxiv.org/abs/2010.11934
- Paper de OPUS-100: https://arxiv.org/abs/2004.11867
- Repositorio OPUS: https://opus.nlpl.eu/
