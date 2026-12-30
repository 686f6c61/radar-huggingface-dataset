# shiwano/swinir-gguf

## Resumen

SwinIR-M para imaging.cpp es una conversión a GGUF de los cuatro checkpoints oficiales de SwinIR-M (variante colorCAR del conjunto DFWB, ventana de atención de 7 × 7) del artículo "SwinIR: Image Restoration Using Swin Transformer" (Liang et al., 2021). El modelo resuelve la eliminación de artefactos de compresión JPEG en imágenes RGB, es decir, la restauración de detalle y color perdidos por la cuantización DCT de JPEG a calidades bajas o moderadas.

La publicación es obra del usuario shiwano y se distribuye como artefacto para la biblioteca ggml dentro del proyecto imaging.cpp, un runtime de procesamiento de imagen en C/C++ que ejecuta la tarea `image.dejpeg`. Cada fichero GGUF corresponde a un nivel de calidad JPEG concreto (10, 20, 30 o 40) y a una precisión de pesos (F16 o F32); el autor advierte de que la calidad de la imagen de entrada no se detecta automáticamente, por lo que el usuario debe elegir el checkpoint adecuado.

La relevancia actual es acotada pero clara: no es un modelo de lenguaje ni un modelo fundacional, sino un restaurador de imagen especializado y ligero (ficheros de ~25 MB en F16) que permite desplegar SwinIR fuera de PyTorch, sobre CPU, con un único binario y sin dependencias de framework. El repositorio ocupa 0,3 GB en total y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (vision transformer con ventanas de atencion desplazadas), tarea de restauracion de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, ventana de atencion de 7 x 7 sobre la imagen completa) |
| Tipos de cuantizacion | F16 y F32 (sin cuantizacion de enteros documentada) |
| Idiomas soportados | no disponibles (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ggml / imaging.cpp); origen: checkpoints PyTorch `.pth` |

## Arquitectura y entrenamiento

SwinIR-M es una red de restauracion basada en bloques Swin Transformer con atencion por ventanas desplazadas, ventana de 7 × 7 y un cuerpo de bloques residuales Swin, seguida de una cabeza de reconstruccion convolucional. La tarea implementada aqui es `jpeg` (denominada `dejpeg` en imaging.cpp) y usa los checkpoints colorCAR del conjunto de datos DFWB publicados por los autores originales en la release v0.0 de su repositorio de GitHub (revision `6545850fbf8df298df73d81f3e8cba638787c8bd`).

No hay reentrenamiento ni ajuste fino: la conversion a GGUF reproduce los pesos originales. Segun el autor, la conversion expande las tablas de sesgo de posicion relativa, omite las mascaras de atencion dependientes del tamano de entrenamiento y almacena los parametros en formato GGUF. Los ficheros F16 guardan pesos de convolucion y capas lineales en media precision; los F32 se ofrecen para acercarse al comportamiento de la implementacion de referencia en PyTorch. La inferencia en imaging.cpp procesa la imagen completa, con replicado (mirror) de los bordes derecho e inferior, y devuelve una imagen PNG a las dimensiones originales. No se documentan datos de entrenamiento propios de esta publicacion, esquemas RLHF/DPO (no aplicables) ni detalles del dataset DFWB mas alla de su nombre.

## Capacidades

- Eliminacion de artefactos de compresion JPEG en imagenes RGB (tarea `image.dejpeg`).
- Cuatro niveles de calidad objetivo: JPEG q10, q20, q30 y q40, con un fichero distinto por nivel.
- Dos precisiones de pesos: F16 (recomendada, ~25,2 MB por fichero) y F32 (~47,9 MB por fichero) para mayor fidelidad respecto a PyTorch.
- Procesamiento a dimensiones nativas: la salida conserva el tamano de la imagen de entrada.
- Inferencia en CPU mediante un unico binario CLI de imaging.cpp, sin PyTorch en tiempo de ejecucion.
- No soporta generacion de texto, codigo, razonamiento, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para restauracion.
- No realiza deteccion automatica de la calidad JPEG de la entrada; la seleccion del checkpoint es responsabilidad del usuario.
- No incluye escalado de resolucion (super-resolucion), solo restauracion de artefactos.

## Casos de uso

