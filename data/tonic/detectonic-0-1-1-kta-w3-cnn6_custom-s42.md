# Tonic/detectonic-0.1.1-KTA-w3-cnn6_custom-s42

## Resumen

detectonic-0.1.1-KTA-w3-cnn6_custom-s42 es un clasificador de audio desarrollado por Tonic, publicado en Hugging Face bajo el paraguas de la familia detectonic. Su proposito es la deteccion de drones mediante senales acusticas en escenarios de defensa anti-dron (C-UAS, counter unmanned aircraft systems). El modelo combina una etapa de "wake" (deteccion de actividad acustica relevante) con una etapa de clasificacion de sonido, segun se deduce de las metricas declaradas en su model-index (wake_duty_cycle y heldout_wake_F1).

El modelo se distribuye en formato ONNX para ejecucion con onnxruntime, lo que indica que esta pensado para despliegue en dispositivos de borde (edge-ai) con recursos limitados, no para inferencia en servidores de gran escala. La nomenclatura del identificador sugiere una arquitectura convolucional (cnn6) con un tamano de ventana de audio de 5 segundos (windows_5s en el dataset de validacion) y un numero de capas o bloques igual a 6.

Se trata de un modelo derivado (fine-tune o variante) de Tonic/detectonic-0.1.0-KTA, con licencia Apache 2.0 pero acceso restringido en Hugging Face (requiere aceptar condiciones). El repositorio aparece vacio (0.0 GB) en el momento de la consulta y no cuenta con descargas ni likes, lo que sugiere una publicacion muy reciente o un artefacto en fase inicial. No se dispone de informacion sobre parametros, contexto ni idiomas, ya que no son magnitudes aplicables a un clasificador acustico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (segun nomenclatura cnn6); clasificador de audio con etapa de wake |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 5 s segun dataset de validacion) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere el identificador del modelo: una red convolucional (cnn6) orientada a clasificacion de audio, con una etapa de deteccion de "wake" acustico que activa la clasificacion solo cuando hay actividad relevante. El modelo se entrena sobre el dataset Tonic/unified-drone-acoustic-cuas, segun declara la model card a traves del campo dataset. No se especifican el numero de tokens (no aplica), la composicion exacta del dataset, ni si se emplearon tecnicas de aumento de datos, destilacion o ajuste fino supervisado mas alla de la relacion con el modelo base Tonic/detectonic-0.1.0-KTA.

El sufijo "custom-s42" sugiere una configuracion personalizada con semilla 42, y "w3" podria referirse a una variante de ventana o de pesos. No se dispone de informacion sobre innovaciones tecnicas como atencion lineal, decodificacion especulativa u otras, ya que no aplican a este tipo de modelo. La ausencia de documentacion detallada en la model card impide confirmar la funcion de perdida, el esquema de entrenamiento o el preprocesado de audio (tipo de espectrograma, sample rate, etc.).

## Capacidades

- Clasificacion de audio binaria o multiclase orientada a la deteccion de drones en entornos acusticos.
- Etapa de "wake" o activacion: el modelo distingue entre presencia de actividad acustica relevante y ausencia, segun la metrica wake_duty_cycle.
- Inferencia en dispositivos de borde mediante ONNX Runtime, sin dependencia de frameworks de deep learning pesados.
- Orientado a sistemas C-UAS (counter unmanned aircraft systems) para alerta temprana.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio generativo ni texto; su unica modalidad de entrada es audio.
- Capacidades multilingues no aplicables.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Deteccion temprana de drones en perimetros criticos: el modelo puede desplegarse en sensores acusticos distribuidos para emitir alertas cuando detecta el patron sonoro de un dron, aprovechando su formato ONNX para ejecucion en hardware de bajo consumo.
- Vigilancia de infraestructuras criticas (aeropuertos, plantas energeticas, recintos penitenciarios): integrado en una red de microfonos, el modelo filtra actividad acustica irrelevante mediante la etapa de wake y reduce falsos positivos.
- Sistemas de seguridad en eventos multitudinarios: despliegue en dispositivos portatiles o Raspberry Pi para monitorizar el espacio aereo y alertar a los equipos de seguridad.
- Complemento a sensores radar o RF en plataformas C-UAS: fusion de la senal acustica con otras modalidades para aumentar la robustez de la deteccion.
- Investigacion en acustica aplicada: el modelo sirve como baseline reproducible (semilla 42, configuracion custom) para experimentos de clasificacion de audio en entornos con ruido.
- Monitorizacion medioambiental y de fauna: aunque su entrenamiento es especifico para drones, la arquitectura de clasificacion acustica podria reutilizarse o ajustarse para detectar otras fuentes sonoras.
- Prototipado rapido en edge: al estar en ONNX, se puede integrar en pipelines de inferencia en C++, Python o Rust sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Tarea / dataset | Valor |
|---|---|---|
| unified_val_F1 | Drone wake detection + sound classification / windows_5s validation | 0.9973 |
| wake_duty_cycle | Drone wake detection + sound classification / windows_5s validation | 0.7772 |
| heldout_wake_F1 | Drone wake detection + sound classification / windows_5s validation | 0 |

El valor de heldout_wake_F1 igual a 0 es especialmente relevante: indica que el modelo no generaliza la deteccion de wake a datos no vistos, a pesar del alto F1 en validacion. Esto sugiere un posible sobreajuste al conjunto de validacion o una discrepancia entre la distribucion de validacion y la de held-out. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (modelo ONNX de clasificacion de audio; el consumo depende del tamano real del grafo, no declarado).
- GPU recomendadas: no disponible; por su orientacion edge-ai, probablemente ejecutable en CPU y en GPUs de gama baja, pero no se confirma.
- Cabe en GPU consumer: no confirmado; el diseno ONNX sugiere que si, pero el repositorio aparece vacio (0.0 GB) y no se puede verificar el tamano de los pesos.
- Opciones de despliegue: ONNX Runtime (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La busqueda web no devolvio resultados relacionados con detectonic ni con clasificadores acusticos de drones; los resultados obtenidos corresponden a entidades no relacionadas (Tonic App, agua tonica, gin tonic, boutique de moda). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- El valor heldout_wake_F1 = 0 indica una falta total de generalizacion en la deteccion de wake sobre datos no vistos; el alto F1 en validacion (0.9973) debe interpretarse con cautela y no como evidencia de rendimiento en produccion.
- El modelo tiene acceso restringido (gated) en Hugging Face: es necesario aceptar condiciones antes de descargarlo, lo que puede limitar su uso automatizado o en pipelines de CI.
- El repositorio figura con 0.0 GB, sin descargas ni likes; no se puede verificar la integridad ni la disponibilidad real de los pesos.
- No se documentan sesgos, composicion del dataset ni procedencia de las grabaciones, lo que impide evaluar sesgos acusticos (entornos urbanos vs. rurales, tipos de dron, ruido de fondo).
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la ausencia de documentacion tecnica pueden complicar la validacion en entornos regulados.
- No se especifican limitaciones de idioma (no aplica) ni de contexto (ventana de audio fija de 5 s segun el dataset de validacion).
- La model card no detalla el preprocesado de audio, lo que dificulta la reproducibilidad.
- No se han publicado resultados de benchmarks verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-cnn6_custom-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web realizada.
