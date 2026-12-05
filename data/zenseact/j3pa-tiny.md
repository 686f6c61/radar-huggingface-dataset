# Zenseact/j3pa-tiny

## Resumen

J3PA-Tiny es un codificador auto-supervisado de nubes de puntos LiDAR desarrollado por Zenseact, el fabricante sueco de software para conduccion autonoma. Forma parte de la familia J3PA (J3PA-Tiny, J3PA-Small, J3PA-Large y J3PA-1B) y se ha obtenido por destilacion del modelo J3PA-1B de 1.010 millones de parametros. Su funcion es generar caracteristicas densas de proposito general para cada punto de un escaneo LiDAR, que despues se aprovechan en tareas posteriores como segmentacion semantica, segmentacion panoptica o deteccion de objetos 3D, ya sea con el codificador congelado o mediante ajuste fino.

El modelo resuelve el problema de disponer de representaciones 3D transferibles sin necesidad de etiquetas: se entrena de forma auto-supervisada sobre nubes de puntos y expone una interfaz sencilla en `transformers` que devuelve un vector de 896 dimensiones por punto de entrada. Con solo 9,78 millones de parametros, J3PA-Tiny esta pensado para despliegues con requisitos estrictos de latencia y memoria, manteniendo la calidad de caracteristicas de un modelo mucho mayor gracias a la destilacion.

