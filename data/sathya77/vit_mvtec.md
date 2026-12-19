# Sathya77/ViT_MvTec

## Resumen

ViT_MvTec es un pipeline de deteccion de anomalias visuales publicado por el usuario Sathya77, que combina un Vision Transformer (ViT) base con un clasificador k-Nearest Neighbors (kNN) para detectar defectos superficiales en tuercas metalicas del conjunto de datos MVTec AD. No es un modelo de pesos entrenados de extremo a extremo, sino un repositorio que contiene el indice kNN ajustado (`knn.pkl`) y las embeddings de las 220 imagenes buenas de entrenamiento (`train_embeddings.npy`); el extractor de caracteristicas se construye a partir de `google/vit-base-patch16-224` modificado a 4 canales (RGB + mapas de bordes Canny).

El enfoque es el clasico de anomaly detection no supervisado: se aprende la distribucion de las muestras normales en el espacio de embeddings y se puntua cada imagen de test por su distancia a los vecinos mas cercanos, de modo que los defectos aparecen como valores atipicos con puntuaciones altas. Sobre el subconjunto metal nut reporta AUROC 0.884, precision 93.6 %, recall 78.5 % y accuracy 78.3 %, con un umbral derivado de la media mas una desviacion tipica de las puntuaciones de entrenamiento (aproximadamente 9.42).

