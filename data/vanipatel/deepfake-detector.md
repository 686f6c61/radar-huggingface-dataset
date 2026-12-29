# vanipatel/deepfake-detector

## Resumen

Deepfake Detector es un sistema de clasificacion de imagenes para detectar caras manipuladas, publicado por el usuario vanipatel en Hugging Face. Se compone de dos modelos CLIP ViT-B/16 afinados sobre el checkpoint `openai/clip-vit-base-patch16`: uno con solo las capas de normalizacion y el clasificador entrenados (41.474 pesos) y otro afinado por completo (85,8 M de pesos). Ambos producen una puntuacion que, combinada segun `detector_config.json`, se convierte en una probabilidad de que la cara sea falsa (etiqueta 1) o real (etiqueta 0).

El modelo resuelve la clasificacion binaria de caras recortadas a 224x224 extraidas de imagenes o videos cortos. Su relevancia actual radica en que aborda la deteccion de deepfakes con una arquitectura ViT-Base de 86 M de parametros, ligera y desplegable con `transformers`, y publica resultados en conjuntos vistos y no vistos durante el entrenamiento (FaceForensics++, Kaggle, FaceShifter, DeepFakeDetection y Celeb-DF v2). La licencia es exclusivamente de investigacion y educacion, lo que restringe su uso comercial.

