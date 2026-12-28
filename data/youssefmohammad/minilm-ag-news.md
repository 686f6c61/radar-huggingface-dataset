# youssefmohammad/minilm-ag-news

## Resumen

minilm-ag-news es un clasificador de temas de noticias en ingles obtenido al ajustar (fine-tuning) el modelo sentence-transformers/all-MiniLM-L6-v2 sobre 20.000 articulos del corpus AG News. Lo desarrolla el usuario de Hugging Face youssefmohammad y su tarea es asignar un texto corto de noticia a una de cuatro categorias: World, Sports, Business o Sci/Tech.

El modelo deriva de una arquitectura transformer tipo BERT con 22,7 millones de parametros, un tamano muy reducido que permite entrenamiento e inferencia en CPU. El ajuste se completo en 55 minutos sobre la CPU de un portatil, y el autor publica tambien una version ONNX cuantizada en int8 de 23 MB que mantiene practicamente la misma precision (92,18 % frente a 92,25 % en PyTorch) con una latencia mediana de 5,3 ms por texto.

Su relevancia ahora es practica: demuestra un flujo completo de clasificacion de texto ligero y reproducible, con pesos en safetensors y ONNX, licencia MIT, y metricas declaradas sobre el conjunto de test de AG News. Es util como linea base barata para enrutado de noticias o etiquetado previo, no como modelo de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM, encoder) |
| Parametros totales | 22.714.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | ONNX int8 (onnx/model_quantized.onnx); pesos PyTorch en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (modelo base Apache 2.0) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de all-MiniLM-L6-v2, que a su vez procede de la familia MiniLM de Microsoft y se distribuye como modelo de sentence-transformers. Sobre esa base se anadio una cabeza de clasificacion de secuencias con cuatro etiquetas (World, Sports, Business, Sci/Tech) y se ajusto de forma supervisada.

El entrenamiento uso 20.000 articulos del split de entrenamiento de AG News (5.000 por tema) con las entidades HTML corruptas reparadas, optimizador AdamW con tasa de aprendizaje 1e-4, calentamiento y decaimiento lineales, lotes de 32, 2 epocas y semilla 0. Las epocas y la cuantizacion int8 se seleccionaron sobre 2.000 articulos adicionales del conjunto de entrenamiento. El autor indica que probo tres conjuntos de entrenamiento mayores o mas recientes y ninguno supero la regla de seleccion fijada de antemano. No se menciona uso de RLHF ni DPO, algo esperable en un clasificador supervisado de este tamano.

## Capacidades

- Clasificacion de texto corto en ingles en cuatro categorias de noticias: World, Sports, Business y Sci/Tech.
- Salida de logits y probabilidades por clase via pipeline de transformers o via ONNX Runtime.
- Ejecucion en CPU sin PyTorch usando el modelo ONNX cuantizado en int8.
- Inferencia de baja latencia (mediana de 5,3 ms por texto en la version int8 sobre un AMD Ryzen 7 4750U con 8 hilos).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.
- No es multilingue: solo ingles.

## Casos de uso

- Enrutado de titulares en un agregador de noticias: clasificar cada titular en una de las cuatro secciones antes de mostrarlo, con 128 tokens de contexto y latencia de milisegundos, suficiente para procesar miles de articulos por minuto en CPU.
- Etiquetado previo en un pipeline de datos: asignar una categoria gruesa a un corpus de noticias en ingles antes de un analisis mas fino o de un modelo mayor, usando la version int8 de 23 MB en contenedores sin GPU.
- Filtrado rapido de contenido en un boletin o feed RSS: descartar o agrupar noticias por tema con un coste de computo minimo en un servidor compartido.
- Linea base en experimentos de clasificacion: comparar cualquier clasificador nuevo contra este modelo, que sirve como referencia barata y reproducible con 92,25 % de precision en AG News.
- Clasificacion en el navegador o en el borde: la demo publica ejecuta el modelo en el navegador, lo que permite escenarios de privacidad donde el texto no sale del dispositivo.
- Monitorizacion de menciones de empresa o sector: agrupar noticias por tema (Business frente a Sci/Tech, por ejemplo) para alimentar paneles de seguimiento con un modelo que cabe en cualquier maquina.
- Docencia y prototipado: ejemplo completo de fine-tuning de un transformer pequeno en CPU con evaluacion, cuantizacion y despliegue ONNX en un mismo repositorio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de AG News (7.600 articulos):

