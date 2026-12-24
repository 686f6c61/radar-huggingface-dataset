# UGREENDEV/RK182X-VIT-siglip2-so400m-patch14-384

## Resumen

El modelo `UGREENDEV/RK182X-VIT-siglip2-so400m-patch14-384` es una conversión a RKNN del codificador de visión SigLIP 2 desarrollado por Google, concretamente de `google/siglip2-so400m-patch14-384`. Lo publica el usuario UGREENDEV orientado a la aceleración por NPU de los SoC Rockchip RK1820 y RK1828, con el pipeline de extracción de características de imagen (*image feature extraction*). El modelo original es un Vision Transformer entrenado con la metodología SigLIP 2 (aprendizaje contrastivo tipo sigmoide) que genera representaciones vectoriales de imágenes para tareas de recuperación, clasificación *zero-shot* y cálculo de similitud imagen-texto.

La relevancia práctica de esta ficha radica en que permite desplegar el codificador visual en hardware embebido Rockchip con cuantización de pesos a 4 y 6 bits y activaciones en 16 bits (w4a16 y w6a16) sobre 8 núcleos NPU, a una resolución fija de 384×384 píxeles. El paquete incluye únicamente el codificador de visión a resolución fija, no el codificador de texto, por lo que no es un modelo de generación ni de descripción de imágenes por sí mismo.

El repositorio ocupa aproximadamente 0,7 GB, se publica bajo licencia Apache 2.0 y declara compatibilidad con la versión de runtime RKNN v1.1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), derivado de google/siglip2-so400m-patch14-384 |
| Parametros totales | No disponibles en la informacion proporcionada (el modelo base se denomina "so400m", sin cifra explicita de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada fija de 384x384 px con patch de 14 px |
| Tipos de cuantizacion | w4a16 y w6a16 (dos configuraciones: `w4a16-8` y `w6a16-8`) |
| Idiomas soportados | No disponibles declarados en la ficha; al contener solo el codificador visual no aplica de forma directa |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0) |

## Arquitectura y entrenamiento

Se trata de una conversión cuantizada a RKNN del codificador visual SigLIP 2 en configuración ViT con patch de 14 píxeles y resolución de entrada de 384×384. El modelo base `google/siglip2-so400m-patch14-384` pertenece a la familia SigLIP 2 de Google, que entrena la alineación imagen-texto con una pérdida contrastiva sigmoide en lugar de softmax; el encoder visual se usa después para extraer embeddings de imagen.

El autor indica que los artefactos son derivados convertidos de los pesos originales, no pesos sin modificar. La conversión aplica cuantización de pesos a 4 o 6 bits con activaciones a 16 bits (w4a16, w6a16) y se compila sobre 8 núcleos NPU para los chips RK1820 y RK1828, con runtime RKNN v1.1.0. No se proporcionan detalles sobre la composición del dataset de entrenamiento, el número de tokens, el uso de RLHF/DPO ni innovaciones técnicas del proceso de conversión (por ejemplo, calibración o método de cuantización más allá de los tipos declarados). El paquete incluye únicamente el codificador visual a resolución fija y excluye el codificador de texto.

## Capacidades

- Extracción de características de imagen (`image_feature_extraction`): produce representaciones vectoriales de imágenes de entrada fijas a 384×384 píxeles.
- Búsqueda de imágenes por similitud, clustering y detección de duplicados en base a embeddings.
- Clasificación *zero-shot* si se combina el embedding de imagen con los embeddings de texto adecuados generados fuera de este paquete.
- Recuperación imagen-texto en el lado visual (solo mediante embeddings de imagen; sin codificador de texto incluido).
- Ejecución en NPU de SoC Rockchip RK1820 y RK1828 con el runtime y driver correspondientes (RKNN v1.1.0).
- No dispone de generación de texto, razonamiento, *tool calling*, agentes, capacidades multilingües ni modo de pensamiento, al ser un codificador visual.
- No incluye el codificador de texto de SigLIP 2, por lo que no puede calcular similitud imagen-texto de forma autónoma.

## Casos de uso

