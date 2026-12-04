# Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s7

## Resumen

Detectonic 0.1.2 KTA w4 cnn6 custom s7 es un modelo de clasificacion de audio orientado a la deteccion de drones (drone wake detection) y a la clasificacion de sonidos en entornos de defensa contra sistemas aereos no tripulados (C-UAS). Lo publica el usuario Tonic en Hugging Face y se distribuye en formato ONNX para su ejecucion con onnxruntime, pensado explicitamente para despliegue en dispositivos de borde (edge AI). El modelo parte de un checkpoint anterior de la misma familia, Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, sobre el que se aplica una variante concreta de cuantizacion w4 y una cabeza convolucional personalizada (cnn6).

La relevancia del modelo esta en su enfoque de bajo coste computacional: combina una red troncal ligera derivada de SqueezeNet con cuantizacion a 4 bits y una ventana de analisis de audio de 5 segundos, lo que permite ejecutar la inferencia en hardware modesto y con un ciclo de trabajo de activacion (wake duty cycle) reducido. Esto encaja en escenarios de vigilancia acustica continua donde el consumo energetico y la latencia son criticos.

Conviene senalar que el acceso al repositorio esta restringido (gated) y que el tamano del repo figura como 0.0 GB, por lo que los pesos no son descargables sin aceptar las condiciones en Hugging Face. Ademas, el modelo declara un rendimiento muy alto en validacion pero un F1 nulo en el conjunto de wake held-out, un desequilibrio que debe tenerse muy en cuenta antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para clasificacion de audio; troncal derivada de SqueezeNet 1.1 con cabeza convolucional personalizada (cnn6) y cuantizacion w4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 segundos (windows_5s) |
| Tipos de cuantizacion | w4 (4 bits), segun el nombre del modelo; no se detallan otros formatos |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo es una red convolucional para clasificacion de audio, no un transformer de lenguaje. La nomenclatura del checkpoint indica una troncal basada en SqueezeNet 1.1 (heredada del modelo base detectonic-0.1.1-KTA-w3-squeezenet1_1-s7) sobre la que se anade una cabeza convolucional propia denominada cnn6, y una cuantizacion w4 que reduce el peso de los parametros a 4 bits. El sufijo s7 y la etiqueta KTA apuntan a una configuracion concreta de la familia detectonic, aunque la model card disponible no detalla el significado exacto de estos identificadores.

El entrenamiento se realiza sobre el dataset Tonic/unified-drone-acoustic-cuas, con evaluacion sobre la particion de validacion windows_5s. No se especifican en la informacion disponible el numero de horas de audio, la composicion del dataset, ni si se emplearon tecnicas de aumento de datos o ajuste fino especifico. Tampoco se documenta el proceso de cuantizacion mas alla de la etiqueta w4.

## Capacidades

- Deteccion de wake acustico de drones: identifica la presencia de senales acusticas compatibles con drones en ventanas de 5 segundos.
- Clasificacion de sonidos: tarea principal declarada como audio-classification dentro del pipeline de Hugging Face.
- Orientado a C-UAS (counter-UAS): pensado para sistemas de defensa contra drones no tripulados.
- Inferencia en borde: formato ONNX y cuantizacion w4 para ejecucion con onnxruntime en hardware de bajas prestaciones.
- Ciclo de trabajo de activacion (wake duty cycle) reducido: el benchmark declara 0.6488, lo que sugiere un diseno para minimizar el tiempo de computo activo.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Vigilancia acustica perimetral en instalaciones criticas: el modelo puede ejecutarse de forma continua sobre flujos de microfonos y activar alertas cuando detecta patrones acusticos de dron, gracias a su ventana de 5 segundos y su bajo coste de inferencia.
- Deteccion embebida en sensores de bajo consumo: al estar cuantizado a 4 bits y exportado a ONNX, puede desplegarse en dispositivos de borde con CPU o aceleradores ligeros, reduciendo el consumo energetico frente a modelos en punto flotante.
- Sistemas C-UAS en entornos urbanos o industriales: integrado en una cadena de sensores acusticos para complementar radar o vision, aportando una capa de confirmacion ante falsos positivos.
- Monitorizacion de ruido y seguridad en aeropuertos o recintos feriales: clasificacion de eventos sonoros anomales asociados a drones en zonas de exclusion aerea.
- Investigacion en deteccion acustica de UAV: el checkpoint sirve como base para experimentos de cuantizacion y ajuste fino sobre el dataset unified-drone-acoustic-cuas.
- Prototipado rapido con onnxruntime: al no requerir un stack de deep learning pesado, permite integrar la inferencia en aplicaciones Python o C++ con dependencias minimas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation | 0.9967 |
| wake_duty_cycle | windows_5s validation | 0.6488 |
| heldout_wake_F1 | windows_5s validation | 0 |

El contraste entre un F1 de validacion de 0.9967 y un F1 de 0 en el conjunto held-out de wake es muy pronunciado y sugiere un posible sobreajuste a la particion de validacion o una discrepancia entre la distribucion de validacion y la de generalizacion. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un modelo convolucional cuantizado a 4 bits y exportado a ONNX, la huella de memoria es reducida, pero no se publican cifras.
- GPU recomendadas: no disponible; el enfasis en edge AI sugiere que no requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente si, dado el formato ONNX y la cuantizacion w4, aunque no se confirma con datos.
- Opciones de despliegue: onnxruntime (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (deteccion acustica de drones) ni sus especificaciones, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; los pesos no estan disponibles publicamente sin ese paso.
- Tamano del repo declarado como 0.0 GB, lo que puede indicar que los artefactos no estan subidos o que la informacion esta incompleta.
- El F1 held-out de wake es 0, lo que indica una falta total de generalizacion en esa particion segun los datos del autor; no debe asumirse un rendimiento de 0.9967 en produccion.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false).
- No se documentan sesgos, composicion del dataset ni condiciones de captura (tipo de microfono, ruido de fondo, distancia), lo que limita la evaluacion de robustez.
- Modelo de audio, sin capacidades de texto ni multilingues; no aplica el uso como asistente conversacional.
- Aunque la licencia es apache-2.0, el acceso gated puede imponer condiciones adicionales de uso.
- No se especifican limitaciones de contexto en terminos de texto; la ventana de analisis es de 5 segundos de audio.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repos ni demos adicionales en la busqueda web.