- Recuperacion de archivos historicos: fototecas con JPEG a calidad baja pueden reprocesarse por lotes con `imaging-cli` empleando el checkpoint q10 o q20, reduciendo bloques de 8 × 8 y halos de croma sin salir de CPU.
- Preprocesado para vision por computador: pipelines de clasificacion o deteccion que ingieren imagenes comprimidas por sistemas heredados pueden aplicar `dejpeg` antes de la inferencia para reducir el dominio shift introducido por los artefactos.
- Despliegue en entornos sin GPU ni Python: el formato GGUF y el binario de imaging.cpp permiten integrar la restauracion en servicios C/C++ o contenedores minimos donde no es viable cargar un entorno de PyTorch.
- Optimizacion de almacenamiento: reencodificar imagenes a calidad 10-20 para ahorrar espacio y reconstruir despues una version de mayor calidad percibida al recuperarlas, usando el checkpoint q10 q20 correspondiente.
- Procesamiento en dispositivos de borde: con ficheros de ~25 MB en F16, el modelo cabe en dispositivos con poca memoria y se ejecuta sin acelerador, lo que permite incluirlo en capturas o kioscos de imagen.
- Telefonia y videollamada archivada: fotogramas o capturas comprimidas con JPEG agresivo pueden restaurarse antes de la generacion de miniaturas o de la publicacion en galerias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza a una pagina de resultados de precision y rendimiento en el repositorio de imaging.cpp (`docs/backends.md#swinir`), pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. Los ficheros F16 ocupan 25 176 448 bytes y los F32 47 940 704 bytes, pero el requisito de memoria durante la inferencia depende de la resolucion de la imagen de entrada y no esta documentado.
- GPU recomendadas: no disponible; el ejemplo de uso de la model card emplea el binario `build/cpu/imaging-cli`, es decir, ejecucion en CPU.
- GPU de consumo: no disponible (no se documenta soporte de aceleracion por GPU en esta publicacion).
- Opciones de despliegue: imaging.cpp (compilado con soporte SwinIR, rama CPU documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/swinir-gguf (esta publicacion) | Restauracion JPEG, SwinIR-M | 25,2 MB (F16) / 47,9 MB (F32) por checkpoint | No aplica | Apache 2.0 | GGUF para imaging.cpp |
| SwinIR (JingyunLiang/SwinIR) | Restauracion JPEG, SwinIR-M | Pesos `.pth` equivalentes | No aplica | Apache 2.0 | PyTorch, release v0.0 |
| Otros restauradores de imagen en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es contra los checkpoints originales de PyTorch de los que derivan estos ficheros: la diferencia es el formato (GGUF frente a `.pth`) y el runtime (imaging.cpp frente a PyTorch), con F32 como opcion de mayor concordancia numerica y F16 como opcion recomendada por tamano y rendimiento.

## Limitaciones y advertencias

- Seleccion manual del checkpoint: la calidad JPEG de la imagen no se detecta automaticamente, y usar un nivel equivocado (por ejemplo, q40 sobre una imagen q10) degrada el resultado esperado.
- Solo JPEG: el modelo esta entrenado para artefactos de compresion JPEG; no esta documentado su comportamiento con otros codecs (WebP, AV1, artefactos de reescalado) ni con super-resolucion.
- Sesgos y alucinacion: como todo restaurador generativo de detalle, puede sintetizar texturas plausibles que no existian en la imagen original; no hay documentacion de sesgos especificos en la informacion disponible.
- Idioma y texto: no aplica; el modelo no procesa lenguaje, pero puede reconstruir de forma imperfecta texto presente en la imagen.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el autor senala que el proyecto original distribuye los checkpoints sin terminos de pesos separados.
- Advertencia de produccion: el repositorio tiene 0 descargas y 0 likes y se creo el 29 de diciembre de 2026, sin validacion comunitaria; conviene reproducir los resultados frente a la referencia en PyTorch antes de usarlo en un pipeline critico.
- Recuento de parametros sin verificar: no debe inferirse el tamano del modelo ni el consumo de memoria a partir de las cifras de descargas, likes o del total de 0,3 GB del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/swinir-gguf
- Articulo original (SwinIR): https://arxiv.org/abs/2108.10257
- Proyecto imaging.cpp: https://github.com/shiwano/imaging.cpp
- Resultados de precision y rendimiento (backends): https://github.com/shiwano/imaging.cpp/blob/main/docs/backends.md#swinir
- Implementacion de referencia (revision usada): https://github.com/JingyunLiang/SwinIR/tree/6545850fbf8df298df73d81f3e8cba638787c8bd
- Release con los checkpoints `.pth`: https://github.com/JingyunLiang/SwinIR/releases/tag/v0.0
