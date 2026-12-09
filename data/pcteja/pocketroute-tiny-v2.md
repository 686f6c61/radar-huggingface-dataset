# pcteja/PocketRoute-Tiny-v2

## Resumen

PocketRoute-Tiny-v2 es un clasificador de intenciones de muy pequeño tamaño (4.386.823 parámetros) desarrollado por pcteja, construido sobre el checkpoint google/bert_uncased_L-2_H-128_A-2 (BERT-Tiny) y afinado sobre el conjunto de datos CLINC OOS. Su propósito es enrutar peticiones cortas en inglés relacionadas con calendario, recordatorios y listas de tareas hacia una etiqueta sugerida o `other`, sin ejecutar ninguna acción. Es un checkpoint de investigación separado del adaptador generativo PocketRoute-135M del mismo autor.

El modelo destaca por su enfoque de clasificación selectiva: incorpora un umbral de decisión calibrado (0,34) que permite abstenerse y devolver `other` cuando la confianza es insuficiente, lo que resulta útil en entornos donde un falso positivo puede desencadenar acciones no deseadas. Está diseñado explícitamente para inferencia local en CPU, con una latencia p95 en caliente de 2,62 ms en un host Xeon con dos hilos de PyTorch.

La relevancia actual del modelo radica en su carácter minimalista y reproducible: incluye paper en formato IEEE, notas extendidas, archivo de reproducción y evaluación JSON, y compara sus resultados contra una línea base léxica TF-IDF + regresión logística, reconociendo abiertamente que la línea base supera al modelo neuronal en varios conjuntos de evaluación. Es, por tanto, una pieza de investigación sobre clasificación selectiva y destilación de conocimiento más que un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-Tiny (transformer encoder, 2 capas, hidden 128, 2 cabezas de atención) |
| Parámetros totales | 4.386.823 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (peticiones cortas de un solo turno en inglés) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder BERT-Tiny con 2 capas, dimensión oculta de 128 y 2 cabezas de atención, sobre el que se añade una cabeza de clasificación de intenciones. Se entrenó mediante destilación de conocimiento desde un checkpoint v1 destilado, y la v2 parte de ese v1 añadiendo 272 ejemplos de entrenamiento emparejados que incluyen negaciones, citas, hipotéticos y peticiones mixtas. Para preservar el comportamiento previo se emplea una pérdida de replay sobre las predicciones de v1 en las entradas originales, sin añadir capas ni pasos de inferencia adicionales.

El conjunto de datos de referencia es CLINC OOS, con etiquetas soportadas `calendar`, `calendar_update`, `reminder`, `reminder_update`, `todo_list` y `todo_list_update`, más la etiqueta `other` para peticiones no soportadas o demasiado inciertas. El umbral de decisión de 0,34 se seleccionó sobre validación. El archivo de reproducción incluye ambas etapas de entrenamiento y los pesos exactos de partida de v1.

## Capacidades

- Clasificación de intenciones de un solo turno en inglés para dominios de calendario, recordatorios y listas de tareas.
- Clasificación selectiva: devuelve `other` cuando la confianza es inferior al umbral calibrado (0,34).
- Etiquetado en seis categorías soportadas más la clase de rechazo.
- Inferencia local en CPU con latencia muy baja (p95 de 2,62 ms en caliente).
- No soporta tool calling ni ejecución de acciones: solo sugiere una etiqueta para revisión.
- No soporta agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento previo en asistentes de productividad: el modelo clasifica una frase corta del usuario como `calendar`, `reminder` o `todo_list` antes de pasarla a un componente generativo o a un parser de acciones, reduciendo el coste computacional del sistema completo.
- Filtro de seguridad en pipelines de agentes: al devolver `other` ante entradas ambiguas o no soportadas con un umbral calibrado, evita que peticiones fuera de dominio lleguen a herramientas con capacidad de ejecución.
- Clasificación en el dispositivo (edge/CPU): su tamaño de 4,4 M de parámetros y su latencia de milisegundos permiten integrarlo en aplicaciones de escritorio o móviles sin GPU ni conexión a red.
- Investigación en clasificación selectiva: sirve como referencia reproducible para estudiar umbrales de abstención y comparar modelos neuronales frente a líneas base léxicas.
- Docencia y experimentación con destilación de conocimiento: el archivo de reproducción y el paper IEEE permiten replicar el entrenamiento y analizar el efecto de la pérdida de replay.
- Preetiquetado de datos: puede usarse para anotar de forma automática grandes volúmenes de utterances cortas antes de una revisión humana, dado su bajo coste de inferencia.
- Comparación de arquitecturas en entornos con restricciones de recursos: útil para justificar (o descartar) el uso de modelos neuronales frente a TF-IDF en problemas de clasificación de intenciones acotados.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a recuentos del checkpoint enviado, no al mejor seed. La métrica "Correct supported" indica aciertos sobre peticiones soportadas y "False accepts" indica falsos positivos sobre peticiones no soportadas.

