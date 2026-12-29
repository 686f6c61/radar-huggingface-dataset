# siddhanttilekar/so101-inspect-sort-smolvla

## Resumen
`so101-inspect-sort-smolvla` es una política de control robótico publicada por el usuario siddhanttilekar, derivada por ajuste fino de `lerobot/smolvla_base` (SmolVLA, la política de visión-lenguaje-acción ligera de Hugging Face/LeRobot). El repositorio contiene dos componentes: una política SmolVLA que coge una pieza impresa en 3D y la coloca en la caja indicada por una instrucción en lenguaje natural, y un "inspector" separado basado en un clasificador lineal sobre características de ResNet18 que decide a qué caja debe ir la pieza según su estado.

El problema que resuelve es la clasificación y el enrutado automático de piezas en una tarea de inspección de calidad con un brazo SO-101 (robot de bajo coste): las piezas buenas van a una caja, los defectos conocidos (agujero ausente, pestaña ausente) a otras, y los defectos desconocidos a revisión. Es relevante porque demuestra detección de defectos no vistos en entrenamiento (una esquina astillada) mediante un clasificador añadido, un patrón habitual en manufactura. Los pesos ocupan 1,0 GB y el modelo tiene 450.046.176 parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política SmolVLA (visión-lenguaje-acción) sobre `lerobot/smolvla_base`, más inspector ResNet18 + clasificador lineal |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entradas: dos cámaras de 640x480, 6 posiciones articulares y una instrucción de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (política); `inspector.pt` (inspector) |

## Arquitectura y entrenamiento
La política sigue la arquitectura SmolVLA del repositorio `lerobot/smolvla_base` de LeRobot: consume dos flujos de imagen (cámara general y cámara de muñeca, 640x480), las seis posiciones articulares del brazo SO-101 y una de cuatro instrucciones en inglés, y emite 50 pasos de objetivos articulares a 30 pasos por segundo. El inspector es un componente independiente formado por características de ResNet18 de las piezas conocidas y un clasificador lineal, archivado en `inspector/inspector.pt`. Los detalles internos de la arquitectura (huesos, mezcla de expertos, encoders) no están descritos en la información disponible.

El ajuste fino se hizo con 299 demostraciones (86.427 fotogramas) grabadas con un brazo líder, 35.000 pasos, tamaño de lote 64, en una NVIDIA A100 durante 7 h 40 min con LeRobot 0.7.1. La pieza con defecto desconocido (esquina astillada) se excluyó del entrenamiento tanto de la política como del inspector, de modo que el acierto en mandarla a revisión mide generalización a defectos no vistos.

## Capacidades
- Robótica de imitación: genera trayectorias de la articulación del brazo SO-101 desde observaciones visuales y estados articulares, a 30 pasos/s y 50 pasos por inferencia.
- Comprensión de instrucciones en lenguaje natural: cuatro instrucciones fijas que asocian estado de la pieza con contenedor (caja amarilla, marrón, espuma blanca, cuenco metálico).
- Inspección de calidad: clasificación de piezas conocidas y detección de defectos desconocidos como caso "a revisión".
- Uso con dos cámaras simultáneas (vista general y vista de muñeca).
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, agentes ni matemáticas: el repositorio es una política de control, no un modelo de chat.

## Casos de uso
- Clasificación de piezas en una línea de prototipado: la política coge cada pieza y la coloca en la caja que indica la instrucción; el inspector decide la caja a partir de la imagen, de modo que el sistema completo enruta tres tipos de defecto y las buenas.
- Detección de defectos no vistos: la exclusión del defecto de esquina astillada en entrenamiento permite usar el pipeline para desviar piezas anómalas a un cuenco de revisión manual en lugar de clasificarlas mal.
- Automatización de laboratorio con SO-101: el brazo de bajo coste y la ejecución local en GPU única permiten montar un puesto de inspección y ordenado en una bancada docente o de I+D.
- Recogida de datos para nuevos casos: el repositorio incluye scripts de evaluación (`rollout_eval.sh`) y el GitHub documenta la configuración del robot, útil como plantilla para grabar demostraciones y ajustar SmolVLA a otras piezas.
- Base para transferencia a tareas de bin-picking: la combinación de instrucción en lenguaje natural más dos cámaras sirve de punto de partida para políticas que eligen destino según una orden textual.
- Validación de pipelines de imitación en LeRobot: el caso sirve para evaluar LeRobot 0.7.1 con un flujo completo de entrenamiento, rollout y métricas reales en robot.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación son pruebas en robot real:

| Prueba | Piezas conocidas en la caja correcta | Defecto desconocido enviado a revisión |
|---|---:|---:|
| Tres piezas en la mesa, diez rondas | 24/25 | 5/5 |
| Una pieza en la mesa (comprobación corta) | 4/6 | no disponible |

Los dos fallos de la comprobación corta se produjeron en una posición no presente en las demostraciones más recientes.

## Requisitos de hardware
- Inferencia de la política: 450 M de parámetros; el repo pesa 1,0 GB. No se publica VRAM medida; con safetensors en fp32 el peso ronda 1,8 GB y en fp16 unos 0,9 GB, más la VRAM de procesamiento de las dos cámaras de 640x480.
- Entrenamiento documentado: una única NVIDIA A100 durante 7 h 40 min para 35.000 pasos y 299 demostraciones.
- GPU de consumo: no hay datos publicados de ejecución en GPU de consumo; el tamaño de parámetros es compatible con tarjetas de 8-16 GB, pero el dato no está verificado.
- Despliegue: vía LeRobot 0.7.1 (carga con `hf download` y scripts de rollout del repositorio de GitHub); no se mencionan vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: la salida es de 50 pasos de control a 30 pasos por segundo por inferencia; la latencia real de la política no está publicada.
- Control en tiempo real del brazo SO-101 con dos cámaras de 640x480; el inspector ResNet18 es ligero y puede ejecutarse en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `siddhanttilekar/so101-inspect-sort-smolvla` | 450 M | dos cámaras 640x480, 6 articulaciones, texto | 24/25 y 5/5 en robot real | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face, modelo base |
| Políticas de imitación tipo ACT/diffusion policy de LeRobot | no disponible | imagen + estado articular | no disponible | no disponible | Hugging Face |

No hay más alternativas comparables descritas en la información disponible.

## Limitaciones y advertencias
- Entrenado en una sola mesa, con cajas y posiciones de cámara fijas; no funciona en otra configuración sin nuevas demostraciones.
- Fallos observados en piezas lejos de las posiciones mostradas en entrenamiento (2 de 6 en la prueba corta).
- El conjunto de instrucciones está restringido a cuatro frases en inglés; no hay generalización a lenguaje libre.
- El inspector clasifica frente a piezas conocidas más el caso de revisión; las clases de defecto no vistas se tratan solo como "desconocido", sin caracterización.
- Tamaño de evaluación pequeño (25 intentos y 6 intentos), por lo que las tasas anteriores son orientativas.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del modelo base no se detalla más allá del vínculo a `lerobot/smolvla_base`.
- Repositorio con 0 descargas y 0 likes en la fecha de la ficha: no hay evidencia de uso comunitario ni mantenimiento.
- No se publican pesos cuantizados ni recetas de despliegue fuera de LeRobot.

## Enlaces
- Hugging Face: https://huggingface.co/siddhanttilekar/so101-inspect-sort-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código, configuración del robot y registros de pruebas: https://github.com/siddhanttilekar/so101-inspect-sort
- Instalación: https://github.com/siddhanttilekar/so101-inspect-sort#installation
