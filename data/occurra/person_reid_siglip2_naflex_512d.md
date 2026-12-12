# occurra/person_reid_siglip2_naflex_512d

## Resumen

`person_reid_siglip2_naflex_512d` es un modelo de reidentificación de personas (person re-ID) publicado por el usuario occurra en Hugging Face. Resuelve una tarea concreta de recuperación visual: dada una imagen de una persona (un recorte o *crop*), producir un vector de 512 dimensiones normalizado que permita comparar identidades entre cámaras distintas mediante producto escalar (similitud coseno). No es un modelo generativo ni un LLM: es un extractor de características de imagen construido sobre un backbone SigLIP2 con tokenización NaFlex (resolución nativa flexible).

La innovación principal es el tratamiento del *aspect ratio* natural de los recortes. En vigilancia, los recortes de personas tienen proporciones muy variables (cuerpos completos, medios cuerpos, recortes parciales), y forzar un redimensionado cuadrado degrada el embedding. Este modelo procesa cada recorte con su relación de aspecto original mediante una rejilla de parches variable, con hasta 256 parches de 16x16 píxeles.

El modelo se distribuye en formato ONNX (opset 17) y como bundle de PyTorch, con licencia Apache 2.0, y está orientado a despliegue en producción sobre cámaras de vigilancia fijas. Su benchmark propio (conjunto interno de cámara real) muestra una mejora sustancial frente a CLIP-ReID ViT-B/16, aunque cede terreno frente a otros modelos en benchmarks públicos como Market-1501 o MSMT17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (backbone SigLIP2) con tokenización NaFlex (parches de 16x16, rejilla variable) y cabeza de proyección a 512 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de hasta 256 parches por imagen |
| Tipos de cuantizacion | no disponible (se distribuye en float32) |
| Idiomas soportados | no aplica (modelo de imagen); no disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y bundle `.pth` de PyTorch (`config`, `backbone`, `neck_scale`, `neck_shift`, `proj_weight`, `proj_bias`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone SigLIP2 (familia de modelos visión-lenguaje de Google basados en ViT con entrenamiento SigLIP) adaptado a extracción de características de imagen. La tokenización NaFlex permite consumir cada recorte a su resolución nativa: la imagen se divide en parches de 16x16 hasta un máximo de 256, y la rejilla resultante (filas, columnas) se pasa como entrada explícita al grafo. El redimensionado posicional se ejecuta dentro del grafo por imagen, de modo que un mismo lote puede contener rejillas de parches distintas sin necesidad de uniformizar la relación de aspecto.

La cabeza de salida es una proyección lineal (con parámetros `neck_scale` y `neck_shift` de normalización y `proj_weight`/`proj_bias`) que reduce la representación a 512 dimensiones, con normalización L2 aplicada dentro del grafo ONNX. La model card indica que la proyección a 512 dimensiones retiene el 99,8 % de la varianza del embedding nativo de 768 dimensiones y cuesta aproximadamente medio punto de mAP en el conjunto de cámara real.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de recuperación) o funciones de pérdida concretas (triplete, ID loss, etc.). Tampoco se especifica el número de parámetros del backbone.

## Capacidades

- Extracción de embeddings de imagen para reidentificación de personas (person re-ID): entrada de recorte de persona, salida de vector de 512 dimensiones normalizado L2.
- Recuperación imagen-a-imagen mediante similitud coseno (producto escalar entre vectores unitarios).
- Procesamiento de recortes con relación de aspecto natural, sin redimensionado cuadrado, con guarda para recortes de lado corto inferior a 32 px o relación de aspecto superior a 5:1.
- Manejo de lotes con rejillas de parches heterogéneas (no requiere que todas las imágenes del lote compartan aspecto).
- Inferencia vía ONNX Runtime (opset 17) y vía PyTorch con el bundle `.pth`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de lenguaje; es exclusivamente un extractor de características visuales.

## Casos de uso

- Reidentificación en sistemas de videovigilancia multi-cámara: el modelo genera un embedding por recorte de persona y el sistema compara vectores entre cámaras para seguir a un individuo. Su tratamiento del aspecto natural es adecuado para recortes de vigilancia, que rara vez son cuadrados.
- Búsqueda de personas en archivos históricos de grabaciones: indexar los embeddings de todos los recortes de un archivo y recuperar candidatos por similitud coseno ante una consulta nueva, sin reentrenar el modelo.
- Control de aforo y análisis de tránsito con identidad anónima: agrupar detecciones de la misma persona entre cámaras para contar visitas únicas, usando el vector de 512 dimensiones como clave de agrupación.
- Verificación de identidad en accesos con cámara fija: comparar el embedding de un recorte de entrada con el de una galería de referencia previamente registrada, con umbral de similitud coseno ajustable.
- Detección de cambios de ropa: el benchmark VC-Clothes del modelo evalúa este escenario, útil para sistemas que deben reconocer a una persona aunque cambie de vestimenta entre cámaras.
- Integración en pipelines de analítica de vídeo en tiempo real: al ser ONNX (opset 17), se puede desplegar con ONNX Runtime en CPU o GPU y encadenar tras un detector de personas, con latencia acotada por el tamaño del lote y el número de parches.
- Evaluación comparativa de modelos de re-ID en dominios propios: el modelo sirve como referencia para medir mAP y rank-1 sobre un conjunto de cámaras concreto antes de elegir un proveedor.

