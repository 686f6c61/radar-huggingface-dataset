# ruslanmv/autoteach-crafter-facing

## Resumen

AutoTeach Crafter Facing es un clasificador de imágenes basado en MobileNetV3 que identifica el bloque que el jugador tiene delante en el videojuego de supervivencia 2D Crafter (un entorno tipo Minecraft). Desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI, el modelo recibe una captura completa del juego en formato RGB de 128×128 píxeles y devuelve una de cinco clases: `grass`, `tree`, `water`, `stone` o `sand`. Este tipo de percepción es un requisito previo para que un agente automatizado pueda talar árboles, beber agua o minar piedra.

El modelo se entrenó mediante el sistema AutoTeach del proyecto BOT-MMORPG-AI, con etiquetas derivadas directamente del mapa del mundo del juego (el tile al que mira el jugador). Con unos 5 ms por imagen en CPU, está pensado para integrarse en bucles de agentes en tiempo real sin necesidad de GPU. Su relevancia es acotada: no es un modelo de propósito general, sino un componente especializado de percepción para investigación en agentes de juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificador de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 128×128 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint cargado con `torch.load(weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional MobileNetV3 que toma la imagen completa del juego redimensionada a 128×128 píxeles en RGB y produce una clasificación entre cinco clases de bloque. La salida es una única etiqueta por imagen, sin detección de objetos ni segmentación.

El entrenamiento se realizó con el sistema AutoTeach de BOT-MMORPG-AI sobre aproximadamente 200 vidas cortas en mundos aleatorios de Crafter con un jugador errante. Las etiquetas se obtuvieron del propio mapa del mundo (el tile al que mira el jugador), descartando imágenes en las que una criatura ocupaba ese tile o en las que aparecía un bloque más raro. La versión 2 del modelo mejora a la versión 1 (3545/3610) gracias a más grabaciones y más entrenamiento. Los pesos se cargan con `weights_only=True` y verificación de hash.

## Capacidades

- Clasificación de imagen en cinco clases: `grass`, `tree`, `water`, `stone` y `sand`.
- Entrada de imagen RGB completa del juego a 128×128 píxeles.
- Inferencia rápida en CPU (aproximadamente 5 ms por imagen).
- Funciona con imágenes nocturnas (más oscuras), incluidas en el conjunto de test.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo: no produce texto ni acciones, solo etiquetas.

## Casos de uso

- Agente de recolección de recursos: antes de talar un árbol o minar piedra, el bot consulta al modelo qué bloque tiene delante y decide la acción adecuada.
- Navegación hacia agua: un agente sediento puede usar el clasificador para detectar `water` en la dirección en la que mira y orientarse hacia ella.
- Bucle de percepción en tiempo real: con ~5 ms por imagen en CPU, el modelo puede ejecutarse en cada paso del agente sin cuello de botella.
- Investigación en aprendizaje por refuerzo sobre Crafter: sirve como módulo de percepción preentrenado para reducir la carga de exploración en tareas de supervivencia.
- Entrenamiento de políticas jerárquicas: el clasificador actúa como capa de percepción de bajo nivel que alimenta a un planificador de alto nivel.
- Evaluación de agentes en mundos nuevos: al generalizar a mundos con otra semilla (3601/3610), permite medir el comportamiento de bots en entornos no vistos durante el entrenamiento.
- Docencia y experimentación con AutoTeach: ejemplo reproducible de cómo etiquetar automáticamente datos de un juego a partir de su mapa interno.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Imágenes reservadas de los mundos de entrenamiento | 99,6 % (macro-F1 0,996) |
| Mundos nuevos con otra semilla | 3601 / 3610 (99,8 %) |
| Línea base (adivinar siempre `grass`) | 1936 / 3610 (54 %) |
| Versión 1 en mundos nuevos | 3545 / 3610 |

El autor señala que `sand` es la clase más débil (F1 0,99) por ser el bloque más raro en los mundos de entrenamiento. Las imágenes nocturnas están incluidas en el conjunto de test.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para inferencia en CPU.
- GPU recomendadas: no aplica; no se requieren GPU para el uso previsto.
- Cabe en cualquier equipo: ~5 ms por imagen en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-crafter-facing my_picture.png`).
- Latencia y throughput estimados: aproximadamente 5 ms por imagen en CPU (unos 200 FPS teóricos en un solo hilo, sin datos de medición formal).

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la información disponible. Se trata de un clasificador específico de un entorno de juego concreto (Crafter), sin alternativas directas documentadas en la ficha.

## Limitaciones y advertencias

- Solo clasifica cinco clases de bloque; no detecta criaturas, objetos ni otros elementos del juego.
- `sand` presenta el rendimiento más bajo (F1 0,99), al ser el bloque más raro en entrenamiento.
- Las imágenes nocturnas son más oscuras y pueden degradar la precisión, aunque están incluidas en el test.
- Depende de la apariencia visual concreta de Crafter; no generaliza a otros juegos ni a versiones gráficas distintas.
- No es un modelo generativo ni un agente: no planifica ni ejecuta acciones por sí mismo.
- Licencia MIT, sin restricciones para uso comercial, pero el modelo no incluye archivos del juego.
- Uso previsto: investigación y aprendizaje en Crafter; no se documentan garantías para producción fuera de ese contexto.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-crafter-facing
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Crafter (Danijar Hafner): https://github.com/danijar/crafter
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-crafter-facing.mp4
