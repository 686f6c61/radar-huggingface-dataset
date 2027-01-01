# Rathallah/ABSA-Shopee-Fashion-Checkpoints

## Resumen

ABSA-Shopee-Fashion-Checkpoints es una coleccion de 10 checkpoints de PyTorch (2,24 GB) para analisis de sentimiento basado en aspectos (ABSA) sobre resenas de moda de Shopee en indonesio. El autor, Rathallah, la publica como material del proyecto I-Smile Research Presentation 2027 (subtopico NLP - analisis de sentimiento) y compara tres enfoques: un baseline TF-IDF + regresion logistica, IndoBERT y IndoBERTweet.

Los checkpoints corresponden a dos modelos Transformer afinados como una tarea multi-tarea de seis cabeceras de clasificacion, una por aspecto (calidad, material, talla, diseno, color y comodidad). Cada variante se entrena con validacion cruzada de 5 pliegues, dando lugar a los ficheros `indobert_fold0-4_best.pt` (124,5M parametros, base `indobenchmark/indobert-base-p1`) e `indoberttweet_fold0-4_best.pt` (110,6M parametros, base `indobenchmark/indobertweet-base-uncased`).

Es relevante porque documenta un hallazgo practico: el orden de los modelos se invierte entre las etiquetas plateadas (silver) y el conjunto dorado (gold) anotado manualmente. IndoBERT gana en silver (Macro-F1 de 0,8579 frente a 0,8284), pero IndoBERTweet gana en gold (0,7430 frente a 0,6983), lo que sugiere que el preentrenamiento en dominio informal (tweets) se ajusta mejor al lenguaje coloquial de las resenas de Shopee que el preentrenamiento formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia BERT) afinado como clasificador multi-tarea de 6 cabeceras (IndoBERT base e IndoBERTweet base) |
| Parametros totales | 124,5M (IndoBERT) / 110,6M (IndoBERTweet) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints solo en PyTorch `.pt`) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), cargados con `torch.load` sobre la arquitectura de `demo/app.py` |

## Arquitectura y entrenamiento

Cada checkpoint parte de un encoder BERT de la familia IndoBERT y anade seis cabeceras de clasificacion simultaneas, una por aspecto de la resena (calidad, material, talla, diseno, color y comodidad). La etiqueta "netral" indica que el aspecto no se menciona en la resena. No se detalla el numero exacto de pasos, el regimen de hiperparametros ni si se empleo un esquema de perdida ponderada entre cabeceras; esa informacion no esta disponible en la ficha.

Los datos son 6.158 resenas de moda de Shopee etiquetadas en indonesio. El diseno limpio ("Clean Design B") separa 5.809 filas no-gold para entrenamiento y validacion de 349 filas gold anotadas manualmente para el test final, con un 0% declarado de fuga (leakage). El entrenamiento se ejecuto en GPU T4 de Kaggle con validacion cruzada de 5 pliegues. No se informa de datos de preentrenamiento propio ni de tecnicas de RLHF/DPO; el proyecto se limita al afinado supervisado de los encoders base.

## Capacidades

- Clasificacion de sentimiento por aspecto en resenas de moda en indonesio, con 6 cabeceras de salida.
- Deteccion de aspectos no mencionados mediante la etiqueta netral.
- Extraccion de sentimiento agregado por aspect (util para resumentes de producto).
- Prediccion en lote y por pliegue; el espacio de demo combina los 5 pliegues como ensemble.
- Sin soporte declarado de tool calling, function calling, agentes o razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo thinking.
- Capacidad multilingue limitada al indonesio; no hay evaluacion fuera de ese idioma.

## Casos de uso

- Analisis de resenas de moda en marketplaces indonesios: el ensemble de 5 pliegues predice el sentimiento de cada aspecto (calidad, talla, color, etc.) sobre resenas de compradores, permitiendo agregar puntuaciones por atributo en paneles de producto.
- Monitorizacion de calidad de proveedores: agrupar resenas por aspecto y detectar picos negativos en "bahan" o "ukuran" para lanzar alertas de inspeccion o cambios de ficha.
- Generacion de resumenes de opinion por aspect para fichas de producto: concatenar la prediccion de las 6 cabeceras por resena y agregar porcentajes positivos/negativos/neutros, expuestos como badges en la ficha del vendedor.
- Triaje de atencion al cliente: clasificar automaticamente resenas con sentimiento negativo en aspectos clave (talla, material) para dirigir incidencias al equipo correspondiente y priorizar reclamaciones.
- Filtrado y destilado de senales para sistemas de recomendacion: usar las etiquetas por aspecto como caracteristicas de similitud entre productos de moda (por ejemplo, "comodidad alta" frente a "comodidad baja").
- Investigacion academica en ABSA en indonesio: el repo incluye comparativa TF-IDF+LogReg vs IndoBERT vs IndoBERTweet con pruebas de significacion sobre 349 ejemplos gold, util como base reproducible para nuevos experimentos.
- Prototipo de producto en Streamlit/Hugging Face Spaces: la demo proporcionada carga el repo al arrancar y ofrece inferencia en vivo; el codigo de carga esta en `demo/app.py` del repositorio GitHub.

