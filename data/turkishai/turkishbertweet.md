# turkishai/TurkishBERTweet

## Resumen
TurkishBERTweet es un modelo de lenguaje de tipo encoder basado en la arquitectura RoBERTa, disenado especificamente para el analisis de redes sociales en turco. Lo desarrolla VRLLab y este repositorio de Hugging Face (turkishai/TurkishBERTweet) es un espejo comunitario con los pesos sin cambios respecto al original. Resuelve el problema de representar y clasificar texto informal de Twitter en turco, incluyendo emojis, hashtags y enlaces, mediante un preprocesador especifico.

El modelo tiene 163 millones de parametros, una longitud maxima de secuencia de 128 tokens y fue preentrenado con 894 millones de tweets en turco sin normalizar mayusculas (uncased). Su relevancia actual reside en que una parte de la investigacion y de los sistemas de moderacion y analisis de opinion sigue dependiendo de encoders especializados y rapido de ejecutar en CPU o GPUs de gama baja, en lugar de modelos generativos de gran tamano.

Se distribuye bajo licencia MIT y soporta PyTorch y JAX. Incluye adaptadores LoRA publicados para clasificacion de sentimiento y deteccion de discurso de odio, lo que permite usar el modelo como base en tareas de analisis social sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, base) |
| Parametros totales | 163 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (monolingual) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo compatible con transformers; tama\u00f1o del repo 1.3 GB) |

## Arquitectura y entrenamiento
TurkishBERTweet es un encoder transformer de la familia RoBERTa en configuracion base, con 163 millones de parametros. Fue preentrenado de forma autocontenida (masked language modeling) sobre un corpus de 894 millones de tweets en turco, en modo uncased. La model card no detalla el numero de tokens totales, la composicion exacta del dataset ni si hubo tecnicas de alineamiento adicionales como DPO, que en un encoder preentrenado con MLM no suele aplicarse.

La innovacion destacable no esta en la arquitectura, sino en el flujo de preprocesamiento especifico para Twitter: el preprocesador `preprocess` normaliza mayusculas y transforma emojis, hashtags y URL a tokens especiales como `<emoji> ... </emoji>`, `<hashtag> ... </hashtag>` y `<http> ... </http>`. Este tratamiento reduce el ruido de texto informal y mejora las tareas posteriores de extraccion de caracteristicas y clasificacion. El modelo se acompa\u00f1a de adaptadores LoRA: uno para analisis de sentimiento (VRLLab/TurkishBERTweet-Lora-SA) entrenado con 42.476 tweets y otro para deteccion de discurso de odio (VRLLab/TurkishBERTweet-Lora-HS) entrenado con 4.683 tweets.

## Capacidades
- Extraccion de representaciones de texto (embeddings por token) para tareas downstream de NLP en turco.
- Clasificacion de sentimiento (negativa, neutra, positiva) mediante el adaptador LoRA SA.
- Deteccion de discurso de odio mediante el adaptador LoRA HS.
- Rellenado de tokens enmascarados (masked language modeling), ilustrado en la model card con "bugun <mask> hissediyorum".
- Tratamiento de artefactos de redes sociales: emojis, hashtags y URLs convertidos a tokens explicitos por el preprocesador.
- No incluye generacion de texto autoregresiva, razonamiento multi-paso ni tool calling.
- Capacidad multilingue limitada a turco (monolingual).

## Casos de uso
- Moderacion de contenido en plataformas sociales: clasificar tweets como odio o no odio con el adaptador LoRA HS, cuyo F1 de test es 0.831, y priorizar revision humana en funcion de la probabilidad.
- Analisis de sentimiento en tiempo real: procesar menciones y comentarios con el adaptador SA (F1 de test 0.692) para medir la percepcion de marca o de una campana.
- Monitorizacion de opinion publica en turco: agrupar tweets mediante embeddings del encoder y detectar cambios de tono alrededor de eventos, aprovechando el preprocesador de hashtags y emojis.
- Sistemas de alerta temprana para crisis: clasificar grandes volumenes de tweets asociados a hashtags concretos y activar avisos cuando el sentimiento o la incidencia de odio supere un umbral.
- Enrutamiento de tickets de soporte: reducir los textos de entrada a embeddings de 768 dimensiones y alimentar un clasificador ligero para asignar departamentos o prioridades.
- Investigacion academica en sociolinguistica digital: disponer de una representacion preentrenada con 894 millones de tweets que captura jerga turca, emojis y abreviaturas, util como baseline o extractor de variables.
- Busqueda semantica y recomendacion de contenido: construir un indice vectorial de publicaciones turcas con los embeddings del encoder para recuperar posts similares.
- Analisis de discurso de odio con adaptacion a dominio: reentrenar o afinar los adaptadores LoRA sobre un corpus propio de 5.000-40.000 ejemplos sin modificar el modelo base.

