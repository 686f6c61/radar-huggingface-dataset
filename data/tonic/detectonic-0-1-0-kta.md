# Tonic/detectonic-0.1.0-KTA

## Resumen

Detectonic-0.1.0-KTA es un modelo de clasificación de audio especializado en la detección de drones y en la clasificación de sonidos asociados a entornos de defensa antiaérea de bajo coste (C-UAS, *counter-unmanned aircraft systems*). Lo desarrolla el usuario Tonic y se distribuye en formato ONNX para su ejecución con onnxruntime, lo que lo orienta a despliegue en dispositivos de borde (*edge AI*) con recursos limitados. El modelo forma parte de la familia Detectonic y se etiqueta como variante "KTA" con puerta (*gated*) y arquitectura de activación por *wake* acústico.

El modelo resuelve un problema concreto: distinguir de forma fiable la presencia de un dron a partir de una ventana de audio de 5 segundos, activando una etapa de "despertar" (*wake*) que reduce el consumo energético al no procesar audio continuamente. Se entrena sobre el dataset propio `Tonic/unified-drone-acoustic-cuas`, que unifica fuentes acústicas de drones y ruido de fondo para tareas C-UAS.

La relevancia actual radica en su enfoque de bajo consumo (duty cycle de 0,65 declarado) y su licencia Apache 2.0, que facilita la integración en sistemas de vigilancia acústica perimetral. El acceso al repositorio está restringido (*gated*), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. No se dispone de información pública sobre el tamaño del modelo, el número de parámetros ni la longitud de contexto, ya que se trata de un clasificador de audio y no de un modelo generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio; pesos en ONNX, ejecutable con onnxruntime) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (ventanas de audio de 5 s) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería onnxruntime) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Por las etiquetas y el pipeline declarado (`audio-classification`), se trata de un clasificador de audio que opera sobre ventanas de 5 segundos y que incorpora un mecanismo de "wake" (*acoustic wake*) con puerta (*gated*), pensado para activar el procesamiento completo solo cuando se detecta un evento acústico relevante. El modelo se distribuye como grafo ONNX, lo que sugiere un diseño orientado a inferencia en dispositivos de borde con onnxruntime.

El entrenamiento se realizó sobre el dataset `Tonic/unified-drone-acoustic-cuas`, una unificación de fuentes acústicas para detección de drones en escenarios C-UAS. No se especifican el número de tokens, la composición exacta del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco habituales en clasificación de audio). La etiqueta "w1" y "gated" apunta a una variante con una única etapa de activación condicionada.

## Capacidades

- Detección de presencia de drones a partir de audio ambiental en ventanas de 5 segundos.
- Clasificación de sonidos asociados a escenarios C-UAS (dron vs. ruido de fondo).
- Mecanismo de *wake* acústico con puerta que reduce el cómputo continuo (duty cycle declarado de 0,65).
- Ejecución en dispositivos de borde mediante ONNX Runtime.
- No se documentan capacidades de *tool calling*, agentes, razonamiento multi-paso ni multilingüismo, al no ser un modelo generativo de texto.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento (*thinking*).

## Casos de uso

- Vigilancia acústica perimetral en instalaciones críticas: el modelo puede desplegarse en sensores de bajo consumo que monitorizan audio continuamente y solo activan el análisis completo cuando la puerta de *wake* detecta un posible dron, reduciendo el gasto energético.
- Sistemas C-UAS de bajo coste: integración en plataformas de detección temprana de aeronaves no tripuladas en entornos urbanos o rurales, usando micrófonos distribuidos y clasificación local en el borde.
- Monitorización de espacios protegidos (aeropuertos, prisiones, infraestructuras energéticas): el clasificador filtra falsos positivos de ruido ambiental y reporta únicamente eventos acústicos compatibles con drones.
- Despliegue en hardware embebido: al estar en formato ONNX y orientado a *edge AI*, puede ejecutarse en dispositivos tipo Raspberry Pi, Jetson Nano o microcontroladores con acelerador, sin necesidad de GPU de centro de datos.
- Investigación en acústica de drones: sirve como línea base reproducible para comparar técnicas de detección y clasificación sobre el dataset `Tonic/unified-drone-acoustic-cuas`.
- Sistemas de alerta temprana en eventos multitudinarios: análisis local de audio en recintos para detectar aproximaciones de drones no autorizados y activar protocolos de seguridad.
- Integración en pipelines de defensa con procesamiento distribuido: cada nodo sensor ejecuta el modelo ONNX y envía solo alertas clasificadas a un centro de mando, reduciendo el ancho de banda necesario.

## Benchmarks y rendimiento

Resultados declarados por el autor en el *model-index* de la model card (no verificados):

| Métrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation | 0,9973 |
| wake_duty_cycle | windows_5s validation | 0,65 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de `heldout_wake_F1` igual a 0 indica que el modelo no generaliza la detección de *wake* en el conjunto de validación reservado, lo que supone una advertencia importante sobre su robustez fuera de la distribución de entrenamiento. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un clasificador de audio en ONNX, se espera un consumo muy bajo, pero no se especifican cifras.
- GPU recomendadas: no disponible. El formato ONNX y la orientación *edge AI* sugieren ejecución en CPU o aceleradores embebidos.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y similares mediante onnxruntime, pero no confirmado por el autor.
- Opciones de despliegue: onnxruntime (CPU/GPU), y potencialmente otros runtimes compatibles con ONNX (OpenVINO, TensorRT) previa conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de detección acústica de drones con licencia abierta y formato ONNX. La búsqueda web realizada no devolvió resultados relevantes sobre modelos de la misma categoría.

## Limitaciones y advertencias

- El valor `heldout_wake_F1 = 0` sugiere que la detección de *wake* no generaliza fuera del conjunto de validación, lo que compromete su uso en producción sin validación adicional.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El acceso al repositorio está restringido (*gated*): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se documentan sesgos conocidos, pero al ser un clasificador acústico puede presentar falsos positivos ante sonidos con firma espectral similar a un dron (motores, ventiladores, aspas).
- No se especifican limitaciones de idioma ni de contexto, al no ser un modelo lingüístico.
- Licencia Apache 2.0 permite uso comercial, pero el acceso restringido puede imponer condiciones adicionales de uso.
- No hay información sobre el tamaño del modelo, lo que dificulta estimar requisitos de despliegue.
- El repositorio tiene 0 descargas y 0 *likes*, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
