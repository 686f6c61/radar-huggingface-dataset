# torch-pointcloud/predator.3dmatch.prs-eth

## Resumen

Predator es un modelo de registro de nubes de puntos 3D diseñado específicamente para el problema del bajo solapamiento (low overlap). Lo desarrollan Shengyu Huang, Zan Gojcic, Mikhail Usvyatsov, Andreas Wieser y Konrad Schindler, y se publicó originalmente en CVPR 2021. Esta ficha concreta corresponde a la conversión del checkpoint original `prs-eth/OverlapPredator` al formato de la librería `torch-pointcloud`, publicada por el usuario `torch-pointcloud` en Hugging Face bajo licencia MIT.

El modelo resuelve la estimación de la transformación rígida (rotación y traslación) entre dos fragmentos de nube de puntos parcialmente solapados. A diferencia de aproximaciones anteriores basadas en descriptores locales o en atención global, Predator introduce un mecanismo de atención sobre el solapamiento (overlap attention) que permite al modelo concentrarse en las regiones donde ambas nubes comparten geometría, lo que mejora notablemente el rendimiento cuando el solapamiento es inferior al 30 %.

Con 7,4 millones de parámetros, es un modelo compacto orientado a inferencia sobre pares de nubes de puntos de 8.192 puntos. Esta versión está entrenada sobre el dataset 3DMatch y reporta un recall (RR) del 88,81 % en 3DMatch y del 61,01 % en 3DLoMatch, la variante de bajo solapamiento. Es relevante para pipelines de reconstrucción 3D, SLAM y registro de escaneos, donde el modelo puede integrarse como módulo de estimación de pose entre fragmentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predator (atención sobre solapamiento + descriptores de puntos, red neuronal sobre nubes de puntos) |
| Parametros totales | 7.425.394 (7,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre pares de nubes de 8.192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo geométrico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 1 |
| Dimensión de features | 1024 |
| Dataset de entrenamiento | 3DMatch |
| Librería | torch-pointcloud |

## Arquitectura y entrenamiento

Predator es una red neuronal que procesa pares de nubes de puntos (nube fuente y nube de referencia) para estimar la transformación rígida que las alinea. Su innovación principal es el módulo de atención sobre el solapamiento, que codifica de forma explícita qué puntos de cada nube pertenecen a la región compartida y propaga esa información a través de las capas de atención. Esto permite que el modelo genere descriptores más discriminativos en zonas de bajo solapamiento, donde los métodos basados en correspondencias locales fallan. La arquitectura incluye además una cabeza de estimación de solapamiento y un decodificador que produce la matriz de transformación de 4x4 junto con las correspondencias entre puntos.

El entrenamiento se realizó sobre el dataset 3DMatch, un conjunto de reconstrucciones RGB-D de interiores ampliamente utilizado para registro de nubes de puntos. La model card no detalla el número de tokens ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint se ha convertido desde el repositorio original `prs-eth/OverlapPredator` (MIT) al formato de `torch-pointcloud`, una librería de PyTorch para aprendizaje profundo sobre nubes de puntos.

## Capacidades

- Registro de nubes de puntos 3D: estima la transformación rígida (rotación y traslación) entre dos fragmentos parcialmente solapados.
- Manejo de bajo solapamiento: diseñado específicamente para escenarios con solapamiento inferior al 30 % (evaluado en 3DLoMatch).
- Generación de correspondencias: el decodificador devuelve tanto la matriz de transformación como las correspondencias entre puntos.
- Estimación de solapamiento: la cabeza de atención permite identificar las regiones compartidas entre ambas nubes.
- Procesamiento de pares de nubes: entrada de nube fuente y nube de referencia con sus posiciones y batches.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Reconstrucción 3D de interiores: el modelo alinea fragmentos de escaneos RGB-D capturados desde distintos puntos de vista, permitiendo fusionar nubes parciales en una reconstrucción completa. Su buen rendimiento en 3DLoMatch (RR 61,01 %) lo hace adecuado cuando los fragmentos apenas comparten geometría.
- SLAM y odometría visual: integrado como módulo de estimación de pose entre fotogramas consecutivos o entre submapas, el modelo calcula la transformación relativa con una latencia baja gracias a sus 7,4 M de parámetros.
- Registro de escaneos en patrimonio y arquitectura: para digitalización de edificios o piezas donde los escaneos individuales tienen solapamiento limitado por oclusiones, el modelo recupera la pose correcta en un 61 % de los casos de bajo solapamiento.
- Robótica de manipulación: estimación de la pose de un objeto escaneado parcialmente respecto a un modelo de referencia, usando el registro para localizar la pieza antes de agarrarla.
- Pipeline de fotogrametría y gemelos digitales: alineación automática de nubes de puntos procedentes de distintas sesiones de captura para mantener coherencia métrica en un gemelo digital.
- Preprocesado para segmentación 3D: el registro previo de múltiples vistas permite agregar puntos y mejorar la densidad antes de alimentar modelos de segmentación o detección.
- Evaluación comparativa de métodos de registro: al estar disponible en formato safetensors y librería `torch-pointcloud`, sirve como referencia reproducible para comparar con otros métodos de registro sobre 3DMatch.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el dataset 3DMatch:

| Metrica | 3DMatch | 3DLoMatch |
|---|---|---|
| RR (recall) | 88,81 | 61,01 |
| FMR (recall) | 96,45 | 78,77 |
| IR (inlier ratio) | 58,08 | 26,71 |

No se han publicado en la información disponible resultados comparativos adicionales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7,4 M de parámetros y pares de 8.192 puntos, la huella es reducida, pero no se especifica una cifra concreta.
- GPU recomendadas: no disponible. El modelo se ejecuta sobre PyTorch con la dependencia `pyg-lib`, que requiere una compilación compatible con la versión de torch y CUDA instaladas.
- ¿Cabe en GPU de consumo? No se confirma en la información disponible; por el tamaño del modelo (7,4 M de parámetros) es plausible, pero no se aporta dato verificado.
- Opciones de despliegue: la vía documentada es la librería `torch-pointcloud` (`pip install torch-pointcloud`) junto con `pyg-lib`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de registro de nubes de puntos (parámetros, contexto, rendimiento, licencia o disponibilidad) para establecer una comparativa rigurosa. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Modelo geométrico, no lingüístico: no genera texto ni mantiene conversaciones; cualquier expectativa de uso como LLM es incorrecta.
- Sesgos de dominio: entrenado exclusivamente sobre 3DMatch (escenas de interior RGB-D); su generalización a exteriores, objetos a escala métrica muy distinta o nubes con ruido no está garantizada.
- Riesgo de fallo en bajo solapamiento: aunque mejora los métodos previos, en 3DLoMatch el recall es del 61,01 %, por lo que un 39 % de pares no se registran correctamente.
- Dependencia de `pyg-lib`: requiere compilación específica para la versión de torch y CUDA, lo que complica el despliegue reproducible en entornos distintos.
- Sin datos de cuantización ni de optimización para producción: no se documentan formatos cuantizados ni latencias medidas.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de las dependencias (`torch-pointcloud`, `pyg-lib`) y del dataset 3DMatch para uso en producción.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`; deben tomarse como declaraciones del autor.
- Sin información sobre sesgos demográficos ni de otro tipo (no aplicable al dominio geométrico, pero no documentado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/predator.3dmatch.prs-eth
- Paper PREDATOR: https://arxiv.org/abs/2011.13005
- Repositorio original OverlapPredator: https://github.com/prs-eth/OverlapPredator
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de PyTorch PointCloud: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
