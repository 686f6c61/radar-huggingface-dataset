# Tonic/detectonic-0.1.1-KTA-w3-mobilenet_v3_small-s42

## Resumen

Detectonic 0.1.1 KTA w3 es un clasificador de audio especializado en la deteccion de drones (C-UAS, counter-unmanned aircraft systems) y en la clasificacion de eventos acusticos de despertar (wake). Lo desarrolla Tonic y se distribuye como modelo derivado del checkpoint base `Tonic/detectonic-0.1.0-KTA`, sobre el que se aplica una cuantizacion w3 (pesos de 3 bits) y una arquitectura de backbone MobileNetV3-Small. El modelo esta pensado para inferencia en el borde (edge AI) mediante ONNX Runtime, no para generacion de texto.

La relevancia practica del modelo es acotada: no es un LLM ni un modelo multimodal general, sino un detector acustico binario/multiclase de baja latencia y bajo coste computacional, orientado a sistemas de vigilancia pasiva que deben funcionar en dispositivos con recursos limitados. Su licencia Apache 2.0 permite uso comercial, aunque el acceso esta restringido en Hugging Face (gated) y requiere aceptar las condiciones del autor.

El checkpoint se publico el 30 de noviembre de 2026 y su tamano de repositorio es practicamente nulo (0.0 GB), lo que sugiere que los pesos pueden no estar materializados en el repositorio o que se sirven de forma externa; conviene verificar la disponibilidad real de los ficheros antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (backbone convolucional) con cuantizacion w3; pipeline de audio-classification |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 5 s en validacion) |
| Tipos de cuantizacion | w3 (3 bits), formato ONNX |
| Idiomas soportados | no disponible (modelo acustico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3-Small como extractor de caracteristicas sobre representaciones de audio, con una cabeza de clasificacion para la tarea de deteccion de despertar (wake) y clasificacion de sonido. La variante publicada aplica una cuantizacion de 3 bits (w3) sobre el checkpoint base `detectonic-0.1.0-KTA`, lo que reduce drasticamente el peso del modelo a costa de una perdida de precision que se refleja en las metricas declaradas (especialmente en el F1 de wake en datos held-out, de 0.5).

El entrenamiento se realizo sobre el dataset `Tonic/unified-drone-acoustic-cuas`, con validacion sobre ventanas de 5 segundos. No se dispone de informacion sobre el numero de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en un clasificador acustico). La innovacion principal es la combinacion de un backbone ligero con cuantizacion agresiva para despliegue en el borde.

## Capacidades

- Clasificacion de audio binaria/multiclase para deteccion de drones (C-UAS).
- Deteccion de eventos acusticos de despertar (wake) con umbral configurable.
- Inferencia en el borde mediante ONNX Runtime, sin dependencias de GPU.
- Bajo coste computacional gracias al backbone MobileNetV3-Small y cuantizacion w3.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Vigilancia perimetral antridron: el modelo se ejecuta en un microcontrolador o SBC con microfono y clasifica ventanas de 5 s para alertar de la presencia de drones en tiempo real, gracias a su bajo coste y formato ONNX.
- Monitorizacion de infraestructuras criticas: despliegue en aeropuertos, plantas industriales o prisiones para detectar aproximaciones de UAV mediante analisis acustico continuo.
- Sistemas de despertar de bajo consumo: uso como etapa wake en un pipeline de audio que activa un modelo mayor solo cuando detecta un evento relevante, reduciendo el consumo energetico.
- Seguridad en eventos multitudinarios: sensores acusticos distribuidos que reportan actividad de drones a un panel central mediante MQTT o similar.
- Investigacion en C-UAS: banco de pruebas para comparar tecnicas de cuantizacion agresiva (w3) frente a variantes de mayor precision sobre el mismo dataset.
- Integracion en drones contras: sistemas embarcados que combinan este clasificador con otros sensores (RF, radar) para fusion de decisiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| unified_val_F1 | 0.9985 | No |
| wake_duty_cycle | 0.772 | No |
| heldout_wake_F1 | 0.5 | No |

El F1 de validacion unificada es muy alto (0.9985), pero el F1 de wake en datos held-out cae a 0.5, lo que indica una generalizacion limitada en esa subtarea. El duty cycle de wake es 0.772.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU y aceleradores de borde (NPU, DSP).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes, cualquier GPU moderna con soporte ONNX Runtime (p. ej. RTX 4090, A100) acelera la inferencia.
- Cabe en GPU de consumo: si, y tambien en dispositivos sin GPU (Raspberry Pi, Coral, MCU con ONNX Runtime Micro).
- Opciones de despliegue: ONNX Runtime (principal), ONNX Runtime Web, ONNX Runtime Mobile; no se indica soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede mencionar como referencia el checkpoint base `Tonic/detectonic-0.1.0-KTA` (mayor precision, mayor tamano) y la variante sin cuantizar del mismo autor, pero no hay datos publicos de rendimiento para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| detectonic-0.1.1-KTA-w3 | no disponible | ventanas 5 s | Apache 2.0 | gated |
| detectonic-0.1.0-KTA (base) | no disponible | no disponible | Apache 2.0 | no disponible |
| Alternativas C-UAS acusticas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El F1 de wake en datos held-out es 0.5, lo que indica riesgo elevado de falsos negativos/positivos en escenarios no vistos.
- La cuantizacion w3 (3 bits) degrada la precision frente al checkpoint base; no se recomienda para aplicaciones criticas sin validacion adicional.
- El modelo es un clasificador acustico, no un LLM: no genera texto, no razona y no soporta instrucciones.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face; el uso comercial esta permitido por licencia Apache 2.0, pero conviene revisar los terminos del autor.
- El repositorio tiene 0.0 GB, lo que puede indicar que los pesos no estan disponibles o se sirven externamente.
- No hay informacion sobre sesgos, composicion del dataset ni dominios de aplicacion fuera del dataset de validacion.
- No apto para tareas multilingues ni de procesamiento de lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-mobilenet_v3_small-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado papers, blogs o demos adicionales en la busqueda web.
