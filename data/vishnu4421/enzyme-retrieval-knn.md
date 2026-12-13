# vishnu4421/enzyme-retrieval-knn

## Resumen

Enzyme-retrieval-knn es un modelo de inicio (starter) publicado por el usuario vishnu4421 en Hugging Face para la tarea de recuperación de números EC (Enzyme Commission) dentro del reto Leak CURBER. No se trata de un modelo de lenguaje ni de una red neuronal entrenada: el repositorio contiene la plantilla de participación (scripts de predicción, utilidades de agrupación de entradas y configuración de Docker) que cada participante debe sustituir por su propio sistema. El objetivo de la tarea es asignar uno o varios números EC a reacciones químicas descritas en formato SMILES, a partir de un fichero Parquet con las columnas `id` y `rxn_smiles`.

El modelo se ejecuta exclusivamente en CPU, con un límite estricto de 2 vCPU, 16 GB de RAM y 15 minutos para procesar todas las entradas, sin GPU ni acceso a red. El repositorio ocupa 0,4 GB y la evaluación se realiza mediante un contenedor Docker construido a partir del `Dockerfile` del participante. La puntuación se calcula como precisión top-1 a niveles EC L4, L3, L2 y L1, ordenándose por L4.

La relevancia de esta ficha es acotada: no describe un modelo con pesos entrenados ni benchmarks publicados, sino un esqueleto de competición. Cualquier evaluación de capacidades, rendimiento o calidad debe hacerse contra los datos privados del leaderboard, no contra el repositorio en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de plantilla; el participante define el modelo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (tarea de clasificación de reacciones, no generación de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea opera sobre SMILES de reacciones, no sobre texto natural) |
| Licencia | no disponible |
| Formato de pesos | JSON de línea base (`weights/baseline.json`); el participante puede usar cualquier formato dentro del límite de 4 GiB del repositorio |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal. La línea base incluida es un clasificador trivial que ignora la entrada y predice el número EC más frecuente del conjunto de entrenamiento, almacenado como un fichero JSON de pesos. El participante debe reemplazar ese comportamiento por cualquier modelo o librería que quepa en las restricciones de CPU, memoria y tiempo del evaluador.

Los datos públicos consisten en `train.parquet` (con etiqueta `ec_number`, una fila por par entrada–EC) y `val_inputs.parquet` (solo entradas). Las etiquetas de validación y el conjunto de test son privados. El vocabulario de EC permitidos (`ec_vocabulary.json`) proviene de ExPASy ENZYME, release 02-Sep-2026, publicado por SIB bajo CC BY 4.0. No se especifica el número de tokens, la composición del dataset ni si hubo ajuste fino con RLHF o DPO, porque no se entrena un modelo de lenguaje en el sentido habitual.

## Capacidades

- Clasificación de reacciones químicas: asigna uno o varios números EC (hasta 10, aunque solo el primero puntúa) a cada reacción SMILES de entrada.
- Agrupación de entradas duplicadas: el script `inputs.py` agrupa reacciones idénticas dentro de cada split y conserva el primer ID, de modo que cada entrada única se puntúa una sola vez.
- Predicción multi-etiqueta a distintos niveles jerárquicos: la métrica evalúa aciertos a nivel L4, L3, L2 y L1, permitiendo puntuación parcial cuando una entrada tiene varios EC registrados.
- Ejecución en CPU sin red: el contenedor se ejecuta con `--network none` y sin GPU, lo que obliga a modelos ligeros o a técnicas de recuperación por similitud.
- Integración con Hugging Face Hub: descarga de datos y subida de modelos mediante `hf download` y `hf upload`.
- Validación local mediante Docker: construcción de imagen, ejecución con límites de CPU y memoria, y verificación del formato JSON Lines de salida.

## Casos de uso

