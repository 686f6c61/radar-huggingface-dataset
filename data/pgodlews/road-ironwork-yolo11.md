# pgodlews/road-ironwork-yolo11

## Resumen

road-ironwork-yolo11 es una familia de tres detectores de objetos YOLO11 desarrollados por el usuario pgodlews para la deteccion de herrajes viarios (rejillas de alcantarillado, tapas de acceso, tapas pequenas y captafaros) desde camaras de salpicadero. El modelo se entrena exclusivamente con metraje grabado por las camaras laterales y la camara trasera ojo de pez de un Tesla, lo que lo hace especialmente adecuado para tareas de inventario y mantenimiento de infraestructura viaria a partir de video de vehiculo.

La relevancia de esta ficha es doble: por un lado, cubre una tarea de vision artificial muy especifica (deteccion de elementos de la calzada en condiciones nocturnas y diurnas) con tres variantes de distinto tamano y resolucion de entrada; por otro, documenta una metodologia de etiquetado semiautomatico basada en seguimiento de objetos, aumento dia-noche y verificacion con modelos de vision, que puede ser de interes para equipos que trabajen con datasets pequenos y clases dificiles.

Los tres modelos comparten datos de entrenamiento (ronda v18, diciembre de 2026) y se distribuyen en formato Ultralytics (.pt). La variante nano declara 2,6 M de parametros y la small 9,4 M, con resoluciones de entrada de 960 px y 1280 px segun la version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,6 M (yolo11n) / 9,4 M (yolo11s) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (Ultralytics / PyTorch) |

## Arquitectura y entrenamiento

Los modelos se basan en la arquitectura YOLO11 de Ultralytics, un detector de objetos de una etapa con backbone y cuello de agregacion de caracteristicas multi-escala. Se distribuyen tres variantes: yolo11n a 960 px de entrada, yolo11s a 960 px y yolo11s a 1280 px. Todos se entrenaron sobre el mismo conjunto de datos, compuesto por fotogramas de las dos camaras laterales y la camara trasera ojo de pez de un Tesla circulando por carreteras del Reino Unido.

El aspecto mas destacable es la metodologia de generacion de etiquetas, disenada para reducir el etiquetado manual en clases dificiles. Para los captafaros se aplica seguimiento de objetos entre fotogramas usando la telemetria que Tesla escribe en cada fotograma (velocidad y direccion) y un modelo de lente por camara, incluida una calibracion del ojo de pez ajustada a partir de los propios captafaros seguidos. Para rejillas y tapas se emparejan trayectos diurnos y nocturnos por posicion y rumbo, buscando en la version nocturna los objetos detectados con confianza en la diurna sobre una copia aclarada, pero etiquetando el fotograma original sin aclarar. Cada nueva caja se verifica con un modelo de vision que responde a una pregunta binaria ("real ironwork or false alarm?"), usando Gemini Decision 1 y un Qwen3.8-27B local para los captafaros, con un recorte de control vacio para medir la tasa de falsos positivos (2-4 %). La distincion entre tapa pequena y tapa se resuelve proyectando la caja sobre el plano de la carretera y midiendo su anchura en metros, con un umbral de 0,47 m calibrado sobre 146 cajas etiquetadas a mano (93,8 % de acierto) y validado sobre 1.188 cajas (90,7 % de acierto).

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: rejilla (grate), tapa (cover), tapa pequena (small cover) y captafaro (road stud).
- Funcionamiento en condiciones diurnas y nocturnas, con entrenamiento especifico para pixels nocturnos sin aclarar.
- Deteccion de objetos pequenos y lejanos, especialmente en la variante de 1280 px sobre la camara trasera.
- Inferencia en dispositivos de borde: el modelo nano alcanza 72 fotogramas por segundo en una AGX Orin con decodificacion JPEG.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un detector de vision, no un modelo de lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion sobre imagen.

## Casos de uso

