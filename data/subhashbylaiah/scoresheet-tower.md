# subhashbylaiah/scoresheet-tower

## Resumen

Scoresheet-tower es un modelo de investigación desarrollado por Subhash Bylaiah que aborda un problema muy concreto dentro del análisis ajedrecístico: la reconstrucción de movimientos no registrados en planillas de ajedrez (scoresheets) con casillas vacías. Dado un fragmento de planilla donde faltan anotaciones, el modelo clasifica y ordena los movimientos legales en cada jugada (ply) no registrada, apoyándose en el estado del tablero, la notación cercana y hasta 48 entradas posteriores con sus desplazamientos de ply.

Se trata de un transformer encoder compacto de 6 capas, dimensión 256 y 5,3 millones de parámetros, entrenado con 500 000 partidas de Lichess (agosto de 2026) convertidas en planillas incompletas simuladas durante 100 000 pasos con 256 posiciones por paso. El modelo se publica como un checkpoint PyTorch (`best.pt`) bajo licencia MIT, orientado a integrarse en el sistema de reconstrucción del autor, no como un modelo de propósito general.

Su relevancia es acotada pero clara: demuestra que una tarea de recuperación de información estructurada sobre un dominio cerrado (ajedrez) puede resolverse con un modelo de apenas 5,3 M de parámetros, alcanzando un 58,4 % de top-1 y un 75,0 % de top-2 en el conjunto de test original cuando se combina con filtrado y búsqueda. El sistema final fusiona este modelo con Maia-3 en un modelo híbrido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 6 capas, d=256 |
| Parámetros totales | 5,3 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 48 entradas posteriores con sus desplazamientos de ply (no se especifica en tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (dominio ajedrecístico, notación de jugadas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, claves `model`, `model_cfg`, `step`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas con dimensión oculta de 256, lo que da un total de 5,3 millones de parámetros. La entrada combina el estado del tablero, la notación ajedrecística cercana a las casillas vacías y hasta 48 entradas escritas posteriormente junto con sus desplazamientos de ply. La salida es un ranking de los movimientos legales en cada ply no registrado.

El entrenamiento se realizó sobre 500 000 partidas de Lichess (agosto de 2026), transformadas en planillas incompletas simuladas, durante 100 000 pasos con 256 posiciones por paso. Se empleó una tarea auxiliar consistente en predecir el tablero en los siguientes movimientos escritos. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, lo cual es coherente con una tarea de clasificación estructurada y dominio cerrado. El dataset de Lichess es de dominio público (CC0).

## Capacidades

- Ranking de movimientos legales en plies no registrados de una planilla de ajedrez.
- Lectura conjunta del tablero, la notación cercana y hasta 48 entradas posteriores con sus desplazamientos de ply.
- Predicción auxiliar del tablero en los siguientes movimientos escritos.
- Integración con filtrado y búsqueda para producir la predicción final (58,4 % top-1, 75,0 % top-2 en el test original).
- Fusión con Maia-3 en el sistema híbrido del autor.
- No soporta tool calling, function calling, agentes ni razonamiento multilingüe: es un modelo especializado de clasificación, no un modelo generativo de propósito general.

## Casos de uso

- Reconstrucción de planillas históricas: digitalizar partidas de torneo donde el árbitro o el jugador omitió anotar algunas jugadas, usando el ranking de movimientos legales para proponer candidatos en cada casilla vacía.
- Verificación de transcripciones: comprobar automáticamente planillas ya digitalizadas y detectar entradas inconsistentes comparando la predicción del modelo con la notación registrada.
- Asistencia a árbitros y organizadores: ante una planilla incompleta en una reclamación, generar una lista ordenada de movimientos plausibles para cada ply no registrado y facilitar la revisión manual.
- Investigación en recuperación de información estructurada: servir como caso de estudio de una tarea de dominio cerrado resuelta con un transformer de 5,3 M de parámetros.
- Integración en pipelines de análisis ajedrecístico: alimentar el modelo con planillas simuladas o reales y combinar su salida con motores como Maia-3 para obtener la predicción híbrida final.
- Docencia y divulgación: ilustrar cómo una tarea aparentemente compleja (recuperar información ausente) se aborda con contexto estructurado y una tarea auxiliar de predicción del tablero.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Top-1 (modelo + filtro + búsqueda, test original) | 58,4 % |
| Top-2 (modelo + filtro + búsqueda, test original) | 75,0 % |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que la tarea no corresponde a esos dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el checkpoint ocupa del orden de decenas de MB en precisión completa.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se carga incluso en CPU (`load("best.pt", "cpu")` según la model card).
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: código de investigación del repositorio del autor (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scoresheet-tower | 5,3 M | hasta 48 entradas posteriores | Ranking de movimientos en planillas incompletas | MIT | Hugging Face |
| Maia-3 | no disponible | no disponible | Predicción de movimientos humanos | no disponible | no disponible en esta ficha |
| Motores de ajedrez clásicos (Stockfish, etc.) | no disponible | no disponible | Evaluación y mejor movimiento | GPL u otras | Amplia |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada solo menciona la fusión con Maia-3 en el sistema híbrido del autor.

## Limitaciones y advertencias

- Modelo de investigación especializado: no es un modelo de lenguaje general y no debe emplearse fuera de la tarea de reconstrucción de planillas.
- Dependencia del pipeline: los resultados de 58,4 % top-1 y 75,0 % top-2 se obtienen con filtrado y búsqueda adicionales, no con el modelo aislado.
- Datos de entrenamiento sintéticos: las planillas incompletas se simulan a partir de partidas de Lichess, por lo que el rendimiento en planillas reales con patrones de error distintos puede degradarse.
- Riesgo de sesgo hacia los estilos de juego presentes en Lichess (agosto de 2026), que puede no representar torneos presenciales u otras poblaciones.
- Sin información sobre cuantización, idiomas ni despliegue en producción más allá del código de investigación.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar el repositorio para conocer el estado del código.
- No se han publicado resultados de benchmarks estándar ni comparativas externas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subhashbylaiah/scoresheet-tower
- Repositorio de investigación: https://github.com/subhashbylaiah/chess-game-reconstruction
- Artículo citado: Bylaiah, S. *Reading Between the Lines: Recovering Unrecorded Moves from Chess Scoresheets.* arXiv, 2026 (enlace pendiente de anuncio según la model card).
- Base de datos de Lichess: https://database.lichess.org/
