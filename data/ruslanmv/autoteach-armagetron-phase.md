# ruslanmv/autoteach-armagetron-phase

## Resumen

AutoTeach · Armagetron Advanced es un clasificador de imágenes entrenado para determinar en qué fase de una ronda del juego libre de motos de luz Armagetron Advanced se encuentra una captura de pantalla. El modelo distingue entre tres clases: `early` (primeros 4 segundos), `mid` (entre 4 y 12 segundos) y `late` (a partir de 12 segundos, cuando la arena se llena de muros de luz). Lo desarrolla el autor de Hugging Face ruslanmv dentro del proyecto BOT-MMORPG-AI, y se publica explícitamente como un "mundo de pruebas para desarrolladores" (developer test world), no como un modelo recomendado para producción.

El modelo se entrenó con el sistema Premium AutoTeach de BOT-MMORPG-AI, que genera las etiquetas automáticamente a partir del reloj de ronda que registra el propio juego en su log, sin anotación humana. El pipeline declarado es `image-classification` y la librería es PyTorch. El repositorio ocupa 0.0 GB, lo que sugiere que los pesos no están incluidos o son mínimos, y no se especifican parámetros, arquitectura ni longitud de contexto en la información disponible.

Su relevancia es limitada y de carácter experimental: sirve como banco de pruebas para validar el flujo de entrenamiento automático de BOT-MMORPG-AI en un entorno de juego controlado, con métricas publicadas de forma honesta (68 % de acierto global, macro-F1 0.69 frente a 0.24 de adivinar al azar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de clasificacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-2.0 |
| Formato de pesos | no disponible (libreria PyTorch; repositorio de 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura concreta del modelo (tipo de red, capas, tamaño de entrada o número de parámetros). El pipeline declarado es `image-classification` y la librería es PyTorch, pero la model card no detalla la topología.

El entrenamiento se realizó mediante el sistema Premium AutoTeach del proyecto BOT-MMORPG-AI. Las etiquetas se obtuvieron automáticamente del reloj de ronda del propio juego registrado en el log, sin intervención humana. La evaluación se llevó a cabo sobre tres sesiones de juego nuevas que el modelo no había visto, con un número distinto de ciclos de IA. No se especifican el número de imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de aumento de datos o ajuste fino.

## Capacidades

- Clasificación de imágenes de capturas de pantalla de Armagetron Advanced en tres clases: `early`, `mid` y `late`.
- Predicción basada en una única imagen (single picture), según la model card.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos especiales como thinking.
- El modelo está etiquetado con los tags `game-ai`, `bot-mmorpg-ai`, `autoteach`, `research`, `racing` y `dev-test-world`.

## Casos de uso

- Validación del pipeline AutoTeach de BOT-MMORPG-AI: el modelo sirve como prueba de concepto para comprobar que el sistema de etiquetado automático a partir de logs del juego produce clasificadores funcionales en un entorno controlado.
- Detección de fase de ronda en bots de investigación: un bot experimental podría usar la salida `early`/`mid`/`late` para ajustar su estrategia (por ejemplo, ser más agresivo en `late` cuando la arena se llena de muros), aunque el propio autor advierte que el modelo no está recomendado para uso real.
- Generación de datos de entrenamiento para otros modelos: las predicciones pueden servir como etiquetas preliminares en experimentos de aprendizaje por refuerzo o imitación dentro de entornos de prueba.
- Estudio de clasificación de imágenes con etiquetas derivadas de logs: caso académico para evaluar técnicas de supervisión débil (weak supervision) donde las etiquetas provienen de una fuente estructurada del propio entorno.
- Depuración de sistemas de captura de pantalla en tiempo real: permite verificar que el pipeline de captura y preprocesado de imágenes del bot entrega frames interpretables por la red.
- Benchmark interno de referencia: con 421/619 aciertos (68 %) y macro-F1 0.69 frente a 0.24 de azar, establece una línea base medible para futuras versiones del mismo sistema AutoTeach.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre tres sesiones de juego nuevas no vistas durante el entrenamiento, con un número distinto de ciclos de IA:

| Clase | F1 |
|---|---|
| Early | 0.87 |
| Late | 0.73 |
| Mid | 0.49 |
| Global | 421 / 619 aciertos (68 %), macro-F1 0.69; azar = 0.24 |

El autor señala que las clases `mid` y `late` se confunden con frecuencia porque la cámara puede apuntar en dirección opuesta a los muros. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo; el repositorio ocupa 0.0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se integra en la aplicación BOT-MMORPG-AI mediante la ruta "ModelHub → Download models → Test worlds" y la opción "Try it" sobre capturas propias. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (clasificador de imágenes específico para un videojuego concreto, entrenado con etiquetas automáticas de logs) es muy nichada y no se citan alternativas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruslanmv/autoteach-armagetron-phase | no disponible | no aplica | 68 % acierto, macro-F1 0.69 | GPL-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor lo marca como "developer test world": hecho para probar BOT-MMORPG-AI, no es un modelo recomendado.
- Confusión notable entre las clases `mid` y `late` (F1 de 0.49 en `mid`), atribuida a que la cámara puede no apuntar a los muros de luz.
- Riesgo de alucinación en el sentido de clasificaciones erróneas cuando la imagen no se parece a las condiciones de entrenamiento (por ejemplo, ángulos de cámara distintos o resoluciones diferentes).
- Entrenado y evaluado únicamente en Armagetron Advanced; no generaliza a otros juegos ni a otras tareas de visión.
- La licencia GPL-2.0 impone obligaciones de copyleft: cualquier obra derivada distribuida debe publicarse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- No se especifican parámetros, arquitectura ni formato de pesos, lo que dificulta la reproducibilidad y la integración en infraestructuras estándar.
- El repositorio ocupa 0.0 GB, por lo que no queda claro si los pesos están realmente disponibles para descarga directa o solo a través de la aplicación BOT-MMORPG-AI.
- El juego Armagetron Advanced es GPL-2.0 y no se incluye en el repositorio; debe obtenerse por separado.
- No hay información sobre sesgos, idiomas ni comportamiento fuera de las tres sesiones de evaluación publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-armagetron-phase
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de Armagetron Advanced: https://www.armagetronad.org/
- Vídeo de evidencia: evidence.mp4 (referenciado en la model card del repositorio)
- Imagen de ejemplo: example.jpg (referenciada en la model card del repositorio)
