# Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s42

## Resumen

Detectonic 0.1.2 (variante KTA-w4, backbone SqueezeNet 1.1, semilla 42) es un modelo de clasificación de audio orientado a la detección acústica de drones en entornos de contramedidas a sistemas aéreos no tripulados (C-UAS). Lo desarrolla el usuario Tonic y se distribuye como un artefacto ONNX ejecutable mediante onnxruntime, lo que lo sitúa en la categoría de modelos de borde (edge AI) para despliegue en dispositivos con recursos limitados. El pipeline declarado es audio-classification y el modelo combina una tarea de activación acústica (wake) con una clasificación de sonido más fina.

El modelo es una cuantización de cuarta generación (w4) derivada del checkpoint previo detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, y se ha entrenado sobre el dataset Tonic/unified-drone-acoustic-cuas. Su relevancia actual radica en la detección temprana de drones mediante audio, un caso de uso sensible donde el coste computacional y el consumo energético importan tanto como la precisión, y donde un backbone compacto como SqueezeNet permite inferencia en hardware de bajo perfil.

La información pública disponible es escasa: el repositorio ocupa 0.0 GB, no registra descargas ni likes, y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. No se han publicado detalles sobre la composición exacta del dataset, el proceso de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.1 (backbone), exportada a ONNX; tarea de wake + clasificación de audio |
| Parametros totales | no disponible (SqueezeNet 1.1 tiene ~1,24 M de parametros en su configuracion estandar; el dato exacto del checkpoint no se ha publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventanas de 5 s segun el dataset de validacion) |
| Tipos de cuantizacion | w4 (cuantizacion de 4 bits); el modelo base era w3 |
| Idiomas soportados | no disponible (la tarea es acustica, no linguistica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se apoya en SqueezeNet 1.1, una red convolucional compacta disenada para minimizar el numero de parametros mediante modulos fire (convoluciones 1x1 seguidas de expansiones 1x1 y 3x3). Sobre este backbone, el modelo implementa dos cabezas funcionales segun los tags y el model-index: una etapa de activacion acustica (wake) que decide si merece la pena procesar la ventana de audio, y una clasificacion de sonido propiamente dicha. El pipeline de Hugging Face es audio-classification.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, con ventanas de 5 segundos en la particion de validacion windows_5s. No se han publicado el numero de tokens, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado adicionales, RLHF o DPO; en un modelo de clasificacion de audio estos ultimos no serian de aplicacion directa. La innovacion tecnica destacable es la cuantizacion agresiva a 4 bits (w4) manteniendo el formato ONNX para inferencia en borde, junto con el esquema de activacion por duty cycle que reduce el computo medio al no procesar continuamente todas las ventanas.

## Capacidades

- Clasificacion de audio para deteccion de drones (deteccion de presencia y clasificacion de sonido asociado).
- Activacion acustica (wake) con control de duty cycle: la etapa de wake filtra ventanas antes de la clasificacion completa.
- Inferencia en borde mediante ONNX Runtime, sin dependencia de frameworks de deep learning pesados.
- Ejecucion con cuantizacion de 4 bits, adecuada para dispositivos con memoria y potencia limitadas.
- Orientado a escenarios C-UAS (contramedidas a sistemas aereos no tripulados).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking.
- Capacidades multilingues: no aplica ni estan documentadas.

## Casos de uso

- Vigilancia perimetral en instalaciones criticas: el modelo se ejecutaria en nodos de audio distribuidos para detectar la firma acustica de drones cerca de aeropuertos, subestaciones o plantas industriales, activando alertas cuando la etapa de wake supera el umbral.
- Proteccion de infraestructuras C-UAS: integrado en un sistema de contramedidas, el modelo aporta la senal de deteccion temprana que dispara sensores opticos o de radiofrecuencia, reduciendo el consumo al no mantener activos esos sensores de forma continua.
- Dispositivos de borde con bateria: gracias a la cuantizacion w4 y al esquema de duty cycle, puede desplegarse en microcontroladores o SBCs con aceleracion ONNX, con un consumo medio bajo al procesar solo ventanas candidatas.
- Monitorizacion de espacios protegidos: deteccion de vuelos no autorizados sobre reservas naturales o zonas de exclusión aerea, usando microfonos de bajo coste y el modelo como primer filtro.
- Analitica de ruido urbano con componente de seguridad: clasificacion de eventos acusticos en ciudades, separando la firma de dron de otros ruidos antropogenicos para estudios de contaminacion acustica y seguridad.
- Investigacion en deteccion acustica: punto de partida reproducible (semilla 42, licencia Apache 2.0) para experimentar con cuantizacion w4 frente a w3 y medir el impacto en F1 y duty cycle.
- Despliegue en pasarelas IoT: ejecucion del grafo ONNX en gateways industriales que agreguen senal de varios microfonos y apliquen la clasificacion en local antes de enviar eventos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| unified_val_F1 | 0.9967 | windows_5s validation |
| wake_duty_cycle | 0.6482 | windows_5s validation |
| heldout_wake_F1 | 0 | windows_5s validation |

El valor de heldout_wake_F1 igual a 0 es llamativo y sugiere que la etapa de wake no generaliza fuera de la distribucion de validacion, o que la metrica no se calculo correctamente. El duty cycle de 0.6482 indica que la etapa de wake deja pasar aproximadamente el 65 % de las ventanas a la clasificacion completa. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del backbone SqueezeNet 1.1 y la cuantizacion w4, el modelo deberia ocupar del orden de unos pocos megabytes en memoria, aunque el dato exacto no se ha publicado.
- GPU recomendadas: no disponible; el modelo esta pensado para inferencia en CPU y aceleradores de borde mediante ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido del backbone y la cuantizacion a 4 bits, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (libreria declarada), con posibilidad de ejecucion en CPU, GPU o aceleradores compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio modelo base detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 (cuantizacion w3) seria el punto de comparacion natural, pero no se han publicado sus metricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| detectonic-0.1.2-KTA-w4-squeezenet1_1-s42 | no disponible (SqueezeNet 1.1) | no aplica | apache-2.0 | gated |
| detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 | no disponible (SqueezeNet 1.1) | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar su uso en produccion o en investigacion automatizada.
- El valor heldout_wake_F1 = 0 sugiere un fallo de generalizacion de la etapa de wake; debe validarse en el dominio objetivo antes de confiar en el modelo.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false).
- No se ha documentado la composicion del dataset de entrenamiento, por lo que se desconocen sesgos acusticos (tipos de dron, condiciones ambientales, ruido de fondo).
- Riesgo de falsos positivos y negativos en entornos con ruido intenso o sonidos similares a drones; el duty cycle de 0.6482 implica que una fraccion relevante de ventanas pasa a clasificacion completa, con el coste asociado.
- Modelo de clasificacion de audio: no genera texto, no soporta tool calling ni razonamiento, y no debe presentarse como un LLM.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentacion sobre el dataset pueden imponer obligaciones adicionales que conviene revisar.
- No se han publicado idiomas soportados ni requisitos de hardware oficiales; cualquier estimacion de despliegue debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web; los resultados obtenidos corresponden a entidades no relacionadas (Tonic App, agua tonica, boutique y cocteleria).
