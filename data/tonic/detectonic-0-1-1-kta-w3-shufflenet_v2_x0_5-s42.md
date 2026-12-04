# Tonic/detectonic-0.1.1-KTA-w3-shufflenet_v2_x0_5-s42

## Resumen

Detectonic 0.1.1 KTA w3 es un clasificador de audio disenado especificamente para la deteccion de drones en entornos de contramedidas contra sistemas aereos no tripulados (C-UAS). Lo desarrolla Tonic y se distribuye como modelo ONNX optimizado para inferencia en el borde (edge AI), no como un modelo de lenguaje. La variante concreta que nos ocupa combina una arquitectura Shufflenet V2 x0.5 como backbone de clasificacion con un mecanismo de activacion acustica ("wake") que permite mantener el sistema en bajo consumo hasta que se detecta una senal de interes.

El modelo se presenta como una iteracion cuantizada del modelo base Tonic/detectonic-0.1.0-KTA, con la etiqueta "w3" que hace referencia a una ventana de analisis de 5 segundos y a un esquema de "gating" (activacion condicional). Su relevancia actual radica en la creciente demanda de soluciones de deteccion acustica de drones que funcionen en dispositivos de bajo consumo, sin depender de GPU de datacenter ni de conectividad a la nube.

No es un modelo generativo ni conversacional: no procesa texto ni mantiene dialogos. Su unica funcion es clasificar fragmentos de audio y decidir si contienen una firma acustica de dron. El acceso esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones de uso antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Shufflenet V2 x0.5 (backbone) con modulo de activacion acustica "wake" y esquema de gating w3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 5 s segun la metrica "windows_5s") |
| Tipos de cuantizacion | modelo ya cuantizado/exportado a ONNX; no se detallan los esquemas exactos |
| Idiomas soportados | no aplica (clasificacion de audio, no texto); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime: onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se basa en Shufflenet V2 con factor de anchura 0.5, una CNN ligera pensada para eficiencia computacional en dispositivos con recursos limitados. Sobre este backbone se anade un mecanismo de "wake" que actua como etapa de activacion: el sistema permanece en un estado de bajo consumo y solo ejecuta la clasificacion completa cuando detecta indicios de actividad acustica relevante. La etiqueta "w3" sugiere una configuracion concreta de ventana (5 segundos) y de politica de activacion.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, un corpus unificado de audio para deteccion de drones en contextos C-UAS. No se dispone de informacion sobre el numero de tokens o muestras de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino especificas. El modelo es una version cuantizada del base Tonic/detectonic-0.1.0-KTA, segun los metadatos de Hugging Face.

## Capacidades

- Clasificacion de audio binaria/multiclase para deteccion de presencia de drones a partir de fragmentos de 5 segundos.
- Activacion acustica condicional ("wake"): el modelo distingue entre estado de reposo y estado activo para reducir el consumo energetico.
- Inferencia en el borde mediante ONNX Runtime, sin necesidad de GPU dedicada.
- Disenado para integracion en pipelines de vigilancia acustica y sistemas C-UAS.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo "thinking", vision ni audio generativo.

## Casos de uso

- Vigilancia perimetral en instalaciones criticas: el modelo se despliega en nodos de audio de bajo consumo que monitorizan el entorno y solo activan la clasificacion completa cuando el mecanismo "wake" detecta actividad, reduciendo falsos positivos y consumo.
- Proteccion de infraestructuras aeroportuarias: integrado en sensores acusticos distribuidos para detectar aproximaciones de drones no autorizados en zonas restringidas.
- Seguridad en eventos multitudinarios: despliegue en dispositivos portatiles que alertan a los equipos de seguridad cuando se detecta una firma acustica de dron sobre el recinto.
- Monitorizacion de fronteras y recintos industriales: el bajo coste computacional permite desplegar muchos nodos con presupuesto energetico limitado.
- Investigacion en acustica C-UAS: sirve como baseline reproducible para comparar tecnicas de deteccion de drones con modelos ligeros.
- Sistemas de alerta temprana en entornos rurales o remotos: al funcionar con ONNX Runtime en hardware embebido, puede operar sin conectividad cloud.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0.9969 |
| wake_duty_cycle | windows_5s validation | 0.6495 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de F1 en validacion es muy alto (0.9969), pero el F1 en el conjunto heldout de "wake" es 0, lo que indica que el mecanismo de activacion no generaliza fuera de la distribucion de validacion. El duty cycle de 0.6495 refleja la proporcion de tiempo que el sistema permanece activo. Estos datos son declarados por el autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: muy baja; al tratarse de una CNN Shufflenet V2 x0.5 exportada a ONNX, cabe holgadamente en GPUs de consumo e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU, Raspberry Pi, NVIDIA Jetson Nano/Orin Nano o cualquier acelerador de borde con soporte ONNX Runtime.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, etc.) y en muchos SoC embebidos.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de conversion a TensorRT, OpenVINO o NCNN para hardware especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano de ventana (5 s).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo de nicho (deteccion acustica de drones en el borde) para el que no se han facilitado alternativas en la busqueda web.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-0.1.1-KTA-w3-shufflenet_v2_x0_5-s42 | no disponible | ventana 5 s | F1 0.9969 (val) | Apache 2.0 | gated en HF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El F1 en el conjunto heldout de "wake" es 0, lo que sugiere que el mecanismo de activacion puede no funcionar correctamente en datos fuera de la distribucion de validacion; riesgo alto de fallos en produccion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modelo esta entrenado sobre un dataset concreto (Tonic/unified-drone-acoustic-cuas); su rendimiento en otros entornos acusticos, condiciones meteorologicas o tipos de dron no esta documentado.
- No se dispone de informacion sobre sesgos acusticos, ruido de fondo o variedad de sensores.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de su uso, lo que puede limitar su adopcion en produccion.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del acceso gated para uso comercial.
- No es un modelo de proposito general: no sirve para tareas de texto, vision ni dialogos.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-shufflenet_v2_x0_5-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs ni repositorios adicionales en la busqueda web.
