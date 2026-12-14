# veripazari/modernbert-tr-base-1k

## Resumen

ModernBERT-TR 1k es un modelo encoder de tipo BERT basado en la arquitectura ModernBERT, desarrollado originalmente por el grupo ytu-ce-cosmos de la Universidad Tecnica de Yildiz (Turquia) y archivado en el Hub por VeriPazari. Con 149,4 millones de parametros, ha sido preentrenado desde cero sobre 144,4 mil millones de tokens en turco, lo que lo convierte en un modelo de referencia para tareas de comprension del lenguaje en ese idioma.

El modelo resuelve el problema de disponer de un encoder moderno, eficiente y especificamente entrenado para la morfologia aglutinante del turco, frente a alternativas multilingues o heredadas de BERT. Incorpora innovaciones de ModernBERT como RoPE, activaciones GLU, atencion local-global alternada y Flash Attention, junto con un tokenizador WordPiece de 50K vocabulario optimizado para turco.

Es relevante ahora porque demuestra que un modelo de 150M de parametros puede superar a encoders hasta cuatro veces mas grandes en tareas de clasificacion y representacion semantica en turco, con una licencia permisiva Apache 2.0. Su ventana de contexto es de 1.024 tokens, adecuada para clasificacion de frases, NER y recuperacion de informacion a nivel de parrafo corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT: RoPE, GLU, atencion local-global alternada, Flash Attention) |
| Parametros totales | 149.378.392 (~150M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT: 22 capas, dimension oculta de 768, 12 cabezas de atencion, embeddings rotatorios (RoPE) en lugar de embeddings posicionales absolutos, activaciones GLU y un patron de atencion alternado entre capas locales y globales. Emplea Flash Attention y entrenamiento con empaquetado de secuencias (sequence packing) para maximizar el rendimiento. El tokenizador es un WordPiece de 50K vocabulario entrenado especificamente sobre datos turcos, disenado para manejar la rica morfologia aglutinante del idioma.

El preentrenamiento se realizo desde cero con objetivo de modelado de lenguaje enmascarado (MLM) al 30% de mascaras en entrenamiento y 15% en evaluacion. El corpus combina FineWeb-2 turco (41,2B tokens) con el corpus BertTurk repetido cinco veces (31,0B tokens), totalizando 72,2B tokens por epoca durante 2 epocas (144,4B tokens en total). Se uso el optimizador StableAdamW con tasa de aprendizaje maxima 2e-4 y programacion coseno, batch de 256 secuencias (262K tokens por paso), precision mixta BF16 y 4 GPU NVIDIA H100 durante 623 horas-GPU. No se menciona RLHF ni DPO, al tratarse de un encoder y no de un modelo generativo.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) para prediccion de tokens ocultos en texto turco.
- Generacion de representaciones contextuales (embeddings) para clasificacion de texto, analisis de sentimiento, deteccion de temas y NER.
- Clasificacion de secuencias mediante fine-tuning o linear probing congelado.
- Similitud semantica de frases (STS) y inferencia de lenguaje natural (NLI).
- Recuperacion de informacion y ranking de documentos en turco.
- Comprension academica y respuesta a preguntas extractivas tras fine-tuning.
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al turco; no se declaran otros idiomas.

## Casos de uso

- Clasificacion de resenas y analisis de sentimiento en turco: el modelo puede afinarse con una cabeza lineal para clasificar opiniones de productos o servicios, aprovechando su rendimiento en las 11 tareas del benchmark turco (60,2 de F1 medio en linear probing).
- Moderacion de contenido: deteccion de discurso de odio, spam o contenido toxico en plataformas turcoparlantes mediante fine-tuning sobre datasets etiquetados, con la ventaja de un encoder ligero de 150M que permite alto throughput.
- Busqueda semantica y recuperacion de informacion: generacion de embeddings de frases para indexar y recuperar documentos en turco en sistemas RAG o motores de busqueda interna, gracias a su buen rendimiento en tareas de STS e IR.
- Extraccion de entidades nombradas (NER): identificacion de personas, organizaciones y lugares en textos turcos para pipelines de enriquecimiento de datos o procesamiento de documentos.
- Enrutamiento y clasificacion de tickets de soporte: categorizacion automatica de consultas de clientes en centros de atencion en turco, con latencia baja y coste reducido al caber en GPU de consumo.
- Analisis de encuestas y feedback abierto: procesamiento por lotes de respuestas de texto libre para extraer temas y sentimiento en estudios de mercado o investigacion social en Turquia.
- Filtrado y deduplicacion de corpus: uso de los embeddings del encoder para detectar near-duplicates y clasificar calidad de documentos en pipelines de curacion de datos turcos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | ModernBERT-TR 1k | Comparativa |
|---|---|---|---|
| Turkish NLP Benchmark (11 tareas, linear probing congelado) | F1 medio | 60,2 | Turkish-E5-large (560M): 53,2; mmBERT (307M): 54,9; TabiBERT (~150M): 49,1; BERTurk (111M): 35,3 |
| TabiBench (28 tareas, fine-tuning completo) | F1 medio | 77,28 | TabiBERT (~150M): 77,58; BERTurk (110M): 75,96 |

