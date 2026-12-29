# Srinjoy99/sensation-detector-nano

## Resumen

SENSATION Detector Nano es un modelo de deteccion de objetos en tiempo real, un fine-tuning de D-FINE nano (3.990.261 parametros) orientado a accesibilidad para personas ciegas o con baja vision. Lo desarrolla Srinjoy99 como componente del proyecto SENSATION, una aplicacion gratuita de asistencia por voz que describe el entorno al usuario.

El modelo amplia las clases del D-FINE nano original (entrenado sobre COCO) hasta 376 categorias, incorporando once clases criticas para la navegacion que los modelos publicos de D-FINE no reconocen: puertas, escaleras, escaleras mecanicas, pasos de cebra, bordillos, postes, bolardos, troncos de arbol, pasamanos, barreras y ascensores. Ademas se reentrena para mantener el rendimiento en resoluciones bajas (416x416 y 512x512), relevantes en dispositivos lentos.

Es relevante porque combina un detector muy ligero (4 millones de parametros, apto para inferencia en CPU via ONNX Runtime) con clases especificas de navegacion peatonal, un nicho que los detectores genericos de proposito general no cubren. La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con distribucion de refinamiento de cajas; ver seccion de arquitectura) |
| Parametros totales | 3.990.261 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje; resolucion de entrada 416x416, 512x512 o 640x640) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `ustc-community/dfine-nano-coco`, un D-FINE nano de 4 millones de parametros. D-FINE es una familia de detectores de objetos basados en transformer que refina las cajas predichas mediante una distribucion de probabilidad (Fine-grained Distribution Refinement), en lugar de regresar directamente coordenadas. El modelo base esta entrenado sobre COCO.

El fine-tuning amplia el espacio de clases hasta 376 categorias, incluyendo las once clases de navegacion mencionadas. El autor indica que el publico D-FINE no conoce esas once clases, por lo que el ajuste se realizo sobre datos adicionales que incluyen esas categorias. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un detector). Tampoco se detalla si se aplico destilacion o decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes con 376 clases distintas, entre ellas once clases de navegacion peatonal (puertas, escaleras, escaleras mecanicas, pasos de cebra, bordillos, postes, bolardos, troncos de arbol, pasamanos, barreras y ascensores).
- Deteccion en tiempo real sobre imagenes de entrada a resolucion 416x416, 512x512 y 640x640.
- Inferencia con transformers (`pipeline("object-detection")`) o con ONNX Runtime sin dependencia de PyTorch.
- Pensado para ejecucion en dispositivos con pocos recursos, segun el autor.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni vision-lenguaje.
- No es un modelo multimodal ni de lenguaje: solo salida de cajas y etiquetas.

## Casos de uso

- Asistente de navegacion para personas ciegas: el modelo detecta puertas, escaleras, pasos de cebra y postes en la imagen de camara y genera avisos de proximidad; se integra en la app SENSATION, que ya existe en el repositorio del autor.
- Deteccion de obstaculos en interiores: reconoce puertas, escaleras y ascensores, util en aplicaciones de movilidad asistida en edificios.
- Procesamiento en dispositivos de bajo consumo: la variante ONNX permite ejecutar la inferencia en CPU, sin GPU, con resolucion 416x416, lo que encaja en moviles o miniordenadores.
- Analisis de imagenes urbanas para accesibilidad: el modelo etiqueta bordillos, pasamanos y barreras en fotografias de calles, util en auditorias de accesibilidad.
- Componente de un pipeline de vision para robots o drones de reparto: deteccion en tiempo real de peatones, coches, mobiliario urbano y obstaculos a baja resolucion.
- Prototipado rapido en investigacion: el modelo es pequeno y Apache 2.0, por lo que se puede reentrenar o comparar con D-FINE nano en experimentos de deteccion con clases personalizadas.

## Benchmarks y rendimiento

Resultados sobre 1.704 imagenes de calle de Open Images (AP@0.5 medio sobre las nueve clases de person a fire hydrant):

| Entrada | D-FINE nano (base) | Este modelo |
|---|---:|---:|
| 640 x 640 | 80.3 | 80.3 |
| 512 x 512 | 77.8 | 79.6 |
| 416 x 416 | 72.4 | 78.5 |

Resultados por clase a 640 x 640 (solo clases con al menos 40 cajas en test):

| Clase | Cajas en test | D-FINE nano | Este modelo |
|---|---:|---:|---:|
| person | 1.922 | 75.3 | 76.3 |
| car | 1.053 | 66.9 | 72.3 |
| bus | 221 | 90.6 | 87.2 |
| truck | 206 | 78.3 | 78.2 |
| bicycle | 263 | 64.9 | 73.7 |
| motorcycle | 249 | 85.2 | 81.4 |
| traffic light | 225 | 66.7 | 63.7 |
| stop sign | 46 | 95.2 | 89.8 |
| fire hydrant | 74 | 100.0 | 100.0 |
| traffic sign | 210 | – | 58.0 |
| street light | 385 | – | 40.4 |
| trash can | 136 | – | 91.7 |
| wheelchair | 356 | – | 72.3 |
| table | 54 | 14.8 | 35.4 |
| door | 244 | – | 48.0 |
| stairs | 133 | – | 50.1 |

