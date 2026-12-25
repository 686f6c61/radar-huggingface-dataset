# ruslanmv/autoteach-carracing-smooth

## Resumen
`autoteach-carracing-smooth` (etiquetado como "Version 2" en su model card) es un modelo de conducción autónoma para el entorno CarRacing de Gymnasium, publicado por el usuario de Hugging Face `ruslanmv`. El modelo observa la imagen renderizada del juego y produce la acción de dirección, mientras que el acelerador y el freno se gestionan mediante una regla de velocidad fija externa al modelo. Su declaración explícita es ser un "test world" de investigación, no un modelo recomendado para producción.

La relevancia del modelo radica en que resuelve un problema concreto frente a su predecesor (`autoteach-carracing-play`): reduce el temblor del volante manteniendo la cobertura de pista. Sobre 20 pistas nuevas de unos 20 segundos cada una, el modelo cubre el 58 % de la pista con 3,5 oscilaciones visibles por cada 100 pasos, frente a 7,1 del modelo v1, y un movimiento medio del volante por paso de 0,021 frente a 0,084.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y está etiquetado con el pipeline `image-classification` y la librería `pytorch`. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el pipeline declarado es `image-classification` con librería PyTorch; no se detalla la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el modelo procesa una imagen del juego por paso; no se declara ventana de contexto) |
| Tipos de cuantizacion | No disponible (solo se distribuye `model.pth` con carga segura y verificación de hash) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pth`), con manifiesto `student_manifest.json` de carga segura y verificación de hash |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo. La model card indica que el modelo "mira la imagen del juego y conduce el coche por sí mismo", que el pipeline declarado es `image-classification` y que se usa la librería PyTorch. Los artefactos distribuidos son `model.pth` y `student_manifest.json`, descritos como "the steering model (safe loading, hash-checked)". No se indican número de capas, tipo de capas, resolución de entrada ni parámetros totales.

Tampoco se detallan los datos de entrenamiento: no hay número de tokens, composición del dataset, número de episodios, ni mención a RLHF, DPO o cualquier forma de ajuste por preferencias. La única evidencia cualitativa de mejora frente a la versión 1 es la reducción de oscilaciones del volante (de 7,1 a 3,5 por cada 100 pasos) manteniendo la cobertura de pista en el 58 %, lo que sugiere una regularización del control de dirección, aunque el mecanismo técnico no se explicita. La model card incluye también `play_manifest.json` con controles, ajustes de dirección, límites de seguridad, resultados de test y el comando para reproducir la evaluación, así como el directorio `play-events/` con cada decisión tomada en las 20 pistas de prueba.

## Capacidades
- Control visual de un coche en el entorno CarRacing de Gymnasium a partir de la imagen renderizada del juego.
- Salida de una única magnitud: la acción de dirección. El acelerador y el freno provienen de una regla de velocidad simple externa al modelo.
- Suavizado de la acción de dirección: 0,021 de movimiento medio del volante por paso, frente a 0,084 de la versión 1.
- Capacidad declarada de ejecutarse realmente ("runnable"): el modelo juega en la aplicación BOT-MMORPG-AI, sección Model Store → Runnable → Play.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara capacidad multilingüe ni de generación de texto, visión general fuera del juego, audio ni modo de razonamiento.
- Evaluación reproducible: eventos de cada decisión en `play-events/` y comando de repetición en `play_manifest.json`.

## Casos de uso
- Investigación de control visual en videojuegos: el modelo puede usarse como referencia de conducta de dirección en CarRacing para comparar métricas de suavidad de volante (movimiento medio por paso y oscilaciones por cada 100 pasos) frente a otras políticas.
- Entorno de pruebas ("test world") para desarrolladores de bots: la model card lo marca explícitamente como "dev-test-world" y advierte de que no es un modelo recomendado, lo que lo hace adecuado para validar el flujo de carga segura con hash, integración con `play_manifest.json` y reproducción de eventos.
- Estudio de la relación entre suavidad de control y cobertura de pista: los datos publicados (58 % de pista, 3,5 oscilaciones por 100 pasos, 0,5 % de fuera de pista sobre hierba) permiten analizar el compromiso entre estabilidad y avance.
- Integración en BOT-MMORPG-AI como demostración ejecutable: requiere una versión de la aplicación posterior a v0.3.1 para disfrutar del suavizado; en v0.3.1 el modelo también puede ejecutarse pero sin suavizado.
- Reproducción de resultados de investigación: los archivos `play-events/` registran cada decisión en las 20 pistas de prueba y permiten auditar la media obtenida con el mismo comando de repetición.
- Objeto de comparación frente a la versión 1 (`autoteach-carracing-play`) en estudios de eliminación de oscilaciones: la propia model card presenta una tabla comparativa con la versión 1 y con la política "driving straight".

## Benchmarks y rendimiento
La model card publica resultados de evaluación propia sobre 20 pistas nuevas de unos 20 segundos cada una:

| Conductor | Pista cubierta | Oscilaciones visibles (por cada 100 pasos) | Movimiento del volante por paso | Sobre hierba |
|---|---|---|---|---|
| Version 2 (este modelo) | 58 % | 3,5 | 0,021 | 0,5 % |
| Version 1 (`autoteach-carracing-play`) | 58 % | 7,1 | 0,084 | 0 % |
| Driving straight | 9 % | 0 | 0 | 70 % |

Definición de oscilación visible empleada por el autor: el volante gira hacia un lado al menos una décima parte de su recorrido. Veredicto declarado: PASS pero por poco margen; la regla escrita antes del test exigía como máximo la mitad de las oscilaciones de la versión 1 y se obtuvo un 0,49. Un test anterior más estricto, que también contaba correcciones mínimas, falló por poco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; no se indican número de parámetros ni tamaño del modelo. El repositorio ocupa 0,0 GB, por lo que el artefacto `model.pth` es de tamaño reducido, aunque no se puede derivar una cifra de VRAM con rigor.
- GPU recomendadas: no disponible; no se especifica hardware de referencia.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en consumer GPU ni en cuáles.
- Opciones de despliegue: la vía documentada es la aplicación BOT-MMORPG-AI (Model Store → Runnable → Play), con versión posterior a v0.3.1 para el suavizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican medidas por paso ni por segundo.
- Dependencia de entorno: el modelo requiere el videojuego CarRacing de Gymnasium (Box2D, licencia MIT), que no se incluye en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (20 pistas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `autoteach-carracing-smooth` (v2) | No disponible | No aplica / no disponible | 58 % pista, 3,5 oscilaciones/100 pasos, 0,5 % sobre hierba | MIT | Hugging Face, 0 descargas, 0 likes |
| `autoteach-carracing-play` (v1) | No disponible | No aplica / no disponible | 58 % pista, 7,1 oscilaciones/100 pasos, 0 % sobre hierba | No disponible en la información | Hugging Face (enlazado desde la model card) |
| Política "driving straight" | No aplica (regla fija) | No aplica | 9 % pista, 0 oscilaciones, 70 % sobre hierba | No disponible | Línea base incluida en la model card |

No se dispone de datos sobre otros modelos comparables de conducción en CarRacing en la información proporcionada.

## Limitaciones y advertencias
- El propio autor lo califica como "test world: a simple free practice game, not a recommended model"; no debe considerarse listo para producción.
- El resultado del test se declara "PASS, but narrowly", con un margen de 0,49 frente al umbral de 0,5 exigido.
- Un test anterior más estricto, que contaba también correcciones mínimas, falló por poco margen.
- El modelo sigue realizando correcciones pequeñas: "it is calmer, not perfect".
- No completa una vuelta en 20 segundos.
- El control se limita a la dirección: el gas y el freno dependen de una regla de velocidad externa, por lo que el rendimiento depende de esa regla.
- Se registra un 0,5 % del tiempo sobre hierba en la versión 2, frente al 0 % de la versión 1.
- No se dispone de información sobre sesgos, idiomas (los idiomas figuran como no disponibles), ni sobre riesgos de alucinación, dado que el modelo no genera texto.
- La licencia MIT permite uso comercial, pero la model card no ofrece garantías ni documentación de robustez fuera de las 20 pistas evaluadas; el juego CarRacing no se distribuye con el repositorio y se debe obtener por separado (Gymnasium, MIT).
- La integración en BOT-MMORPG-AI requiere una versión posterior a v0.3.1; con v0.3.1 el suavizado no está disponible.
- El repositorio presenta 0 descargas y 0 likes, lo que indica ausencia de validación por parte de terceros en el momento de la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/ruslanmv/autoteach-carracing-smooth
- Versión 1: https://huggingface.co/ruslanmv/autoteach-carracing-play
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Entorno CarRacing de Gymnasium: https://gymnasium.farama.org/environments/box2d/car_racing/
- Vídeo de evidencia (`evidence.mp4`) y `example.jpg`, referenciados en la model card dentro del propio repositorio de Hugging Face.