- Inventario de herrajes viarios: procesar video de flota de vehiculos para localizar y contar rejillas, tapas y captafaros por tramo de carretera, usando la variante nano por su velocidad en dispositivos de borde.
- Mantenimiento predictivo de calzada: detectar tapas pequenas (tapas de valvula y contador) y rejillas deterioradas o desplazadas para priorizar inspecciones, apoyandose en la variante de 1280 px para mayor precision en objetos pequenos.
- Auditoria nocturna de infraestructura: emplear la variante yolo11s-960, que segun el autor es la que mas objetos encuentra de noche (193 de 327), para revisiones de captafaros y elementos reflectantes.
- Sistemas de asistencia a la conduccion: integrar el detector en pipelines de percepcion de bajo coste para identificar captafaros y tapas en tiempo real desde camaras de salpicadero, con 54-72 fps en AGX Orin.
- Cartografiado automatico: combinar las detecciones con la telemetria del vehiculo para georreferenciar herrajes y construir mapas de infraestructura viaria.
- Investigacion en etiquetado semiautomatico: reutilizar la metodologia de seguimiento, aumento dia-noche y verificacion con modelos de vision para otros dominios con clases dificiles y pocos datos etiquetados.
- Control de calidad de obra publica: verificar la presencia y el estado de tapas y rejillas tras una reparacion mediante pasadas de video comparadas con el inventario previo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test humano de road-ironwork (327 fotogramas, no publicado). Las metricas no estan verificadas de forma independiente.

| Modelo | Entrada | mAP50 | mAP50-95 | grate AP50 | cover AP50 | small AP50 | road_stud AP50 | Hallazgos nocturnos (de 327) | Rendimiento en AGX Orin |
|---|---|---|---|---|---|---|---|---|---|
| road-ironwork-yolo11n | 960 px | 0,868 | 0,689 | 0,980 | 0,915 | 0,881 | 0,697 | 182 | 72 fps |
| road-ironwork-yolo11s-960 | 960 px | 0,853 | 0,681 | 0,982 | 0,908 | 0,825 | 0,696 | 193 | 64 fps |
| road-ironwork-yolo11s-1280 | 1280 px | 0,873 | 0,702 | 0,983 | 0,920 | 0,895 | 0,694 | 173 | 54 fps |

El autor advierte que las tres ejecuciones del modelo nano difieren hasta 1,6 puntos de mAP50, por lo que las diferencias menores entre filas deben interpretarse con cautela. Los hallazgos nocturnos se puntuan de forma laxa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (2,6 M y 9,4 M de parametros) es un modelo muy ligero que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: AGX Orin (referencia medida por el autor, 54-72 fps con decodificacion JPEG); cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: Ultralytics (libreria nativa), exportacion a TensorRT, ONNX u otros formatos soportados por Ultralytics; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un detector de vision).
- Latencia y throughput: 72 fps (yolo11n, 960 px), 64 fps (yolo11s-960) y 54 fps (yolo11s-1280) en AGX Orin con decodificacion JPEG incluida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50 (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| road-ironwork-yolo11n | 2,6 M | 960 px | 0,868 | AGPL-3.0 | Hugging Face |
| road-ironwork-yolo11s-960 | 9,4 M | 960 px | 0,853 | AGPL-3.0 | Hugging Face |
| road-ironwork-yolo11s-1280 | 9,4 M | 1280 px | 0,873 | AGPL-3.0 | Hugging Face |
| YOLO11n base (Ultralytics) | 2,6 M | variable | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| YOLO11s base (Ultralytics) | 9,4 M | variable | no disponible en esta ficha | AGPL-3.0 | Ultralytics |

No se dispone de comparaciones con otros detectores especializados en herrajes viarios en la informacion proporcionada. Los modelos base YOLO11 de Ultralytics son la referencia arquitectonica directa, pero no se han publicado en esta ficha resultados comparables sobre el mismo conjunto de test.

## Limitaciones y advertencias

- Entrenado exclusivamente con metraje de un unico Tesla y carreteras del Reino Unido; la generalizacion a otras camaras, vehiculos o paises no esta evaluada.
- El split de test (327 fotogramas) no es publico, por lo que los resultados no son reproducibles de forma independiente.
- Las metricas declaradas no estan verificadas (verified: false en el model-index).
- El autor reconoce que la variante yolo11s-960 dibuja mas cajas falsas en carretera vacia durante la noche, pese a encontrar mas objetos.
- La distincion entre tapa pequena y tapa depende de una calibracion de camara y un umbral de 0,47 m con un 90,7 % de acierto global, menor en camaras laterales donde las tapas suelen medirse estrechas.
- La licencia AGPL-3.0 impone obligaciones de liberacion de codigo para uso en red; para uso comercial propietario puede requerir licencia alternativa de Ultralytics.
- Riesgo de falsos positivos en superficies con texturas similares; la tasa de falsos positivos del verificador se situa en el 2-4 %.
- No disponible informacion sobre sesgos demograficos o geograficos mas alla del origen del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/road-ironwork-yolo11
- Version anterior (noviembre 2026, nano): https://huggingface.co/pgodlews/road-ironwork-yolo11n
- Ultralytics (framework y modelos base YOLO11): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
