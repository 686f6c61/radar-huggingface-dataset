# Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s42-i160

## Resumen

Detectonic 0.1.2 KTA w4 es un clasificador de audio de tipo CNN (SqueezeNet 1.1) entrenado para deteccion acustica de drones en entornos de sistemas anti-UAS (counter-UAS, C-UAS). Lo desarrolla el usuario Tonic y forma parte de una familia de variantes "detectonic" que combinan una etapa de wake acustico (deteccion de presencia de dron) con clasificacion de sonido. Esta version concreta parte del modelo 0.1.1 KTA w3 y aplica una cuantizacion w4 (pesos de 4 bits) con semilla 42 y una entrada de 160 (i160), empaquetada para despliegue en edge (ONNX Runtime y TFLite).

El modelo resuelve el problema de detectar y clasificar ruido de dron en dispositivos de muy bajos recursos, como un ESP32, sin depender de la nube. Su relevancia esta en el nicho C-UAS: procesamiento local de audio con latencia declarada de aproximadamente 1 segundo en ESP32-S3, lo que permite wake-on-drone en sensores distribuidos. No es un modelo de lenguaje: es una red convolucional de clasificacion de audio.

La informacion publica es escasa. El repositorio figura con 0 GB y 0 descargas, el acceso es restringido (gated) y la model card no esta incluida en la informacion proporcionada. Los datos disponibles se limitan a etiquetas, metadatos y al model-index con metricas declaradas por el autor, no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.1 (clasificacion de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion por ventanas de audio de 5 s) |
| Tipos de cuantizacion | w4 (pesos de 4 bits); variante derivada de un modelo w3 |
| Idiomas soportados | no disponible (audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (runtime: onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura es SqueezeNet 1.1, una CNN compacta disenada para inferencia en dispositivos con recursos limitados, adaptada aqui a clasificacion de audio. El pipeline declarado en las etiquetas combina una etapa de "acoustic wake" (deteccion de presencia de dron) con clasificacion de sonido, bajo el nombre KTA (wake) y la variante w4. El modelo base es Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, del que esta version es una cuantizacion adicional a 4 bits con semilla 42 y entrada 160.

Los datos de entrenamiento no estan detallados en la informacion disponible; el dataset asociado es Tonic/unified-drone-acoustic-cuas. La validacion declarada usa "windows_5s", lo que sugiere ventanas de audio de 5 segundos. No se especifican numero de tokens, composicion del dataset ni si hubo ajuste fino con RLHF/DPO (no aplicable a clasificacion de audio). La innovacion destacable es la orientacion a despliegue edge: cuantizacion agresiva a 4 bits y exportacion a ONNX/TFLite para microcontroladores.

## Capacidades

- Clasificacion de audio para deteccion de drones (drone detection) en el dominio C-UAS.
- Etapa de wake acustico: deteccion de presencia de dron antes de la clasificacion completa.
- Clasificacion de sonido asociada a la ventana de audio (windows_5s).
- Inferencia en edge: exportacion a ONNX y TFLite, con soporte declarado para ESP32.
- Baja huella: cuantizacion w4 para reducir memoria y computo.
- No soporta tool calling, agentes, generacion de texto ni vision (es un clasificador de audio, no un LLM).
- Capacidades multilingues: no aplica.

## Casos de uso

- Vigilancia perimetral anti-dron: el modelo se ejecuta en nodos ESP32-S3 distribuidos para detectar ruido de dron y activar alertas locales, con latencia declarada de ~1 s.
- Wake-on-drone en sensores de bajo consumo: la etapa de wake permite mantener el dispositivo en modo dormido hasta detectar indicios acusticos, ahorrando energia.
- Monitorizacion de infraestructuras criticas (aeropuertos, plantas industriales): clasificacion continua de audio ambiental para identificar intrusiones de drones.
- Red de sensores acusticos en malla: multiples dispositivos edge que reportan detecciones y permiten triangulacion aproximada.
- Filtrado previo en pipelines de seguridad: usar la salida del clasificador como disparador para activar camaras o sistemas de mayor coste.
- Investigacion en C-UAS y datasets acusticos: el modelo sirve como baseline ligero para comparar tecnicas de deteccion y cuantizacion en edge.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| unified_val_F1 (windows_5s validation) | 0.9967 |
| wake_duty_cycle | 0.6482 |
| heldout_wake_F1 | 0 |
| latency_ms_esp32_s31 | 1017.8 |

Nota: el valor de heldout_wake_F1 igual a 0 indica que el modelo no generaliza la etapa de wake a datos no vistos, un caveat importante. No se incluyen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo SqueezeNet cuantizado a 4 bits, la huella es muy reducida y cabe en dispositivos edge.
- GPU recomendadas: no aplica para el caso de uso principal; puede ejecutarse en CPU y microcontroladores.
- Cabe en consumer GPU: si, con margen amplio (no se dispone de cifras exactas).
- Opciones de despliegue: ONNX Runtime, TFLite; soporte declarado para ESP32.
- Latencia: ~1017.8 ms en ESP32-S3 segun el autor (no verificado). Throughput no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Comparativa: no disponible.

## Limitaciones y advertencias

- El acceso al modelo es restringido (gated): requiere aceptar condiciones en Hugging Face.
- El valor heldout_wake_F1 = 0 sugiere fallo de generalizacion de la etapa de wake en datos no vistos; conviene validar antes de produccion.
- Metricas declaradas por el autor y no verificadas; el repositorio muestra 0 descargas y 0 likes, sin evidencia de uso externo.
- Model card no disponible en la informacion proporcionada; faltan detalles de entrenamiento, composicion del dataset y sesgos.
- Riesgo de falsos positivos/negativos en entornos con ruido acustico no representado en el dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling).

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s42-i160
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo (los resultados corresponden a entidades no relacionadas).