| Modelo | Precision | Tamano | Tiempo mediano por texto |
|---|---|---|---|
| TF-IDF + regresion logistica（mismos datos) | 89,50 % | 5,7 MB | 0,6 ms |
| minilm-ag-news, PyTorch | 92,25 % | 90,9 MB | 15,4 ms |
| minilm-ag-news, ONNX int8 | 92,18 % | 23,0 MB | 5,3 ms |

Metricas del model-index: accuracy 0,9225 y Macro-F1 0,922 en el split test de fancyzhx/ag_news, ambas marcadas como no verificadas.

Evaluacion en textos no vistos durante el entrenamiento (articulos de Wikinews, modelo int8, promedio de los cuatro temas):

| Textos | Precision |
|---|---|
| 260 articulos de 2018 a 2026, titular y primera frase | 84,2 % (intervalo del 95 %: 79 a 89 %) |
| Los mismos articulos, solo titular | 81,8 % (77 a 87 %) |
| 240 titulares adicionales de 2011 a 2025 | 89,2 % (85 a 93 %) |

Los tiempos se midieron en un AMD Ryzen 7 4750U con 8 hilos.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal. El modelo PyTorch ocupa unos 91 MB y el ONNX int8 23 MB; funciona en cualquier portatil moderno.
- VRAM en GPU: no disponible de forma explicita; por tamano de pesos, menos de 1 GB en fp32 y del orden de decenas de MB en int8, por lo que cabe en cualquier GPU consumer, incluida una RTX 3060 o inferior.
- GPU recomendadas: no es necesario GPU; si se usa, cualquier A100, H100, RTX 4090 o similar funciona sin aprovechar su capacidad.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime (recomendado por el autor para CPU), text-embeddings-inference segun los tags del repositorio y despliegue en navegador para la demo.
- Latencia y throughput: 5,3 ms por texto (mediana) con ONNX int8 y 15,4 ms con PyTorch en el hardware indicado; el throughput estimado con 8 hilos seria de varios cientos de textos por segundo en int8, aunque el autor no publica una cifra agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en AG News | Licencia |
|---|---|---|---|---|
| minilm-ag-news | 22,7 M | 128 tokens | 92,25 % (declarado) | MIT |
| all-MiniLM-L6-v2 (base, sin ajustar a la tarea) | 22,7 M | 256 tokens | no disponible | Apache 2.0 |
| TF-IDF + regresion logistica (mismos datos) | no aplica | no disponible | 89,50 % | no disponible |
| DistilBERT-base-uncased ajustado a AG News | no disponible | 512 tokens | no disponible | Apache 2.0 (base) |

La comparativa directa con otros clasificadores de AG News publicados no esta disponible en la informacion consultada; el unico punto de referencia con numeros es el traslado clasico TF-IDF del propio autor y el modelo base sin ajustar.

## Limitaciones y advertencias

- El corpus AG News tiene unos 20 anos: nombres, empresas y tecnologias posteriores pueden confundir al modelo.
- Siempre elige una de las cuatro categorias, incluso para textos que no son noticias o no estan en ingles, y puede hacerlo con confianza alta. El repositorio de GitHub anade una comprobacion que aviso sobre 42 de 48 textos de ese tipo, pero no forma parte de los archivos publicados en Hugging Face.
- El modelo esta sobreconfiado: dividir los logits por 1,22 antes del softmax reduce la brecha media entre confianza y precision de 3,3 a 1,9 puntos en AG News. El pipeline de transformers no aplica esa correccion.
- Business y Sci/Tech se solapan: casi la mitad de los errores son confusiones entre esas dos clases.
- Limite de 128 tokens: los textos mas largos deben recortarse, como hacen los ejemplos de la model card.
- El rendimiento cae en noticias recientes: 84,2 % en articulos de Wikinews de 2018 a 2026.
- No debe usarse para decisiones sobre personas ni para juzgar la veracidad de noticias.
- Licencia: MIT para este modelo, pero el modelo base es Apache 2.0 y AG News se recopilo para investigacion y uso no comercial; el autor recomienda consultar la pagina del corpus antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youssefmohammad/minilm-ag-news
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/youssefmohammad/news-topic-classifier
- Codigo, experimentos y resultados completos en GitHub: https://github.com/youssefmohammedex-code/cpu-text-classifier
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Corpus AG News (pagina original archivada): https://web.archive.org/web/20261112071833/http://groups.di.unipi.it/~gulli/AG_corpus_of_news_articles.html
- Dataset en Hugging Face: https://huggingface.co/datasets/fancyzhx/ag_news
