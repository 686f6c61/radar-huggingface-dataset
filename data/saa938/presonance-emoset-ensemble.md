# saa938/presonance-emoset-ensemble

## Resumen

Presonance EmoSet ensemble es un conjunto de cuatro codificadores de imagen adaptados a la tarea de clasificación de emociones, publicado por el usuario saa938 en Hugging Face. No es un modelo único ni un transformer generativo, sino un ensemble de clasificación de imágenes construido sobre cuatro backbones de visión de terceros: OpenAI CLIP-L14, BAAI EVA02-L14, Meta PE-Core-L14 y Google SigLIP2-giant. Los cuatro backbones fueron afinados (fine-tuning completo, no solo una cabeza sobre características congeladas) y combinados mediante una selección validada sobre el split de validación oficial.

El modelo resuelve una tarea concreta: asignar una de ocho categorías de emoción (amusement, awe, contentment, excitement, anger, disgust, fear, sadness) a una imagen, siguiendo la taxonomía del dataset EmoSet-118K. Su relevancia actual radica en que declara un 87,1077 % de accuracy sobre el split de test oficial de 17.716 imágenes, lo que supone una mejora de 1,9982 puntos porcentuales frente a una réplica propia del modelo externo PerceptCLIP. El autor es explícito al señalar que se trata de una evaluación autoinformada y no de un ranking certificado.

El repositorio ocupa 4,2 GB y requiere descargar los pesos completos y ejecutar el código incluido (`predict.py`), ya que no es un `AutoModel` de Transformers ni un endpoint alojado. La licencia es `presonance-research-only`, de uso exclusivamente investigador, con componentes upstream que conservan sus licencias MIT y Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cuatro codificadores de imagen tipo transformer ViT (CLIP-L14, EVA02-L14, PE-Core-L14, SigLIP2-giant) con cabezas de clasificación afinadas |
| Parametros totales | no disponible (cuatro backbones; el mayor es SigLIP2-giant) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada 336 px en la mayoría de miembros; 384 px en SigLIP2) |
| Tipos de cuantizacion | FP16 (serialización validada); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (tarea visual, sin componente textual) |
| Licencia | presonance-research-only (uso exclusivo de investigación); componentes upstream MIT y Apache-2.0 |
| Formato de pesos | safetensors (pesos timm), repo de 4,2 GB con código Python |
| Tarea | Clasificación de imágenes en 8 emociones |
| Numero de clases | 8 (amusement, awe, contentment, excitement, anger, disgust, fear, sadness) |
| Modelos base | timm/eva02_large_patch14_clip_336.merged2b, timm/vit_pe_core_large_patch14_336.fb, timm/vit_giantopt_patch16_siglip_384.v2_webli, CLIP-L14 |
| Libreria | timm |
| Hardware validado | GPU CUDA capaz de alojar al miembro mayor; ejecución secuencial |

## Arquitectura y entrenamiento

La arquitectura es un ensemble de cuatro codificadores ViT independientes, cada uno afinado sobre la tarea de clasificación de emociones de EmoSet. Los backbones son CLIP-L14 de OpenAI, EVA02-L14 de BAAI, PE-Core-L14 de Meta (Perception Models) y SigLIP2-giant de Google. El autor subraya que los cuatro backbones fueron afinados, no solo una cabeza sobre características congeladas. Los miembros y sus checkpoints seleccionados (época 6) se fijaron usando el split de validación oficial de 5.905 imágenes, sin nuevo entrenamiento ni nueva selección en la réplica de publicación.

La innovación técnica principal es la combinación de cuatro familias de codificadores con sesgos inductivos distintos, lo que aporta diversidad al ensemble. La evaluación se realizó sobre el split de test oficial de 17.716 imágenes, con serialización FP16 de los pesos. El autor advierte que el proyecto ha inspeccionado repetidamente resultados de test, que el solapamiento con datos de preentrenamiento es desconocido y que la criba de huellas no detecta todo el solapamiento semántico o de fuente; por tanto, no debe interpretarse como una replicación prospectiva intacta. No se documentan detalles sobre volumen de tokens de entrenamiento (es una tarea visual), composición del dataset más allá de EmoSet-118K ni uso de RLHF o DPO.

## Capacidades

