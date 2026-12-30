# RhizomeResearch/libreyolo26-n-obj365

## Resumen

`libreyolo26-n-obj365` es una conversión a JAX/Equinox del modelo de detección de objetos LibreYOLO26n, publicado por RhizomeResearch dentro de su librería Meristax. Se trata de un detector de objetos en imágenes con resolución de entrada de 640x640 píxeles, construido sobre un backbone HGNetv2 y una cabeza específica de detección con cuello CSP-PAFPN y NMS por clase. El checkpoint original procede de LibreYOLO/LibreYOLO26n-obj365, entrenado sobre el conjunto Objects365.

El modelo tiene 3.494.363 parámetros totales y se distribuye en formato safetensors con un tamaño de repo de 14,0 MB. Su relevancia radica en que ofrece una implementación de detección de objetos en el ecosistema JAX/Equinox, lo que permite integrarlo en pipelines diferenciables y acelerados en TPU o GPU con JAX, algo poco habitual en la familia YOLO, tradicionalmente ligada a PyTorch.

La conversión preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, e incluye un registro de validación con replay en doble precisión de la cabeza frente a la implementación de referencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26 (backbone HGNetv2 + cuello CSP-PAFPN + cabeza de deteccion) |
| Parametros totales | 3.494.363 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 3x640x640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LibreYOLO26, que combina un backbone HGNetv2 con una cabeza específica de tarea. Para tareas densas como la detección, emplea un cuello CSP-PAFPN y aplica NMS por clase en la salida. La familia LibreYOLO26 cubre detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento en Objects365; esta variante concreta corresponde al preentrenamiento en Objects365 con la variante `n` (nano).

Los pesos originales en PyTorch (`LibreYOLO26n-obj365.pt`) se convirtieron al layout de parámetros de Meristax en JAX/Equinox y se almacenaron como safetensors. La conversión conserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables. La validación frente a la implementación upstream reporta un error absoluto máximo de 0,00381 y un error absoluto medio de 9,85e-05, además de un registro en `config.json` con replay en doble precisión de la cabeza y diferencias en float32 junto con la deriva de fusión propia de PyTorch. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Detección de objetos en imágenes RGB de 640x640 píxeles con salida de cajas y clases mediante NMS por clase.
- Preentrenamiento sobre Objects365, orientado a servir de base para tareas de detección y como punto de partida para fine-tuning.
- Ejecución en JAX/Equinox, compatible con `jax.vmap` para procesar lotes y con selección de precisión y dispositivo en la carga (`dtype=`, `device=`).
- Carga verificada mediante comprobación de digest SHA-256 de cada fichero descargado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión.
- No incluye modo de razonamiento ni capacidades de audio o vídeo.

## Casos de uso

- Detección de objetos en pipelines de visión por computador en JAX: el modelo se integra directamente en flujos diferenciables y acelerados en GPU o TPU, aprovechando `jax.vmap` para procesar lotes de imágenes de 640x640.
- Fine-tuning para dominios específicos: al estar preentrenado en Objects365, sirve como inicialización para detectores especializados en sectores como retail, industria o agricultura, reduciendo el coste de entrenamiento desde cero.
- Análisis de imágenes en producción con requisitos de latencia baja: sus 3,49 millones de parámetros y 14 MB de pesos permiten despliegue en dispositivos con recursos limitados, incluidos entornos edge con JAX.
- Investigación en arquitecturas YOLO sobre JAX: la conversión preserva ramas auxiliares y estadísticas sin fusionar, lo que facilita experimentos de ablación y comparación frente a la implementación PyTorch de referencia.
- Prototipado rápido de sistemas de conteo y localización de objetos: la entrada fija de 640x640 con letterbox simplifica el preprocesado en aplicaciones de conteo de personas, vehículos o productos.
- Validación cruzada de implementaciones: el registro de validación con replay en doble precisión permite auditar la fidelidad numérica de la conversión frente al modelo original, útil en entornos con requisitos de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento reportada es la fidelidad de la conversión frente a la implementación upstream en PyTorch: error absoluto máximo de 0,00381 y error absoluto medio de 9,85e-05.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,49 millones de parámetros en float32 los pesos ocupan aproximadamente 14 MB, por lo que el consumo dominante será el de las activaciones de la entrada 3x640x640.
- GPU recomendadas: no disponible; al ejecutarse en JAX, es compatible con GPU NVIDIA (CUDA) y TPU, así como con CPU.
- Cabe en GPU de consumo: sí, por el reducido tamaño del modelo (14 MB de pesos), aunque no se especifican modelos concretos.
- Opciones de despliegue: librería Meristax (`meristax.from_pretrained` o `libreyolo26_n_obj365(pretrained=True)`), con soporte de `jax.vmap` para lotes y carga directa a otra precisión o acelerador mediante `dtype=` y `device=`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| libreyolo26-n-obj365 (este) | 3.494.363 | 3x640x640 | Apache 2.0 | safetensors (JAX/Equinox) | Hugging Face, via Meristax |
| LibreYOLO/LibreYOLO26n-obj365 | no disponible | no disponible | Apache 2.0 | PyTorch (.pt) | Hugging Face (upstream) |
| Otras variantes LibreYOLO26 (COCO, segmentacion, pose, DOTA) | no disponible | no disponible | Apache 2.0 | no disponible | Repositorio LibreYOLO |

La comparativa se limita a la familia LibreYOLO26 porque no se han proporcionado datos de modelos alternativos de detección de objetos de otros proyectos. El modelo de este repositorio es una conversión independiente del upstream, no una release oficial de los autores originales.

## Limitaciones y advertencias

- Es una conversión independiente: no cuenta con el aval de los autores de LibreYOLO26 y no implica respaldo por su parte.
- La licencia Apache 2.0 se hereda del proyecto upstream y puede cambiar; conviene consultar la versión vigente del repositorio LibreYOLO antes de usarlo en producción.
- No se dispone de información sobre sesgos del dataset Objects365 ni sobre el rendimiento en clases poco representadas.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos propio de cualquier detector; no hay métricas publicadas de precisión o recall en este repositorio.
- La entrada está fijada a 3x640x640 con letterbox en [0, 1]; imágenes con otras resoluciones o relaciones de aspecto requerirán el preprocesado incluido en el modelo.
- No se especifican tipos de cuantización soportados ni requisitos de hardware validados.
- El modelo no procesa lenguaje ni texto, por lo que no aplica a tareas multimodales con instrucciones textuales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-n-obj365
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