| Evaluación | Modelo | Correct supported ↑ | False accepts ↓ |
|---|---|---|---|
| Subconjunto organizador CLINC | Checkpoint KD original | 108/180 | 9/400 |
| Subconjunto organizador CLINC | Checkpoint refinado (v2) | 142/180 | 9/400 |
| Subconjunto organizador CLINC | TF-IDF + logística | 151/180 | 1/400 |
| Reto autor original | Checkpoint KD original | 20/36 | 33/52 |
| Reto autor original | Checkpoint refinado (v2) | 25/36 | 19/52 |
| Reto autor original | TF-IDF + logística | 20/36 | 17/52 |
| Reto autor nuevo | Checkpoint KD original | 15/48 | 25/48 |
| Reto autor nuevo | Checkpoint refinado (v2) | 21/48 | 13/48 |
| Reto autor nuevo | TF-IDF + logística | 19/48 | 8/48 |

En el reto nuevo, v2 mejora al menos una métrica sin empeorar la otra respecto a v1. En el subconjunto CLINC ocurre lo mismo. La línea base TF-IDF + regresión logística supera al modelo neuronal en aciertos sobre CLINC (151/180 frente a 142/180) y en falsos positivos en el reto nuevo (8/48 frente a 13/48). El autor advierte que la tasa absoluta de falsos positivos no constituye una propiedad de seguridad.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cabe holgadamente en memoria de CPU (pesos del orden de decenas de MB en safetensors).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, aunque su uso previsto es CPU.
- Opciones de despliegue: PyTorch + Transformers (versión 4.57.3 según el archivo de reproducción), con el wrapper `student.py` incluido. La pipeline genérica de clasificación de Transformers no aplica el umbral de este release, por lo que debe usarse el wrapper. También figura la etiqueta `text-embeddings-inference` y `endpoints_compatible` en Hugging Face.
- Latencia y throughput: p95 de 2,62 ms en caliente (batch uno, dos hilos de PyTorch, un host Xeon), incluyendo tokenización y scoring tras el calentamiento, sin contar la carga del modelo. Puede variar según la CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketRoute-Tiny-v2 | 4.386.823 | no disponible | Clasificación selectiva de intenciones (BERT-Tiny destilado) | apache-2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Clasificación léxica | no disponible | Reproducible en el archivo del proyecto |
| PocketRoute-135M | 135 M (adaptador generativo) | no disponible | Adaptador generativo | no disponible | Hugging Face (pcteja/PocketRoute-135M) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa inglés y utterances cortas de un solo turno; no está pensado para conversaciones multi-turno ni textos largos.
- Las peticiones ambiguas, entrecomilladas, con múltiples acciones, adversariales o indirectas pueden enrutarse incorrectamente.
- El benchmark empleado no es tráfico de producción; los resultados no garantizan comportamiento en entornos reales.
- La tasa absoluta de falsos positivos en el conjunto nuevo no constituye una propiedad de seguridad.
- El modelo no ejecuta acciones: solo devuelve una etiqueta sugerida o `other` para revisión; no debe usarse para autorizar llamadas a herramientas.
- La línea base TF-IDF + regresión logística supera al modelo en varios conjuntos, por lo que no debe asumirse que un modelo neuronal sea necesario para esta tarea.
- El conjunto de evaluación nuevo es sintético y no ha sido anotado de forma independiente.
- La implementación experimental y el working paper fueron asistidos por IA, según se declara en el manuscrito; es un release de investigación sin revisión por pares.
- La licencia apache-2.0 permite uso comercial, pero el autor restringe explícitamente el propósito a investigación y revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pcteja/PocketRoute-Tiny-v2
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Adaptador generativo PocketRoute-135M: https://huggingface.co/pcteja/PocketRoute-135M
- Demo comparativa en vivo: https://huggingface.co/spaces/pcteja/PocketRoute-Tiny-Lab
- Colección de modelos CPU: https://huggingface.co/collections/pcteja/small-models-real-cpu-benchmarks
- Repositorio de reproducción en GitHub: https://github.com/PCTEJA/PocketRoute-Tiny
- Paper IEEE (PDF): ./PocketRoute-Tiny-IEEE.pdf
- Fuente LaTeX del paper: ./PocketRoute-Tiny-IEEE.tex
- Notas de investigación extendidas: ./Paper.md
- Archivo de reproducción: ./Reproduce.zip
- Evaluación JSON: ./evaluation.json
- Créditos y licencias upstream: ./NOTICE.md
- Conjunto de datos CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