- Clasificación de imágenes en ocho categorías de emoción según la taxonomía EmoSet.
- Inferencia por lotes (`batch_size` configurable, validado hasta 64 en el ejemplo).
- Ejecución secuencial de los cuatro miembros en GPU CUDA.
- Adaptación de dominio mediante fine-tuning completo de los cuatro backbones, no solo de la cabeza.
- Transferencia a expresión facial: el autor reporta evaluación sobre FER2013 (MTEB/MIEB) sin fine-tuning adicional sobre ese dataset.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step: es un clasificador puro.
- No soporta visión generativa ni audio; solo clasificación de imagen.

## Casos de uso

- Moderación de contenido visual: el ensemble puede etiquetar imágenes según su carga emocional (ira, miedo, asco) para priorizar revisiones humanas en plataformas con grandes volúmenes de contenido.
- Análisis de experiencia de usuario en productos digitales: clasificar capturas o creatividades publicitarias por emoción predominante para medir el tono afectivo de campañas antes de su lanzamiento.
- Investigación en psicología computacional: usar las ocho etiquetas como variable dependiente en estudios que correlacionan estímulos visuales con categorías emocionales, siempre con la cautela de que el modelo describe categorías del dataset, no sentimientos de personas concretas.
- Etiquetado asistido de datasets de imágenes: preanotar grandes colecciones con las ocho clases y revisar manualmente solo los casos de baja confianza, reduciendo el coste de anotación.
- Análisis de expresión facial en investigación: el autor reporta transferencia a FER2013 (58,7295 % de accuracy frente a 53,9928 % de e5-v), lo que permite usar el modelo como extractor de representación emocional en pipelines de análisis facial.
- Filtrado de contenido en redes sociales: detectar imágenes con carga emocional negativa intensa para enrutarlas a sistemas de soporte o revisión, aprovechando la diversidad de los cuatro backbones para reducir falsos positivos.
- Benchmarking interno de codificadores visuales: servir como referencia reproducible para comparar nuevas arquitecturas ViT en una tarea de clasificación de 8 clases con un test oficial de 17.716 imágenes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (evaluación autoinformada, no verificada de forma independiente):

| Modelo / condicion | Accuracy en TEST oficial de EmoSet-118K |
|---|---:|
| Este ensemble descargable (exacto) | 87,1077 % |
| Replica propia del modelo externo PerceptCLIP | 85,1095 % |
| Ensemble histórico antes de serialización FP16 (mismo autor) | 87,1246 % |
| Ensemble descargable sin 229 imágenes casi duplicadas (17.487 imágenes) | 87,0189 % |

Mejora frente a la réplica de PerceptCLIP: 1,9982 puntos porcentuales, con intervalo de confianza bootstrap pareado del 95 % de [1,6087; 2,3990].

Resultados de transferencia a FER2013 (MTEB/MIEB), sin fine-tuning sobre FER2013:

| Modelo | Accuracy nativa FER2013 | Balanced accuracy | Macro-F1 |
|---|---:|---:|---:|
| Este ensemble (sin cambios) | 58,7295 % | 58,1306 % | 0,492365 |
| Replica fresca de e5-v (externo) | 53,9928 % | 53,8549 % | 0,487618 |
| CLIP adaptado solo (miembro del ensemble) | 57,7765 % | no disponible | no disponible |
| CLIP original emparejado | 47,0075 % | no disponible | no disponible |

