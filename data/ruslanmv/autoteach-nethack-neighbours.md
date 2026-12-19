# ruslanmv/autoteach-nethack-neighbours

## Resumen

`ruslanmv/autoteach-nethack-neighbours` es un clasificador de imágenes basado en MobileNetV3, desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI. Su tarea es muy concreta: a partir de una captura del mapa de NetHack renderizado como terminal en color, predice qué hay en la casilla inmediatamente adyacente al héroe (`@`), distinguiendo entre tres clases: `creature` (monstruo o mascota), `doorway` (puerta) y `open` (suelo transitable).

El modelo se presenta explícitamente como un "mundo de prueba para desarrolladores": no es un agente jugador de NetHack, sino una pieza de validación para ajustar el pipeline de entrenamiento de BOT-MMORPG-AI. Aun así, reporta una precisión del 97 % (3384/3473) sobre mazmorras nuevas generadas con otra semilla, frente al 55 % de la línea base trivial que siempre predice `open`.

Es relevante ahora como ejemplo reproducible de cómo entrenar clasificadores visuales pequeños sobre entornos de juego (NetHack Learning Environment), con etiquetado automático derivado del propio estado del juego y verificación de integridad de pesos. El repositorio ocupa 0.0 GB, lo que indica que los pesos no están subidos o son despreciables en tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificador de imágenes, 3 clases) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 189×182 RGB, 13×27 celdas de mapa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True` y hash de pesos) |

## Arquitectura y entrenamiento

El modelo es un MobileNetV3 estándar adaptado a una entrada RGB de 189×182 píxeles, que corresponde a una rejilla de 13×27 celdas del mapa de NetHack. La salida es una clasificación en tres clases: `creature`, `doorway` y `open`. Fue generado con la factoría de modelos de BOT-MMORPG-AI mediante el comando `factory.py make nethack`.

Los datos provienen del NetHack Learning Environment (NLE) de Meta/Facebook AI Research (licencia MIT). El procedimiento de recolección usa un héroe errante y genera una mazmorra nueva cada 500 pasos. Las etiquetas se obtienen directamente del mapa interno del juego, lo que evita etiquetado manual. Se excluyeron las imágenes de puertas sin puerta visible (que el juego representa como suelo) para no introducir ruido en las etiquetas. No se documenta el número total de tokens, épocas, hiperparámetros ni si hubo aumento de datos.

## Capacidades

- Clasificación de imágenes de mapas de NetHack en tres clases: `creature`, `doorway` y `open`.
- Predicción de la casilla adyacente al héroe `@` a partir de una captura del terminal en color.
- Inferencia sobre mazmorras no vistas durante el entrenamiento (evaluado con otra semilla).
- Carga segura de pesos con `torch.load(weights_only=True)` y verificación por hash.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Validación del pipeline de entrenamiento de BOT-MMORPG-AI: sirve como test world para comprobar que la factoría de modelos (`factory.py make nethack`) produce artefactos correctos antes de escalar a tareas más complejas.
- Componente auxiliar en un bot de NetHack: puede integrarse como módulo de percepción local que informe al planificador de si la casilla contigua es transitable, una puerta o una criatura.
- Investigación en aprendizaje por refuerzo sobre NLE: permite evaluar políticas que dependan de una percepción local barata (MobileNetV3) en lugar de procesar el mapa completo.
- Enseñanza de visión por computador aplicada a videojuegos: ejemplo reproducible de clasificación de imágenes con etiquetado automático desde el estado del entorno.
- Benchmark de referencia para tareas de percepción en juegos tipo roguelike: la línea base trivial (`open` siempre) y el F1 por clase permiten comparar modelos mayores.
- Pruebas de integración y CI en el repositorio BOT-MMORPG-AI: al cargar con `weights_only=True` y hash verificado, es adecuado como smoke test de la cadena de carga de pesos.
- Filtrado de datos de entrenamiento: puede usarse para descartar capturas ambiguas (por ejemplo, puertas sin puerta visible) antes de alimentar modelos más grandes.

## Benchmarks y rendimiento

| Test | Aciertos |
|---|---|
| Imágenes reservadas de las mazmorras de entrenamiento | 757 / 780 |
| Mazmorras nuevas (otra semilla) | 3384 / 3473 (97 %) |
| Línea base "siempre `open`" | 1926 / 3473 (55 %) |

La model card indica que `doorway` es la clase más débil, con F1 de 0.85, porque las puertas son marcas naranjas pequeñas y mucho menos frecuentes que el suelo abierto. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño típico de MobileNetV3 (unos pocos millones de parámetros) es del orden de decenas o pocos cientos de MB, pero no se confirma con datos del autor.
- GPU recomendadas: no disponible. Cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para un modelo de este tamaño, aunque no hay cifras publicadas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (el modelo carga con `torch.load(weights_only=True)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, el propio autor incluye una línea base trivial ("siempre `open`", 55 %) frente al 97 % del modelo, pero no hay comparación con otros clasificadores de percepción para NetHack.

## Limitaciones y advertencias

- El autor lo declara explícitamente como "developer test world": está pensado para ajustar el entrenamiento, no para jugar.
- Clase `doorway` débil (F1 0.85): las puertas son pequeñas y raras, lo que provoca falsos negativos.
- Las puertas sin puerta visible (representadas como suelo por el juego) se excluyeron del entrenamiento, por lo que el modelo no las reconocerá como `doorway`.
- El modelo solo clasifica la casilla adyacente al héroe; no tiene percepción global del mapa ni planificación.
- Sesgos conocidos: no se documentan sesgos específicos, pero el desequilibrio de clases (suelo abierto mucho más frecuente) favorece la predicción de `open`.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí puede clasificar erróneamente casillas ambiguas.
- Restricciones de licencia: el modelo es MIT, pero NetHack está bajo NetHack General Public License y NLE bajo MIT; el repositorio no incluye archivos del juego.
- El tamaño del repositorio es 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o son despreciables; conviene verificar antes de usarlo en producción.
- No hay información sobre idiomas, cuantización ni despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-nethack-neighbours
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-nethack-neighbours.mp4
- NetHack: https://www.nethack.org/
- NetHack Learning Environment (NLE): instalable con `pip install nle`
