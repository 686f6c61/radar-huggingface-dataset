# statsmaths/dvt-models

## Resumen

`statsmaths/dvt-models` es un repositorio de pesos auxiliares para el Distant Viewing Toolkit (DVT), una herramienta de código abierto desarrollada por Taylor Arnold y Lauren Tilton para el análisis computacional de grandes corpus visuales. No se trata de un modelo de lenguaje ni de un modelo fundacional único, sino de una colección de cuatro artefactos de distinto tipo que el toolkit descarga desde este repositorio porque sus fuentes originales no los publican de forma fiable o no los alojan en Hugging Face.

Los pesos cubren tres tareas de visión por computador orientadas al análisis de vídeo: detección de cortes de plano (TransNetV2), detección de cabezas humanas (YOLO26-large) y anotación de risas (una red neuronal más un clasificador de 200 árboles en JSON). El repositorio ocupa aproximadamente 0,1 GB, no registra descargas ni interacciones en el momento de la consulta y no expone una pipeline declarada.

Su relevancia es acotada pero práctica: quien use el DVT para investigaciones en humanidades digitales o análisis de medios audiovisuales necesita estos ficheros para que el toolkit funcione sin depender de LFS saturados o de repositorios externos. La licencia es mixta y conviene revisarla archivo por archivo antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: TransNetV2 (red convolucional para deteccion de cortes), YOLO26-large (detector de objetos), red neuronal para clasificacion de risas y un clasificador de 200 arboles en JSON |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en punto flotante PyTorch (`.pt`) |
| Idiomas soportados | no disponible (procesan senal visual y audio, no texto) |
| Licencia | mixta: MIT para `detect_shots.pt` y los dos ficheros de risa; AGPL-3.0 para `yolo26l_heads.pt` |
| Formato de pesos | PyTorch state dict (`.pt`) y JSON (`laughter_classifier.json`) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro componentes independientes. `detect_shots.pt` contiene los pesos de TransNetV2 de Souček y Lokoč, convertidos al formato PyTorch que espera el script `inference-pytorch/convert_weights.py` del repositorio original; se aloja aquí porque el repositorio de origen guarda los pesos en Git LFS y su cuota se agota con frecuencia. `yolo26l_heads.pt` es un detector YOLO26-large entrenado con la librería Ultralytics a partir de `yolo26l.pt`, especializado en localizar cabezas humanas en fotogramas de vídeo.

Los dos ficheros de risa proceden del propio Distant Viewing Lab: una red neuronal (`laughter_net.pt`) y un clasificador de 200 árboles serializado en JSON (`laughter_classifier.json`). No se documentan en la model card el número de tokens, la composición del dataset de entrenamiento, ni si hubo ajuste fino con RLHF o DPO, algo que en cualquier caso no aplica a estos modelos de visión y clasificación. Tampoco se detallan innovaciones técnicas más allá del uso de TransNetV2 para segmentación temporal de planos y de YOLO26 para detección de objetos.

## Capacidades

- Detección de cortes de plano en vídeo mediante TransNetV2, útil para segmentar automáticamente material audiovisual en planos.
- Detección de cabezas humanas en fotogramas mediante un YOLO26-large ajustado, orientada a análisis de presencia y composición de escena.
- Anotación automática de risas a partir de audio, combinando una red neuronal con un clasificador de árboles.
- Integración con el pipeline del Distant Viewing Toolkit, que orquesta estas tareas sobre corpus visuales grandes.
- No incluye generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión generativa ni audio generativo.

## Casos de uso

- Segmentación de archivos audiovisuales en humanidades digitales: `detect_shots.pt` permite dividir un corpus de vídeo en planos para analizar ritmo de montaje, duración media de plano o cambios de escena a lo largo de una filmografía.
- Análisis de composición y presencia en medios: `yolo26l_heads.pt` detecta cabezas en fotogramas para medir cuántas personas aparecen, su distribución en el encuadre o la frecuencia de primeros planos en un noticiario.
- Estudio de la risa en televisión o radio: los ficheros de `laughter/` permiten marcar automáticamente risas en pistas de audio y correlacionarlas con momentos del guion o con la presencia de público en plató.
- Investigación sobre representación visual: combinando detección de cabezas y segmentación de planos se pueden construir métricas de diversidad de encuadre o de exposición de personas a lo largo de un corpus.
- Docencia y prototipado en análisis de medios: el toolkit con estos pesos permite montar un laboratorio de análisis visual sin depender de servicios en la nube ni de descargas desde LFS inestables.
- Reproducibilidad de estudios publicados: al fijar los pesos en este repositorio, un artículo que use el DVT puede indicar exactamente qué artefactos se emplearon y desde dónde se obtuvieron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repositorio completo ocupa 0,1 GB, por lo que los pesos individuales son ligeros y probablemente quepan en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tipo de modelos (TransNetV2 y YOLO26-large) es razonable esperar que funcionen en GPU consumer tipo RTX 3060 o superiores, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí, sin confirmación oficial.
- Opciones de despliegue: el consumo previsto es a través del propio Distant Viewing Toolkit; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `statsmaths/dvt-models` | Coleccion de pesos de vision y audio | no disponible | no aplica | Mixta (MIT + AGPL-3.0) | Hugging Face, 0 descargas |
| `soCzech/TransNetV2` | Deteccion de cortes de plano | no disponible | no aplica | MIT | GitHub con pesos en LFS |
| Ultralytics YOLO26 | Deteccion de objetos | no disponible | no aplica | AGPL-3.0 (o licencia Enterprise) | Repositorio oficial de Ultralytics |

La comparativa se limita a las fuentes originales de los componentes, ya que no se conocen alternativas empaquetadas equivalentes para el flujo completo del Distant Viewing Toolkit.

## Limitaciones y advertencias

- La licencia es mixta: `yolo26l_heads.pt` está bajo AGPL-3.0, lo que impone obligaciones de copyleft sobre el software que lo integre; Ultralytics vende una licencia Enterprise para evitarlas.
- `detect_shots.pt` y los ficheros de risa son MIT, pero el usuario debe verificar cada archivo por separado antes de redistribuirlo.
- No hay información sobre sesgos de los detectores: un modelo de detección de cabezas entrenado con un dataset concreto puede fallar en encuadres, iluminaciones o demografías poco representadas.
- Riesgo de falsos positivos y negativos en la detección de risas y de cabezas; la model card no reporta métricas de precisión o recall.
- No se documentan limitaciones de idioma porque los modelos no procesan texto, pero el rendimiento en audio puede depender del idioma y del tipo de risa.
- El repositorio no declara pipeline ni idiomas soportados, y no registra descargas, lo que dificulta evaluar su madurez y mantenimiento.
- Para producción, conviene fijar versiones concretas de los pesos y revisar los términos de Ultralytics si el uso es comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/statsmaths/dvt-models
- Distant Viewing Toolkit en GitHub: https://github.com/distant-viewing/dvt
- TransNetV2 original: https://github.com/soCzech/TransNetV2
- Ultralytics (YOLO): https://github.com/ultralytics/ultralytics
- Cita: Arnold, Taylor and Lauren Tilton. "Distant Viewing: Analyzing Large Visual Corpora." *Digital Scholarship in the Humanities*, 2019.
