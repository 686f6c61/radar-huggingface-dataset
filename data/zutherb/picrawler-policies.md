# zutherb/picrawler-policies

## Resumen

PiCrawler policies es un conjunto de siete redes neuronales pequeñas desarrolladas por zutherb para controlar la locomoción y la navegación de un robot cuadrúpedo de aficionado (SunFounder PiCrawler, 12 servos, Raspberry Pi). Se trata de un paquete de políticas de aprendizaje por refuerzo (entrenadas con PPO en simulación) que se ejecutan en la CPU de la Raspberry Pi mediante LiteRT/TFLite: una política de marcha (gait) que genera los ángulos de los servos a 50 Hz y seis políticas de alto nivel que deciden hacia dónde caminar (ir a un objeto, seguir una ruta, seguir a una persona, deambular, buscar y desatascarse).

El modelo no es un modelo de lenguaje ni un modelo multimodal con parámetros masivos: son redes muy pequeñas (la política de marcha es un perceptrón 40→12 en int8; las seis políticas superiores son MLP de 31/43→64→64→2). Su relevancia radica en demostrar sim-to-real en robótica de bajo coste: control de locomoción y navegación reactiva desplegado en hardware embebido sin GPU y sin framework de inferencia pesado, usando TFLite y NumPy.

El estado del proyecto a 1 de enero de 2027 es experimental: la política de marcha v9 ha caminado sobre el robot real unos 4,5 minutos sin mediciones, las seis políticas superiores no se han probado en hardware real y existe un fallo sin resolver por el que el robot se apaga esporádicamente. Todos los números publicados provienen de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) para marcha 40→12 en int8; seis políticas MLP 31→64→64→2 y 43→64→64→2; entrenamiento con PPO en simulación |
| Parametros totales | No disponible (redes muy pequeñas; la de marcha tiene 492 conexiones 40×12) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; el estado se compone de observaciones de sensores y las dos últimas acciones) |
| Tipos de cuantizacion | int8 (política de marcha en TFLite); las políticas .npz son arrays en punto flotante |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tflite` (gait_policy_int8.tflite) y `.npz` (NumPy, sin objetos serializados con pickle) |
| Libreria / runtime | LiteRT (`ai-edge-litert`) y NumPy |
| Frecuencia de control | Marcha a 50 Hz; políticas superiores a 5 Hz (cada 0,2 s) |
| Hardware objetivo | SunFounder PiCrawler (12 servos, Raspberry Pi), CPU |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La pila se divide en dos capas. La inferior es una política de marcha (`gait_policy_int8.tflite`, versión v9) que parte de una marcha de trote fija a 0,8 Hz y añade hasta 15 mm por pie y eje, 50 veces por segundo, a partir de la consigna de velocidad, la IMU, el movimiento de la cámara, la distancia ultrasónica y las dos últimas acciones. La suma pasa por cinemática inversa hasta los servos. La red tiene 40 entradas y 12 salidas (una por servo) en formato int8.

La capa superior son seis políticas MLP entrenadas con PPO que, cada 0,2 s, convierten informes de sensores (rumbo y distancia al objetivo, distancia libre en 12 sectores, ultrasónico y velocidad de giro) en una velocidad avance y una tasa de giro. Ninguna recibe píxeles: requiere un detector de objetos previo. Las arquitecturas son 31→64→64→2 (`goto`, `route`) y 43→64→64→2 (`follow`, `roam`, `search`, `unstick`). Todas las redes se entrenaron en simulación; las seis políticas superiores se entrenaron con una marcha anterior más rápida (v8) y no se reentrenaron para v9. Cada sensor lleva un indicador "ok" y durante el entrenamiento se omitió a veces, de modo que las políticas funcionan sin IMU, ultrasónico o cámara con peor rendimiento. No se indica número de tokens, composición de dataset ni uso de RLHF/DPO (no aplica).

## Capacidades

- Marcha y giro a velocidad comandada sobre un robot cuadrúpedo de 12 servos a 50 Hz, con corrección reactiva a partir de IMU, cámara y ultrasónico.
- Navegación reactiva de alto nivel a 5 Hz: `goto` (ir a un objeto visible), `route` (seguir puntos de ruta de un mapa), `follow` (seguir a una persona), `roam` (deambular sin objetivo), `search` (buscar algo fuera de vista) y `unstick` (librarse de atascos).
- Funcionamiento degradado tolerante a sensores ausentes (IMU, ultrasónico o cámara).
- Ejecución en CPU de Raspberry Pi mediante LiteRT y NumPy, sin GPU.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, capacidades multilingües, visión por píxeles ni modo de razonamiento.
- Control entrenado para una geometría concreta: longitudes de pata, postura de 60 mm y elevación de 25 mm del PiCrawler.

## Casos de uso

- Robots educativos y de aficionado: desplegar locomoción aprendida en lugar de la marcha escrita a mano en un PiCrawler con 12 servos, gracias a la ejecución íntegra en CPU de Raspberry Pi con TFLite.
- Navegación reactiva a un objeto visible: `goto` convierte el rumbo y la distancia del objetivo (obtenidos por un detector externo) en velocidad y giro, con un 85 % de éxito en simulación en pisos amueblados.
- Seguimiento de rutas en interiores: `route` sigue puntos de ruta de un mapa para ir a una habitación (76 % de éxito en simulación, 12 % de contactos).
- Búsqueda de objetivos fuera de campo de visión: `search` explora otras habitaciones con mapa (86 % de éxito) para localizar un objeto antes de aplicar `goto`.
- Recuperación de atascos: `unstick` desatasca el robot cuando colisiona o queda bloqueado (94 % de éxito en simulación), como capa de recuperación dentro de una máquina de estados.
- Exploración autónoma de espacios: `roam` recorre sin objetivo (2,2 m² de suelo nuevo por ejecución en simulación), útil para mapeo o exploración.
- Investigación en sim-to-real de bajo coste: el repositorio y los scripts de evaluación en MuJoCo sirven como banco de pruebas reproducible de PPO sobre hardware embebido sin GPU.

## Benchmarks y rendimiento

Resultados en simulación de la política de marcha (terreno plano, con ultrasónico y sin IMU). "Classic" es la marcha escrita a mano (10 caminatas), v8 la red anterior (14 caminatas) y v9 la actual (60 caminatas):

| Metrica | classic | v8 | v9 |
|---|---|---|---|
| Velocidad (cm/s) | 1,5 | 9,3 | 5,9 |
| Giro (deg/s) | 11 | 39 | 22 |
| Potencia de servos modelada (W) | 2,0 | 3,5 | 2,2 |
| Comando de servo mas rapido (deg/s) | 159 | 1223 | 205 |
| Caidas plano / irregular / umbral | 0 / 0 / 0 % | 7 % / - / - | 0 / 2 / 0 % |

Todas las políticas con la marcha v9, en pisos amueblados aleatorios en MuJoCo, 72 ejecuciones cada una, con el software real del robot alrededor:

| Politica | Completado | Toco algo |
|---|---|---|
| `goto` | 85 % | 7 % |
| `search` | 76 % | 17 % |
| `search`, otras habitaciones con mapa | 86 % | 22 % |
| `route` | 76 % | 12 % |
| `unstick` | 94 % | 14 % |
| `follow` | 51 % | 51 % |
| `roam` | 2,2 m² de suelo nuevo | 8 % |

Con la marcha v8 la mayoría de las políticas superiores obtenían algo mejores resultados (`goto` 93 %, `follow` 64 %).

## Requisitos de hardware

- Inferencia en CPU: las redes son diminutas (492 conexiones la de marcha; MLP 31/43→64→64→2 las superiores) y están cuantizadas a int8, por lo que corren en la CPU de una Raspberry Pi a 50 Hz (marcha) y 5 Hz (políticas).
- No requiere GPU ni VRAM dedicada. Los archivos `.tflite` y `.npz` ocupan del orden de kilobytes; el repositorio se lista como 0,0 GB.
- Opciones de despliegue: `ai-edge-litert` (LiteRT/TFLite) y NumPy; el ejemplo del repositorio no necesita robot.
- Plataforma real: SunFounder PiCrawler con 12 servos y Raspberry Pi, con longitudes de pata, postura de 60 mm y elevación de 25 mm específicas.
- Latencia y throughput: control a 50 Hz para la marcha y 0,2 s por decisión en las políticas superiores; no se publican mediciones de tiempo de inferencia en el robot real.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos o políticas de robótica cuadrúpeda (por ejemplo, políticas de control aprendidas para robots como Unitree o da Vinci). La única comparación disponible es interna:

| Modelo | Tipo | Entrada / salida | Rendimiento en simulación | Licencia |
|---|---|---|---|---|
| PiCrawler gait v9 | MLP int8 (TFLite) | 40 → 12 | 5,9 cm/s, 22 deg/s, 0 % caídas en plano | GPL-3.0 |
| PiCrawler gait v8 | MLP | 40 → 12 | 9,3 cm/s, 39 deg/s, 7 % caídas en plano | GPL-3.0 |
| Marcha classic (escrita a mano) | Reglas | - | 1,5 cm/s, 11 deg/s, 0 % caídas | GPL-3.0 |

## Limitaciones y advertencias

- Todos los resultados son de simulación: la marcha v9 ha caminado unos 4,5 minutos en el robot real sin mediciones y las seis políticas superiores no se han probado en hardware real.
- El robot presenta un fallo sin resolver: se apaga esporádicamente, incluso sentado y con la marcha clásica; hasta localizarlo no habrá mediciones.
- `follow` es débil: pierde a la persona o toca algo en aproximadamente la mitad de las ejecuciones (51 % de contactos).
- La marcha no supera escalones de 14 mm; el robot trepa con pasos escritos a mano, no con red.
- La simulación modela cilindros, cajas y paredes: no hay cables, mascotas ni una segunda persona.
- Las redes no constituyen un sistema de seguridad: en el robot una regla separada detiene el movimiento ante obstáculos y la orden de parada no espera a ninguna red.
- Las políticas esperan consignas de alto nivel sin píxeles; necesitan un detector de objetos externo antes de `goto`, `search`, `follow` y `roam`.
- Ajuste estricto a la geometría del PiCrawler (longitudes de pata, postura de 60 mm, elevación de 25 mm); no son transferibles a otros cuadrúpedos sin reentrenamiento.
- Licencia GPL-3.0: cualquier redistribución o integración debe cumplir las obligaciones de copyleft del proyecto, que es un fork de la librería PiCrawler de SunFounder.
- Existe un modelo de voz asociado del mismo autor (`picrawler-functiongemma`, `picrawler-intent`) del que esta ficha no cubre sus limitaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zutherb/picrawler-policies
- Proyecto (código del robot, entrenamiento y evaluación): https://github.com/zutherb/picrawler
- Entrenamiento de locomoción: https://github.com/zutherb/picrawler/tree/master/learned_locomotion
- Modelo de comandos de voz relacionado: https://huggingface.co/zutherb/picrawler-functiongemma
- Modelo de intenciones relacionado: https://huggingface.co/zutherb/picrawler-intent