- Búsqueda visual y recuperación de imágenes en dispositivos embebidos: el modelo genera un embedding de cada imagen a 384×384, almacenado en una base vectorial local; los resultados se obtienen por vecinos más cercanos, adecuado en cámaras o *docks* con SoC RK1820/RK1828.
- Deduplicación y gestión de galerías fotográficas en el dispositivo: calcular embeddings de cada foto y detectar imágenes casi idénticas o duplicadas mediante umbral de similitud coseno, sin enviar imágenes a la nube.
- Clasificación *zero-shot* en el borde: combinando los embeddings de imagen del modelo con embeddings de texto precalculados del nombres de clases, se pueden clasificar imágenes en el dispositivo (por ejemplo, escenas, productos o categorías de inspección).
- Filtrado de contenido y moderación en cámara: con un clasificador lineal o *few-shot* sobre los embeddings extraídos, detectar contenido no deseado en flujo de captura de una cámara embebida RK1820/RK1828.
- Organización y agrupación de catálogo por similitud visual en aplicaciones de almacenamiento NAS con SoC RK182X: agrupar fotos por contenido similar para creación de álbumes o *clustering*.
- Etiquetado asistido en pipelines de datos para entrenamiento: usar el encoder visual dentro de un *dock* RK182X para precalcular embeddings de datasets de imágenes antes de entrenar clasificadores o sistemas de recuperación.
- Inspección de productos en línea de producción con baja latencia: extracción de embeddings a 384×384 en NPU y comparación contra embeddings de referencia para detectar desviaciones de apariencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: SoC Rockchip RK1820 o RK1828 con su NPU de 8 núcleos; no está diseñado para ejecutarse en CPU o GPU x86/ARM genéricas en formato RKNN.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; el autor recomienda comprobar la versión en dispositivo con `rknn-smi -v`.
- Memoria: se desconoce el consumo exacto de RAM o memoria NPU; el repositorio ocupa 0,7 GB y contiene dos configuraciones (w4a16 y w6a16).
- Cuantizaciones disponibles: w4a16 (menor huella y probablemente mayor velocidad) y w6a16 (mayor calidad de representación con más bits de peso).
- Despliegue: el artefacto RKNN se genera e instala con el ecosistema RKNN Toolkit y Runtime; no se mencionan soporte para vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia en la información disponible.
- Latencia y throughput: no disponibles; dependen del SoC (RK1820 o RK1828), la configuración de cuantización y los 8 núcleos NPU usados.
- Resolución de entrada fija: 384×384 píxeles; no se ha documentado preprocesado alternativo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-VIT-siglip2-so400m-patch14-384 | No disponible (base "so400m") | 384x384 px fijos | w4a16 y w6a16, RKNN v1.1.0 | Apache 2.0 | Hugging Face (UGREENDEV) |
| google/siglip2-so400m-patch14-384 | No disponible en la informacion | 384x384 px | Pesos originales en el formato del autor base | Apache 2.0 | Hugging Face (Google) |
| Visión ViT genérica orientada a NPU (p. ej. ViT-B/16 RKNN) | No disponible | Fijada por el autor | No disponible | No disponible | No disponible |

El modelo original de Google y esta conversión comparten arquitectura y licencia; la diferencia principal es la cuantización y el formato orientado a NPU RK1820/RK1828. No hay datos de rendimiento publicados para esta versión que permitan compararla en precisión frente al modelo base.

## Limitaciones y advertencias

- Solo incluye el codificador de visión a resolución fija (384×384); no incluye el codificador de texto, por lo que no sirve por sí solo para tareas de descripción de imagen o búsqueda texto→imagen sin un encoder de texto adicional.
- Dependencia estricta de hardware: solo RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver compatibles; comprobar la versión con `rknn-smi -v` antes de ejecutar.
- Los archivos de una configuración deben usarse juntos; mezclar directorios de configuración puede provocar incompatibilidad.
- Los artefactos son derivados convertidos y cuantizados de los pesos originales, no equivalen numéricamente al modelo base; no hay benchmarks publicados que cuantifiquen la pérdida de precisión en w4a16 o w6a16.
- Licencia Apache 2.0 del modelo base; adicionalmente se aplican las licencias de RKNN Toolkit y RKNN Runtime (no incluidas en el paquete).
- No hay datos publicados de sesgos, alucinación o rendimiento multilingüe; al ser un encoder visual, las consideraciones de sesgo dependen del dataset original de SigLIP 2 y no se detallan aquí.
- Utilizar solo tras verificar la integridad con `sha256sum -c SHA256SUMS` en el directorio de configuración.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VIT-siglip2-so400m-patch14-384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Repositorio derivado (nombre en model card): `UGREENDEV/VIT-siglip2-so400m-patch14-384-T20`, revisión `v1.1.0`