El repositorio ocupa 0,7 GB, no registra descargas ni likes en el momento de la consulta y se publico el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer CLIP ViT-B/16 (dos variantes: solo normalizacion + clasificador, y afinado completo) |
| Parametros totales | 85,8 M en el modelo afinado completo; 41.474 pesos entrenados en la variante parcial |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes); entrada de 224x224 px |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (modelo visual, sin texto) |
| Licencia | research-and-education-only (uso solo para investigacion y educacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-base-patch16`, un Vision Transformer con parches de 16x16 y 86 M de parametros, adaptado a clasificacion binaria de caras (0 = real, 1 = falsa). Se entrenan dos cabezas por separado: una variante `T1fix_seed0` en la que solo se ajustan las capas de normalizacion y el clasificador (41.474 pesos entrenables), y una variante `J_seed0` con afinado completo (85,8 M de pesos). Las puntuaciones de ambas se escalan y combinan mediante los parametros de `detector_config.json` para producir una probabilidad final. El autor indica que usar un solo modelo es mas debil que combinar los dos.

Los datos de entrenamiento son FaceForensics++ (calidad C23) con los metodos Deepfakes, Face2Face, FaceSwap y NeuralTextures, y el conjunto "Deepfake and Real Images" de Kaggle. No se documenta el numero de tokens ni de imagenes, la composicion exacta del dataset, ni el uso de RLHF o DPO (no aplica a un clasificador visual). Tampoco se detalla si hubo aumento de datos o estrategia de congelacion mas alla de lo indicado. Los umbrales de decision se entrenaron sobre datos de validacion, aunque el autor reconoce que se reemplazo un metodo anterior despues de conocer los resultados de los cuatro primeros conjuntos de test; esto no afecta al AUC.

## Capacidades

- Clasificacion binaria de caras como reales o manipuladas en imagenes y videos cortos.
- Deteccion sobre caras recortadas: el pipeline espera el rostro mas grande con un margen del 30 %, redimensionado a 224x224.
- Procesamiento de video mediante muestreo de fotogramas y agregacion de puntuaciones (segun el codigo del repositorio GitHub).
- Integracion con la libreria `transformers` y compatibilidad con endpoints.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking ni de entrada de audio.
- Capacidad especial: combinacion de dos modelos con escalado configurable en `detector_config.json`.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede analizar fotogramas de videos subidos por usuarios y marcar caras sospechosas para revision humana, aprovechando su AUC de 0,957 en FaceForensics++.
- Verificacion periodistica de material audiovisual: como filtro inicial para priorizar que videos requieren analisis forense manual, con la advertencia de que la puntuacion no es prueba suficiente.
- Investigacion academica en deteccion de deepfakes: el codigo y los pesos permiten reproducir y comparar metodos de afinado parcial frente a completo sobre CLIP ViT-B/16.
- Educacion y formacion en seguridad audiovisual: demostraciones practicas de clasificacion de caras manipuladas con un pipeline de inferencia sencillo (`python -m src.predict`).
- Auditoria de datasets de imagenes: deteccion preliminar de caras sinteticas en corpus recopilados antes de su publicacion o entrenamiento.
- Filtrado en pipelines de datos de entrenamiento: descartar imagenes de caras potencialmente manipuladas en conjuntos destinados a modelos de vision, aunque con cautela por la tasa de falsos positivos.

## Benchmarks y rendimiento

Resultados publicados por el autor para los dos modelos combinados (seed 0). La metrica "fakes caught" es el porcentaje de falsos detectados y "reals wrongly flagged" el porcentaje de reales marcados como falsos.

| Conjunto de test | Metodos vistos en entrenamiento | AUC | Fakes detectados | Reales mal marcados |
|---|---|---|---|---|
| FaceForensics++ (4 metodos) | Si | 0,957 | 86 % | 6 % |
| Deepfake and Real Images (Kaggle) | Si | 0,983 | 98 % | 11 % |
| FaceShifter | No | 0,830 | 47 % | 6 % |
| DeepFakeDetection | No | 0,918 | 74 % | 6 % |
| Celeb-DF v2 (lista oficial de test) | No | 0,918 | 89 % | 24 % |

Notas del autor: el conjunto de Kaggle se evalua por imagen y el resto por video; los falsos de DeepFakeDetection se comparan con videos reales de FaceForensics++, por lo que diferencias de estilo de grabacion pueden afectar al resultado. No se publican comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7-1,5 GB para los pesos en precision completa (dos ViT-B/16, unos 86 M de parametros cada uno) mas el margen de activaciones para lotes pequenos; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de `image-classification`), endpoints compatibles; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican directamente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanipatel/deepfake-detector | 85,8 M (variante completa) | Imagen 224x224 | AUC 0,830-0,983 segun conjunto | research-and-education-only | Hugging Face |
| openai/clip-vit-base-patch16 | 86 M | Imagen 224x224 | No es detector de deepfakes; es el modelo base | MIT (CLIP) | Hugging Face |
| Alternativas especificas de deteccion de deepfakes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros detectores de deepfakes en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Los metodos nuevos de manipulacion pueden escaparse: solo se detecta el 47 % de los falsos de FaceShifter.
- Falsos positivos elevados en fuentes nuevas: un 24 % de videos reales de Celeb-DF v2 se marcan erroneamente.
- Caras muy pequenas o borrosas pueden dar resultados poco fiables.
- No se ha probado con videos de redes sociales con compresion fuerte ni con imagenes generadas integramente por IA como categoria separada.
- La puntuacion no es prueba de manipulacion; el propio autor advierte que no debe usarse como unica evidencia.
- La licencia `research-and-education-only` prohibe el uso comercial; cualquier despliegue en produccion requeriria autorizacion expresa.
- Los umbrales de decision se ajustaron tras conocer los resultados de los cuatro primeros conjuntos de test, lo que introduce un sesgo de evaluacion (aunque no afecta al AUC).
- Sesgos conocidos: no documentados por el autor; el entrenamiento con FaceForensics++ y el conjunto de Kaggle puede no representar la diversidad demografica y de dominios real.
- Riesgo de alucinacion no aplica (clasificador), pero si existe riesgo de clasificacion erronea sistematica en dominios no vistos.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/vanipatel/deepfake-detector
- Codigo en GitHub: https://github.com/vani361/Deepfake-Detector-TL
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch16
- FaceForensics++: https://github.com/ondyari/FaceForensics
- Dataset Deepfake and Real Images (Kaggle): https://www.kaggle.com/datasets/manjilkarki/deepfake-and-real-images
- Paper FaceForensics++ (ICCV 2019): https://arxiv.org/abs/1901.08971
