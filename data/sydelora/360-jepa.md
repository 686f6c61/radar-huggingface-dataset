# Sydelora/360-JEPA

## Resumen

360-JEPA es un conjunto de tres encoders de vision basados en la arquitectura ViT-L/16, publicados por Sydelora en colaboracion con el proyecto DeepCybo-PhysAI. El modelo se obtiene tras una pasada de adaptacion sobre aproximadamente 85.000 imagenes panoramicas de 360 grados mediante prediccion de rotacion cruzada sin etiquetas, una variante del paradigma JEPA (Joint Embedding Predictive Architecture) aplicado al dominio equirectangular.

El repositorio proporciona unicamente pesos del encoder estudiante, no un pipeline de inferencia completo ni una model card estandar de Hugging Face. Los tres checkpoints comparten la arquitectura de inferencia de DINOv3-L y difieren en su inicializacion: dos parten de DINOv3-L (variantes P y C) y una tercera (C, MTPano) parte de MTPano-140k con una tasa de aprendizaje de 2e-6 durante la adaptacion.

Su relevancia radica en la escasez de encoders de vision preentrenados especificamente para panoramas de 360 grados y en la reutilizacion de tecnologia DINOv3, lo que permite obtener representaciones densas utiles para tareas de vision omnidireccional sin necesidad de etiquetas humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (encoder estudiante tipo DINOv3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | DINOv3 License para los checkpoints; Apache 2.0 para los pesos MTPano-140k heredados |
| Formato de pesos | .pth (PyTorch), 3.6 GB totales en el repositorio |

## Arquitectura y entrenamiento

Cada fichero contiene un encoder estudiante ViT-L/16 tras una pasada de entrenamiento sobre unas 85.000 panoramas. El aprendizado se basa en prediccion de rotacion cruzada sin etiquetas, un mecanismo de auto-supervision que actualiza los pesos del encoder explotando las rotaciones de las imagenes equirectangulares. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de alineacion o fine-tuning.

Los tres checkpoints comparten la arquitectura de inferencia DINOv3-L. Las variantes 360-JEPA-P y 360-JEPA-C se inicializan desde DINOv3-L (con configuraciones `configs/dino_p.yaml` y `configs/dino_c.yaml` respectivamente). La tercera variante, 360-JEPA-C con MTPano, se inicializa desde MTPano-140k y aplica una tasa de aprendizaje de 2e-6 al encoder durante la adaptacion, manteniendo la misma arquitectura de inferencia. La inferencia con la bandera `--checkpoint` del codigo oficial no requiere descargar un backbone separado.

## Capacidades

- Extraccion de representaciones visuales densas para imagenes panoramicas de 360 grados en proyeccion equirectangular.
- Aprendizaje auto-supervisado mediante prediccion de rotacion cruzada (no requiere etiquetas).
- Compatibilidad directa con la arquitectura y los scripts de inferencia de DINOv3-L.
- Tres variantes de inicializacion (DINOv3-L P, DINOv3-L C y MTPano-140k) para comparar comportamientos.
- Capacidades derivadas heredadas de DINOv3 (como segmentacion densa o retrieval visual) no se documentan explicitamente en la informacion disponible.
- No se documenta soporte de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en vision omnidireccional: usar los encoders como backbone para tareas de segmentacion, deteccion o clasificacion en panoramas 360, aprovechando representaciones ajustadas al dominio equirectangular.
- Sistemas de realidad virtual y aumentada: extraer caracteristicas de fotografias panoramicas para emparejamiento de vistas, localizacion o reconstruccion de escenas.
- Localizacion visual indoor con camaras 360: emplear los embeddings como firma visual para reconocimiento de lugares en robots o dispositivos moviles.
- Preentrenamiento para tareas aguas abajo: inicializar modelos de segmentacion semantica o estimacion de profundidad sobre panoramas, reduciendo el coste de fine-tuning con etiquetas.
- Benchmarking de auto-supervision: comparar las tres variantes (DINOv3-L P/C y MTPano-140k) para evaluar el impacto de la inicializacion en la calidad de las representaciones.
- Analisis de contenido 360 a gran escala: generar embeddings de corpus de panoramas para clustering, deduplicacion o busqueda por similitud visual.
- Pipelines de investigacion reproducible: ejecutar la inferencia oficial con `--checkpoint` sin descargas adicionales del backbone, simplificando el despliegue en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3.6 GB y contiene tres checkpoints ViT-L/16 en formato PyTorch `.pth`. Para cargar una sola variante en inferencia se necesitan aproximadamente los pesos de un ViT-L/16 (del orden de 1,2 GB en precision completa), aunque el dato exacto de parametros totales no figura en la informacion disponible.
- GPU recomendadas: no especificadas por el autor. Por tamano de backbone ViT-L/16, cabe holgadamente en GPUs de consumo como RTX 3090, RTX 4090 o RTX A6000 en precision FP16/BF16, y en GPUs profesionales A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: si, presumiblemente en tarjetas con 16 GB o mas de VRAM, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: el autor referencia unicamente el codigo oficial en GitHub (DeepCybo-PhysAI/360-JEPA) con inferencia mediante `--checkpoint` y ficheros YAML (`configs/dino_p.yaml`, `configs/dino_c.yaml`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un encoder de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 360-JEPA (Sydelora) | ViT-L/16 adaptado | no disponible | Vision panoramica 360, entrenado sobre 85k panoramas | DINOv3 License (mas Apache 2.0 en pesos MTPano) | Hugging Face y GitHub |
| DINOv3-L | ViT-L/16 | no disponible en la informacion | Vision natural (imagenes rectilineas) | DINOv3 License | Repositorio Facebook Research |
| MTPano-140k | no disponible | no disponible | Vision panoramica | Apache 2.0 | Hugging Face (jdzhang0929/MTPano) |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de benchmarks que permitan ordenar variantes por rendimiento.

## Limitaciones y advertencias

- La model card no incluye resultados de benchmarks, por lo que el rendimiento real de las variantes frente a DINOv3-L original o MTPano-140k no puede verificarse con datos publicados.
- Los pesos estan sujetos a la DINOv3 License, que puede restringir el uso comercial; conviene revisar el fichero `LICENSE-DINOv3.md` antes de usar los checkpoints en produccion. Los pesos MTPano heredan Apache 2.0, pero la combinacion con la licencia DINOv3 debe verificarse.
- Solo se distribuyen pesos del encoder estudiante (ViT-L/16) tras una unica pasada sobre 85.000 panoramas; no se documenta el predictor, el teacher ni otros componentes del paradigma JEPA.
- No hay datos sobre sesgos, idiomas (es un modelo de vision), dominio de aplicacion ni composicion del dataset de entrenamiento.
- No hay pipeline de Hugging Face declarado ni configuracion de cuantizacion, lo que dificulta la integracion directa en herramientas estandar del ecosistema.
- El repositorio no proporciona instrucciones de despliegue en servidores ni metricas de latencia, memoria o throughput.
- Riesgo de alucinacion: no aplica como tal a un encoder de vision, pero si existe el riesgo habitual de representaciones poco robustas fuera de la distribucion de panoramas 360 usada en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Sydelora/360-JEPA
- Codigo e instrucciones de inferencia: https://github.com/DeepCybo-PhysAI/360-JEPA
- DINOv3 (repositorio de referencia): https://github.com/facebookresearch/dinov3
- MTPano-140k (pesos de inicializacion): https://huggingface.co/jdzhang0929/MTPano
