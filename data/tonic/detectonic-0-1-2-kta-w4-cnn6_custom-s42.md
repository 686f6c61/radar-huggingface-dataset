# Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s42

## Resumen

detectonic-0.1.2-KTA-w4-cnn6_custom-s42 es un modelo de clasificacion de audio orientado a la deteccion de drones (drone wake detection) y a la clasificacion de sonidos en escenarios de sistemas aereos no tripulados (c-uas, counter-UAS). Lo desarrolla el usuario Tonic y se publica bajo licencia Apache 2.0 con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

El modelo es una evolucion del checkpoint detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, del que hereda la base arquitectonica, y se distribuye en formato ONNX para ejecucion con onnxruntime. La nomenclatura del identificador sugiere una variante "w4" con un backbone "cnn6_custom" y una semilla de entrenamiento "s42", aunque la informacion disponible no detalla la arquitectura interna.

Su relevancia practica esta en el despliegue en el borde (edge-ai): se etiqueta como modelo de wake acustico para deteccion temprana de drones, una tarea con aplicaciones en seguridad, defensa y monitorizacion de espacio aereo. El modelo declara un F1 de validacion de 0,9969 sobre el split windows_5s del dataset Tonic/unified-drone-acoustic-cuas, aunque el propio autor marca esos resultados como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (backbone "cnn6_custom", derivado de squeezenet1_1 segun el modelo base); no se detalla la topologia exacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventanas de 5 s segun el split de validacion) |
| Tipos de cuantizacion | el identificador indica "w4"; no se detallan mas variantes |
| Idiomas soportados | no disponible (clasificacion de audio, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo convolucional para clasificacion de audio, con un backbone denominado "cnn6_custom" y un predecesor basado en squeezenet1_1. El identificador "w4" sugiere una variante de cuantizacion o de ancho de red en su cuarta iteracion, pero no se especifica el numero de parametros, la composicion del dataset de entrenamiento ni el numero de tokens o muestras procesadas.

El modelo se entrena sobre el dataset Tonic/unified-drone-acoustic-cuas y se evalua sobre el split windows_5s, lo que indica un procesamiento por ventanas de audio de 5 segundos. No se documenta en la informacion proporcionada si hubo tecnicas de aumento de datos, destilacion, RLHF u otras innovaciones de entrenamiento. La metrica "wake_duty_cycle" (0,65) apunta a un diseno orientado a un detector de activacion (wake) que no permanece siempre encendido, sino que opera con un ciclo de trabajo para ahorrar energia en dispositivos de borde.

## Capacidades

- Deteccion de activacion acustica de drones (wake detection) en flujos de audio.
- Clasificacion de sonidos asociados a drones en ventanas de 5 segundos.
- Orientado a sistemas c-uas (counter-UAS) y monitorizacion acustica de espacio aereo.
- Ejecucion en el borde mediante ONNX Runtime (edge-ai).
- Operacion con ciclo de trabajo de activacion (wake duty cycle) para reducir consumo.
- No se documentan capacidades de texto, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Vigilancia perimetral acustica: el modelo se integra en sensores de campo que analizan ventanas de 5 s y activan una alerta cuando detecta firma acustica de dron, reduciendo falsos positivos frente a ruido ambiental.
- Sistemas counter-UAS en infraestructuras criticas: se despliega en nodos de borde en aeropuertos, plantas industriales o recintos penitenciarios para detectar aproximaciones de drones antes de que sean visibles.
- Dispositivos de bajo consumo con wake acustico: gracias al ciclo de trabajo (wake_duty_cycle de 0,65), el modelo puede mantener un detector en espera activa en hardware embebido sin agotar la bateria.
- Monitorizacion de fauna y espacios naturales: clasificacion de eventos sonoros aereos para distinguir drones de ruido biologico en estudios de impacto ambiental.
- Seguridad en eventos multitudinarios: despliegue en unidades portatiles que escuchan el entorno y alertan a los operadores de seguridad ante presencia de drones no autorizados.
- Investigacion en acustica aplicada: uso como linea base reproducible (formato ONNX, licencia Apache 2.0) para comparar tecnicas de deteccion acustica de drones en nuevos datasets.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| unified_val_F1 | Tonic/unified-drone-acoustic-cuas (windows_5s validation) | 0,9969 |
| wake_duty_cycle | Tonic/unified-drone-acoustic-cuas | 0,65 |
| heldout_wake_F1 | Tonic/unified-drone-acoustic-cuas | 0 |

El valor de 0 en heldout_wake_F1 es especialmente relevante: indica que el modelo no generaliza la deteccion de activacion a datos no vistos fuera del split de validacion, lo que limita su uso en produccion sin un reentrenamiento o ajuste adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo convolucional de audio en formato ONNX, es probable que quepa en GPUs de gama baja, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; por el tipo de tarea (audio, CNN) es plausible que funcione en GPUs consumer, pero no hay datos.
- Opciones de despliegue: ONNX Runtime (libreria declarada); otras opciones como llama.cpp, vLLM, Ollama o TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede mencionar como referencia el modelo base Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, del que este deriva, pero no se ofrecen datos comparativos de rendimiento, parametros ni contexto.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Resultados de benchmarks no verificados por el autor; el F1 de 0,9969 debe tomarse con cautela.
- heldout_wake_F1 = 0: el modelo no muestra capacidad de generalizacion en la deteccion de activacion sobre datos no vistos, lo que es un riesgo serio para produccion.
- No se documentan sesgos, pero al ser un modelo de audio entrenado en un dataset especifico, puede fallar ante condiciones acusticas, entornos o tipos de dron no representados.
- No se especifican idiomas ni cobertura geografica (no aplica a texto, pero si a variedad de entornos sonoros).
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No se detalla la arquitectura exacta ni el numero de parametros, lo que dificulta estimar requisitos de hardware y latencia.
- El modelo es de clasificacion de audio: no soporta texto, vision ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-cnn6_custom-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Los resultados de busqueda web no contienen enlaces relevantes al modelo (las referencias encontradas corresponden a entidades no relacionadas: Tonic App, agua tonica, boutique Tonic y recetas de gin tonic).