Su relevancia es acotada: es un proyecto de nicho para inspeccion industrial de una sola categoria, con licencia Apache 2.0 y cero descargas en el momento de la consulta, pero sirve como referencia reproducible de una arquitectura ViT + kNN para control de calidad en linea de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolucion 224) modificado a 4 canales de entrada (RGB + bordes Canny) + kNN sobre embeddings |
| Parametros totales | No disponible en la informacion proporcionada (el backbone `google/vit-base-patch16-224` tiene aproximadamente 86 M, dato no confirmado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `language: en`; las etiquetas de clase son textuales en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | No contiene pesos del modelo; contiene `knn.pkl` (scikit-learn 1.10.0) y `train_embeddings.npy`. El ViT de 4 canales se reconstruye desde `google/vit-base-patch16-224` mediante el codigo del repositorio GitHub |

## Arquitectura y entrenamiento

El pipeline emplea un ViT-Base preentrenado (`google/vit-base-patch16-224`) al que se le sustituye la primera capa convolucional para aceptar 4 canales: los tres canales RGB mas un mapa de bordes Canny calculado sobre la imagen. Las imagenes se redimensionan a 224x224 y se normalizan antes de pasar por el extractor. Sobre las embeddings resultantes se ajusta un kNN con las 220 imagenes buenas de entrenamiento del subconjunto metal nut de MVTec AD; las imagenes de test (mezcla de buenas y defectuosas) se puntuan por distancia a sus vecinos, de modo que las muestras normales forman un cluster compacto y los defectos quedan como valores atipicos.

El umbral de decision se fija como media mas una desviacion tipica de las puntuaciones de entrenamiento (aproximadamente 9.42). No se reporta entrenamiento supervisado con etiquetas de defecto, ni RLHF, ni DPO. La model card advierte de que `knn.pkl` y `train_embeddings.npy` se regeneraron el 2026-12-19 con scikit-learn 1.10.0 y solo son compatibles con las embeddings del ViT de 4 canales; las graficas publicadas provienen de una ejecucion anterior del notebook en la que la capa inicial tenia el sesgo sin inicializar, por lo que sus puntuaciones no coinciden con las de los ficheros actuales.

## Capacidades

- Clasificacion binaria de imagenes de tuercas metalicas en buenas o defectuosas mediante puntuacion de anomalia.
- Deteccion de defectos sutiles de fabricacion: rayones, contaminacion, defectos superficiales y anomalias estructurales.
- Extraccion de embeddings de imagen con ViT de 4 canales (RGB + bordes), lo que refuerza la sensibilidad a discontinuidades de contorno.
- Puntuacion por distancia kNN con umbral derivado estadisticamente de los datos de entrenamiento.
- Visualizacion interpretable mediante Top-K de muestras mas normales y mas anomalas.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo thinking.
- No localiza el defecto en la imagen: puntua la imagen completa.

## Casos de uso

- Inspeccion de calidad en linea de produccion de tuercas metalicas: cada imagen capturada por una camara industrial se pasa por el extractor y el kNN, y se marca como DEFECT si la puntuacion supera el umbral de 9.42. Adecuado porque el coste computacional por imagen es bajo y el umbral se ajusta con las propias muestras buenas.
- Prototipado rapido de control de calidad en entornos academicos o de I+D: el pipeline completo se reproduce con el repositorio GitHub y un entorno Python con `requirements.txt`, sin necesidad de entrenar una red desde cero.
- Deteccion de defectos con pocas muestras buenas: al usar kNN sobre 220 imagenes normales, funciona en escenarios donde no hay ejemplos etiquetados de cada tipo de defecto.
- Analisis retrospectivo de lotes rechazados: se pueden recalcular puntuaciones de imagenes historicas y ordenarlas por anomalia para priorizar la revision humana (Top-K de muestras mas anomalas).
- Integracion en pipelines de vision con Hugging Face `transformers` y `huggingface_hub`: el repositorio es compatible con endpoints y permite descargar `knn.pkl` con `hf_hub_download`.
- Base para transferencia a otras categorias de MVTec AD: la misma arquitectura ViT de 4 canales + kNN se puede reajustar sobre otras clases (tornillos, cables, etc.) sustituyendo las embeddings de entrenamiento, aunque requiere reentrenar el indice kNN.
- Evaluacion comparativa de metodos de anomaly detection: sirve como referencia reproducible con metricas publicadas (AUROC 0.884, precision 93.6 %, recall 78.5 %, accuracy 78.3 %) para contrastar con otros enfoques como PatchCore o Padim.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el subconjunto metal nut de MVTec AD, con umbral derivado de las muestras buenas de entrenamiento:

| Metrica | Valor |
|---|---|
| AUROC | 0.884 |
| Precision | 93.6 % |
| Recall (defectos detectados) | 78.5 % |
| Accuracy | 78.3 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El backbone ViT-Base en precision FP32 ocupa del orden de 350 MB, pero el dato no esta confirmado en el repositorio.
- GPU recomendadas: no disponible. Al ser un ViT-Base de 224x224, cabe en cualquier GPU consumer con al menos 4 GB de VRAM, aunque el repositorio no especifica requisitos.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no confirmado por el autor.
- Opciones de despliegue: `transformers` y `huggingface_hub` para descargar el indice kNN; el extractor de 4 canales se construye con el codigo del repositorio GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia cualitativa, el enfoque ViT + kNN es alternativo a metodos como PatchCore o PaDiM sobre MVTec AD, pero no se dispone de datos numericos de esos modelos en la informacion proporcionada para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado y evaluado en una unica categoria de MVTec AD (metal nut); no se ha validado en otras clases ni en dominios industriales distintos.
- El umbral (media mas desviacion tipica de las puntuaciones) se fija a partir de los datos y no se ajusta por tipo de defecto.
- El metodo puntua imagenes completas; no localiza el defecto ni genera mapas de calor por pixel.
- Las graficas publicadas provienen de una ejecucion anterior del notebook con el sesgo de la primera capa sin inicializar, por lo que sus puntuaciones no coinciden con las de `knn.pkl` y `train_embeddings.npy` actuales.
- `knn.pkl` y `train_embeddings.npy` solo funcionan con embeddings del ViT de 4 canales (RGB + bordes) construido con el codigo del repositorio; no son compatibles con el ViT estandar de 3 canales.
- El repositorio no contiene pesos del modelo: solo el indice kNN y las embeddings. El extractor debe reconstruirse desde `google/vit-base-patch16-224` con el codigo del GitHub.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos negativos (recall 78.5 %) y de deriva si cambian las condiciones de iluminacion o camara respecto a las imagenes de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin garantias.
- Cero descargas y cero likes en el momento de la consulta; proyecto de baja madurez y sin mantenimiento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Sathya77/ViT_MvTec
- Repositorio GitHub: https://github.com/SathyaSantosh77/industrial-defect-detection-vit-knn
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Dataset MVTec AD (referenciado en la model card, sin enlace directo en la informacion proporcionada): no disponible
