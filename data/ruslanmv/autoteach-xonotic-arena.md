# ruslanmv/autoteach-xonotic-arena

## Resumen

AutoTeach · Xonotic: which arena is this? es un clasificador de imágenes desarrollado por ruslanmv que identifica en cuál de los cinco mapas de Xonotic (stormkeep, solarium, glowplant, afterslime y catharsis) se está disputando una partida a partir de una única captura de pantalla. Xonotic es un shooter de arena 3D libre y gratuito, y este modelo resuelve el problema de reconocimiento de escenario para agentes de juego automatizados, bots y herramientas de análisis de partidas.

El modelo se entrenó con el sistema Premium AutoTeach del proyecto BOT-MMORPG-AI del mismo autor, utilizando imágenes capturadas por un espectador que sigue a los bots integrados de Xonotic en un servidor local. La etiqueta de cada imagen es el mapa que cargó el juego, por lo que el conjunto de datos se generó de forma automática sin etiquetado humano. El repositorio de Hugging Face ocupa 0.0 GB y no se especifican la arquitectura concreta ni el número de parámetros en la información disponible.

El resultado publicado es de 316 aciertos sobre 494 imágenes (64 % de exactitud) en cinco partidas nuevas no vistas durante el entrenamiento, con un macro-F1 de 0.63 frente a un 0.07 esperado por azar. Es un modelo de investigación con 0 descargas y 0 likes en el momento de la consulta, orientado a experimentación con bots de juego más que a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de imágenes en PyTorch) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la salida son etiquetas de mapa, no texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible (librería PyTorch; no se detalla si safetensors, .pt o .bin) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del clasificador: solo se indica que es un modelo de PyTorch con pipeline de clasificación de imágenes. No se especifica si emplea una CNN, un ViT o un backbone preentrenado, ni el número de parámetros o la resolución de entrada.

El entrenamiento se realizó con Premium AutoTeach de BOT-MMORPG-AI. Las imágenes provienen de partidas de los bots integrados de Xonotic en un servidor local, con una cámara en modo espectador que sigue a los bots. La etiqueta de cada muestra es el mapa cargado por el juego, lo que elimina el etiquetado manual. La evaluación se hizo sobre cinco partidas nuevas no vistas, con bots más fuertes y en menor número que en entrenamiento, lo que explica parte de la caída de rendimiento respecto al conjunto de entrenamiento. No se menciona el uso de RLHF, DPO ni técnicas de aumento de datos.

## Capacidades

- Clasificación de imágenes de partidas de Xonotic en una de cinco clases: stormkeep, solarium, glowplant, afterslime y catharsis.
- Reconocimiento de escenario a partir de una sola captura de pantalla, sin necesidad de secuencias temporales.
- Integración con BOT-MMORPG-AI mediante ModelHub (descarga de modelos) y la función "Try it" para probar capturas propias.
- Salida de etiqueta de mapa con puntuaciones por clase (F1 por arena reportado en la model card).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Bots de juego conscientes del escenario: un agente de Xonotic puede consultar el clasificador en cada frame o cada pocos frames para saber en qué mapa está y activar políticas específicas (rutas, puntos de control, estrategias de recogida de ítems) sin depender de la API del servidor.
- Análisis automático de partidas grabadas: procesar capturas de demos o vídeos para segmentar automáticamente por mapa y generar estadísticas de tiempo jugado por arena.
- Indexación y etiquetado de contenido: clasificar capturas de streaming o clips de la comunidad para organizar bibliotecas por mapa sin intervención manual.
- Detección de cambios de mapa en directo: en una retransmisión o en un servidor con rotación de mapas, el modelo permite detectar el cambio de arena a partir de la imagen y disparar avisos o transiciones en la interfaz.
- Investigación en aprendizaje por refuerzo con recompensa visual: usar la etiqueta de mapa como señal auxiliar para entrenar agentes que deban generalizar entre escenarios.
- Prototipado de pipelines de visión para juegos: sirve como ejemplo reproducible de AutoTeach para generar clasificadores de escenario en otros juegos con bots integrados, reutilizando la misma metodología.
- Control de calidad de datos de entrenamiento: verificar que las capturas almacenadas corresponden al mapa declarado en los metadatos antes de usarlas en otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre cinco partidas nuevas no vistas (bots más fuertes y menos numerosos):

| Arena | F1 |
|---|---|
| solarium | 0.81 |
| catharsis | 0.66 |
| afterslime | 0.64 |
| stormkeep | 0.61 |
| glowplant | 0.43 |
| Conjunto completo | 316 / 494 aciertos (64 %), macro-F1 0.63 |

Referencia de azar: 0.07 (cinco clases). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni tamaño de entrada; el repo ocupa 0.0 GB, lo que sugiere un modelo pequeño).
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que quepa en cualquier GPU consumer, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado explícitamente; el tamaño del repo (0.0 GB) apunta a que sí.
- Opciones de despliegue: PyTorch (librería declarada); integración con BOT-MMORPG-AI mediante ModelHub. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación de mapas de Xonotic en la información proporcionada. Como referencia de categoría, los clasificadores de imágenes genéricos (ResNet, ViT, ConvNeXt) podrían ajustarse para la misma tarea, pero no se han encontrado resultados publicados que permitan comparar parámetros, contexto, rendimiento o licencia con este modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach · Xonotic | No disponible | No aplica | 64 % exactitud, macro-F1 0.63 | GPL-3.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Exactitud moderada: 64 % global y F1 de 0.43 en glowplant. La propia model card advierte que, cuando la cámara está cerca de una pared de metal gris, glowplant, afterslime y stormkeep se confunden entre sí.
- Dependencia de la cámara: el modelo se entrenó con la cámara en modo espectador siguiendo a bots; su rendimiento con perspectiva en primera persona u otros ángulos no está documentado.
- Evaluación limitada: solo cinco partidas nuevas y bots más fuertes y menos numerosos; no hay validación cruzada ni pruebas en servidores públicos con muchos jugadores.
- Sesgo de dominio: entrenado exclusivamente con imágenes de Xonotic; no generaliza a otros juegos ni a mapas distintos de los cinco incluidos.
- Licencia GPL-3.0: impone obligaciones de copyleft si se distribuye el modelo o software derivado; conviene revisar la compatibilidad antes de integrarlo en productos propietarios.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar una etiqueta incorrecta con alta confianza en escenas ambiguas; no se documentan calibraciones de probabilidad.
- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento continuado.
- El juego Xonotic no se incluye en el repositorio; debe obtenerse por separado desde xonotic.org.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-xonotic-arena
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Xonotic (juego): https://xonotic.org/
- Vídeo de evidencia: evidence.mp4 (referenciado en la model card del repositorio)
- Imagen de ejemplo: example.jpg (referenciada en la model card del repositorio)