Una innovacion destacable es que el tamano de voxel se pasa como argumento de entrada, de modo que un unico conjunto de pesos sirve para voxeles de entre 4 y 20 cm. Los voxeles mas grandes aumentan el rendimiento a cambio de una perdida menor en las tareas posteriores. La licencia Apache 2.0 y la publicacion del paper y el codigo lo hacen especialmente atractivo para investigacion y para integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos LiDAR con atencion sobre grupos formados por curvas de llenado de espacio (space-filling curves); procesamiento en cinco etapas jerarquicas |
| Parametros totales | 9.784.427 (9,78 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del numero de puntos de la nube; no hay ventana de tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision 3D, no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

J3PA es un codificador jerarquico que voxeliza la nube de puntos en cinco etapas, donde los voxeles de la etapa s tienen un tamano de 2^s veces el voxel base. La atencion se organiza sobre grupos definidos por curvas de llenado de espacio, lo que permite agregar puntos vecinos de forma eficiente y paralelizable sin la complejidad cuadratica de una atencion global. En modo entrenamiento el modelo aleatoriza el orden de esas curvas, replicando el procedimiento de preentrenamiento y actuando como regularizacion.

El entrenamiento es auto-supervisado (el paper lo describe como un enfoque predictivo para el aprendizaje de representaciones 3D), por lo que no requiere anotaciones humanas. J3PA-Tiny se obtiene por destilacion de J3PA-1B, lo que le permite heredar buena parte de la calidad de representaciones del modelo grande con dos ordenes de magnitud menos de parametros. Al aceptar el tamano de voxel como entrada, un mismo modelo cubre el rango de 4 a 20 cm, entrenado explicitamente en ese intervalo. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens o puntos vistos durante el preentrenamiento, la composicion del dataset ni el uso de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Extraccion de caracteristicas densas por punto: devuelve un vector de 896 canales por cada punto de entrada, en el mismo orden que la nube original.
- Caracteristicas por voxel y por etapa: `voxel_features()` y `features[s]` con canales de 256, 256, 192, 128 y 64 por etapa (de la mas profunda a la mas fina), utiles para tareas densas.
- Seleccion configurable de etapas mediante indices (por ejemplo, `point_features(0)` para la etapa mas fina de 64 canales o `point_features([0, -1])`).
- Soporte de lotes: acepta una lista de nubes y devuelve las caracteristicas separables por nube con `split`.
- Tamano de voxel configurable por nube (escalar o tensor con un valor por nube) en el rango de 4 a 20 cm.
- Entrada multimodal por punto: edad temporal (para apilar barridos), coordenadas x, y, z e intensidad.
- Ajuste fino como cualquier modulo PyTorch, con aleatorizacion de curvas en modo entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un codificador puro de representacion 3D.

## Casos de uso

- Segmentacion semantica de nubes LiDAR: usar las caracteristicas por punto como entrada a una cabeza ligera (por ejemplo, un MLP o una capa lineal) para clasificar cada punto en clases como coche, peaton, vegetacion o calzada; el modelo congelado ya ofrece representaciones utiles segun la evaluacion de linear probing del paper.
- Deteccion de objetos 3D: alimentar las caracteristicas por voxel a un detector basado en anclas o en centros para localizar coches, peatones y ciclistas en escenas de conduccion, aprovechando la jerarquia de cinco etapas para objetos de distintos tamanos.
- Segmentacion panoptica: combinar las caracteristicas densas por punto con un modulo de agrupacion para separar instancias y clases semanticas en una sola pasada, tarea para la que el modelo fue disenado explicitamente.
- Preprocesado en pipelines de conduccion autonoma con restricciones de latencia: elegir voxeles grandes (por ejemplo, 10 o 20 cm) para aumentar el throughput manteniendo una perdida menor de calidad, adecuado para vehiculos con GPUs embebidas.
- Etiquetado asistido y autoetiquetado: generar caracteristicas con el modelo congelado sobre grandes volúmenes de datos sin anotar y entrenar clasificadores ligeros encima, reduciendo el coste de anotacion manual en flotas de sensores.
- Investigacion en representacion 3D: usar J3PA-Tiny como baseline ligero para comparar estrategias de ajuste fino, destilacion o seleccion de etapas, gracias a su tamano reducido y a la disponibilidad del codigo y del paper.
- Fusión multi-barrido: apilar varios barridos LiDAR usando la columna de edad temporal para mejorar la densidad de puntos en zonas ocluidas antes de la extraccion de caracteristicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de linear probing sobre las caracteristicas concatenadas de las cinco etapas (896 canales) y remite al paper (arXiv:2611.35165) para los resultados completos, pero no se incluyen cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 9,78 M de parametros en float32 los pesos ocupan aproximadamente 39 MB, por lo que la memoria dominante sera la de las activaciones y los kernels personalizados, que crecen con el numero de puntos y el tamano de voxel.
- GPU recomendadas: cualquier GPU CUDA moderna; el modelo se ejecuta en CUDA segun la model card (`.cuda()`), y por su tamano cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, con holgura en terminos de pesos; el limite practico sera el tamano de la nube de puntos y el lote.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, ya que el repositorio incluye kernels GPU personalizados; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la model card indica cualitativamente que voxeles mayores aumentan el throughput con una perdida menor de rendimiento, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J3PA-Tiny | 9,8 M | Nubes LiDAR, voxel 4-20 cm | No disponible (paper) | Apache 2.0 | Hugging Face |
| J3PA-Small | 42,4 M | Nubes LiDAR, voxel 4-20 cm | No disponible (paper) | Apache 2.0 | Hugging Face |
| J3PA-Large | 134,6 M | Nubes LiDAR, voxel 4-20 cm | No disponible (paper) | Apache 2.0 | Hugging Face |
| J3PA-1B | 1,01 B | Nubes LiDAR, voxel 4-20 cm | No disponible (paper) | Apache 2.0 | Hugging Face |

La comparativa mas directa es dentro de la propia familia J3PA, ya que la informacion proporcionada no incluye otros codificadores LiDAR auto-supervisados con los que contrastar parametros, contexto y rendimiento. Los cuatro modelos comparten licencia y disponibilidad, y se diferencian por tamano y coste computacional; J3PA-Tiny es el mas ligero y el destilado del 1B.

## Limitaciones y advertencias

- Es un codificador de caracteristicas, no un modelo generativo ni conversacional: no produce texto, codigo ni respuestas, por lo que no debe evaluarse con benchmarks de lenguaje.
- Requiere `trust_remote_code=True` y ejecucion en CUDA: los kernels personalizados del repositorio deben auditarse antes de usarlos en entornos de produccion o con datos sensibles.
- La entrada debe respetar el formato exacto (tensor float32 de forma (N, 5) con columnas edad, x, y, z e intensidad en el rango 0-255); un preprocesado incorrecto degradara las caracteristicas sin aviso.
- El rendimiento depende del tamano de voxel elegido: fuera del rango de 4 a 20 cm el modelo no fue entrenado y su comportamiento no esta garantizado.
- No se detallan en la informacion disponible los sesgos del dataset de preentrenamiento ni su cobertura geografica o de sensores, lo que puede afectar a la generalizacion a flotas o paises distintos de los usados por Zenseact.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si existe riesgo de predicciones erroneas en tareas posteriores cuando las caracteristicas se usan fuera de distribucion (clima adverso, sensores distintos, escenas no viales).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las dependencias de los kernels personalizados.
- No se han publicado en la informacion disponible cifras de benchmarks, latencia ni consumo de memoria, lo que dificulta una evaluacion cuantitativa previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenseact/j3pa-tiny
- Paper (arXiv:2611.35165): https://arxiv.org/abs/2611.35165
- Codigo: https://github.com/PaulineNasslander/J3PA
- J3PA-Small: https://huggingface.co/Zenseact/j3pa-small
- J3PA-Large: https://huggingface.co/Zenseact/j3pa-large
- J3PA-1B: https://huggingface.co/Zenseact/j3pa-1b
