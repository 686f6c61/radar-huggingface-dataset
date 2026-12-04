# opoeci6/siglip2-so400m-patch16-naflex-onnx

## Resumen

SigLIP 2 SO400M patch16 naflex ONNX es una conversion a formato ONNX del modelo vision-lenguaje `google/siglip2-so400m-patch16-naflex` de Google, publicada por el usuario opoeci6. El modelo original pertenece a la familia SigLIP 2, un conjunto de codificadores de imagen y texto disenados para tareas de vision-lenguaje como clasificacion zero-shot, recuperacion imagen-texto y alineamiento multimodal. Esta version concreta no introduce cambios en los pesos: se limita a exportar los dos torres (vision y texto) como grafos ONNX independientes en fp32 con tamano de lote dinamico.

La relevancia de esta ficha radica en que el modelo original solo se distribuia en formato PyTorch, mientras que esta conversion permite ejecutar inferencia sobre ONNX Runtime sin dependencia de PyTorch. El paquete esta pensado para la aplicacion VBLIS (busqueda local de imagenes basada en VLM) y no constituye un lanzamiento oficial de Google. El repositorio ocupa 4,6 GB y esta publicado bajo licencia Apache 2.0.

El modelo emplea la variante naflex de SigLIP 2, que procesa la imagen como un maximo de 256 parches de 16x16 pixeles en lugar de una rejilla fija, lo que permite manejar relaciones de aspecto variables. La dimension de embedding es de 1152 y la torre de texto trunca a 64 tokens. Es una pieza de infraestructura mas que un modelo generativo: no produce texto libre, sino puntuaciones de similitud entre imagenes y etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (par de torres transformer vision + texto, variante naflex) |
| Parametros totales | no disponible (repo de 4,6 GB en fp32; torre de texto ~2,83 GB y torre de vision ~1,71 GB en pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; 256 parches de imagen de 16x16 |
| Tipos de cuantizacion | solo fp32 (los pesos son valores fp32 sin modificar) |
| Idiomas soportados | no disponible (tokenizador SentencePiece copiado del modelo base, sin lista explicita) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), con datos en `vision.onnx.data` y `text.onnx.data`; `pos_embedding_grid.npy` auxiliar |

## Arquitectura y entrenamiento

La arquitectura es la de SigLIP 2 en configuracion SO400M, es decir, un par de codificadores transformer independientes: una torre de vision que procesa la imagen como secuencia de parches y una torre de texto que procesa la etiqueta o consulta. La variante naflex sustituye la rejilla fija por un esquema de parches flexible: el procesador redimensiona la imagen a un maximo de 256 parches de 16x16 y devuelve las dimensiones resultantes en `spatial_shapes`. Los embeddings de posicion se generan fuera del grafo ONNX a partir de `pos_embedding_grid.npy` (rejilla de 16x16x1152) mediante un redimensionado bilineal antialias y un relleno hasta 256 filas.

La conversion mantiene los pesos originales en fp32 y separa vision y texto en dos grafos exportados con el exportador dynamo de PyTorch, ONNX opset 18 y lote dinamico. La unica modificacion funcional es que todos los nodos `Reshape` llevan `allowzero=0` en lugar de `allowzero=1`, sin efecto numerico porque ninguna forma contiene un cero literal. Los grafos devuelven caracteristicas sin normalizar, que deben normalizarse L2 antes de comparar. La puntuacion SigLIP se calcula como `sigmoid(exp(logit_scale) * coseno + logit_bias)`, con `logit_scale` y `logit_bias` almacenados en `vblis_onnx.json`. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes zero-shot: empareja una imagen con un conjunto de etiquetas de texto y devuelve puntuaciones de similitud.
- Recuperacion imagen-texto y texto-imagen mediante similitud coseno entre embeddings de 1152 dimensiones.
- Procesamiento de imagenes con relaciones de aspecto variables gracias al esquema naflex de parches.
- Inferencia por lotes con tamano de lote dinamico en ambos grafos.
- Ejecucion sobre ONNX Runtime en CPU (y potencialmente otros execution providers), sin necesidad de PyTorch.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni salidas multimodales generativas.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Busqueda local de imagenes: indexar un directorio de fotos calculando embeddings de vision y consultar con descripciones textuales mediante similitud coseno, que es el proposito original de la app VBLIS.
- Etiquetado automatico de imagenes: clasificar zero-shot cada imagen contra un vocabulario cerrado de categorias definido por el usuario, sin reentrenamiento.
- Filtrado y moderacion de contenido visual: puntuar imagenes frente a etiquetas de politicas y marcar las que superen un umbral de similitud.
- Organizacion de bibliotecas multimedia: agrupar imagenes por similitud de embedding para deteccion de duplicados o agrupacion semantica.
- Despliegue en entornos sin PyTorch: servicios de inferencia ligeros que solo disponen de ONNX Runtime, por ejemplo contenedores minimos o backends en C++/Java.
- Prototipado de sistemas de recomendacion visual: calcular embeddings de catalogo y de consultas de usuario para recuperar articulos relevantes.
- Preetiquetado para anotacion humana: generar candidatos de clase zero-shot que un anotador revisa, reduciendo el coste de etiquetado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una comprobacion de paridad entre ONNX Runtime 1.24.3 (CPU) y el modelo PyTorch sobre 12 generaciones, sin cifras de MMLU, ImageNet u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en fp32, los pesos ocupan aproximadamente 4,5 GB en total (2,83 GB de texto y 1,71 GB de vision); se recomienda al menos 6 GB de memoria disponible para ambos grafos y activaciones.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; tambien es viable en CPU con ONNX Runtime.
- Cabe en GPU de consumo: si, en modelos con 6-8 GB de VRAM o mas en fp32.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider u otros execution providers); no se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-naflex-onnx (este) | no disponible (repo 4,6 GB fp32) | 64 tokens texto / 256 parches | ONNX | Apache 2.0 | Conversion no oficial, sin PyTorch |
| google/siglip2-so400m-patch16-naflex | no disponible | 64 tokens texto / 256 parches | PyTorch | Apache 2.0 | Modelo base oficial, requiere PyTorch |
| Otros SigLIP 2 de menor tamano | no disponible | no disponible | PyTorch / ONNX | Apache 2.0 | Alternativas de la misma familia, datos no disponibles en esta busqueda |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Google; la conversion la mantiene un tercero (opoeci6) y puede no recibir actualizaciones.
- Solo se distribuye en fp32: no hay versiones cuantizadas, lo que limita el despliegue en hardware con poca memoria.
- Las caracteristicas de salida no estan normalizadas; es obligatorio aplicar normalizacion L2 antes de calcular similitudes, de lo contrario los resultados son incorrectos.
- El calculo de `position_embeddings` se realiza fuera del grafo y depende de una implementacion correcta del redimensionado bilineal antialias; un error aqui degrada silenciosamente la calidad.
- La torre de texto trunca a 64 tokens y pasa el texto a minusculas, lo que limita consultas largas y puede afectar a terminos sensibles a mayusculas.
- Riesgo de sesgos y alucinaciones en las puntuaciones de similitud: no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversion no oficial conviene verificar la procedencia y los hashes SHA-256 incluidos en la model card.
- No apta para generacion de texto ni tareas generativas; su uso esta acotado a similitud imagen-texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/opoeci6/siglip2-so400m-patch16-naflex-onnx
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Repositorio VBLIS: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search
- Script de exportacion: `api/tools/export_onnx.py` en el repositorio VBLIS
- Utilidad de embeddings de posicion: `api/tools/naflex_np.py` en el repositorio VBLIS