Segun la model card, el modelo logra una mejora relativa del +13,1% frente al segundo mejor modelo en linear probing y del +70,3% frente a BERTurk, superando a modelos hasta cuatro veces mas grandes. En TabiBench completo queda ligeramente por detras de TabiBERT (77,28 frente a 77,58), aunque lidera en 5 de las 8 categorias (clasificacion de texto, STS, NLI, comprension academica y recuperacion de informacion); TabiBERT lidera en codigo y QA por haber sido entrenado con datos de codigo y matematicas.

## Requisitos de hardware

- VRAM para inferencia en FP32: aproximadamente 0,6 GB solo para pesos; en BF16/FP16 unos 0,3 GB. Con overhead de activaciones y batch pequeno, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas para produccion: NVIDIA A100, H100 o L4 para alto throughput; tambien funciona bien en T4.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (nativo), Optimum/ONNX Runtime, TorchScript, Text Embeddings Inference (TEI) para servir embeddings, y exportacion a ONNX para entornos de baja latencia. llama.cpp y Ollama no aplican al ser un encoder no generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su tamano (150M) se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 linear probing (11 tareas) | F1 TabiBench (28 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ModernBERT-TR 1k | ~150M | 1.024 | 60,2 | 77,28 | Apache 2.0 | Hugging Face |
| TabiBERT | ~150M | no disponible | 49,1 | 77,58 | no disponible | Hugging Face |
| BERTurk | 111M | 512 (BERT estandar) | 35,3 | 75,96 | no disponible | Hugging Face |
| Turkish-E5-large | 560M | no disponible | 53,2 | no disponible | no disponible | Hugging Face |
| mmBERT | 307M | no disponible | 54,9 | no disponible | no disponible | Hugging Face |

ModernBERT-TR 1k destaca en representaciones congeladas (linear probing), donde supera claramente a modelos mas grandes, mientras que en fine-tuning completo queda practicamente empatado con TabiBERT. Su ventaja diferencial es la combinacion de tamano reducido, contexto de 1.024 tokens (el doble que BERT clasico) y licencia Apache 2.0 explicita.

## Limitaciones y advertencias

- Solo soporta turco; no esta entrenado para otros idiomas y su uso multilingue daria resultados pobres.
- Ventana de contexto de 1.024 tokens, insuficiente para documentos largos sin truncado o segmentacion previa.
- Es un encoder de modelado de lenguaje enmascarado, no un modelo generativo: no produce texto libre ni soporta chat, tool calling o razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las predicciones fill-mask pueden ser incorrectas o reflejar sesgos del corpus FineWeb-2 y BertTurk.
- Los sesgos presentes en los datos de entrenamiento (web turca y corpus BertTurk) pueden propagarse a las representaciones y clasificaciones; no se documenta una evaluacion de sesgos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- La model card indica que el modelo fue desarrollado originalmente por ytu-ce-cosmos y archivado por VeriPazari; conviene referenciar el repositorio original para la version canonica.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones de los datasets de origen (FineWeb-2 y BertTurk Corpus).
- No se documentan tipos de cuantizacion soportados ni cifras de latencia/throughput en produccion.

## Enlaces

- Hugging Face (repo archivado): https://huggingface.co/veripazari/modernbert-tr-base-1k
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base-1k
- Pagina web del proyecto: https://cosmos-ytu.github.io/modernbert-tr-1k/
- Codigo de entrenamiento: https://github.com/Cosmos-YTU/ModernBERT
- Codigo de evaluacion: https://github.com/mrbesher/encoder-fast-eval
- Preprint (Research Square): https://doi.org/10.21203/rs.3.rs-9500377/v1
- ModernBERT (arquitectura base): https://huggingface.co/answerdotai/ModernBERT-base
- Codigo ModernBERT: https://github.com/AnswerDotAI/ModernBERT
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Corpus BertTurk: https://github.com/dbmdz/berts
- Plataforma VeriPazari: https://veripazari.com.tr