- Participación en el leaderboard Leak CURBER: el repositorio sirve como punto de partida para construir un sistema de recuperación de EC y someterlo a evaluación en la pestaña de Enzyme retrieval del space del reto.
- Clasificación automática de reacciones en pipelines de anotación enzimática: un participante puede entrenar un modelo de recuperación por similitud (kNN sobre fingerprints de reacción) y desplegarlo en el contenedor para anotar lotes de reacciones con números EC.
- Desarrollo de líneas base reproducibles: el script `train.py` permite regenerar la línea base de EC más frecuente y comparar cualquier modelo nuevo contra ella.
- Evaluación de estrategias de agrupación de entradas: `inputs.py` facilita comprobar que el pipeline de predicción respeta la deduplicación exigida por el evaluador, un requisito habitual en competiciones de datos.
- Pruebas de contenedores con restricciones duras: el `Dockerfile` y las instrucciones de ejecución sirven para validar que un modelo cabe en 2 vCPU, 16 GB y 15 minutos, un escenario realista de despliegue en entornos sin GPU.
- Docencia e investigación en anotación enzimática: el conjunto de datos público y la métrica jerárquica permiten estudiar el rendimiento de clasificadores multi-etiqueta en reacciones químicas sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el evaluador no dispone de GPU.
- GPU recomendadas: ninguna; la ejecución es exclusivamente en CPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: Docker (obligatorio para la evaluación), con Python en `/usr/local/bin/python` y directorio de trabajo `/app`; el comando de inferencia es `python /app/predict.py --input INPUT --output OUTPUT`.
- Límites del evaluador: 2 vCPU, 16 GB de RAM, 15 minutos para todas las entradas, sin red, imagen construida en menos de 30 minutos, repositorio de 4 GiB o menos y ningún fichero escrito por `predict.py` mayor de 16 MiB.
- Latencia y throughput estimados: no disponibles; dependen del modelo que implemente cada participante.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vishnu4421/enzyme-retrieval-knn | Plantilla de competición (línea base trivial) | no disponible | no aplica | no disponible | Hugging Face, repo público |
| starkAhmed43/leak-curber-enzyme-retrieval-starter | Plantilla de competición (origen del starter) | no disponible | no aplica | no disponible | Hugging Face, repo público |
| Modelos de anotación enzimática basados en aprendizaje profundo (p. ej., CLEAN, ECRECer) | Clasificadores supervisados de EC | no disponible en la información proporcionada | no aplica | variable según publicación | Repositorios académicos |

La comparación con modelos de anotación enzimática publicados no puede cuantificarse porque la información proporcionada no incluye parámetros, contexto ni resultados de benchmarks de este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado con capacidad predictiva real; la línea base ignora la entrada y predice siempre el EC más frecuente.
- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe verificarse en el repositorio antes de cualquier despliegue.
- La evaluación es completamente cerrada: etiquetas de validación y test son privadas, por lo que no es posible reproducir la puntuación del leaderboard localmente.
- Restricciones duras de ejecución: sin GPU, sin red, 2 vCPU, 16 GB de RAM y 15 minutos; cualquier modelo que exceda estos límites falla la evaluación.
- Límite de 2 envíos diarios y 20 totales por tarea y equipo; los fallos cuentan contra el límite.
- El formato de salida es estricto: JSON Lines con exactamente las claves `id` y `prediction`, sin líneas en blanco, sin IDs duplicados o ausentes, sin EC duplicados y sin EC fuera de `ec_vocabulary.json`.
- Solo la primera predicción puntúa; listar hasta 10 EC no mejora la puntuación top-1.
- Riesgo de sesgo hacia las clases EC más frecuentes en el conjunto de entrenamiento, especialmente si se reutiliza la línea base.
- No se debe canonicalizar las reacciones de entrada, según las instrucciones del reto.
- El vocabulario EC proviene de ExPASy ENZYME (release 02-Sep-2026) bajo CC BY 4.0; su uso está sujeto a esa licencia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/vishnu4421/enzyme-retrieval-knn
- Repositorio starter de referencia: https://huggingface.co/starkAhmed43/leak-curber-enzyme-retrieval-starter
- Dataset del reto: https://huggingface.co/datasets/starkAhmed43/leak-curber-enzyme-retrieval
- Leaderboard: https://huggingface.co/spaces/starkAhmed43/leak-curber-leaderboard
- Hoja de asignación de tareas: https://docs.google.com/spreadsheets/d/12c2PaYcNDpa6bA0JPmKi6tHsdV-EdFe2IYQ70RqpGRI/edit?usp=sharing
- ExPASy ENZYME: https://enzyme.expasy.org/
