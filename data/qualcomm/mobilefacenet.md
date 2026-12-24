# qualcomm/MobileFaceNet

## Resumen

MobileFaceNet es una red convolucional ligera (CNN) desarrollada por Qualcomm para verificacion facial en tiempo real en dispositivos moviles y de borde. El modelo mapea una imagen de cara de 112x112 pixeles a un embedding compacto de 128 dimensiones; dos embeddings se comparan mediante similitud coseno para determinar si pertenecen a la misma persona, con una precision del 99,48 % en el benchmark LFW. Con menos de 1 millon de parametros y un peso en float de 4 MB, esta disenado para ejecutarse en la NPU de chipsets Qualcomm.

El repositorio de Hugging Face contiene ficheros pre-exportados y optimizados para dispositivos Qualcomm, no los pesos originales en PyTorch. La receta se ejecuta como un pipeline de dos componentes: un detector RetinaFace (640x640) localiza la cara y MobileFaceNet (112x112) calcula el embedding. Ambos componentes se compilan y perfilan conjuntamente, por lo que las metricas de rendimiento publicadas cubren el pipeline completo.

El modelo resulta relevante porque representa un caso de despliegue edge de IA con cuantizacion int8 (w8a16) y latencias inferiores a 1,5 ms en NPU, lo que habilita autenticacion biomedica local sin dependencia de la nube en moviles, IoT y automocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con convoluciones depthwise-separable y bloques residuales invertidos (estilo MobileNetV2) |
| Parametros totales | ~1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 112x112) |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, QNN_DLC, TFLITE |
| Dimension del embedding | 128 |
| Resolucion de entrada | 112x112 |
| Tamano del modelo (float) | 4 MB |
| Checkpoint | mobilefacenet.pt |

## Arquitectura y entrenamiento

MobileFaceNet es una CNN disenada para eficiencia computacional: emplea convoluciones depthwise-separable y bloques residuales invertidos al estilo de MobileNetV2, lo que le permite mantenerse por debajo de 1 M de parametros y 4 MB en precision float. La entrada es una imagen facial de 112x112 pixeles y la salida un vector de 128 dimensiones.

El entrenamiento se realizo con la funcion de perdida ArcFace sobre el dataset MS-Celeb-1M, una estrategia habitual en reconocimiento facial que mejora la discriminacion entre identidades. La evaluacion en LFW (99,48 %) emplea los puntos de referencia propios del dataset, por lo que no depende del detector RetinaFace que acompania el pipeline. El repositorio incluye la implementacion base del autor original (foamliu/MobileFaceNet) reempaquetada y compilada por Qualcomm AI Hub Models.

## Capacidades

- Verificacion facial: compara dos embeddings de 128 dimensiones mediante similitud coseno para confirmar identidad.
- Deteccion de rostro: el pipeline incluye RetinaFace a 640x640 para localizar caras antes del embedding.
- Ejecucion en tiempo real en NPU de chipsets Qualcomm, con latencias sub-milisegundo en algunos modelos.
- Cuantizacion int8 (w8a16) con impacto minimo en latencia.
- Exportacion a multiples runtimes: ONNX, QNN_DLC y TFLite.
- Integracion con Qualcomm AI Hub Workbench para compilacion, perfilado y evaluacion en dispositivo real.
- No soporta generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Desbloqueo de dispositivos moviles: verificacion facial en el propio terminal usando la NPU, con latencias inferiores a 1,5 ms que permiten una respuesta imperceptible al usuario.
- Control de acceso en edificios: autenticacion biometrica en camaras IP o terminales de borde sin enviar imagenes a la nube, reduciendo costes de ancho de banda y cumplimiento normativo.
- Sistemas de vigilancia con conteo o deteccion de personas: combinacion del detector RetinaFace con el embedding para agrupar caras y evitar falsos positivos en entornos con muchas personas.
- Automocion y flotas: verificacion del conductor (drowsiness/identificacion de conductor autorizado) en chipsets SA8650P y SA8255P, orientados a automocion.
- Kioscos de verificacion de identidad en retail: comparacion en tiempo real del rostro capturado con la foto de un documento en dispositivos con NPU Qualcomm.
- Aplicaciones de realidad aumentada: filtrado y personalizacion por usuario en funcion de la identidad detectada en escena, con baja latencia para no degradar la experiencia.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| MobileFaceNet | Precision en LFW | 99,48 % |

No se han publicado resultados comparativos adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en float: 4 MB; con cuantizacion w8a16, aproximadamente 1-2 MB.
- Disenado para NPU de chipsets Qualcomm: QCS8450, Dragonwing IQ-X7181, Q-8750, Q-7790, SA8650P y SA8255P.
- Latencia de inferencia medida (solo MobileFaceNet, sin RetinaFace): entre 0,446 ms y 1,482 ms segun runtime, precision y chipset.
- Memoria pico observada: entre 0 y 64 MB segun configuracion.
- No esta pensado para GPU de servidor (A100, H100, RTX 4090); su proposito es el borde.
- Runtimes soportados: ONNX Runtime 1.30.0, QAIRT 2.51, QNN_DLC y TFLITE.
- Despliegue via libreria Python de Qualcomm AI Hub Models con configuraciones personalizadas.
- Cabe holgadamente en memoria de cualquier dispositivo movil actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precision LFW | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileFaceNet (Qualcomm) | ~1 M | 112x112 | 99,48 % | Apache-2.0 | Hugging Face y Qualcomm AI Hub |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos alternativos de la misma categoria para comparar.

## Limitaciones y advertencias

- El repositorio no contiene los pesos originales en PyTorch puros, sino ficheros pre-exportados y optimizados para dispositivos Qualcomm; el checkpoint `mobilefacenet.pt` se menciona, pero la distribucion esta orientada a ONNX, QNN_DLC y TFLITE.
- La precision de 99,48 % en LFW corresponde a la tarea de verificacion (comparar pares) y usa los puntos de referencia propios del dataset; el rendimiento real en produccion puede ser inferior, especialmente con condiciones de iluminacion, pose o resolucion adversas.
- El pipeline funcional requiere RetinaFace (640x640) como detector; las latencias reportadas no incluyen el coste del detector.
- No se han publicado datos sobre sesgos demograficos en la informacion disponible.
- El modelo esta licenciado bajo Apache-2.0, lo que permite uso comercial, pero el reglamento de verificacion biometrica en algunas jurisdicciones exige consentimiento explicito y cumplimiento del GDPR y similares.
- No disponible informacion sobre idiomas, robustez ante ataques de suplantacion (spoofing) ni pruebas de estres.
- Las metricas de rendimiento se reportan en hardware especifico de Qualcomm; el rendimiento en otras plataformas no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileFaceNet
- Qualcomm AI Hub: https://aihub.qualcomm.com/models/mobile_facenet
- Repositorio GitHub de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mobile_facenet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original: https://github.com/foamliu/MobileFaceNet
- Web de Qualcomm: https://www.qualcomm.com/
