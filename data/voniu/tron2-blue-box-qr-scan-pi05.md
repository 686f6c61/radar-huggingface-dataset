# voniu/tron2-blue-box-qr-scan-pi05

## Resumen

TRON2 Blue Box QR Scan π0.5 es un checkpoint de inferencia para robótica construido sobre OpenPI π0.5, el framework de modelos vision-language-action (VLA) de Physical Intelligence. Lo publica el usuario voniu y está especializado en una tarea concreta de manipulación bimanual con un robot LIMX TRON2: recoger objetos de una caja azul, detectar códigos QR, escanearlos o voltear las piezas según corresponda y depositarlas en una cinta transportadora.

El modelo no es un modelo de lenguaje general, sino una política de control entrenada para un entorno físico específico. Toma tres entradas RGB (cámara alta, muñeca izquierda y muñeca derecha) y produce acciones de 16 dimensiones a 30 Hz, correspondientes a dos brazos de 7 grados de libertad más dos pinzas. El checkpoint representa 35.000 actualizaciones del optimizador y se distribuye con los parámetros de inferencia y los activos de normalización.

Su relevancia es la de un ejemplo práctico de despliegue VLA en robótica industrial: la model card documenta métricas de validación offline sobre episodios de replay, la interfaz WebSocket de servicio y los detalles de normalización, lo que facilita reproducir el pipeline. No se han publicado resultados de éxito en hardware real, que queda pendiente de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en OpenPI π0.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de texto) |
| Licencia | no disponible |
| Formato de pesos | checkpoint OpenPI (parámetros de inferencia y activos de normalización), tamaño del repo 12,4 GB |

## Arquitectura y entrenamiento

El modelo se apoya en π0.5, la arquitectura VLA de Physical Intelligence integrada en OpenPI, que combina un backbone de visión y lenguaje con un cabezal de acciones que emite secuencias de comandos motores. En este caso la política está condicionada por instrucciones de tarea en lenguaje natural y por tres flujos de imagen, y devuelve acciones de forma `(50, 16)` mediante un servidor WebSocket, con soporte adicional de `raw_actions` de forma `(50, 32)` cuando se usa el modo RTC (real-time chunking) entrenado.

El entrenamiento se realizó sobre un conjunto de 503 episodios de entrenamiento, 49 de validación y 45 de test reservado, con 283.020 fotogramas en el split de entrenamiento usados para calcular la normalización. El checkpoint corresponde a 35.000 actualizaciones del optimizador. La configuración de inferencia es `pi05_tron2_example` y el identificador del activo de normalización es `tron2_qr_scan_20261204_pi05_v1`. No se detalla en la información disponible la composición exacta del dataset, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Control bimanual de un robot LIMX TRON2 con dos brazos de 7 grados de libertad y dos pinzas.
- Percepción visual desde tres cámaras RGB (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).
- Ejecución de instrucciones de tarea en lenguaje natural, como la secuencia de recogida, escaneo y depósito descrita en la model card.
- Detección implícita de códigos QR orientados hacia arriba y decisión de voltear piezas cuando el QR no es visible en la cara frontal.
- Generación de acciones como objetivos articulares absolutos en radianes, con apertura de pinza normalizada continua.
- Salida de trozos de acción de 50 pasos a 30 Hz, compatible con despliegue en tiempo real mediante RTC.
- Servicio de política vía WebSocket para integración con el cliente del robot.
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingüismo de texto.

## Casos de uso

- Clasificación y escaneo automatizado de paquetes: el modelo recoge objetos de una caja, comprueba la orientación del QR y lo presenta en la zona de escaneo, adecuado para líneas de verificación de trazabilidad.
- Manipulación con volteo de piezas: cuando el QR no es visible en la cara frontal, la política voltea el objeto antes de escanearlo, útil en procesos de inspección que requieren orientación correcta.
- Alimentación de cintas transportadoras: tras el escaneo, deposita las piezas en una cinta, integrable en celdas de logística y empaquetado.
- Validación offline de políticas antes de despliegue: las métricas de replay permiten comprobar el comportamiento del checkpoint sobre episodios grabados antes de arriesgar hardware.
- Investigación en VLA aplicada: sirve como referencia reproducible de un pipeline OpenPI completo con normalización, servidor y cliente documentados.
- Pruebas de integración de RTC en tiempo real: el modo RTC entrenado permite evaluar latencia y estabilidad de chunks de acción en un robot real.
- Desarrollo de gemelos digitales de célula: el replay de acciones sobre episodios grabados facilita simular y depurar la secuencia de tareas sin el robot físico.

## Benchmarks y rendimiento

Resultados de validación offline por replay (no son métricas de éxito en hardware):

| Split | Episodios | Peticiones | MAE articular (rad) | MAE pinza izquierda | MAE pinza derecha |
|---|---:|---:|---:|---:|---:|
| Validación | 49 | 342 | 0,03465 | 0,02125 | 0,02755 |
| Test reservado | 45 | 315 | 0,03397 | 0,02445 | 0,02316 |

En el replay de test reservado, 1.638 de 14.584 fotogramas de chunk puntuados presentaron al menos una apertura de pinza predicha fuera del rango [0, 1] antes del recorte en tiempo de ejecución. Ningún par de objetivos articulares adyacentes dentro de un chunk puntuado difirió más de 0,1 rad. El éxito de la tarea en robot real está pendiente de validación en hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (12,4 GB) incluye parámetros y activos de normalización, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible; al tratarse de un modelo VLA con backbone de visión y lenguaje, se requerirá una GPU con suficiente memoria para el backbone, pero no se documenta cuál.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de política OpenPI mediante `scripts/serve_policy.py` con perfil `server.yaml`, expuesto por WebSocket en el puerto 8000 en loopback.
- Latencia y throughput: no disponibles; la política opera a 30 Hz de reproducción y devuelve chunks de 50 acciones, pero no se publican cifras de latencia del servidor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar como referencia arquitectónica la familia OpenPI π0.5 de Physical Intelligence, de la que este checkpoint deriva, pero no se aportan datos comparativos de parámetros, contexto o rendimiento.

| Modelo | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| TRON2 Blue Box QR Scan π0.5 | OpenPI π0.5 | Manipulación bimanual QR | no disponible | Hugging Face |
| Otros checkpoints OpenPI π0.5 | OpenPI π0.5 | Variables | no disponible | no disponible |

## Limitaciones y advertencias

- El éxito de la tarea en robot real está pendiente de validación en hardware; las métricas publicadas son solo de replay offline.
- Se detectaron aperturas de pinza fuera de rango en 1.638 de 14.584 fotogramas puntuados antes del recorte, lo que indica que el recorte en tiempo de ejecución es necesario.
- El modelo está especializado en una única tarea y un único robot (LIMX TRON2); no es generalizable a otras plataformas sin reentrenamiento.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- No se documentan sesgos, pero al ser un modelo entrenado con datos de un entorno concreto puede fallar ante cambios de iluminación, posición de cámara u objetos distintos.
- Riesgo de alucinación en la percepción de QR y en la decisión de voltear piezas; requiere pruebas de las ramas "QR visible" y "volteo requerido" en la célula de trabajo antes de producción.
- El perfil de servidor se enlaza a loopback en el puerto 8000; para uso en red hay que revisar la configuración de seguridad.
- No se especifican requisitos de GPU ni latencia, lo que dificulta planificar el despliegue en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/voniu/tron2-blue-box-qr-scan-pi05)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
