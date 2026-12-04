# Tonic/detectonic-0.2.0-KTA-w7

## Resumen

detectonic-0.2.0-KTA-w7 es un clasificador de audio orientado a la deteccion acustica de drones en el contexto de sistemas contra-UAS (counter-unmanned aircraft systems, C-UAS). Lo desarrolla el usuario Tonic y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El modelo resuelve dos tareas acopladas: una funcion de "wake" o activacion acustica que decide cuando hay senal relevante, y una clasificacion de sonido propiamente dicha. Esta pensado para despliegue en el borde (edge AI), con exportaciones a ONNX y TFLite y con metricas de latencia medidas sobre un ESP32-S3.

La relevancia del modelo radica en su orientacion a hardware de muy bajas prestaciones: no es un modelo de lenguaje ni un transformer de gran escala, sino un clasificador compacto derivado de un modelo base multi-cabeza (Tonic/detectonic-0.2.0-KTA-w7-multih-i224) y cuantizado para inferencia en microcontroladores. El sufijo "w7" y la etiqueta "gated" sugieren una variante con mecanismos de compuerta (gating) y un regimen de acceso controlado.

La informacion publica disponible es escasa: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, y la model card no detalla arquitectura interna, numero de parametros ni composicion del dataset de entrenamiento mas alla del identificador Tonic/unified-drone-acoustic-cuas-v2. Esta ficha recoge lo declarado por el autor y marca explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; etiquetas indican "gated" y "MUGA") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (ventana de analisis de audio de 5 s segun validacion "windows_5s") |
| Tipos de cuantizacion | exportaciones ONNX y TFLite; niveles concretos no disponibles |
| Idiomas soportados | no disponible (clasificacion acustica, no linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (libreria onnxruntime) |
| Modelo base | Tonic/detectonic-0.2.0-KTA-w7-multih-i224 |
| Pipeline | audio-classification |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

No se dispone de detalle sobre la arquitectura interna. Las etiquetas del repositorio apuntan a un diseno con mecanismos de compuerta ("gated", "MUGA") y a un modelo base multi-cabeza (sufijo "multih-i224"), del que esta variante seria una destilacion o cuantizacion orientada a despliegue. El pipeline declarado es audio-classification y la libreria de inferencia es onnxruntime, con artefactos adicionales en TFLite para microcontroladores.

En cuanto a datos, el unico dato verificable es el identificador del dataset Tonic/unified-drone-acoustic-cuas-v2, empleado para la validacion sobre el split "windows_5s". No consta el numero de tokens, horas de audio, composicion del corpus, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en un clasificador de audio). Tampoco se documenta el preprocesado de senal (tipo de espectrograma, sample rate, normalizacion).

## Capacidades

- Deteccion de "wake" acustico: decide si una ventana de audio contiene senal de interes (dron) antes de ejecutar la clasificacion completa.
- Clasificacion de sonido en la tarea de deteccion de drones y sonidos asociados.
- Inferencia en el borde: exportaciones ONNX y TFLite para ejecucion en microcontroladores y dispositivos de bajos recursos.
- Operacion sobre ventanas de audio de 5 segundos (segun el split de validacion).
- Orientado a sistemas C-UAS (contra-drones) en escenarios de vigilancia acustica.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No consta soporte de vision, audio generativo ni modo "thinking".

## Casos de uso

- Vigilancia perimetral contra drones: el modelo se ejecuta en un ESP32-S3 o nodo de borde para detectar la firma acustica de un dron y disparar una alerta, gracias a su formato TFLite y a latencias declaradas en el orden de centenares de milisegundos a pocos segundos.
- Activacion de bajo consumo en sensores remotos: la funcion de wake permite mantener el dispositivo en estado de bajo consumo y despertar solo cuando hay senal acustica relevante, reduciendo el gasto energetico en despliegues con bateria.
- Red de sensores acusticos distribuidos: multiples nodos baratos pueden clasificar sonidos localmente y enviar solo eventos confirmados, aprovechando la compuerta de activacion para filtrar ruido.
- Monitorizacion de seguridad en infraestructuras criticas (aeropuertos, plantas industriales): integracion en pipelines de alerta temprana que combinan audio con otras modalidades.
- Investigacion en C-UAS: uso como baseline reproducible sobre el dataset unified-drone-acoustic-cuas-v2 para comparar tecnicas de deteccion acustica.
- Prototipado rapido en entornos embebidos: la disponibilidad de ONNX y TFLite permite desplegar en placas como ESP32-S3 y validar latencia real antes de escalar a produccion.
- Filtrado previo en sistemas de grabacion: activar la grabacion solo cuando se detecta un dron, ahorrando almacenamiento y ancho de banda.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation | 0.867 |
| wake_duty_cycle | windows_5s validation | 1 |
| heldout_wake_F1 | windows_5s validation | 0.4 |
| latency_ms_esp32_s31 | — | 2453.7 |
| latency_ms_esp32_s31 | — | 22879.816071428573 |
| latency_ms_esp32_s31 | — | 802.9 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) por no tratarse de un modelo de lenguaje. Las tres entradas de latencia sobre ESP32-S3 no vienen etiquetadas de forma que permita distinguir a que regimen corresponden; se recogen tal cual.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta orientado a inferencia en CPU y microcontroladores, no a GPU.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU/edge.
- Cabe en consumer GPU: no aplica; cabe en microcontroladores tipo ESP32-S3 segun las metricas de latencia declaradas.
- Opciones de despliegue: onnxruntime (libreria declarada), TFLite para microcontroladores; otros runtimes no constan.
- Latencia y throughput: latencias declaradas sobre ESP32-S3 de 802.9 ms, 2453.7 ms y 22879.8 ms segun la entrada del model-index; throughput no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion acustica de drones ni datos suficientes para establecer una comparativa fiable en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Model card incompleta: no se documentan parametros, arquitectura interna, composicion del dataset ni preprocesado, lo que dificulta la reproducibilidad.
- El F1 en wake sobre datos held-out es 0.4, notablemente inferior al F1 de validacion unificada (0.867), lo que sugiere posible sobreajuste o baja generalizacion en la tarea de activacion.
- Las latencias declaradas sobre ESP32-S3 son muy dispares (de 0.8 s a 22.9 s); conviene validar el regimen real de despliegue antes de asumir requisitos de tiempo real.
- No consta evaluacion de sesgos ni de robustez frente a ruido ambiental, condiciones meteorologicas o variaciones de firma acustica entre modelos de dron.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes; su uso esta acotado a clasificacion acustica.
- No hay informacion sobre idiomas ni sobre cobertura geografica de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w7-multih-i224
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; las busquedas devuelven resultados no relacionados (Tonic App, agua tonica, boutique Tonic, receta de gin tonic).
