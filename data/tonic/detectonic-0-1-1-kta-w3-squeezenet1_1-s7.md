# Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7

## Resumen

Detectonic 0.1.1 KTA w3 squeezenet1_1 s7 es un modelo de clasificacion de audio orientado a la deteccion acustica de drones en entornos de defensa antidrone (C-UAS, *counter-unmanned aircraft systems*). Lo publica el usuario Tonic en Hugging Face bajo licencia Apache 2.0, como version cuantizada y derivada de `Tonic/detectonic-0.1.0-KTA`. No es un modelo de lenguaje: es un clasificador acustico de ventana corta que combina una etapa de "wake" (deteccion de presencia de dron) con una etapa de clasificacion de sonido, empaquetado en formato ONNX para ejecucion con ONNX Runtime en dispositivos edge.

El identificador revela parte de su construccion: variante KTA, ventana de audio `w3` y backbone convolucional `squeezenet1_1` con un stride o configuracion `s7`. El repositorio pesa 0.0 GB y el acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. Su relevancia practica esta en el despliegue de vigilancia acustica de bajo coste computacional, no en tareas generativas.

La informacion publica disponible es muy escasa: no hay idiomas declarados, no se detalla el dataset de entrenamiento mas alla de su nombre, y los benchmarks del model-index no estan verificados y contienen una metrica de F1 en conjunto reservado con valor 0. Cualquier evaluacion en produccion deberia partir de una validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (backbone SqueezeNet 1.1), pipeline de dos etapas: wake + clasificacion de sonido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 s (`windows_5s`) |
| Tipos de cuantizacion | modelo ya derivado de una version base cuantizada (`base_model:quantized`); niveles concretos no disponibles |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecucion via onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional SqueezeNet 1.1 adaptada a clasificacion de audio, probablemente sobre representaciones tiempo-frecuencia (mel-espectrogramas u otras) de ventanas de 5 segundos. El nombre del modelo indica una configuracion `w3` (variante de ventana) y `s7` (probablemente stride o factor de submuestreo). El pipeline se describe como "drone wake detection + sound classification": una primera etapa de activacion (wake) que decide si hay indicios de dron y una segunda de clasificacion del sonido, lo que reduce el consumo energetico en despliegues edge al no ejecutar el clasificador completo de forma continua.

El entrenamiento se realizo sobre el dataset `Tonic/unified-drone-acoustic-cuas`, segun el model-index, y el modelo deriva de `Tonic/detectonic-0.1.0-KTA`. No se especifican en la informacion disponible el numero de horas de audio, la composicion del dataset, ni si hubo aumento de datos, balanceo de clases o tecnicas de destilacion. Tampoco se documenta el proceso de cuantizacion mas alla de la etiqueta `quantized` en el modelo base.

## Capacidades

- Deteccion acustica de presencia de dron (etapa wake) sobre ventanas de audio de 5 segundos.
- Clasificacion de sonido asociada a la deteccion, orientada a escenarios C-UAS.
- Inferencia en dispositivos edge mediante ONNX Runtime, con requisitos de computo reducidos.
- Operacion en modo "gated": el modelo solo se distribuye tras aceptar condiciones.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling.
- No se documentan capacidades multilingues (no aplica a audio ambiental).
- No se documenta modo thinking ni capacidades multimodales.

## Casos de uso

