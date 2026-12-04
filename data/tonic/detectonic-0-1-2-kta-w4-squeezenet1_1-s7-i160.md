# Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s7-i160

## Resumen

Detectonic 0.1.2 KTA w4 es un modelo de clasificacion de audio orientado a la deteccion acustica de drones y a la activacion por palabra clave (wake word) en dispositivos de borde. Lo desarrolla el usuario Tonic y se distribuye bajo licencia Apache 2.0 en Hugging Face, con acceso restringido (gated). Se trata de la cuarta iteracion de una familia de modelos derivados de una arquitectura SqueezeNet 1.1 adaptada a espectrogramas de audio, cuantizada a 4 bits (w4) para su despliegue en microcontroladores como el ESP32 (variante S3), dentro de un caso de uso de sistemas contra drones (C-UAS).

El modelo resuelve el problema de ejecutar clasificacion acustica en tiempo real en hardware de muy baja potencia, donde no es viable un modelo de audio convencional. Para ello combina una red convolucional ligera (SqueezeNet 1.1), una ventana de analisis de 5 segundos y una etapa de activacion (wake) que decide cuando despertar el clasificador completo, reduciendo el consumo energetico. El identificador incluye los sufijos w4 (pesos de 4 bits), s7 (probablemente stride o paso de ventana) e i160 (probablemente entrada de 160 muestras o dimension de feature).

Es relevante ahora porque los sistemas C-UAS de bajo coste y las aplicaciones de seguridad perimetral demandan deteccion acustica embebida, y este modelo apunta a ese nicho con un formato ONNX/TFLite listo para edge. No obstante, la informacion publica es muy escasa y el propio model-index declara un F1 de 0 en el conjunto heldout de wake, lo que exige cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (SqueezeNet 1.1 adaptada a clasificacion de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 s (windows_5s) |
| Tipos de cuantizacion | 4 bits (w4) sobre el modelo base w3; formatos ONNX y TFLite |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (libreria onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se basa en SqueezeNet 1.1, una CNN compacta disenada originalmente para vision y aqui reutilizada sobre representaciones tiempo-frecuencia del audio. El modelo parte de la version 0.1.1 KTA w3 (3 bits) y aplica una cuantizacion adicional a 4 bits, lo que sugiere un proceso iterativo de compresion orientado a reducir el peso y el coste computacional en el ESP32 S3. La etiqueta "KTA" y "gated" en los tags apuntan a una etapa de activacion condicionada (wake) que filtra el audio antes de ejecutar la clasificacion completa.

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, con validacion sobre ventanas de 5 segundos (windows_5s validation). No se dispone de informacion sobre el numero de tokens, horas de audio, composicion del dataset ni sobre el uso de tecnicas de ajuste fino como RLHF o DPO, que en un modelo de clasificacion de audio no serian aplicables en su forma habitual. Tampoco se detalla si hubo destilacion, aumento de datos o entrenamiento especifico para el dominio C-UAS mas alla de lo que sugiere el nombre del dataset.

## Capacidades

- Clasificacion de audio en dos etapas: activacion por wake word o evento acustico y clasificacion posterior de la senal.
- Deteccion acustica de drones (C-UAS) en ventanas de 5 segundos.
- Inferencia en dispositivos de borde: el model-index declara una latencia de 1037,2 ms en ESP32 S3.
- Exportacion a ONNX y TFLite, compatible con onnxruntime y con runtimes de microcontrolador.
- Cuantizacion agresiva a 4 bits para minimizar huella de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingues: no aplica (audio no linguistico).

## Casos de uso

- Deteccion perimetral de drones en instalaciones criticas: el modelo puede ejecutarse en nodos ESP32 S3 distribuidos por el perimetro y emitir una alerta cuando la etapa de wake detecta una firma acustica compatible con un dron, con una latencia declarada de aproximadamente 1 segundo.
- Vigilancia de espacios protegidos con bajo consumo: la etapa de activacion (wake) reduce el duty cycle al 65,08 % declarado, lo que permite alimentar los nodos con bateria o paneles solares en despliegues prolongados.
- Complemento a sensores radar o RF en sistemas C-UAS: al ser un sensor pasivo y de bajo coste, aporta una capa de confirmacion acustica que reduce falsos positivos de otros sensores.
- Monitorizacion de aeropuertos o zonas de exclusión aerea: despliegue de una malla de sensores acusticos que clasifican eventos en ventanas de 5 segundos y envian solo las detecciones positivas a un servidor central.
- Investigacion en clasificacion de audio embebida: sirve como referencia para estudiar el impacto de la cuantizacion a 4 bits en tareas de audio con SqueezeNet sobre microcontroladores.
- Prototipado de wake words acusticas personalizadas: la arquitectura de dos etapas puede reutilizarse para activar otros eventos sonoros en dispositivos de bajo consumo, aunque requeriria reentrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 unificado de validacion | 0,9948 | windows_5s validation |
| Duty cycle de wake | 0,6508 | windows_5s validation |
| F1 de wake en heldout | 0 | heldout |
| Latencia en ESP32 S3 | 1037,2 ms | dispositivo |

El F1 de 0 en el conjunto heldout de wake es una senal de alarma: sugiere que la etapa de activacion no generaliza fuera de los datos de validacion, o que la metrica se calculo de forma que no refleja el rendimiento real. El F1 unificado de 0,9948 debe interpretarse con cautela al no estar verificado y al proceder del propio autor.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU y microcontroladores, no en GPU.
- GPU recomendadas: no aplica para el caso de uso objetivo; para pruebas en servidor bastaria cualquier GPU moderna, pero no se han publicado requisitos.
- Compatibilidad con GPU de consumo: tecnicamente si, pero el modelo esta optimizado para edge.
- Despliegue: onnxruntime, TFLite, y potencialmente runtimes para ESP32 S3; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia: 1037,2 ms declarados en ESP32 S3; throughput no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La busqueda web no devolvio resultados relevantes (los resultados se refieren a una aplicacion medica, agua tonica y una marca de ropa, sin relacion con el modelo). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- El F1 de wake en el conjunto heldout es 0 segun el propio model-index; no hay evidencia de que la etapa de activacion generalice.
- El F1 unificado de 0,9948 no esta verificado y procede del autor; no debe tomarse como garantia de rendimiento en produccion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Informacion publica muy escasa: no se detallan parametros, dataset, composicion de entrenamiento ni sesgos.
- Riesgo de falsos positivos y negativos en entornos acusticos ruidosos no evaluado.
- Modelo especifico para deteccion de drones y wake words; no es un modelo generativo ni multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente impide verificar la procedencia y los derechos de los datos de entrenamiento.
- La latencia de 1037,2 ms en ESP32 S3 puede ser excesiva para aplicaciones de respuesta inmediata.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-squeezenet1_1-s7-i160
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se encontraron papers, blogs, repositorios ni demos adicionales en la busqueda web.