## Benchmarks y rendimiento

Resultados publicados en la model card (mAP / rank-1). El modelo se evalúa a su anchura nativa de 768 dimensiones para que la comparación sea neutral en anchura; la variante de 512 dimensiones obtiene 0,9180 / 0,9700 en el conjunto de cámara real. En negrita, el mejor de cada fila.

| Benchmark | Este modelo | CLIP-ReID ViT-B/16 | MarketaJu SigLIP2 |
|---|---|---|---|
| Conjunto de cámara real (200q / 598g) | **0,9230 / 0,9750** | 0,8169 / 0,8900 | 0,8692 / 0,9200 |
| Market-1501 | 0,7360 / 0,8694 | 0,7784 / 0,9026 | **0,8090 / 0,9068** |
| DukeMTMC-reID | **0,5772 / 0,7527** | 0,4363 / 0,6346 | 0,5547 / 0,7365 |
| MSMT17 | 0,4681 / 0,7117 | 0,1503 / 0,3831 | **0,5660 / 0,7899** |
| Conjunto cross-domain (3.000q / 10.415g) | 0,3981 / 0,3903 | 0,3021 / 0,3099 | **0,4692 / 0,4694** |
| VC-Clothes (cambio de ropa) | 0,4756 / 0,6820 | 0,4838 / 0,6997 | **0,6115 / 0,7596** |

Protocolo declarado: se descartan como *junk* las entradas de galería que comparten identidad y cámara con la consulta; las consultas sin coincidencia verdadera se omiten. En el conjunto de cámara real, los errores top-1 bajan de 22 sobre 200 (CLIP-ReID) a 9. La model card señala que las victorias de MarketaJu en benchmarks públicos son consistentes con solapamiento de fuentes de entrenamiento (CUHK-PEDES e ICFG-PEDES se construyen a partir de imágenes de Market-1501 y MSMT17), mientras que en DukeMTMC, ausente de sus fuentes, pierde.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,1 GB, lo que sugiere pesos en float32 de un backbone ViT de tamaño moderado. Con lotes pequeños (1-32 recortes de hasta 256 parches) la huella es reducida.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del repositorio y la naturaleza del modelo (ViT con hasta 256 tokens por imagen), es viable en GPUs de gama media; para producción de alta concurrencia se recomiendan GPUs con al menos 16 GB (A100, L40S, RTX 4090) para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 en adelante con lotes pequeños, aunque no hay cifras oficiales de VRAM en la model card.
- Opciones de despliegue: ONNX Runtime (opset 17) para el archivo `.onnx`; PyTorch para el bundle `.pth`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un extractor de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `occurra/person_reid_siglip2_naflex_512d` | Extractor de imagen (re-ID) | no disponible | hasta 256 parches, aspecto natural | Apache 2.0 | Hugging Face (ONNX + PyTorch) |
| CLIP-ReID ViT-B/16 | Extractor de imagen (re-ID) | ViT-B/16 (aprox. 86 M en el backbone) | imagen redimensionada fija | no disponible en la información | Pesos publicados por sus autores |
| MarketaJu SigLIP2 | Extractor de imagen (re-ID) | no disponible | no disponible | no disponible en la información | Pesos publicados por sus autores |

En rendimiento, este modelo lidera en el conjunto de cámara real (0,9230 mAP) y en DukeMTMC-reID (0,5772 mAP), mientras que MarketaJu SigLIP2 lidera en Market-1501, MSMT17, cross-domain y VC-Clothes, y CLIP-ReID ViT-B/16 queda por detrás en la mayoría de filas. La elección depende del dominio de despliegue: para cámaras fijas de vigilancia, el conjunto de cámara real es el proxy más cercano a producción según el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al ser un modelo de re-ID entrenado sobre datos de vigilancia, puede heredar sesgos demográficos y de apariencia de los conjuntos de entrenamiento (no detallados).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la recuperación (asignar la misma identidad a personas distintas) cuando la similitud coseno supera el umbral; requiere calibración por dominio.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está limitada a 256 parches por imagen, con guarda para recortes de lado corto inferior a 32 px o aspecto superior a 5:1, que altera los embeddings si se omite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla la licencia del backbone SigLIP2 subyacente ni de los datos de entrenamiento; conviene verificar la procedencia antes de un despliegue comercial.
- Caveat para producción: los benchmarks públicos y el conjunto interno del autor discrepan sobre qué modelo es mejor; las cifras de Market-1501 y MSMT17 pueden estar infladas por solapamiento de fuentes en los competidores. El rendimiento en dominios no vistos (cross-domain: 0,3981 mAP) es notablemente inferior al del conjunto de cámara real, por lo que se recomienda validar sobre cámaras propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occurra/person_reid_siglip2_naflex_512d
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
