# Travor278/ict-zn-agent

## Resumen

El modelo `Travor278/ict-zn-agent` no es un modelo de lenguaje, sino un conjunto de pesos de visión por computador para la detección de cortocircuitos en placas de zinc durante el proceso de electrólisis (electrowinning). Lo publica el usuario Travor278 y está construido sobre YOLO11 de Ultralytics, concretamente sobre el backbone YOLO11s con entrada de 1280 píxeles. El problema que aborda es la inspección automática de cubas electrolíticas a partir de imágenes térmicas en falso color, clasificando cada placa en tres niveles de severidad: leve (`slight`), media (`middle`) y grave (`serious`).

El repositorio no contiene solo el detector, sino un pequeño sistema de decisión en cascada: un detector principal, un detector aumentado con imágenes sintéticas de interferencia (módulo ElecAug), un libro de evidencias (`ledger.pkl`), un regrador térmico (`grader.pkl`) y un modelo de predicción de empeoramiento (`forecast.pkl`). Este conjunto se presenta como un "agente de inspección" que combina detección, evidencia y umbrales calibrados para reducir falsos positivos y mejorar la detección de placas graves.

Es relevante ahora porque demuestra un patrón práctico de integración de un detector YOLO en un pipeline industrial con lógica de decisión posterior, y porque publica métricas honestas separando detección pura de sistema completo. El tamaño del repositorio es de 0,2 GB y la licencia es AGPL-3.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa; el sistema incluye además modelos auxiliares de scikit-learn en pickles |
| Parametros totales | no disponible (YOLO11s, orden de magnitud de millones, no especificado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen a 1280 px |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch; no se documentan versiones ONNX, TensorRT ni GGUF) |
| Idiomas soportados | no aplica (visión); etiquetas en inglés (`slight`, `middle`, `serious`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics) y `.pkl` (pickle de Python con objetos de scikit-learn y clases del proyecto) |

## Arquitectura y entrenamiento

La arquitectura base es YOLO11s de Ultralytics, un detector de objetos de una etapa con entrada de 1280 píxeles, afinado desde pesos preentrenados. Se publican varias variantes: el detector principal de tres clases, un detector de una sola clase (`short`), un detector YOLO11m de tres clases, un detector entrenado con aumento de datos sintéticos de interferencia (ElecAug, 1316 imágenes) y cuatro pliegues de validación cruzada por días de entrenamiento. Sobre estas salidas se ajustan modelos auxiliares: un libro de evidencias con umbrales de parada por etapa, un regrador térmico y un modelo de predicción de empeoramiento.

Los datos de entrenamiento provienen de un único horno de zinc: 16 cubas de mayo de 2023, con una imagen térmica en falso color cada 30 minutos y 1193 fotogramas etiquetados en leve, media y grave. La partición es temporal por fechas (1–16 de mayo para entrenamiento, 17–19 para validación, 20–31 para test), lo que evita la fuga de información entre fotogramas adyacentes. El autor advierte explícitamente de que una partición aleatoria (7:1,5:1,5) infla las métricas porque fotogramas separados solo 30 minutos caen en train y test; esa variante se publica como control. No se documenta uso de RLHF, DPO ni técnicas de alineación, al no ser un modelo generativo. La innovación destacable es el componente de aumento sintético de interferencias y la calibración de la confianza del detector como "segunda opinión" dentro del libro de evidencias.

## Capacidades

- Detección de placas de zinc en imágenes térmicas en falso color, con cajas delimitadoras y clase de severidad (leve, media, grave).
- Detección de una sola clase de cortocircuito (`short`) mediante el modelo de control `y11s_1cls`.
- Clasificación de severidad en tres niveles y regrado térmico posterior a partir de la evidencia de la imagen.
- Predicción de empeoramiento: ordenación de placas con probabilidad de pasar a grave en el siguiente intervalo.
- Combinación de dos detectores (principal y aumentado) como expertos en un libro de evidencias con umbrales de parada por etapa.
- Extracción de un índice de calor relativo mediante la tabla `palette_lut.npy`, que mapea falso color a intensidad térmica (sin escala absoluta, al no haber barra de color).
- Corrección de perspectiva de las cubas mediante `pitch.json`, que da la separación entre placas tras el enderezado.
- No soporta tool calling, agentes conversacionales, razonamiento multi-paso en lenguaje natural ni capacidades multilingües: es un sistema de visión y decisión, no un LLM.

## Casos de uso

