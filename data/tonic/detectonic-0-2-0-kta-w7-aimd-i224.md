# Tonic/detectonic-0.2.0-KTA-w7-AIMD-i224

## Resumen

detectonic-0.2.0-KTA-w7-AIMD-i224 es un clasificador de audio para deteccion acustica de drones en entornos de defensa antiaerea de bajo coste (C-UAS, counter-unmanned aerial systems). Lo desarrolla Tonic y deriva del modelo base Tonic/detectonic-0.2.0-KTA-w7-multih-i224 mediante cuantizacion, con el objetivo de ejecutarse en dispositivos de borde de muy baja potencia, incluyendo microcontroladores de la familia ESP32. El modelo combina una etapa de "wake" (deteccion de presencia de dron) con una etapa de clasificacion de sonido, y se distribuye en formato ONNX y TFLite para su despliegue con onnxruntime.

La variante concreta incorpora el sufijo AIMD (additive increase, multiplicative decrease), un esquema de control de umbral o de duty cycle que ajusta dinamicamente la sensibilidad del detector de wake para mantener un compromiso entre tasa de deteccion y consumo energetico. El sufijo w7 indica la ventana de analisis de 7 unidades (presumiblemente ventanas de audio de 5 s segun el conjunto de validacion declarado) e i224 hace referencia a la resolucion de entrada de 224, coherente con un front-end tipo espectrograma tratado como imagen.

El modelo es relevante porque aborda un caso de uso de seguridad con restricciones severas de computo: la deteccion acustica continua de drones en nodos alimentados por bateria o energia solar, donde el consumo en reposo es tan critico como la precision. Su licencia Apache 2.0 y su acceso restringido (gated) condicionan su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificacion de audio con etapa de wake y clasificador; arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 s segun el conjunto de validacion declarado |
| Tipos de cuantizacion | variante cuantizada del modelo base; esquemas exactos no disponibles |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. Por las etiquetas del repositorio (KTA, w7, gated, AIMD) y por el pipeline declarado de audio-classification, se trata de un modelo de clasificacion de audio con una compuerta de activacion (wake) seguida de un clasificador, disenado para operar sobre ventanas de 5 s. El sufijo i224 sugiere una entrada de 224, probablemente un espectrograma de 224x224, lo que permitiria reutilizar bloques convolucionales habituales en vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de RLHF o DPO; al ser un modelo de clasificacion, estos mecanismos no serian de aplicacion directa.

El entrenamiento se apoya en el dataset Tonic/unified-drone-acoustic-cuas-v2, segun la model card. La innovacion destacable es el mecanismo AIMD, que adapta el umbral de decision del detector de wake de forma adaptativa (incremento aditivo, decremento multiplicativo), analogo al control de congestion en redes. Este esquema permite mantener un duty cycle controlado del detector y reducir falsos positivos sostenidos en entornos con ruido de fondo variable. El modelo base es Tonic/detectonic-0.2.0-KTA-w7-multih-i224, del que esta version es una cuantizacion optimizada para borde.

## Capacidades

- Deteccion de presencia de dron (wake) sobre flujo de audio continuo.
- Clasificacion de sonido asociada a la ventana detectada, con etiquetas del dataset unificado.
- Operacion en dispositivos de borde de muy baja potencia, incluidos ESP32, gracias a los formatos ONNX y TFLite.
- Control adaptativo de umbral mediante AIMD para gestionar el compromiso deteccion/consumo.
- Inferencia por ventanas de 5 s, adecuada para procesamiento en tiempo casi real en nodos autonomos.
- Soporte de ejecucion con onnxruntime y con el runtime de TFLite.
- No dispone de tool calling, function calling, capacidades de agente ni generacion de texto: es un clasificador de audio puro.
- Capacidades multilingues no aplicables.

## Casos de uso

- Vigilancia perimetral de instalaciones criticas: el modelo se ejecuta en nodos acusticos distribuidos que solo despiertan al sistema de comunicaciones cuando detecta un dron, reduciendo el consumo y el ancho de banda frente a un streaming continuo de audio.
- Proteccion de infraestructuras energeticas: despliegue en subestaciones o parques eolicos con paneles solares, donde el bajo consumo del wake permite operacion autonoma durante meses.
- Seguridad en eventos multitudinarios: sensores acusticos desechables o de bajo coste alrededor del recinto que alertan de la presencia de drones no autorizados sin necesidad de radar.
- Monitorizacion de espacios naturales y lucha contra la caza furtiva: nodos remotos que detectan drones de vigilancia ilegal en reservas, con clasificacion de la ventana para descartar ruido de fauna.
- Investigacion en bioacustica y ecologia: reutilizacion del pipeline de wake y clasificacion para detectar eventos sonoros concretos en grabaciones largas, adaptando el umbral AIMD al ruido de fondo.
- Docencia y prototipado en sistemas embebidos: ejemplo completo de despliegue de un clasificador de audio cuantizado en ESP32 con ONNX/TFLite para asignaturas de edge AI.
- Complemento de sistemas C-UAS multimodales: fusion del score acustico con radar o RF para reducir falsos positivos en la capa de decision.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | Tonic/unified-drone-acoustic-cuas-v2, validacion windows_5s | 0.867 |
| wake_duty_cycle | Tonic/unified-drone-acoustic-cuas-v2, validacion windows_5s | 1 |
| heldout_wake_F1 | Tonic/unified-drone-acoustic-cuas-v2, validacion windows_5s | 0.400 |

El valor de wake_duty_cycle igual a 1 indica que el detector de wake permanece activo el 100 % del tiempo en la evaluacion, lo que sugiere que la configuracion AIMD no logro reducir el duty cycle en ese conjunto. El F1 en el conjunto heldout de wake (0.400) es notablemente inferior al F1 unificado (0.867), lo que apunta a una brecha de generalizacion en escenarios no vistos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0.0 GB) y el destino ESP32, el modelo es de pocos millones de parametros o menos.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes en servidor, cualquier GPU moderna es sobredimensionada.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU y microcontroladores.
- Opciones de despliegue: onnxruntime (CPU, ARM), TFLite Micro para ESP32, y potencialmente ejecucion en Raspberry Pi u otros SBC.
- Latencia y throughput estimados: no disponibles. La ventana de 5 s impone una granularidad temporal de decision de al menos ese orden.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda realizada. Los resultados web obtenidos no guardan relacion con el modelo (corresponden a una aplicacion medica, una bebida y una tienda de ropa). Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la automatizacion de pipelines.
- El F1 en el conjunto heldout de wake es 0.400, muy por debajo del 0.867 del conjunto unificado; la generalizacion a entornos acusticos no vistos es dudosa.
- El duty cycle declarado es 1, lo que cuestiona el beneficio energetico esperado del esquema AIMD en la evaluacion reportada.
- Riesgo de falsos positivos y negativos en entornos con ruido industrial, trafico o fauna; no se documentan tasas de error por categoria.
- Modelo de clasificacion binaria o multiclase sobre audio; no genera texto ni razona, por lo que no debe presentarse como un sistema C-UAS completo.
- Sesgos conocidos: no documentados; el dataset unificado puede no representar todas las geografias, tipos de dron ni condiciones meteorologicas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentacion sobre el dataset subyacente pueden imponer obligaciones adicionales al redistribuir.
- No apto como unica fuente de decision en aplicaciones de seguridad critica; requiere validacion en campo y fusion con otras modalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w7-AIMD-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w7-multih-i224
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Perfil del autor: https://huggingface.co/Tonic
- No se han encontrado papers, blogs ni repositorios adicionales en la busqueda web realizada.