## Benchmarks y rendimiento
Los datos de la model card se centran en los adaptadores LoRA. La imagen de resultados principales no es legible en la informacion disponible, por lo que no se pueden extraer cifras adicionales.

| Modelo | Entrenamiento | Dev F1 | Test F1 | Tama\u00f1o dataset |
|---|---|---|---|---|
| VRLLab/TurkishBERTweet-Lora-SA | Sentimiento | 0.687 | 0.692 | 42.476 tweets turcos |
| VRLLab/TurkishBERTweet-Lora-HS | Discurso de odio | 0.796 | 0.831 | 4.683 tweets turcos |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: cerca de 0.65 GB en FP32 (163 M parametros) y en torno a 0.33 GB en FP16; el repo ocupa 1.3 GB por incluir pesos y archivos auxiliares.
- Cabe holgadamente en cualquier GPU consumer de los ultimos 8-10 anos (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- GPU de datacenter recomendadas para procesado por lotes a gran escala: A100, H100 o L4; en inferencia masiva el cuello de botella sera el preprocesado, no la VRAM.
- Despliegue: transformers (PyTorch y JAX), TorchServe o Triton para produccion; ONNX Runtime y TensorRT son alternativas razonables, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Longitud maxima de 128 tokens, lo que limita el procesado por lotes a textos cortos tipo tweet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Observaciones |
|---|---|---|---|---|---|
| TurkishBERTweet | 163 M | 128 | Turco | MIT | Preentrenado con 894 M de tweets; adaptadores SA y HS publicados |
| BERTurk (dbmdz) | no disponible en la informacion disponible | no disponible | Turco | no disponible | Alternativa conocida para turco; sin datos aqui |
| XLM-RoBERTa | no disponible en la informacion disponible | no disponible | Multilingue | no disponible | Alternativa multilingue generica; sin datos aqui |
| RoBERTa base | 125 M | 512 | Ingles | MIT | Misma familia arquitectonica; no adaptado a turco ni a tweets |

La informacion disponible no incluye resultados comparativos con estos modelos, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias
- Longitud maxima de 128 tokens: los textos mas largos se truncan y se pierde contexto.
- Es un modelo monolingue en turco; el rendimiento en castellano, ingles u otros idiomas no esta garantizado.
- Preentrenado con texto de Twitter no normalizado en mayusculas y con ruido propio de redes sociales; puede no generalizar bien a prosa formal, normativa o periodistica.
- Sesgos heredados del corpus de 894 millones de tweets: no hay auditoria publicada de sesgos demograficos, politicos o geograficos en la informacion disponible.
- Riesgo de alucinacion no aplica de forma directa al no ser un modelo generativo, pero los clasificadores pueden producir etiquetas erroneas con alta confianza en textos fuera de dominio.
- Los metricas de los adaptadores son moderadas (dev F1 0.687 en sentimiento); conviene validar con datos propios antes de usarlos en produccion.
- El repositorio es un espejo comunitario (turkishai) del original VRLLab; para citas academicas y soporte debe usarse la fuente original.
- Licencia MIT permite uso comercial, pero no exime de responsabilidad en aplicaciones de moderacion o decisiones automatizadas; conviene incluir revision humana.
- No hay documentacion publicada sobre cuantizacion, despliegue en llama.cpp u Ollama ni latencias, por lo que deben validarse internamente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/turkishai/TurkishBERTweet
- Repositorio original: https://huggingface.co/VRLLab/TurkishBERTweet
- Adaptador de sentimiento: https://huggingface.co/VRLLab/TurkishBERTweet-Lora-SA
- Adaptador de discurso de odio: https://huggingface.co/VRLLab/TurkishBERTweet-Lora-HS
- Repositorio de codigo: https://github.com/ViralLab/TurkishBERTweet
- Articulo arXiv referenciado: arxiv:2311.18063
- Licencia MIT: https://opensource.org/license/mit
