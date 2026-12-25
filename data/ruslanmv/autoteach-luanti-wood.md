# ruslanmv/autoteach-luanti-wood

## Resumen

`ruslanmv/autoteach-luanti-wood` es un paquete de investigación que contiene el "cerebro visual" de un agente capaz de jugar a Luanti (antes Minetest), un juego de bloques libre y de código abierto. El agente se coloca en un mundo nuevo sin conocerlo, con las manos vacías y dos minutos de tiempo, y su objetivo es localizar el árbol más cercano, caminar hasta él y extraer al menos cuatro troncos de madera. Para ello combina una red neuronal ligera (MobileNetV3-Small) que actúa como sistema visual y una regla heurística escrita a mano que decide las acciones.

El modelo no es un modelo de lenguaje ni un policy end-to-end: es un clasificador de imagen por parches que etiqueta cada cuadrado de la pantalla del juego (tronco de árbol, hojas, otros bloques, agua, cielo) y estima la distancia en bloques. El agente controla el juego con entradas reales de teclado y ratón, lo que lo convierte en una demostración reproducible de "aprendizaje visual para juegos" con muy pocos recursos de cómputo.

Su relevancia es fundamentalmente metodológica: documenta una evaluación controlada (20 mundos nuevos, comparación contra políticas triviales, métricas F1 y logs por mundo) y publica evidencias, eventos de decisión y manifiestos de reproducibilidad. Es un artefacto de investigación pequeño (el repositorio ocupa 0,0 GB y el checkpoint es `model.pth`), con licencia LGPL-2.1 y pensado para ser ejecutado en local sobre Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN ligera, clasificación por parches de 32 × 18 celdas de la pantalla) + regla heurística escrita a mano |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB; no se publica cifra exacta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; la ventana de decisión es la imagen actual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | LGPL-2.1 |
| Formato de pesos | PyTorch (`model.pth` con carga segura y verificación de hash mediante `student_manifest.json`) |

## Arquitectura y entrenamiento

El componente aprendido es una red MobileNetV3-Small descrita en la model card como "de tamaño móvil" (*phone-sized*). La pantalla del juego se divide en una rejilla de 32 × 18 celdas y la red clasifica cada celda en categorías semánticas del entorno: tronco de árbol, hojas, otros bloques, agua y cielo, además de estimar la distancia en bloques hasta el elemento observado. El entrenamiento se realizó con 4.255 imágenes extraídas de 46 mundos distintos (mundos de desarrollo, no los 20 mundos de test). En mundos nuevos, la model card reporta F1 de 0,92 para troncos y 0,95 para hojas.

La política de actuación no es aprendida: es una regla heurística que combina la salida de la red con observaciones del estado del juego. El agente mira alrededor, calcula la dirección del tronco más cercano, camina hacia él y golpea los troncos que tenga a su alcance. Detecta que ha extrayido un tronco observando la barra de inventario (*pocket bar*) y abandona una posición cuando no se produce ningún progreso de rotura. La model card describe explícitamente el sistema como híbrido: "el ver es aprendido, el plan no". No se menciona uso de RLHF, DPO ni entrenamiento por refuerzo en la información disponible.

## Capacidades

- Clasificación visual por parches de la pantalla del juego en cinco categorías: tronco, hojas, otros bloques, agua y cielo.
- Estimación de distancia en bloques a los elementos detectados.
- Navegación reactiva: orientación de la mirada, caminar hacia el objetivo y golpear bloques al alcance.
- Detección de progreso mediante la barra de inventario (reconocimiento de que un tronco ha sido extraído).
- Control real del juego mediante teclado y ratón (movimiento y clic), no mediante una API privilegiada.
- Ejecución autónoma en un mundo nuevo durante 2 minutos con arranque de instancia propia del juego.

## Casos de uso

- Investigación en agentes visuales para videojuegos: sirve como línea base reproducible y de bajo coste para comparar políticas aprendidas frente a heurísticas en un entorno abierto.
- Evaluación de visión artificial en entornos sintéticos: la tarea de segmentación por parches sobre una rejilla 32 × 18 con etiquetas semánticas es un banco de pruebas para medir precisión de detección en dominios renderizados.
- Docencia y formación en IA: el paquete incluye manifiestos, eventos de decisión y guion de ejecución que permiten reproducir el experimento y analizar la brecha entre percepción aprendida y planificación manual.
- Prototipado de bots para juegos de bloques: la combinación de red ligera más reglas puede adaptarse a otras tareas de recolección simples en Luanti (minería, tala, recolección de cultivos).
- Estudio de robustez y variabilidad de agentes en tiempo real: la model card documenta que partidas repetidas sobre los mismos mundos producen resultados distintos (4, 14 y 22 troncos frente a 16, 14 y 19 en el test), lo que resulta útil para analizar la varianza de políticas reactivas.
- Validación de tuberías de captura y control en Linux: el flujo con `xvfb`, `mss` y `python-xlib` sirve como plantilla para automatizar juegos sin API y para pruebas de integración en entornos sin escritorio.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks convencionales (MMLU, HumanEval, GSM8K). En su lugar, documenta una evaluación propia en 20 mundos nuevos de 2 minutos cada uno:

| Jugador | 4 o más troncos | Al menos 1 tronco | Troncos por mundo |
|---|---|---|---|
| Este agente (híbrido) | 18 / 20 | 18 / 20 | 17,0 |
| Caminar y golpear (sin visión) | 1 / 20 | 6 / 20 | 1,0 |
| Teclas aleatorias | 0 / 20 | 0 / 20 | 0,0 |

Criterio de éxito predefinido antes del entrenamiento: al menos 15 de 20 mundos nuevos y al menos 8 mundos más que el mejor jugador simple. Veredicto publicado: PASS. En la mitad de los mundos exitosos se alcanzaron los 4 troncos en menos de 24 segundos. Precisión del sistema visual en mundos nuevos: F1 de 0,92 para troncos y 0,95 para hojas.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; dado que la red es MobileNetV3-Small (arquitectura de tamaño móvil, clasificación por parches 32 × 18), la inferencia es viable en CPU dedicada y en GPU de consumo de gama media y baja.
- GPU recomendadas: no se especifican; por arquitectura y carga de trabajo, no requiere GPU de centro de datos (A100, H100) ni tarjetas de gama alta.
- Cabida en GPU de consumo: previsiblemente sí en cualquier GPU de consumo reciente, así como en CPU; el cuello de botella real del experimento es el renderizado del juego, no la red.
- Opciones de despliegue: ejecución por línea de comandos en Linux (`python code/play.py run --player ai --weights model.pth --starts starts.json --only 7001-7001 --film --out out/`), con instancia propia de Luanti 5.6.1 lanzada en segundo plano bajo X virtual. Dependencias: `minetest`, `minetest-data`, `xvfb`, `ffmpeg`, `torch`, `torchvision`, `opencv-python-headless`, `mss` y `python-xlib`.
- Latencia y throughput: no disponibles de forma numérica; se reporta que la mitad de los mundos exitosos completaron los 4 troncos en menos de 24 segundos.
- Nota: el botón de reproducción de la aplicación BOT-MMORPG-AI todavía no soporta Luanti; la ejecución es solo por línea de comandos.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de la misma categoría en la información disponible. La model card únicamente ofrece comparación contra dos políticas triviales de referencia dentro del mismo entorno (caminar y golpear, y teclas aleatorias).

| Sistema | Tipo de política | 4 o más troncos (20 mundos) | Visión aprendida | Licencia |
|---|---|---|---|---|
| Este paquete (`autoteach-luanti-wood`) | Híbrida (CNN + reglas) | 18 / 20 | Sí (MobileNetV3-Small) | LGPL-2.1 |
| Caminar y golpear | Script fijo sin percepción | 1 / 20 | No | no aplica |
| Teclas aleatorias | Política aleatoria | 0 / 20 | No | no aplica |

## Limitaciones y advertencias

- Alcance funcional muy limitado: no craftea, no construye, no combate, no sobrevive a la noche ni realiza tareas encadenadas más allá de talar un árbol.
- Confusiones visuales reconocidas: puede confundir piedra oscura con corteza durante algún instante.
- Fallos registrados en el test: 2 de los 20 mundos fallaron; uno por perderse en un desierto y otro por caer en un barranco.
- Entorno de evaluación restringido: terreno abierto, un árbol a entre 10 y 30 bloques de distancia, luz diurna y sin daño. No hay garantía de comportamiento fuera de esas condiciones.
- No determinismo: los resultados varían entre ejecuciones por operar en tiempo real (se documentan repeticiones con 4, 14 y 22 troncos frente a 16, 14 y 19 en el test original).
- No es un modelo de lenguaje: no procesa instrucciones textuales ni proporciona-salida textual; el tag `image-classification` describe únicamente el clasificador de parches.
- Licencia LGPL-2.1: afecta al código y a las obras derivadas distribuidas; conviene revisar obligaciones de redistribución y enlazado antes de integrarlo en productos propietarios.
- Restricciones de uso del juego: la model card pide ejecutarlo en mundos propios y no en servidores de terceros sin autorización.
- Estabilidad de dependencias: la ejecución se apoya en Luanti/Minetest 5.6.1, `xvfb`, cortes de pantalla y control X11; cambios en versiones del juego o del entorno gráfico pueden romper la tubería.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, lo que indica ausencia de validación externa más allá de la evidencia publicada por el propio autor.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-luanti-wood
- Sitio oficial del juego Luanti (Minetest): https://www.luanti.org/
- Repositorio del proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo tutorial completo: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/tutorials/autoteach-luanti-wood/tutorial-16x9.mp4
