# StatsGary/siglip2-base-pets-wise-ft

## Resumen

siglip2-base-pets-wise-ft es un modelo de clasificacion de imagenes zero-shot derivado de google/siglip2-base-patch16-224, publicado por el autor StatsGary como parte de la serie de tutoriales hug-and-tune (cuaderno 18). El objetivo era adaptar un modelo imagen-texto SigLIP 2 base a fotografias de mascotas (perros y gatos) mediante ajuste fino supervisado sobre 21 razas de Oxford-IIIT Pet y, a continuacion, aplicar WiSE-FT (ponderacion de pesos entre el modelo original y el ajustado) para preservar la capacidad zero-shot sobre razas no vistas durante el entrenamiento.

El resultado experimental es negativo en cuanto a mejora: el valor optimo de alpha seleccionado sobre 6 razas de validacion fue 0.0, de modo que los pesos finales son identicos a los del modelo base google/siglip2-base-patch16-224. El ajuste fino completo (alpha = 1) elevaba ligeramente la precision en razas vistas (0.960 a 0.968) pero degradaba la precision en razas nuevas (0.951 a 0.823), por lo que la mezcla optima fue conservar el modelo original. El repositorio se mantiene como registro de ese resultado negativo.

Es relevante para desarrolladores e investigadores porque documenta de forma reproducible (3 minutos de entrenamiento en una Tesla T4) por que el ajuste fino supervisado de un modelo de vision-lenguaje fuerte puede perjudicar la generalizacion zero-shot, y porque ofrece una linea base cuantificada con intervalos de confianza bootstrap para comparar metodos posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (torre de vision ViT-B/16 a 224 px + torre de texto, entrenamiento con perdida sigmoidea) |
| Parametros totales | 375.187.970 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (las etiquetas de clase son texto libre; el entrenamiento se realizo con plantillas en ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-224, un codificador dual imagen-texto de la familia SigLIP 2 con parches de 16x16 y resolucion de entrada de 224 px. SigLIP 2 sustituye la perdida contrastiva softmax de CLIP por una perdida sigmoidea por pares, lo que permite entrenar con lotes mayores sin normalizacion global entre muestras.

El ajuste fino se realizo sobre el conjunto Oxford-IIIT Pet, con una division de razas fijada antes de ejecutar ningun modelo: 21 razas vistas (para entrenamiento), 6 razas de validacion no vistas (para elegir alpha) y 10 razas de test no vistas (birman, egyptian mau, german shorthaired, havanese, japanese chin, keeshond, miniature pinscher, newfoundland, persian, yorkshire terrier), nunca usadas en entrenamiento ni en la seleccion de hiperparametros. Se actualizaron ambos codificadores con perdida sigmoidea frente a las frases de las 21 razas vistas, 5 epocas, lote de 32, AdamW con tasa de aprendizaje 1e-05, weight decay 0.1, planificacion coseno con 10 por ciento de calentamiento, precision fp16, y aumentos de datos de recorte aleatorio con reescalado y volteos horizontales.

Tras el ajuste se aplico WiSE-FT (Wortsman et al., CVPR 2022): pesos finales = (1 - alpha) x original + alpha x ajustado, con alpha elegido maximizando la media armonica de la precision en razas vistas de validacion y razas nuevas de validacion. El alpha seleccionado fue 0.0, es decir, el modelo original. El entrenamiento completo llevo 3 minutos en una Tesla T4.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas de clase en texto libre: el usuario escribe los nombres de raza y el modelo puntua cada imagen frente a cada etiqueta.
- Clasificacion de fotografias de perros y gatos en razas, incluidas razas nunca vistas durante el ajuste.
- Uso con plantillas de frase (hypothesis_template); los resultados publicados emplean la frase "a photo of a {}, a type of pet." para todas las razas.
- Integracion directa con el pipeline zero-shot-image-classification de transformers.
- No es un modelo generativo: no produce texto, codigo, razonamiento ni respuestas conversacionales.
- No se documenta soporte de tool calling, agentes, vision generativa, audio ni modo de razonamiento.
- Capacidad multilingue: no documentada; las plantillas y puntuaciones publicadas estan en ingles.

## Casos de uso

- Clasificacion de fotos de mascotas en una aplicacion web: el modelo recibe la imagen y una lista de razas escritas por el usuario y devuelve puntuaciones; al ser zero-shot no requiere reentrenar para anadir razas nuevas.
- Etiquetado de un catalogo de refugio o protectora: procesar lotes de fotos con un conjunto abierto de razas (mas un umbral de confianza) para preetiquetar y revisar manualmente despues.
- Moderacion o filtrado de contenido en plataformas de adopcion: comprobar si una foto corresponde a un perro o un gato frente a etiquetas alternativas como "a photo of a cat, a type of pet." / "a photo of a dog, a type of pet.".
- Linea base de investigacion para evaluar tecnicas de adaptacion de dominio: el repositorio documenta con intervalos bootstrap que el ajuste fino completo baja la precision en razas nuevas de 0.951 a 0.823, util como referencia controlada.
- Recuperacion o busqueda semantica sobre un archivo de imagenes de mascotas: usar los embeddings imagen-texto del modelo para ordenar imagenes frente a consultas de raza o descripcion.
- Prototipado educativo: servir como ejemplo reproducible (notebook 18 de hug-and-tune) de WiSE-FT y de seleccion de hiperparametros por validacion sobre razas no vistas.
- Deteccion de razas poco frecuentes con vocabulario abierto: el modelo funciona mejor que el ajuste fino completo en razas novedosas (0.951 frente a 0.823) porque conserva los pesos originales.

## Benchmarks y rendimiento

Resultados sobre las fotos de test oficiales de Oxford-IIIT Pet. Cada modelo usa la frase "a photo of a {}, a type of pet." por raza. Intervalos de confianza del 95 por ciento por bootstrap sobre fotos. H es la media armonica de la precision en razas vistas y nuevas.

| Sistema | Nuevas (10 razas, entre las 37) | IC 95% | Vistas (21, entre las 37) | Todas las 37 | H | Nuevas, 10 clases |
|---|---|---|---|---|---|---|
| Azar | 0.027 | no disponible | 0.027 | 0.027 | 0.027 | 0.100 |
| SigLIP 2 base zero-shot (punto de partida) | 0.951 | 0.937 a 0.964 | 0.960 | 0.947 | 0.955 | 0.998 |
| Oráculo supervisado (37 razas etiquetadas) | 0.954 | 0.940 a 0.967 | 0.946 | 0.945 | 0.950 | 0.997 |
| SigLIP 2 large (256 px) zero-shot | 0.968 | 0.957 a 0.979 | 0.972 | 0.963 | 0.970 | 0.998 |
| SigLIP 2 so400m (384 px) zero-shot | 0.982 | 0.974 a 0.990 | 0.979 | 0.966 | 0.980 | 0.999 |
| CLIP ViT-L/14 zero-shot | 0.927 | 0.911 a 0.943 | 0.949 | 0.935 | 0.938 | 0.997 |
| SigLIP 2 base ajustado fino (alpha 1) | 0.823 | 0.799 a 0.847 | 0.968 | 0.904 | 0.890 | 0.994 |
| SigLIP 2 base WiSE-FT (alpha 0.0, este repo) | 0.951 | 0.937 a 0.964 | 0.960 | 0.947 | 0.955 | 0.998 |

Comparaciones declaradas por el autor:

- No supera al mejor modelo zero-shot evaluado (SigLIP 2 so400m a 384 px) en razas nuevas: -0.031, IC 95% de -0.042 a -0.020.
- Frente a su punto de partida (SigLIP 2 base zero-shot): +0.000 en razas nuevas (IC 95% de 0.000 a 0.000) y +0.000 en razas vistas (IC 95% de 0.000 a 0.000). Son identicos porque alpha = 0.
- Frente al ajuste fino completo (alpha 1): +0.128 en razas nuevas (IC 95% de +0.102 a +0.153) y -0.008 en razas vistas (IC 95% de -0.017 a +0.000), no claramente distinta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 375.187.970 parametros en fp16 el peso supone aproximadamente 0,75 GB, a lo que hay que sumar activaciones de la torre de vision a 224 px. El repositorio ocupa 1,5 GB.
- GPU recomendadas: no hechas publicadas para inferencia. El entrenamiento se hizo en una Tesla T4.
- GPU de consumo: por tamaño de pesos en fp16 (alrededor de 0,75 GB), cabe en GPU de consumo de 4 GB o mas, como GTX 1650, RTX 3050, RTX 3060 y superiores; no se han publicado mediciones del autor.
- Opciones de despliegue: transformers con el pipeline zero-shot-image-classification; el repositorio esta marcado como endpoints_compatible (compatible con Hugging Face Inference Endpoints). No se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible. El dato de tiempo documentado es el entrenamiento (3 minutos en Tesla T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en razas nuevas | Espera/precision en razas vistas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StatsGary/siglip2-base-pets-wise-ft | 375.187.970 | no disponible | 0.951 | 0.960 | cc-by-sa-4.0 | Hugging Face (pesos identicos al base) |
| google/siglip2-base-patch16-224 | 375.187.970 | no disponible | 0.951 | 0.960 | Apache 2.0 | Hugging Face (modelo base) |
| SigLIP 2 so400m a 384 px | no disponible en la informacion proporcionada | no disponible | 0.982 | 0.979 | no disponible | citado como cero-shot de referencia |
| CLIP ViT-L/14 zero-shot | no disponible en la informacion proporcionada | no disponible | 0.927 | 0.949 | no disponible | citado como referencia |

Nota: este repositorio contiene exactamente los mismos pesos que google/siglip2-base-patch16-224, con la salvedad de que hereda licencia cc-by-sa-4.0 frente a Apache 2.0 del original. Para una alternativa con mejora real el autor remite a StatsGary/siglip2-so400m-pets-wise-ft.

## Limitaciones y advertencias

- Los pesos son identicos a google/siglip2-base-patch16-224: no hay ganancia demostrada frente al modelo base (diferencia +0.000 en razas nuevas y vistas).
- Solo mascotas: esta ajustado para fotos de perros y gatos; en otras imagenes se comporta como el SigLIP 2 base o puede rendir peor.
- Depende de una unica plantilla de frase: las puntuaciones cambian con la redaccion usada; los resultados publicados emplean una sola plantilla para todos los modelos.
- El conjunto de evaluacion de razas nuevas tiene solo 10 razas, por lo que las diferencias dentro de los intervalos de confianza no deben interpretarse como reales.
- Licencia CC BY-SA 4.0, heredada de Oxford-IIIT Pet: obliga a atribucion y a compartir obras derivadas bajo la misma licencia, con implicaciones para uso comercial.
- Riesgo de alucinacion en el sentido de etiquetado erroneo con confianza alta: al ser un clasificador zero-shot, siempre asigna puntuaciones a todas las etiquetas candidatas aunque ninguna sea correcta; conviene fijar umbrales.
- No es un modelo generativo ni conversacional: no cubre tareas de texto, codigo, razonamiento o agentes.
- Idiomas no documentados; la evaluacion y la plantilla publicada estan en ingles.
- Unico caso de prueba publicado sobre Oxford-IIIT Pet; no hay evaluacion en dominios de mascotas del mundo real (iluminacion, razas mestizas, fondos complejos).

## Enlaces

- Hugging Face: https://huggingface.co/StatsGary/siglip2-base-pets-wise-ft
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Alternativa con mejora declarada por el autor: https://huggingface.co/StatsGary/siglip2-so400m-pets-wise-ft
- Repositorio de tutoriales hug-and-tune (cuaderno 18): https://github.com/StatsGary/hug-and-tune
- Dataset Oxford-IIIT Pet en la Hub: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Referencia WiSE-FT: Wortsman et al., Robust fine-tuning of zero-shot models, CVPR 2022 (sin enlace proporcionado en la informacion disponible)
- Referencia Oxford-IIIT Pet: Parkhi, Vedaldi, Zisserman y Jawahar, Cats and Dogs, CVPR 2012 (sin enlace proporcionado en la informacion disponible)