- Vigilancia perimetral antidrone en instalaciones criticas: el modelo procesa audio de microfonos distribuidos en ventanas de 5 s y activa alertas cuando la etapa wake detecta patrones acusticos compatibles con un dron, reduciendo falsos positivos frente a umbrales de energia simples.
- Proteccion de infraestructuras aeroportuarias: integrado en un pipeline de sensores acusticos junto a radar o RF, aporta una senal independiente de bajo coste para corroborar detecciones y disminuir el ratio de falsas alarmas.
- Despliegue en nodos edge alimentados por bateria o panel solar: al usar SqueezeNet 1.1 y ONNX Runtime, el modelo puede ejecutarse en SoC de bajo consumo (Raspberry Pi, Jetson Nano) sin GPU dedicada, manteniendo la etapa de clasificacion dormida hasta que la etapa wake se active.
- Monitorizacion de espacios naturales y reservas: deteccion de drones no autorizados en zonas protegidas donde el ruido de motores es la unica senal disponible, con un duty cycle declarado del 65 % que limita el consumo del clasificador.
- Auditoria y analisis forense de grabaciones: procesamiento por lotes de archivos de audio historicos para localizar segmentos con posible presencia de dron y priorizar la revision humana.
- Sistemas de contramedidas activas: el clasificador puede alimentar un modulo de decision que dispare inhibidores o protocolos de respuesta una vez confirmada la deteccion, siempre con validacion humana en el bucle.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| F1 unificado de validacion (`unified_val_F1`) | windows_5s validation | 0.9973 |
| Duty cycle de wake (`wake_duty_cycle`) | windows_5s validation | 0.65 |
| F1 de wake en conjunto reservado (`heldout_wake_F1`) | windows_5s validation | 0 |

El valor 0 en `heldout_wake_F1` es especialmente relevante: sugiere que la etapa wake no generaliza fuera del conjunto de validacion o que la metrica no se calculo correctamente. El F1 de 0.9973 en validacion debe interpretarse con cautela al no estar verificado y al proceder del mismo dataset de entrenamiento declarado.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano de SqueezeNet 1.1 (del orden de 1,2 M de parametros en su version original) y el formato ONNX, la huella de memoria es de pocos MB y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes o multiples flujos de audio, una GPU consumer modesta (GTX 1650, RTX 3050) es mas que suficiente.
- Cabe en cualquier GPU consumer y en SoC edge (Raspberry Pi 4/5, Jetson Nano, Coral con soporte ONNX).
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, OpenVINO), integracion en servicios Python o C++.
- Latencia y throughput: no disponibles; dependen del hardware y del tamano de ventana (5 s), lo que impone un limite natural a la frecuencia de decision.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detectonic 0.1.1 KTA w3 s7 | CNN SqueezeNet 1.1 + wake | no disponible | 5 s | Apache 2.0 | Gated en HF |
| Yamnet (Google) | CNN de clasificacion de audio | ~3,7 M | 0,975 s | Apache 2.0 | Publico |
| PANNs (CNN14) | CNN de audio | ~80 M | variable | Apache 2.0 | Publico |
| AST (Audio Spectrogram Transformer) | Transformer de audio | ~87 M | 10 s | BSD-3 | Publico |

La comparacion directa con estos modelos genericos de audio no es equivalente: Detectonic esta especializado en deteccion de drones y su metrica principal (F1 en un dataset propio) no es trasladable a benchmarks publicos como AudioSet. No se dispone de comparaciones verificadas frente a otros detectores acusticos de drones.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en pipelines automatizados.
- El F1 de 0.9973 no esta verificado y procede de un unico dataset; el F1 en conjunto reservado para la etapa wake es 0, lo que indica un fallo grave de generalizacion o un error de calculo.
- No se documentan sesgos acusticos: el rendimiento puede degradarse con ruido de fondo, condiciones meteorologicas, tipo de dron o distancia, y no hay informacion sobre la diversidad del dataset de entrenamiento.
- Riesgo de falsos positivos y negativos en produccion: el duty cycle de wake del 65 % implica que la etapa de clasificacion se ejecuta una parte importante del tiempo, con el coste energetico asociado.
- Ausencia de informacion sobre el proceso de cuantizacion y su impacto en precision.
- Licencia Apache 2.0 permite uso comercial, pero el caracter gated y la falta de documentacion tecnica exigen una validacion propia antes de desplegarlo en entornos criticos.
- No es un modelo de lenguaje: no debe evaluarse con metricas de NLP ni usarse para tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset declarado: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- ONNX Runtime: https://onnxruntime.ai/
- SqueezeNet (referencia): https://arxiv.org/abs/1602.07360
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
