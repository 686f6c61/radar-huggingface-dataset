# Tbs4y/LaMa

## Resumen

LaMa (Resolution-robust Large Mask Inpainting with Fourier Convolutions) es un modelo de vision por computador especializado en inpainting de imagenes, es decir, en rellenar de forma coherente las regiones de una imagen que han sido enmascaradas o eliminadas. Fue desarrollado por Samsung Research y presentado en el articulo de Suvorov et al. en WACV 2022. Esta ficha concreta corresponde a un repositorio de Hugging Face (Tbs4y/LaMa) que redistribuye sin modificaciones dos exportaciones ONNX de LaMa con entrada fija de 512x512, originalmente publicadas por el usuario g-ronimo.

El modelo resuelve el problema del inpainting de mascaras grandes, donde los enfoques clasicos basados en convoluciones locales fallan al no disponer de contexto suficiente. LaMa introduce convoluciones de Fourier (fast Fourier convolution) que permiten un campo receptivo global a bajo coste computacional, lo que mejora la coherencia estructural en huecos extensos. Es relevante ahora porque su exportacion a ONNX facilita el despliegue en produccion sin dependencias de PyTorch, y por su licencia Apache 2.0, permisiva para uso comercial.

Este repositorio en particular no aporta pesos nuevos: solo empaqueta dos ficheros ONNX (INT8 y FP16) con tamano total de 0,2 GB, pensados para inferencia directa en entornos con ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generativa de inpainting con convoluciones de Fourier (LaMa, Suvorov et al., WACV 2022) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 512x512) |
| Tipos de cuantizacion | INT8 (weight-only) y FP16 |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

LaMa es una red de inpainting basada en un generador con convoluciones de Fourier rapidas (fast Fourier convolutions), que combinan una rama espacial local con una rama en el dominio de la frecuencia para lograr un campo receptivo global. El entrenamiento original emplea una perdida compuesta que incluye perdida perceptual, perdida de alta frecuencia y una perdida adversarial (GAN) para mejorar el realismo de las regiones rellenadas. El articulo de WACV 2022 reporta entrenamiento sobre el dataset Places (y evaluacion en CelebA-HQ y otros), aunque esta ficha no dispone del numero exacto de tokens ni de la composicion detallada del dataset en la informacion proporcionada.

La innovacion principal es la resolution-robustez: el modelo generaliza a resoluciones distintas de las vistas en entrenamiento gracias a las convoluciones de Fourier y a un esquema de entrenamiento con mascaras generadas dinamicamente. Las exportaciones ONNX de este repositorio fijan la entrada a 512x512, por lo que esa robustez de resolucion no se aprovecha en estos ficheros concretos: la resolucion de entrada esta fijada. La version INT8 aplica cuantizacion weight-only (pesos en int8, activaciones en mayor precision), mientras que la FP16 usa computo en media precision.

## Capacidades

- Inpainting de imagenes: rellena regiones enmascaradas de forma coherente con el contexto circundante.
- Manejo de mascaras grandes: las convoluciones de Fourier permiten reconstruir huecos extensos con coherencia estructural.
- Eliminacion de objetos: borrado de objetos no deseados en fotografias.
- Restauracion de imagenes: recuperacion de zonas danadas, con texto superpuesto o artefactos.
- Inferencia via ONNX Runtime: no requiere PyTorch en produccion.
- No soporta tool calling, agentes ni capacidades multilingues (es un modelo de vision).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Eliminacion de objetos en fotografias: el usuario marca con una mascara el objeto a borrar y el modelo rellena la zona con el fondo circundante; la entrada fija 512x512 lo hace adecuado para imagenes redimensionadas o parches.
- Restauracion de fotos antiguas: relleno de zonas danadas, rasgaduras o manchas tras enmascararlas manualmente o con un detector.
- Limpieza de marcas de agua o texto superpuesto: enmascarar la marca y reconstruir la textura subyacente en imagenes de hasta 512x512.
- Edicion creativa por regiones: sustituir un objeto por otro rellenando primero el hueco con LaMa y componiendo despues el nuevo contenido.
- Pipeline de preprocesado en vision por computador: eliminar distractores o regiones etiquetadas antes de pasar la imagen a un detector o clasificador.
- Integracion en aplicaciones web o moviles mediante ONNX Runtime: el formato ONNX y la version INT8 reducen el peso y permiten despliegue en CPU sin GPU dedicada.
- Generacion de datos sinteticos de entrenamiento: crear variaciones de imagenes rellenando regiones enmascaradas para aumentar datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo original de LaMa (Suvorov et al., WACV 2022) reporta metricas como FID, LPIPS y SSIM en Places y CelebA-HQ, pero esta ficha no dispone de esos numeros en la informacion proporcionada y no se inventan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 0,2 GB en disco para los dos ficheros ONNX, lo que sugiere un modelo de decenas de millones de parametros, pero no se confirma.
- GPU recomendadas: no disponible; al ser ONNX, puede ejecutarse en CPU con ONNX Runtime y en GPU compatibles con CUDA o DirectML.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repo (0,2 GB), aunque no hay datos confirmados de VRAM en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en servidores de inferencia compatibles con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LaMa 512 (este repo) | Inpainting con Fourier convolutions | 512x512 fija | Apache 2.0 | ONNX (INT8, FP16) | Hugging Face (Tbs4y/LaMa) |
| LaMa original (advimman/lama) | Inpainting con Fourier convolutions | Resolucion variable | Apache 2.0 | PyTorch | GitHub oficial |
| g-ronimo/lama | Exportacion ONNX de LaMa | 512x512 fija | Apache 2.0 | ONNX | Hugging Face |
| Stable Diffusion Inpainting | Difusion latente | Variable | CreativeML OpenRAIL-M | PyTorch / safetensors | Hugging Face |

La diferencia clave frente a los modelos de difusion es que LaMa es una red feed-forward mucho mas ligera y rapida, adecuada para inpainting rapido y determinista, mientras que los modelos de difusion ofrecen mayor calidad generativa a cambio de mas recursos y latencia. Frente al LaMa original, este repo solo cambia el formato (ONNX) y fija la resolucion a 512x512.

## Limitaciones y advertencias

- Entrada fija a 512x512: las imagenes de mayor resolucion deben redimensionarse o procesarse por parches, lo que puede perder detalle.
- Calidad limitada en huecos muy grandes o con contenido semantico complejo; el modelo rellena texturas, no inventa objetos nuevos con precision.
- Riesgo de artefactos y repeticiones en regiones rellenadas, especialmente con la cuantizacion INT8.
- No es un modelo generativo guiado por texto: no acepta prompts; solo rellena a partir del contexto visual.
- Sesgos: al entrenarse sobre datasets fotograficos (Places, CelebA-HQ), puede reproducir sesgos de esos datos en los rellenos.
- Licencia Apache 2.0 permisiva para uso comercial, siempre que se conserve el aviso de licencia y atribucion.
- Este repositorio no es el oficial: los ficheros fueron convertidos por g-ronimo y redistribuidos sin modificacion; conviene verificar los SHA-256 publicados en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del empaquetado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tbs4y/LaMa
- Repositorio origen de la exportacion ONNX: https://huggingface.co/g-ronimo/lama
- Codigo y pesos originales de LaMa: https://github.com/advimman/lama
- Articulo original (Suvorov et al., WACV 2022): no disponible como enlace directo en la informacion proporcionada.
