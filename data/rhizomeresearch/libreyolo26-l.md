# RhizomeResearch/libreyolo26-l

## Resumen

`RhizomeResearch/libreyolo26-l` es una conversión a JAX/Equinox de los pesos de LibreYOLO26l, un detector de objetos de la familia LibreYOLO26 orientado a la tarea COCO de detección. Lo publica RhizomeResearch dentro del proyecto Meristax, una biblioteca de modelos multimodales en JAX/Equinox, y está pensado para usuarios que trabajan con ese ecosistema y necesitan los pesos en formato safetensors con el layout de parámetros de Equinox.

El modelo combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza específica de detección con NMS por clase. Cuenta con 31.524.060 parámetros (aproximadamente 31,5 M) y procesa entradas RGB de 3 × 640 × 640 píxeles en `float32`, con letterbox y normalización en el rango [0, 1]. El repositorio ocupa unos 0,1 GB y los pesos pesan 126,2 MB.

Su relevancia ahora es doble: por un lado, ofrece pesos Apache 2.0 de detección de objetos, y por otro, publica una validación numérica explícita frente a la implementación original en PyTorch (error absoluto máximo de 0,0065 y error absoluto medio de 0,00019), lo que facilita la evaluación de la conversión en pipelines de inferencia en JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2, cuello CSP-PAFPN, cabeza de deteccion con NMS por clase |
| Parametros totales | 31.524.060 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 3 × 640 × 640 píxeles) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors en precision nativa; la carga acepta `dtype=` para otra precision) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26; no es la licencia de Meristax) |
| Formato de pesos | safetensors, layout de parametros JAX/Equinox |

## Arquitectura y entrenamiento

LibreYOLO26 es una familia de detectores que empareja un backbone HGNetv2 con una cabeza específica por tarea. En tareas densas (detección, segmentación de instancias, pose) utiliza un cuello CSP-PAFPN y aplica NMS por clase. La familia cubre detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365. Esta conversión concreta corresponde a la variante `l` de detección COCO.

Los detalles de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO o de técnicas de aumento) no están disponibles en la información proporcionada. La conversión a Meristax garantiza que se preservan las estadísticas de batch sin fusionar y las ramas auxiliares entrenables del modelo original. La validación registrada en `config.json` incluye una reproducción en doble precisión de la cabeza original, las diferencias en float32 y la deriva de fusión que reporta PyTorch. El upstream utilizado es `LibreYOLO/LibreYOLO26l` en la revisión `89deff5fa33ba875b670cea9e55a2f58c6ecb721`, con checkpoint `LibreYOLO26l.pt` (SHA-256 `1bfd049b9947578b5e287e13b73de62777c1cafcec2054dbe04ff8455b9e5af1`).

## Capacidades

- Detección de objetos sobre imágenes RGB con entrada fija de 3 × 640 × 640 píxeles y preprocesado de letterbox a [0, 1].
- Salida con predicciones por clase y NMS por clase en la cabeza de detección.
- Ejecución en JAX/Equinox mediante la librería Meristax, con carga directa de pesos por SHA-256 y soporte de `dtype=` y `device=` en la carga.
- Procesado de un ejemplo sin batch; las inferencias por lotes se hacen con `jax.vmap`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingües: es un modelo exclusivamente de visión para detección.

## Casos de uso

- Detección de objetos en imágenes de vigilancia y seguridad: el modelo procesa entradas de 640 × 640 con NMS por clase, lo que resulta adecuado para obtener cajas por categoría en flujos de imagen fija.
- Automatización de inventario en almacén: a partir de fotografías de estanterías, se localizan productos y se cuentan detecciones por clase con una entrada fija y preprocesado reproducible.
- Análisis de imágenes aéreas o remotas: aunque la variante orientada DOTA es otra del portfolio, esta variante de detección con 640 × 640 permite localizar vehículos y estructuras en recortes georreferenciados.
- Validación de conversiones y paridad numérica en pipelines JAX: al documentar la diferencia máxima (0,0065) y media (0,00019) frente a PyTorch, sirve como referencia para verificar portes propios a Equinox.
- Prototipado en investigación con hardware acelerador TPU/GPU en JAX: la carga directa con `device=` y `dtype=` simplifica entrenamientos de ajuste fino sobre el backbone HGNetv2 con las ramas auxiliares preservadas.
- Integración en aplicaciones de control de calidad industrial: la entrada de tamaño fijo y la salida con NMS por clase permiten inspeccionar piezas y clasificar defectos en imágenes estandarizadas.
- Servicio de conteo y localización en aplicaciones móviles o web: los pesos de 126,2 MB en safetensors y los 31,5 M de parámetros hacen viable el despliegue en entornos con recursos contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de validación incluida es la paridad numérica de la conversión: error máximo absoluto de 0,0065 y error absoluto medio de 0,00019 frente a la implementación original en PyTorch.

## Requisitos de hardware

- VRAM estimada en inferencia en `float32` con entrada 3 × 640 × 640: aproximadamente 1-2 GB, incluyendo pesos (unos 126,2 MB en el fichero) y activaciones intermedias; no disponible una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte de JAX y al menos 4 GB de VRAM; en práctica, GPU de datacenter (A100, H100) o consumer (RTX 3060, RTX 4090) para conversiones a `bfloat16`/`float16` y mayor throughput.
- Cabe en GPU consumer: sí, con 31,5 M de parámetros y 126,2 MB de pesos es holgado en GPUs de 4 GB o más.
- Opciones de despliegue: Meristax sobre JAX (vía `meristax.from_pretrained` o `libreyolo26_l(pretrained=True)`); no se documentan exportaciones a GGUF, ONNX, vLLM, TGI ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-l | 31,5 M | 3 × 640 × 640 | Paridad PyTorch documentada; sin benchmark COCO disponible | Apache 2.0 | Hugging Face, pesos safetensors para JAX/Equinox |
| LibreYOLO/LibreYOLO26l (upstream) | no disponible en la información; checkpoint `LibreYOLO26l.pt` | 3 × 640 × 640 | Paper de LibreYOLO26 (DOI en Zenodo); resultados no incluidos aquí | Apache 2.0 | Hugging Face, pesos PyTorch |
| Otras variantes de la familia LibreYOLO26 (detección, segmentación, pose, DOTA) | no disponible | 640 × 640 (asumido por la familia) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; al derivar de un modelo entrenado en COCO, es esperable el sesgo de dominio del conjunto de entrenamiento.
- Riesgo de alucinación: en un detector de objetos se traduce en falsos positivos y detecciones espurias; no se aportan métricas de precisión o recall para cuantificarlo.
- Limitaciones de contexto o idioma: no aplica texti ni multilingüismo; la entrada está fijada a 3 × 640 × 640 en `float32`, sin flexibilidad documentada de resolución.
- Restricciones de licencia: la licencia es Apache 2.0 heredada de LibreYOLO26, no la de Meristax (MIT y Apache 2.0). Los términos pueden cambiar aguas arriba; hay que comprobar la versión actual antes del uso comercial. Es una conversión independiente, no una publicación oficial de los autores originales, sin aval implícito.
- Caveat importante para producción: es un modelo recién publicado (creado el 30 de diciembre de 2026) sin descargas ni likes, y no hay benchmarks COCO publicados en la información disponible; conviene validar precisión en el dominio propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-l
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper LibreYOLO26 (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
