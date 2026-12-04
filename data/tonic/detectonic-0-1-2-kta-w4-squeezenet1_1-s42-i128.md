# Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s42-i128

## Resumen

Detectonic 0.1.2 es un clasificador de audio orientado a la deteccion de drones y a la activacion acustica (acoustic wake) en sistemas anti-dron (C-UAS, counter-unmanned aerial systems). Lo desarrolla el usuario Tonic y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El modelo parte de una version anterior (0.1.1, con cuantizacion w3) y esta disenado para ejecutarse en hardware de borde, incluyendo microcontroladores como ESP32.

Tecnicamente no es un modelo de lenguaje: es una red convolucional de vision reciclada para espectrogramas de audio. Se basa en la arquitectura SqueezeNet 1.1, adaptada a clasificacion de audio, con cuantizacion de pesos a 4 bits (w4) y exportada a formatos ONNX y TFLite para inferencia en onnxruntime. La entrada declarada es de 128 dimensiones (i128), probablemente un espectrograma de mel o similar.

Su relevancia actual esta en el nicho de la deteccion acustica de drones en dispositivos de bajo consumo, donde los modelos de lenguaje no aplican. Los resultados declarados por el autor son muy altos en validacion (F1 de 0,9946) pero nulos en el conjunto held-out (F1 de 0), lo que sugiere sobreajuste al conjunto de validacion y limita su uso en produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SqueezeNet 1.1 adaptada a clasificacion de audio (CNN sobre espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 s (dataset de validacion windows_5s) |
| Tipos de cuantizacion | pesos a 4 bits (w4); el modelo base usaba w3 |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | Apache 2.0, con acceso gated |
| Formato de pesos | ONNX y TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo es una SqueezeNet 1.1, una CNN compacta basada en modulos fire (convoluciones 1x1 seguidas de 1x1 y 3x3 en paralelo) disenada originalmente para clasificacion de imagenes en ImageNet. Aqui se reutiliza para clasificar representaciones tiempo-frecuencia de audio, con entrada de 128 dimensiones. La cuantizacion a 4 bits (w4) reduce el peso y el coste computacional para despliegue en dispositivos de borde, y la exportacion a ONNX y TFLite permite ejecucion en onnxruntime y en microcontroladores como ESP32.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, con una particion de validacion de ventanas de 5 s. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador). El modelo base es detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, del que esta version es una refinacion con cuantizacion w4 y semilla 42.

## Capacidades

- Clasificacion de audio binaria o multiclase para deteccion de drones (drone detection).
- Deteccion de activacion acustica (acoustic wake): el modelo decide si activar un pipeline de escucha mayor.
- Inferencia en dispositivos de borde: exportado a ONNX y TFLite, con soporte para ESP32.
- Clasificacion de sonidos ambientales en el contexto C-UAS (counter-UAS).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica.

## Casos de uso

- Deteccion de drones en sistemas de seguridad perimetral: el modelo clasifica ventanas de audio de 5 s y activa una alarma cuando detecta la firma acustica de un dron, adecuado por su bajo coste computacional y su despliegue en ONNX.
- Activacion de bajo consumo en nodos ESP32: el modelo actua como etapa de wake (duty cycle declarado de 0,6515) para despertar un procesador mayor solo cuando hay indicios de dron, reduciendo el consumo energetico en sensores desplegados en campo.
- Monitorizacion acustica distribuida en infraestructuras criticas (aeropuertos, plantas industriales): se despliega en multiples nodos de bajo coste que envian alertas a un servidor central cuando detectan actividad de drones.
- Filtrado previo en pipelines de vision: el clasificador acustico descarta segmentos sin drones antes de procesar video, reduciendo la carga de los modelos de vision asociados.
- Prototipado de sistemas C-UAS en investigacion: sirve como baseline ligero para comparar tecnicas de deteccion acustica en entornos academicos, dado su formato ONNX y su licencia permisiva.
- Integracion en dispositivos portatiles o wearables de seguridad: su tamano reducido y su cuantizacion w4 permiten ejecutarlo en hardware con recursos limitados, aunque la fiabilidad en produccion requiere validacion adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| unified_val_F1 | 0,9946 | windows_5s validation |
| wake_duty_cycle | 0,6515 | windows_5s validation |
| heldout_wake_F1 | 0 | held-out (no especificado) |
| latency_ms_esp32_s31 | 701,1 ms | ESP32 (S31) |

La discrepancia entre el F1 de validacion (0,9946) y el F1 held-out (0) es una senal de alarma: sugiere que el modelo no generaliza fuera del conjunto de validacion y que los resultados publicados no son representativos de un uso real.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es muy pequeno (repo de 0,0 GB) y cabe en memoria de microcontroladores.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en microcontroladores.
- Cabe en GPU de consumo: si, en cualquier GPU consumer; tambien en CPU y en ESP32.
- Opciones de despliegue: onnxruntime, TFLite, y potencialmente llama.cpp no aplica (no es un modelo de lenguaje).
- Latencia estimada: 701,1 ms en ESP32 (S31) segun el autor; no se dispone de datos de throughput en otros dispositivos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificacion acustica de drones en edge) con datos publicos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El F1 held-out declarado es 0, lo que indica que el modelo no generaliza a datos no vistos; no debe usarse en produccion sin una evaluacion independiente.
- Los resultados de validacion (F1 de 0,9946) pueden reflejar sobreajuste al conjunto de validacion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y su redistribucion.
- Es un clasificador de audio, no un modelo de lenguaje: no soporta generacion de texto, razonamiento ni tool calling.
- No se dispone de informacion sobre sesgos, composicion del dataset ni cobertura de distintos tipos de drones o condiciones acusticas.
- La licencia Apache 2.0 permite uso comercial, pero la clausula gated y la falta de validacion externa desaconsejan su uso en produccion sin pruebas adicionales.
- No se dispone de informacion sobre idiomas ni sobre el rendimiento en entornos con ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s42-i128
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