– indica que el modelo publico no conoce esa clase.

Resultados sobre las clases nuevas (conjunto de validacion de Open Images, umbral 50%):

| Clase | Imagenes con / sin la clase | Found | False alarm | AUC |
|---|---:|---:|---:|---:|
| pole | 74 / 50 | 85% | 28% | 85 |
| crosswalk | 47 / 91 | 57% | 8% | 81 |
| escalator | 55 / 45 | 58% | 20% | 78 |
| curb | 83 / 62 | 53% | 11% | 79 |
| handrail | 91 / 49 | 53% | 20% | 65 |
| door | 51 / 22 | 41% | 9% | 63 |
| barrier | 157 / 70 | 22% | 13% | 62 |
| stairs | 43 / 40 | 21% | 18% | 52 |
| elevator | 18 / 52 | 0% | 0% | 24 |

No hay cifras para bolardos ni troncos de arbol porque no se han anotado suficientes imagenes de esas clases.

## Requisitos de hardware

- Con 3.990.261 parametros, la inferencia en FP32 ocupa aproximadamente 16 MB de pesos; la huella de VRAM es muy reducida y el cuello de botella es el coste de computo de la resolucion de entrada.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con uso de memoria minimo, y tambien en CPU via ONNX Runtime.
- Recomendado para dispositivos de borde y moviles; el autor ofece ejecucion sin PyTorch usando ONNX Runtime.
- Opciones de despliegue: transformers (pipeline de object-detection), ONNX Runtime, Hugging Face Hub con `hf download`. No se indica soporte de vLLM ni llama.cpp (no son aplicables a deteccion).
- Latencia y throughput: el autor indica que la version small (10.7M) "necesita cuatro veces el trabajo", lo que implica que nano es la opcion rapida; no se publican numeros de latencia ni FPS concretos.
- Resoluciones de trabajo: 640x640 (mejor precision), 512x512 y 416x416 (para dispositivos lentos).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | AP medio (Open Images 9 clases) | Contexto/entrada | Licencia | Clases de navegacion |
|---|---:|---|---:|---|---|---|
| SENSATION Detector Nano | 3.990.261 | 416 / 512 / 640 | 78.5 (416) / 79.6 (512) / 80.3 (640) | imagen 416-640 | Apache 2.0 | Si (11 clases) |
| D-FINE nano (ustc-community) | ~4 M | 416 / 512 / 640 | 72.4 (416) / 77.8 (512) / 80.3 (640) | imagen 416-640 | Apache 2.0 | No |
| SENSATION Detector Small | 10.7 M | No disponible | No disponible | imagen | Apache 2.0 | Si (mas clases: pasamanos, barreras, farolas) |

La comparativa directa con D-FINE nano muestra ventaja de 6 puntos a 416x416 y 2 puntos a 512x512, igualdad a 640x640. La variante small del mismo proyecto tiene 10,7 millones de parametros y requiere 4 veces el trabajo, pero detecta mas clases.

## Limitaciones y advertencias

- Los resultados de las clases nuevas son modestos: door con 41% found (AUC 63), barrier 22% (AUC 62), stairs 21% (AUC 52) y elevator 0% (AUC 24). No es un detector fiable para escaleras ni ascensores.
- En clases como stop sign o motorcycle el fine-tuning degrada ligeramente respecto al base (95.2 a 89.8 y 85.2 a 81.4, respectivamente).
- No hay cifras de bolardos ni troncos de arbol por falta de anotaciones.
- El modelo es solo de deteccion de imagenes: no genera descripciones, no responde preguntas sobre la imagen ni funciona con texto o voz.
- La app SENSATION todavia carga los modelos publicos D-FINE; este modelo solo se puede usar por ahora en un ordenador siguiendo las instrucciones de la model card.
- Riesgo de alucinacion: como todo detector, puede predecir cajas falsas (tasa de falsos positivos entre 8% y 28% en las clases nuevas) y no localizar objetos poco visibles; el ejemplo de la model card señala que no detecta un muro bajo.
- No se han documentado sesgos de genero, raza u origen; no disponible.
- El idioma y los datos de entrenamiento no estan documentados, lo que dificulta evaluar el sesgo geografico (las imagenes de Open Images no representan todas las regiones ni condiciones de iluminacion).
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se conserve el aviso de licencia.
- Verificar el rendimiento en la resolucion real de despliegue; el modelo se comporta peor por debajo de 416x416 (no hay datos publicados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Srinjoy99/sensation-detector-nano
- Repositorio y app SENSATION: https://github.com/GhoshSrinjoy/SENSATION-Voice-assistant
- Modelo de deteccion small: https://huggingface.co/Srinjoy99/sensation-detector-small
- Modelo de distancia: https://huggingface.co/Srinjoy99/sensation-distance
- Modelo de comandos: https://huggingface.co/Srinjoy99/sensation-commands
- Modelo base D-FINE nano: https://huggingface.co/ustc-community/dfine-nano-coco
- Conjunto de datos Open Images: https://storage.googleapis.com/openimages/web/index.html