Mejora nativa sobre e5-v: 4,7367 puntos porcentuales, con intervalo ajustado del 95 % de [3,6699; 5,7797]. En el diagnóstico post-hoc con tope de 2.000 iteraciones, el ensemble se mantiene en 58,7295 % y e5-v sube a 54,0513 %; con e5-v normalizado por unidad, la ventaja es de 3,6640 puntos, intervalo [2,7642; 4,5895]. El autor no reclama superioridad significativa en macro-F1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 4,2 GB en FP16 y los modelos se ejecutan secuencialmente, por lo que la VRAM necesaria equivale al miembro mayor (SigLIP2-giant, el de más parámetros) más el lote de imágenes.
- GPU recomendadas: cualquier GPU CUDA capaz de alojar al miembro mayor; el autor no especifica modelos concretos. Por el tamaño de los backbones (ViT-L y ViT-g), se requiere al menos una GPU de 16-24 GB para ejecución cómoda con lotes moderados.
- GPU de consumo: probablemente cabe en RTX 4090 (24 GB) y posiblemente en RTX 3090 (24 GB), dado que la ejecución es secuencial y en FP16; no confirmado por el autor.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo). El despliegue se realiza con el script `predict.py` incluido, que usa `timm` y `torch`, y `huggingface_hub` para la descarga.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `batch_size=64` y `torch.backends.cuda.matmul.allow_tf32 = True`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy EmoSet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Presonance EmoSet ensemble (este) | Cuatro ViT-L/g (no desglosado) | Imagen 336-384 px | 87,1077 % | presonance-research-only | Hugging Face, repo completo 4,2 GB |
| PerceptCLIP (externo) | no disponible | Imagen | 85,1095 % (réplica del autor) | no disponible | Referencia en arXiv:2503.13260 |
| e5-v (externo, FER2013) | no disponible | Imagen | 53,9928 % (FER2013) | no disponible | Referencia comparativa en la model card |
| CLIP-L14 original | ViT-L/14 | Imagen 336 px | 47,0075 % (FER2013) | MIT (OpenAI CLIP) | Ampliamente disponible |

La comparación con PerceptCLIP es la más directa en EmoSet; e5-v y CLIP original se comparan solo en la tarea de transferencia a FER2013. No se dispone de datos de otros ensembles de EmoSet en la información proporcionada.

## Limitaciones y advertencias

- Evaluación autoinformada: el 87,1077 % no es un ranking de competición aceptado ni un primer puesto mundial certificado; el propio autor lo indica.
- Contaminación potencial: el proyecto ha inspeccionado repetidamente resultados de test y el solapamiento con datos de preentrenamiento es desconocido; la criba de huellas no detecta todo el solapamiento semántico o de fuente. No debe interpretarse como replicación prospectiva intacta.
- Licencia restrictiva: `presonance-research-only` impide el uso comercial del código y los pesos adaptados; los componentes upstream conservan sus licencias MIT y Apache-2.0, que deben respetarse por separado.
- Sesgos: las ocho categorías provienen de la taxonomía de EmoSet y pueden no cubrir la diversidad emocional real; no se documentan análisis de sesgo por género, etnia o edad.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar emociones con alta confianza a imágenes ambiguas o fuera de distribución.
- Limitaciones de idioma: no aplica (tarea visual), pero las etiquetas están en inglés y la taxonomía está anclada a la anotación de EmoSet.
- Los resultados en FER2013 son una evaluación de transferencia sin fine-tuning; el autor no reclama superioridad significativa en macro-F1 (0,492365 frente a 0,487618).
- Los outputs describen categorías del dataset asociadas a imágenes, no miden los sentimientos de una persona concreta ni la inteligencia emocional general.
- Derechos de las fotografías: la licencia del código de EmoSet no resuelve por sí sola los derechos de todas las imágenes; hay que verificar los términos originales del dataset antes de reutilizarlo.
- No es un `AutoModel` de Transformers: requiere descargar el repositorio completo y ejecutar código propio, lo que complica su integración en pipelines estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-emoset-ensemble
- Repositorio EmoSet: https://github.com/JingyuanYY/EmoSet
- Página del proyecto EmoSet: https://vcc.tech/EmoSet
- OpenAI CLIP: https://github.com/openai/CLIP
- BAAI EVA: https://github.com/baaivision/EVA
- Meta Perception Models: https://github.com/facebookresearch/perception_models
- Paper de referencia (arXiv:2502.14786): https://arxiv.org/abs/2502.14786
- Paper de PerceptCLIP (arXiv:2503.13260): https://arxiv.org/abs/2503.13260
- Informe de referencia fría (COLD_REFERENCE_REPORT.md): incluido en el repositorio del modelo
- Resultados y diagnósticos (COLD_REFERENCE_RESULTS.json): incluido en el repositorio del modelo
- Archivo de evaluación (evaluation.json): incluido en el repositorio del modelo
- Documento de validación (VALIDATION.md): incluido en el repositorio del modelo
- Licencia (LICENSE) y avisos (NOTICE): incluidos en el repositorio del modelo
