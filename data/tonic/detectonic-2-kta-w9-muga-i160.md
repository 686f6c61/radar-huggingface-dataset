# Tonic/detectonic-2-KTA-w9-MUGA-i160

## Resumen

detectonic-2-KTA-w9-MUGA-i160 es un clasificador de audio para deteccion acustica de drones y activacion por palabra clave (wake), desarrollado por Tonic dentro de la familia detectonic. El modelo resuelve el problema de la deteccion temprana de UAV en entornos de contramedidas (C-UAS) mediante un pipeline de dos etapas: una etapa de wake que decide cuando muestrear la senal acustica y una etapa de clasificacion que identifica la presencia y categoria de dron. La variante w9 hace referencia a una ventana de deteccion de 9 unidades temporales, MUGA al bloque de atencion con compuerta (gated attention) y i160 al tamano de entrada de 160.

El modelo es una evolucion del checkpoint base Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, sobre el que se aplica una arquitectura ligera con compuerta MUGA y se exporta a ONNX y TFLite para despliegue en dispositivos de borde, incluyendo ESP32. Esta orientado a inferencia de baja potencia en microcontroladores y SoCs empotrados, no a servidores de gran escala.

Su relevancia actual radica en la combinacion de deteccion acustica C-UAS con un esquema de wake que reduce el ciclo de trabajo del muestreo, lo que permite operar de forma continua en hardware con presupuesto energetico muy limitado. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera derivada de SqueezeNet 1.1 con bloque de atencion con compuerta (MUGA) y etapa de wake |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de audio; ventana de inferencia w9) |
| Tipos de cuantizacion | exportado a ONNX y TFLite; cuantizacion concreta no disponible |
| Idiomas soportados | no disponible (modelo acustico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (runtime onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone SqueezeNet 1.1 (heredado del checkpoint base detectonic-0.1.1-KTA-w3-squeezenet1_1-s7), sobre el que se anade un bloque MUGA (atencion con compuerta) y una etapa de wake que decide si la ventana acustica debe procesarse por el clasificador completo. La variante w9 define la ventana de deteccion y i160 el tamano de entrada espectral. El modelo se distribuye como grafo ONNX y TFLite, lo que sugiere un proceso de exportacion y posible cuantizacion para despliegue en ESP32 y otros dispositivos de borde.

El entrenamiento utiliza los datasets Tonic/unified-drone-acoustic-cuas-v2 y Tonic/unified-drone-acoustic-cuas-v2p1, orientados a deteccion acustica de drones en escenarios C-UAS. No se dispone de informacion sobre el numero de tokens o muestras, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables en un clasificador de audio). La innovacion tecnica destacable es el esquema de wake con compuerta, que permite reducir el ciclo de trabajo del muestreo acustico manteniendo la sensibilidad de deteccion.

## Capacidades

- Clasificacion de audio para deteccion de drones (presencia y categoria) en ventanas de 5 segundos.
- Etapa de wake que decide cuando activar el clasificador completo, reduciendo consumo energetico.
- Deteccion de palabras clave acusticas (wake) con umbral configurable.
- Inferencia en dispositivos de borde: exportacion ONNX y TFLite, con soporte declarado para ESP32.
- Pipeline de dos etapas (wake + clasificacion) integrable en sistemas C-UAS.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues no aplicables (modelo acustico, no linguistico).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Deteccion temprana de drones en perimetro: el modelo procesa ventanas acusticas de 5 segundos y activa alertas cuando detecta patrones de UAV, adecuado para vigilancia de instalaciones criticas.
- Sensores C-UAS de bajo consumo: la etapa de wake con ciclo de trabajo reducido permite desplegar nodos acusticos alimentados por bateria o energia solar en campo.
- Vigilancia de infraestructuras: integracion en torres de monitorizacion con ESP32 para deteccion continua de UAV en aeropuertos, plantas industriales o fronteras.
- Sistemas de alerta temprana en eventos: despliegue en dispositivos de borde para detectar drones no autorizados en recintos con alta afluencia.
- Investigacion en acustica C-UAS: base para experimentos de clasificacion de drones con datasets unificados v2 y v2p1, replicables en ONNX/TFLite.
- Prototipado en hardware empotrado: uso de los grafos ONNX y TFLite para validar pipelines de wake + clasificacion en microcontroladores antes de pasar a produccion.
- Monitorizacion de ruido ambiental con deteccion selectiva: el wake permite filtrar eventos acusticos relevantes y reducir el volumen de datos transmitidos.

## Benchmarks y rendimiento

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0.819 |
| wake_duty_cycle | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 1 |
| heldout_wake_F1 | Tonic/unified-drone-acoustic-cuas-v2p1 (windows_5s validation) | 0.4 |

Los resultados son los declarados por el autor en el model-index de la model card y no estan verificados de forma independiente. El valor wake_duty_cycle = 1 indica que la etapa de wake se activa en todas las ventanas evaluadas, lo que sugiere un umbral poco selectivo en la validacion. El heldout_wake_F1 de 0.4 es notablemente inferior al F1 unificado, lo que apunta a una brecha de generalizacion en el conjunto retenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion en CPU y aceleradores de borde, no en GPU.
- GPU recomendadas: no aplica; el despliegue previsto es en ESP32 y SoCs empotrados mediante ONNX Runtime o TFLite.
- Cabe en GPU consumer: si, pero su uso objetivo es hardware de borde, no GPU.
- Opciones de despliegue: ONNX Runtime, TFLite, y runtimes empotrados compatibles con ESP32.
- Latencia y throughput estimados: no disponibles; dependen del dispositivo de borde y de la ventana w9.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-2-KTA-w9-MUGA-i160 | no disponible | no aplica (ventana w9) | 0.819 | Apache 2.0 | Restringido (gated) |
| detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 (base) | no disponible | no aplica | no disponible | Apache 2.0 | no disponible |
| Alternativas C-UAS acusticas publicas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicos de modelos comparables de deteccion acustica de drones con los que contrastar parametros, contexto y rendimiento. La comparativa con el checkpoint base no puede completarse porque no se han publicado sus metricas en la informacion disponible.

## Limitaciones y advertencias

- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- El F1 en el conjunto retenido de wake (0.4) es bajo, lo que indica riesgo de falsos negativos en la etapa de activacion.
- El ciclo de trabajo de wake = 1 en validacion sugiere que el umbral de activacion puede no estar bien calibrado y que el ahorro energetico en produccion podria no materializarse.
- No se han publicado datos sobre sesgos acusticos, robustez frente a ruido ambiental ni rendimiento en condiciones de viento o interferencias.
- Riesgo de alucinacion no aplicable (clasificador), pero si riesgo de falsos positivos y negativos en la deteccion.
- Modelo acustico: no soporta idiomas ni texto; no debe evaluarse con metricas linguisticas.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated anade una capa de condiciones que debe revisarse antes de integrar en producto.
- No se dispone de informacion sobre el numero de parametros, la composicion del dataset ni el proceso de cuantizacion, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-2-KTA-w9-MUGA-i160
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset v2: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Dataset v2p1: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2p1
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