## Benchmarks y rendimiento

Metrica principal: Macro-F1 por aspecto. Resultados oficiales del rerun completo en Kaggle con GPU T4 (28 de diciembre de 2026).

| Modelo | CV silver Macro-F1 | Gold Macro-F1 (N=349) |
|---|---|---|
| TF-IDF + Regresion logistica | 0,7889 | 0,6862 |
| IndoBERT | 0,8579 ± 0,0059 | 0,6983 |
| IndoBERTweet | 0,8284 ± 0,0059 | 0,7430 |

Pruebas de significacion sobre el conjunto gold: IndoBERTweet frente a LogReg, +0,0568 con p = 0,0104 (significativo); IndoBERTweet frente a IndoBERT, +0,0446 con p = 0,0644 (no significativo); IndoBERT frente a LogReg, p = 0,3532 (no significativo).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos de un checkpoint de 124,5M parametros (IndoBERT) y 0,44 GB para uno de 110,6M (IndoBERTweet), mas el overhead de activaciones y del tokenizador segun la longitud de la entrada.
- El ensemble de los 5 pliegues por variante multiplica aproximadamente por 5 la memoria de pesos y los costes de latencia.
- GPU recomendadas para entrenamiento o afinado: NVIDIA T4 (usada en el rerun oficial), A100, H100 o RTX 4090 para mayores lotes.
- Cabe en GPU de consumo: si; modelos de unos 124M parametros en fp32 cabenPracticMatemente en cualquier GPU moderna con 4 GB o mas (por ejemplo GTX 1660, RTX 3060, RTX 4090). En CPU es viable para inferencia en lote pequenos.
- Opciones de despliegue: inferencia nativa con PyTorch cargando los `.pt` segun `demo/app.py`; exportacion a ONNX o TorchScript es posible pero no se documenta en el repo; no se publican pesos en GGUF ni soporte directo para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modelo base tiene 124,5M parametros y se ejecuta en T4 sin cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 gold (N=349) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABSA-Shopee-Fashion (IndoBERTweet) | 110,6M | no disponible | 0,7430 | MIT | Checkpoints `.pt` en HF + demo Space |
| ABSA-Shopee-Fashion (IndoBERT) | 124,5M | no disponible | 0,6983 | MIT | Checkpoints `.pt` en HF + demo Space |
| TF-IDF + Regresion logistica | no disponible (sparse) | no aplica (bolsa de palabras) | 0,6862 | MIT (repo GitHub) | Fichero `logreg_5fold.joblib` en el repositorio GitHub |
| indobenchmark/indobert-base-p1 | 124,5M | no disponible | no aplica (modelo base, sin afinado ABSA) | no disponible en la ficha | Hugging Face (modelo base) |
| indobenchmark/indobertweet-base-uncased | 110,6M | no disponible | no aplica (modelo base, sin afinado ABSA) | no disponible en la ficha | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Modelo afinado solo para resenas de moda de Shopee en indonesio; su rendimiento fuera de ese dominio y lenguaje no ha sido evaluado.
- El conjunto gold tiene solo 349 ejemplos, por lo que las diferencias pequenas entre IndoBERT e IndoBERTweet no alcanzan significacion estadistica (p = 0,0644).
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero existe riesgo de etiquetas incorrectas en resenas ambiguas o con sarcasmo no representado en el conjunto de entrenamiento.
- No se documenta la longitud maxima de contexto efectiva ni la distribucion de longitudes de las resenas; entradas muy largas pueden truncarse.
- Los checkpoints estan en formato PyTorch `.pt` y deben cargarse con `torch.load` sobre la arquitectura concreta de `demo/app.py`; no hay pesos publicados en GGUF, ONNX ni safetensors.
- Licencia MIT declarada en la ficha, por lo que el uso comercial es permitido, pero conviene revisar los terminos de las resenas originales de Shopee y de los modelos base de los que deriva.
- Despliegue en produccion requiere el codigo de `demo/app.py` del repositorio GitHub, no solo el repo de modelos, para reconstruir la arquitectura multi-cabecera.

## Enlaces

- Repositorio de modelos en Hugging Face: https://huggingface.co/Rathallah/ABSA-Shopee-Fashion-Checkpoints
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Rathallah/ABSA-Shopee-Fashion
- Repositorio GitHub con codigo, notebooks y baseline: https://github.com/Rathallah03/ABSA-Shopee-Fashion
- Codigo de carga de checkpoints (`demo/app.py`): https://github.com/Rathallah03/ABSA-Shopee-Fashion/blob/main/demo/app.py
- Baseline TF-IDF + LogReg (`logreg_5fold.joblib`): https://github.com/Rathallah03/ABSA-Shopee-Fashion/tree/main/demo/assets
