# ruslanmv/autoteach-kaz-danger

## Resumen

AutoTeach · Knights Archers Zombies es un clasificador de imágenes binario desarrollado por ruslanmv dentro del proyecto BOT-MMORPG-AI. El modelo observa una captura completa del campo de juego del entorno `knights_archers_zombies_v11` de PettingZoo y determina si algún zombi se encuentra cerca de la línea de defensores situada en la parte inferior de la pantalla, devolviendo la etiqueta `danger` o `safe`.

No se trata de un modelo de lenguaje ni de un agente jugador, sino de un componente perceptivo de un pipeline mayor: un mundo de pruebas para desarrolladores que sirve para validar la fábrica de modelos de BOT-MMORPG-AI y el bucle de entrenamiento con datos etiquetados automáticamente desde el propio simulador. La arquitectura es MobileNetV3 con entrada RGB de 320×180 y dos clases de salida.

Su relevancia es metodológica más que de producto: demuestra cómo generar etiquetas fiables a partir del estado interno del juego (la lista de zombis) y entrenar un clasificador ligero que generaliza a partidas nuevas con semillas distintas, alcanzando 1674 aciertos sobre 1687 en partidas no vistas. El repositorio tiene 0 descargas y 0 likes, y el tamaño publicado es de 0.0 GB, por lo que los pesos no parecen estar realmente alojados en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 320×180 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (carga con `torch.load(weights_only=True)`, presumiblemente `.pt`/`.pth`) |

## Arquitectura y entrenamiento

El modelo es un MobileNetV3 adaptado por la fábrica de modelos de BOT-MMORPG-AI (`factory.py make kaz`), con entrada de imagen RGB de 320×180 píxeles y una cabeza de clasificación de dos clases (`danger`, `safe`). No hay información publicada sobre el número exacto de parámetros, la variante concreta de MobileNetV3 (Large o Small) ni la configuración de entrenamiento (épocas, optimizador, aumentos de datos).

Los datos provienen del entorno `knights_archers_zombies_v11` de PettingZoo (butterfly), configurado con 2 arqueros, 2 caballeros y hasta 10 zombis, con los héroes actuando de forma aleatoria. Las etiquetas se generan automáticamente a partir de la lista de zombis del propio juego, tomando el zombi más cercano a la línea de defensa; las imágenes intermedias o ambiguas se descartaron del conjunto. La carga de pesos usa `torch.load` con `weights_only=True` y verificación de hash, lo que reduce el riesgo de ejecución de código arbitrario al importar el modelo.

## Capacidades

- Clasificación binaria de imágenes de juego en dos clases: `danger` y `safe`.
- Detección de proximidad de zombis a la línea de defensores en el entorno Knights Archers Zombies.
- Generalización a partidas nuevas con semillas distintas a las del entrenamiento (99% de acierto reportado).
- Integración como componente perceptivo dentro de pipelines de agentes de BOT-MMORPG-AI.
- Carga segura de pesos con `weights_only=True` y comprobación de hash.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión general fuera del dominio del juego ni capacidades multilingües.

## Casos de uso

- Validación de la fábrica de modelos de BOT-MMORPG-AI: sirve como prueba de humo para comprobar que el pipeline `factory.py make kaz` produce artefactos cargables y con rendimiento aceptable antes de entrenar modelos sobre juegos reales.
- Etiquetado automático desde el simulador: el flujo demuestra cómo extraer etiquetas fiables del estado interno del juego (lista de zombis) en lugar de anotación manual, patrón reutilizable en otros entornos PettingZoo.
- Componente de percepción en un agente jerárquico: la salida `danger`/`safe` puede alimentar una política de alto nivel que decida cuándo reposicionar defensores o gastar recursos.
- Investigación en aprendizaje por refuerzo con recompensas derivadas de percepción: el clasificador puede usarse como módulo de recompensa o de terminación en entornos de prueba.
- Docencia y tutoriales sobre visión por computador aplicada a videojuegos: el modelo es pequeño, la licencia es MIT y el dataset es reproducible con `pip install "pettingzoo[butterfly]"`.
- Benchmarking de modelos ligeros de clasificación: MobileNetV3 a 320×180 con dos clases sirve como línea base para comparar arquitecturas en tareas de percepción de juego.
- Pruebas de robustez ante cambios de semilla: el conjunto de evaluación con otra semilla (1674/1687) permite medir deriva de rendimiento al variar la distribución de partidas.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Imágenes reservadas de las partidas de entrenamiento | 810 / 810 (100%) |
| Partidas nuevas, grabadas después con otra semilla | 1674 / 1687 (99%) |
| Línea base "siempre safe" | 1040 / 1687 (62%) |

No se han publicado resultados de benchmarks estándar (ImageNet, MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es específico de dominio y no es comparable con modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB en FP32 para una MobileNetV3 a 320×180; no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos con soporte PyTorch.
- Opciones de despliegue: PyTorch nativo (`torch.load` con `weights_only=True`), exportación a TorchScript u ONNX no documentada pero viable; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; para una MobileNetV3 a 320×180 se espera latencia de milisegundos en GPU consumer, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach · Knights Archers Zombies (este modelo) | MobileNetV3 | 320×180 RGB | 2 | MIT | Hugging Face (repo de 0.0 GB) |
| Otros modelos de BOT-MMORPG-AI | MobileNetV3 (fábrica) | no disponible | variable | MIT (presumible) | no disponible |
| Clasificadores MobileNetV3 preentrenados en ImageNet | MobileNetV3 | 224×224 RGB | 1000 | Apache 2.0 / BSD | Amplia |
| Clasificadores específicos de juego en PettingZoo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas públicas directamente comparables para esta tarea concreta; la comparativa con modelos de lenguaje no aplica.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: solo distingue `danger`/`safe` en Knights Archers Zombies con la configuración descrita (2 arqueros, 2 caballeros, hasta 10 zombis); no generaliza a otros juegos ni a variantes del entorno.
- Sesgo de etiquetado: las etiquetas provienen de la lista de zombis del juego y se descartaron imágenes intermedias, lo que puede introducir un sesgo hacia estados claramente separables y degradar el rendimiento en situaciones límite.
- Riesgo de falsos negativos en `safe`: con una línea base del 62% para "siempre safe", un fallo del clasificador puede traducirse en no reaccionar ante una amenaza real; conviene calibrar el umbral según el coste asimétrico de los errores.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks de NLP.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin archivos del juego; el uso del entorno PettingZoo está sujeto a su propia licencia MIT.
- El repositorio figura con 0.0 GB y 0 descargas, por lo que la disponibilidad real de los pesos no está garantizada; verificar antes de integrarlo en producción.
- No hay información sobre cuantizaciones, latencia ni requisitos exactos de memoria; cualquier estimación debe validarse empíricamente.
- El autor lo etiqueta explícitamente como "developer test world", no como modelo listo para jugar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-kaz-danger
- Entorno Knights Archers Zombies de PettingZoo: https://pettingzoo.farama.org/environments/butterfly/knights_archers_zombies/
- Documentación de PettingZoo (butterfly): https://pettingzoo.farama.org/environments/butterfly/
- Proyecto BOT-MMORPG-AI: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
