# Tonic/detectonic-1-KTA

## Resumen

detectonic-1-KTA es un modelo de clasificacion de audio orientado a la deteccion de drones (C-UAS, counter-unmanned aircraft systems) y a la deteccion de palabras de activacion acustica (acoustic wake) en dispositivos de borde. Lo desarrolla Tonic y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El modelo parte de detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, un SqueezeNet 1.1 adaptado a espectrogramas de audio, y se publica en formatos ONNX y TFLite para su despliegue en microcontroladores y plataformas de bajo consumo.

El problema que resuelve es la deteccion temprana de drones mediante su firma acustica en escenarios de seguridad, con la particularidad de incorporar una etapa de "wake" que mantiene el clasificador principal en reposo hasta que se detecta una senal acustica relevante, reduciendo el consumo energetico en dispositivos como el ESP32-S3. Segun los datos declarados por el autor, alcanza un F1 de 0,996 en el conjunto de validacion de ventanas de 5 segundos del dataset Tonic/unified-drone-acoustic-cuas.

Es relevante por su enfoque de edge AI: no es un modelo de lenguaje ni un transformer de gran tamano, sino una CNN compacta cuantizada pensada para inferencia local en hardware embebido, con latencias declaradas en el rango de 0,6 a 1,8 segundos en ESP32-S3. Su publicacion es reciente (noviembre de 2026) y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (SqueezeNet 1.1 adaptado a clasificacion de audio sobre espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de audio; ventanas de 5 s) |
| Tipos de cuantizacion | cuantizacion declarada en el nombre base (w3); pesos ONNX y TFLite |
| Idiomas soportados | no disponible (modelo acustico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo se basa en SqueezeNet 1.1, una CNN ligera con modulos fire (convoluciones 1x1 seguidas de expansiones 1x1 y 3x3) disenada originalmente para vision y aqui adaptada para operar sobre representaciones tiempo-frecuencia de audio. La variante base, detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, sugiere una cuantizacion de pesos a 3 bits (w3) y una ventana de segmentacion de 7 segundos en la version base, mientras que el modelo publicado evalua ventanas de 5 segundos. La salida se organiza en dos tareas: deteccion de "wake" (presencia de senal acustica de interes) y clasificacion de sonido.

El entrenamiento utiliza el dataset Tonic/unified-drone-acoustic-cuas, orientado a escenarios C-UAS. No se dispone de informacion sobre el numero de tokens o muestras, la composicion exacta del dataset, ni sobre el uso de tecnicas de refinamiento como RLHF o DPO (no aplicables a un clasificador de audio). La innovacion destacable es el diseno "gated": una etapa de wake de bajo coste decide si activar el clasificador completo, lo que reduce el ciclo de trabajo (wake_duty_cycle declarado de 0,6502) y el consumo en dispositivos de borde. El modelo se distribuye en ONNX y TFLite para facilitar su integracion en runtimes embebidos.

## Capacidades

- Clasificacion de audio binaria/multiclase orientada a la deteccion de drones mediante firma acustica.
- Deteccion de palabra de activacion acustica (acoustic wake) para activar el clasificador principal de forma condicional.
- Clasificacion de sonido ambiental en ventanas de 5 segundos.
- Inferencia en dispositivos de borde: soporte ONNX Runtime y TFLite, incluido ESP32-S3.
- Modo "gated" con etapa de wake de bajo consumo y activacion condicional del clasificador.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo acustico, no linguistico.
- No dispone de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Vigilancia perimetral anti-dron: el modelo clasifica ventanas de audio de 5 segundos captadas por microfonos distribuidos y activa alertas cuando detecta la firma acustica de un dron, con la etapa de wake filtrando el ruido de fondo para reducir falsos positivos.
- Nodos de sensores en ESP32-S3: gracias a sus latencias declaradas de 0,6-1,8 s y a los formatos TFLite/ONNX, puede ejecutarse en microcontroladores alimentados por bateria en despliegues de campo sin conectividad.
- Proteccion de infraestructuras criticas: aeropuertos, plantas industriales o recintos penitenciarios pueden desplegar una red de nodos acusticos que solo envian eventos al servidor cuando el wake se dispara, ahorrando ancho de banda.
- Seguridad en eventos y recintos: deteccion temprana de drones no autorizados sobre aglomeraciones mediante unidades de bajo coste montadas en farolas o mastiles.
- Investigacion en C-UAS: el dataset y el modelo sirven como linea base reproducible para experimentos de deteccion acustica de drones y comparacion de tecnicas de cuantizacion en edge.
- Monitorizacion de ruido y clasificacion sonora ambiental: reutilizable como clasificador de sonido generico en ventanas de 5 s para aplicaciones de ciudad inteligente o agricultura de precision.
- Sistemas de activacion por voz o sonido en dispositivos empotrados: la etapa de wake permite despertar un sistema mayor solo ante senales acusticas relevantes, reduciendo el consumo medio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| unified_val_F1 (windows_5s validation) | 0,996 |
| wake_duty_cycle | 0,6502 |
| heldout_wake_F1 | 0 |
| latency_ms_esp32_s31 | 910,8 |
| latency_ms_esp32_s31 | 1793,7 |
| latency_ms_esp32_s31 | 725,7 |
| latency_ms_esp32_s31 | 609,7 |

El valor heldout_wake_F1 de 0 indica que el modelo no generaliza la deteccion de wake a datos no vistos, un dato critico para produccion. Las cuatro entradas de latencia en ESP32-S3 corresponden presumiblemente a distintas configuraciones de cuantizacion o modos de ejecucion, pero la model card no las desglosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para CPU y microcontroladores, no para GPU.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU embebida y ESP32-S3.
- Cabe en consumer GPU: si, pero es innecesario; el modelo es de escala embebida.
- Opciones de despliegue: ONNX Runtime, TFLite (incluido microcontrolador), TensorFlow Lite Micro, integracion custom en firmware ESP-IDF.
- Latencia declarada en ESP32-S3: entre 609,7 ms y 1793,7 ms segun la configuracion.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparativa con alternativas de deteccion acustica de drones o clasificadores de audio en edge queda como no disponible.

## Limitaciones y advertencias

- heldout_wake_F1 declarado de 0: el modelo falla en la deteccion de wake sobre datos no vistos, lo que compromete su uso en produccion sin reentrenamiento o validacion adicional.
- Resultados no verificados: todos los benchmarks son declarados por el autor y no han sido validados de forma independiente.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Dominio acustico limitado: entrenado sobre un unico dataset (Tonic/unified-drone-acoustic-cuas); el rendimiento fuera de ese dominio (otros tipos de dron, ruido urbano, condiciones meteorologicas) es desconocido.
- Riesgo de falsos positivos y negativos en entornos con ruido acustico intenso; la etapa de wake puede degradar la sensibilidad global.
- Sin soporte linguistico ni multilingue: no es aplicable a tareas de texto, codigo o razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero la clausula gated anade una aceptacion de condiciones que conviene revisar antes de integrar en producto.
- No hay informacion sobre sesgos acusticos (tipos de dron, generos, entornos) ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-1-KTA
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; las busquedas devuelven resultados no relacionados (Tonic App, agua tonica, boutique Tonic) que no se incluyen por no ser pertinentes.