- Inspección automática de cubas electrolíticas: el detector principal procesa una imagen térmica cada 30 minutos y devuelve cajas y severidad por placa, sustituyendo la revisión visual manual de 16 cubas.
- Priorización de mantenimiento: el modelo `forecast.pkl` ordena las placas con mayor probabilidad de pasar a grave, de modo que el operario revisa primero las tres primeras de cada fotograma (cobertura del 69 % frente al 22 % aleatorio en test).
- Reducción de falsos positivos en producción: el libro de evidencias combina el detector principal y el aumentado con umbrales calibrados, bajando de 1227 a 949 falsos positivos por fotograma en el conjunto de test.
- Detección temprana de cortocircuitos: el modelo de una clase (`short`) alcanza un mAP50 de 0,85 en test, adecuado para alertar de la presencia de cortocircuito aunque no se requiera graduar la severidad.
- Monitorización de deriva térmica: la tabla `palette_lut.npy` permite convertir la imagen en falso color a un índice de calor relativo y seguir su evolución por placa a lo largo del turno.
- Integración en un sistema de alertas de planta: los `.pkl` y los pesos `.pt` pueden cargarse desde un servicio de inferencia que consulte la cámara cada 30 minutos y emita alertas solo cuando el libro de evidencias supere sus umbrales.
- Reentrenamiento con nuevas cámaras o paletas: al estar los pesos en formato Ultralytics, se pueden afinar con imágenes de otra instalación, siempre que se respete la licencia AGPL-3.0.

## Benchmarks y rendimiento

Resultados publicados por el autor en los días de test (20–31 de mayo, 419 fotogramas):

| Metrica | Deteccion pura | Sistema con agente |
|---|---|---|
| Falsos positivos por placa | 1227 | 949 |
| Recuperacion (recall) de placas | 0,823 | 0,820 |
| Recuperacion de placas graves | 0,4 % | 33,5 % |
| Cobertura de las 3 primeras placas en alerta de empeoramiento | 22 % (azar) | 69 % |

Además, el detector principal obtiene un mAP50 de 0,48 en las tres clases en test, y el detector de una clase alcanza 0,85. El autor señala que localizar el cortocircuito es sencillo, pero graduar su severidad es la parte difícil. No se publican comparaciones con otros detectores genéricos (por ejemplo, Faster R-CNN o DETR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un YOLO11s a 1280 px se espera un consumo moderado, pero el autor no lo especifica.
- GPU recomendadas: no disponibles; por el tamaño del modelo, una GPU de consumo media-alta sería suficiente, pero no hay dato oficial.
- ¿Cabe en GPU de consumo? Probablemente sí, al tratarse de un YOLO11s, pero no se confirma en la documentación.
- Opciones de despliegue: la única vía documentada es Ultralytics (`from ultralytics import YOLO`). No se publican exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF; los `.pkl` requieren el código del proyecto, que no está publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Travor278/ict-zn-agent (YOLO11s) | Detector de objetos sobre térmicas | no disponible | 1280 px | AGPL-3.0 | Pesos en HF |
| YOLO11s (Ultralytics, genérico) | Detector de objetos | no disponible | configurable | AGPL-3.0 | Pesos y código públicos |
| YOLO11m (variante incluida) | Detector de objetos | no disponible | 1280 px | AGPL-3.0 | Pesos en el mismo repo |
| Detectores genéricos tipo Faster R-CNN / DETR | Detector de objetos | variable | variable | variable | Públicos |

La comparación útil es contra el YOLO11s genérico de Ultralytics, del que este modelo es un afinamiento vertical para un dominio muy concreto (térmicas de electrólisis de zinc). No se dispone de comparaciones numéricas con detectores alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado con datos de una sola planta y un solo periodo (mayo de 2023); no hay garantía de generalización a otras cámaras, paletas de falso color u hornos.
- La entrada debe ser la imagen en falso color de la misma cámara; el autor indica que cambiar de cámara o de paleta exige reentrenar.
- El índice de calor es relativo, no absoluto, porque las imágenes no incluyen barra de color.
- La graduación de severidad es el punto débil: mAP50 de 0,48 en tres clases y recuperación de placas graves del 33,5 % incluso con el sistema completo.
- El sistema completo reduce falsos positivos (de 1227 a 949) pero no los elimina; en producción habrá todavía muchas alertas espurias.
- Los `.pkl` contienen objetos pickle de scikit-learn y clases definidas en el proyecto, cuyo código no se ha publicado; solo deben cargarse desde fuentes de confianza.
- Licencia AGPL-3.0: cualquier uso en red o distribución del modelo modificado obliga a liberar el código bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- No se documentan sesgos demográficos (no aplica), pero sí un posible sesgo de dominio por la partición temporal y la escasez de datos (1193 fotogramas etiquetados).
- No hay información sobre latencia, cuantización ni exportación a formatos de producción, lo que dificulta una integración industrial directa sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Travor278/ict-zn-agent
- Ultralytics YOLO11 (framework base): https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com/
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
