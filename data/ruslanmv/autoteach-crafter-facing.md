# ruslanmv/autoteach-crafter-facing

## Resumen

`ruslanmv/autoteach-crafter-facing` es un clasificador de imágenes de pequeña escala entrenado para el videojuego de supervivencia 2D Crafter, una suerte de Minecraft bidimensional desarrollado por Danijar Hafner. El modelo responde a una pregunta muy concreta: qué bloque tiene el jugador justo delante (hierba, árbol, agua, piedra o arena). Es, por tanto, un componente auxiliar para agentes automáticos que necesitan percibir el entorno antes de actuar, por ejemplo para talar, beber o minar.

Lo desarrolla el usuario de Hugging Face ruslanmv mediante la herramienta AutoTeach, integrada en su proyecto BOT-MMORPG-AI. La arquitectura es una MobileNetV3 que recibe la imagen completa del juego reescalada a 128×128 píxeles en RGB y devuelve una de cinco clases. No es un modelo de lenguaje: no genera texto ni razona, sino que realiza clasificación visual de fotograma único.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación y aprendizaje dentro del ecosistema Crafter, con licencia MIT y un rendimiento reportado de 3601 aciertos sobre 3610 imágenes de mundos nuevos (99,8 %). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 128×128 RGB) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; el autor no documenta variantes GGUF u otras) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`), sin safetensors ni GGUF documentados |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3 adaptada por la factoría de modelos de BOT-MMORPG-AI. La entrada es la imagen completa del juego reescalada a 128×128 píxeles en RGB y la salida es una distribución sobre cinco clases: `grass`, `tree`, `water`, `stone` y `sand`. No hay componente de lenguaje ni de secuencia; es un clasificador convolucional puro orientado a inferencia rápida (unos 5 ms por imagen en CPU según el autor).

Los datos de entrenamiento provienen de aproximadamente 200 partidas cortas en mundos aleatorios de Crafter con un jugador errante. Las etiquetas se extraen directamente del mapa del mundo del propio juego: el bloque al que mira el jugador. Se excluyeron las imágenes en las que una criatura ocupaba esa casilla o en las que aparecía un bloque más raro que los cinco contemplados. La versión 2 del modelo, según la model card, amplía las grabaciones y el entrenamiento respecto a la versión 1, que obtenía 3545 aciertos sobre 3610. No se documenta el número de tokens ni de imágenes exactas, ni el uso de RLHF, DPO o técnicas de alineación, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación visual de fotograma único: identifica el bloque situado frente al jugador entre cinco categorías (hierba, árbol, agua, piedra, arena).
- Funciona con imágenes nocturnas, más oscuras, que el autor incluye explícitamente en el conjunto de prueba.
- Inferencia muy ligera: alrededor de 5 ms por imagen en CPU, lo que permite su uso en bucles de agente en tiempo real.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento, generación de texto, código, matemáticas, visión general, audio ni capacidades multilingües.
- Integración con la CLI de BOT-MMORPG-AI para predicción sobre imágenes sueltas.

## Casos de uso

- Agente de navegación en Crafter: el bot consulta el modelo en cada fotograma para saber si tiene un árbol delante antes de decidir talar, o agua antes de beber. La latencia de milisegundos permite integrarlo en el bucle de decisión sin cuello de botella perceptible.
- Recolección de recursos automatizada: el agente detecta piedra o árbol en la casilla frontal y activa la acción de minado o tala correspondiente, evitando acciones inválidas sobre hierba o arena.
- Supervivencia autónoma: la detección de agua permite al agente saciar la sed cuando su indicador interno baja, cerrando el ciclo percepción-acción con un clasificador especializado.
- Investigación en aprendizaje por refuerzo: sirve como módulo de percepción congelado para experimentos donde se entrena una política sobre representaciones precomputadas, reduciendo el coste de entrenamiento al no requerir un codificador visual desde cero.
- Docencia y prototipado de pipelines de IA para videojuegos: el ejemplo de AutoTeach ilustra cómo etiquetar datos a partir del propio estado del juego y entrenar un clasificador pequeño con resultados casi perfectos en dominios cerrados.
- Pruebas de robustez visual: al incluir imágenes nocturnas y de distintos mundos, puede emplearse para evaluar la degradación de clasificadores convolucionales ante cambios de iluminación en entornos de juego.
- Componente de un sistema mayor de bot MMORPG: se integra como plugin de percepción dentro de BOT-MMORPG-AI, combinándose con otros clasificadores o políticas para tareas de mayor nivel.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Imágenes reservadas de los mundos de entrenamiento | 99,6 % de acierto (macro-F1 0,996) |
| Mundos nuevos, grabados después con otra semilla | 3601 / 3610 (99,8 %) |
| Línea base trivial (adivinar siempre "grass") | 1936 / 3610 (54 %) |
| Versión 1 del modelo en la misma prueba de mundos nuevos | 3545 / 3610 |
| F1 de la clase "sand" | 0,99 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes de dominio cerrado.

## Requisitos de hardware

- VRAM estimada: mínima. Una MobileNetV3 con entrada de 128×128 y cinco clases ocupa del orden de megabytes en memoria; no se dispone de cifra exacta en la información proporcionada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo está pensado para ejecutarse incluso en CPU.
- Cabe en cualquier GPU consumer e integrada; el autor reporta unos 5 ms por imagen en CPU.
- Opciones de despliegue: la CLI propia de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict`), o carga directa con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 5 ms por imagen en CPU según el autor; el throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Acierto reportado | Licencia |
|---|---|---|---|---|---|
| autoteach-crafter-facing (este) | MobileNetV3 | 5 | 128×128 RGB | 99,8 % en mundos nuevos | MIT |
| Versión 1 del mismo modelo | MobileNetV3 | 5 | 128×128 RGB | 98,2 % (3545/3610) | MIT |
| Clasificador trivial "siempre grass" | Línea base | 1 | no aplica | 54 % | no aplica |

No se dispone de información sobre otros clasificadores comparables para Crafter en la documentación proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente cerrado: solo distingue cinco bloques; cualquier otro bloque o elemento del juego queda fuera de su alcance y puede confundirse con una de las cinco clases.
- La clase "sand" es la más débil (F1 0,99) por ser el bloque más raro en los mundos de entrenamiento, lo que puede generar falsos negativos en terrenos arenosos.
- Las imágenes con criaturas sobre la casilla frontal o con bloques raros se excluyeron del entrenamiento, por lo que el modelo no está entrenado para esos casos y su comportamiento ante ellos es incierto.
- Solo se evaluó sobre imágenes de Crafter; no generaliza a otros juegos ni a imágenes del mundo real.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificación errónea en condiciones de iluminación o texturas no vistas.
- Licencia MIT, que permite uso comercial y modificación con atribución; el autor restringe el uso declarado a investigación y aprendizaje en Crafter, aunque la licencia no impone esa restricción legalmente.
- No se incluyen archivos del juego en el repositorio; es necesario instalar Crafter por separado.
- El repositorio no registra descargas ni validación externa por parte de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-crafter-facing
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Crafter (juego original, Danijar Hafner): https://github.com/danijar/crafter
- Página de Crafter en PyPI: `pip install crafter`
