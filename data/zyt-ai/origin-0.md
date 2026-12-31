# ZYT-AI/ORIGIN-0

## Resumen

ORIGIN-0 es un modelo de política robótica (visión-lenguaje-acción) publicado por ZYT-AI el 28 de diciembre de 2026 en Hugging Face. No es un modelo de lenguaje generalista: su repositorio distribuye tres checkpoints orientados a control de brazos robóticos de doble brazo, con los activos de inferencia asociados (URDF de cinemática, configuraciones de embodiment, estadísticas de normalización de efector final y articulaciones, y embeddings de texto precalculados).

El repositorio ocupa 10,9 GB e incluye el checkpoint base co-entrenado (`Cotrain_pretrain.pt`) y dos checkpoints post-entrenados para los entornos de simulación RoboTwin (robot dual-arm ARX5) y RoboDojo (robot X5A). El modelo consume instrucciones en lenguaje natural (embeddings T5 de longitud 128 precomputados) y produce acciones representadas como cuantiles de efector final de 10 dimensiones o como valores de 6 articulaciones por brazo.

Su relevancia ahora es de nicho: se publica con una licencia propia (`zyt-license`, etiquetada como `other`), cero descargas y 6 likes en el momento de la consulta, y referencia a un preprint arXiv (2612.40796) del que no se proporciona contenido. La información técnica detallada sobre arquitectura, número de parámetros y datos de entrenamiento no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política robótica con entrada de texto T5 e imágenes; backbone no detallado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (embeddings de instrucción T5 con longitud de secuencia 128) |
| Tipos de cuantizacion | no disponible (solo pesos en PyTorch `.pt`; no se distribuyen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | zyt-license (`license: other`, fichero `LICENSE` en el repositorio) |
| Formato de pesos | PyTorch `.pt` (`Cotrain_pretrain.pt`, `Robotwin_posttrain.pt`, `Robodojo_posttrain.pt`) |

Datos adicionales del repositorio: tamaño 10,9 GB; tres checkpoints; activos auxiliares en YAML, JSON, URDF, STL, GLB y `.pt` de embeddings; creado el 2026-12-28 y actualizado el 2026-12-31.

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red: no indica si el backbone es un transformer de visión-lenguaje, un diffusion policy, un flow matching o un modelo multimodal conectado a un cabezal de acciones. Lo que sí documenta es la interfaz de extremo a extremo. Las instrucciones en lenguaje natural se codifican con T5 (los embeddings precomputados se nombran `*.t5_len128.wan22ti2v5b.pt`, lo que indica secuencia de longitud 128 y se asocia a un espacio de embeddings de un modelo de la familia Wan 2.2 TI2V-5B). La salida de acciones se expresa mediante cuantiles: estadísticas por dimensión del percentil 1 y el percentil 99 para la representación de efector final de 10 dimensiones (`eef/left`, `eef/right`) y para los valores de 6 articulaciones de cada brazo ARX5 (`joint/arx5/left`, `joint/arx5/right`). Esa normalización por cuantiles es coherente con un cabezal de predicción de acciones por cuantiles o regresión distribucional, aunque la model card no lo confirma.

El entrenamiento se organiza en dos fases documentadas implícitamente por la estructura de ficheros: un checkpoint co-entrenado (`shared/pretrained/Cotrain_pretrain.pt`) pensado para inferencia o para inicializar entrenamientos posteriores, y dos post-entrenamientos sobre entornos concretos: RoboTwin con el robot dual-arm ARX5 y RoboDojo con el robot X5A. Para RoboDojo se distribuyen 280 embeddings de texto T5 precalculados correspondientes a las instrucciones del conjunto. No se especifican volúmenes de datos, número de trayectorias, composición del dataset, ni si hubo RLHF, DPO o aprendizaje por imitación exclusivamente. La model card referencia el preprint arXiv 2612.40796, pero su contenido no está recogido en la información disponible.

## Capacidades

- Generación de acciones de control robótico de doble brazo: representaciones de efector final de 10 dimensiones por mano y de 6 articulaciones por brazo.
- Interpretación de instrucciones en lenguaje natural mediante embeddings T5 (secuencia de 128 tokens).
- Condicionamiento en imágenes y configuración de cámara: los `config.yml` de cada embodiment definen intrínsecos, extrínsecos, tamaño de imagen y offset del TCP.
- Adaptación a embodiment concreto: integración con URDF de ARX5 (dual-arm) y X5A (incluye mallas STL y GLB para la cámara).
- Normalización configurable de acciones: cuantiles 1-99 por dimensión para efector final y articulaciones, con ficheros JSON por lado y por robot.
- Post-entrenamiento específico por entorno de simulación: checkpoints separados para RoboTwin y RoboDojo.
- Punto de partida reutilizable: `Cotrain_pretrain.pt` para inicializar entrenamientos adicionales.
- No disponible: soporte de tool calling, function calling, agentes basados en texto, razonamiento multi-paso textual, capacidades multilingües declaradas o modo de pensamiento. No hay evidencia de que el modelo genere texto.

## Casos de uso

- Aprendizaje por imitación en simulación con RoboTwin: usar `Robotwin_posttrain.pt` junto con `embodiment/config.yml` y el URDF de ARX5 para ejecutar políticas de manipulación bimanual en el simulador, aprovechando que el checkpoint ya está ajustado al embodiment concreto.
- Aprendizaje por imitación en RoboDojo: emplear `Robodojo_posttrain.pt` con las transformaciones de cámara y el URDF de X5A; los 280 embeddings T5 precomputados eliminan la necesidad de ejecutar el codificador de texto en tiempo de inferencia, reduciendo la latencia del bucle de control.
- Inicialización de entrenamientos propios: partir de `Cotrain_pretrain.pt` y las estadísticas de efector final de `shared/pretrained/stats/` para reentrenar o hacer fine-tuning sobre un robot nuevo, evitando entrenar desde cero.
- Transferencia a hardware real: convertir acciones de efector final normalizadas a trayectorias de articulaciones mediante el URDF incluido y las estadísticas de articulación, para controlar un brazo con cinemática conocida.
- Evaluación comparativa de políticas robóticas: los tres checkpoints permiten comparar una política co-entrenada frente a dos políticas post-entrenadas por entorno sobre las mismas métricas de manipulación.
- Investigación en condicionamiento lingüístico de la acción: con embeddings T5 de 128 tokens y 280 instrucciones anotadas en RoboDojo, el modelo es utilizable como banco de pruebas para medir sensibilidad de la política a variaciones de instrucción.
- Integración en pipelines de robótica de simulación con paridad cinemática: al incluir URDF, mallas y estadísticas, el repositorio contiene todo lo necesario para reproducir el embodiment en Isaac Sim (el fichero de ARX5 se denomina `arx5_description_isaac.urdf`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito en RoboTwin ni en RoboDojo, ni comparación con políticas de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio completo ocupa 10,9 GB, pero incluye tres checkpoints más mallas, URDF y estadísticas; un solo checkpoint en precisión FP32 o BF16 puede situarse en un orden de magnitud de unos pocos gigabytes, sin confirmación oficial.
- GPU recomendadas: no disponibles. No hay indicaciones del autor sobre A100, H100 u otras.
- Cabeza en GPU de consumo: no confirmado. Dado el tamaño del repositorio y la ausencia de cuantizaciones publicadas, la inferencia en GPU de consumo de 8-24 GB no puede darse por garantizada.
- Opciones de despliegue: solo está documentada la carga directa de `.pt` en PyTorch con los activos de `embodiment/` y `stats/`. No hay integración declarada con vLLM, llama.cpp, Ollama ni TGI, que además son runners de modelos de lenguaje y no aplican a una política robótica.
- Latencia y throughput: no disponibles. Los embeddings T5 precalculados para RoboDojo indican que el autor prevé ejecutar la inferencia sin el codificador de texto, pero no se publican cifras de frecuencia de control.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a políticas robóticas comparables (por ejemplo, modelos visión-lenguaje-acción de acceso abierto) ni datos que permitan establecer comparaciones cuantitativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ORIGIN-0 | no disponible | no disponible | no disponible | zyt-license (other) | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de datos de arquitectura y entrenamiento en la model card: no se puede evaluar el coste computacional, el número de parámetros ni la procedencia de los datos.
- Licencia `zyt-license` propietaria y etiquetada como `other`: las condiciones de uso comercial, redistribución y derivados no son verificables desde la información disponible; es imprescindible leer el fichero `LICENSE` antes de cualquier uso en producción.
- Política especializada por embodiment: los checkpoints de RoboTwin y RoboDojo están ligados a robots concretos (ARX5 dual-arm y X5A). Usarlos fuera de esa configuración exige recalibración de estadísticas y revisión del URDF.
- Dependencia de las estadísticas de normalización: las acciones se desnormalizan con percentiles 1-99 por dimensión; un emparejamiento incorrecto entre checkpoint y ficheros JSON degrada directamente la calidad de las acciones.
- Riesgo de alucinación en el sentido literal del término no aplica (no es un modelo generador de texto), pero sí existe el riesgo equivalente de acciones fuera de distribución cuando la instrucción o la escena se alejan de la distribución de entrenamiento.
- Cobertura lingüística no declarada: hay embeddings T5 de instrucciones, pero el campo de idiomas del repositorio figura vacío; no se puede asumir buen comportamiento con instrucciones en castellano.
- Repositorio recién creado (28 de diciembre de 2026) con 0 descargas y 6 likes: no hay evidencia comunitaria de reprodicibilidad ni informes independientes de fallos.
- El preprint referenciado (arXiv 2612.40796) no está incluido en la información disponible; no se ha podido contrastar ningún detalle técnico.
- Requisito de mantener la estructura de directorios: la model card advierte de que descargar un subconjunto sin respetar el árbol de carpetas rompe las rutas internas de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/ZYT-AI/ORIGIN-0
- Licencia: fichero `LICENSE` dentro del repositorio (no se proporciona URL directa en la información disponible)
- Preprint referenciado: arXiv 2612.40796 (sin enlace ni contenido proporcionados)
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
