# nhdnhut/NoosLoop-Neural-CDS

## Resumen

NoosLoop Neural CDS 0.2 es un planificador neuronal de presupuesto de etiquetado para evaluación activa de modelos. Lo publica el usuario de Hugging Face nhdnhut (dangnhutnguyen) y resuelve un problema concreto: decidir qué casos de un conjunto fijo etiquetar primero cuando se comparan cinco clasificadores challenger contra una línea base, con un límite de peticiones y latencia de respuesta incierta.

No es un modelo de lenguaje: es una red neuronal muy pequeña (3.457 parámetros) que puntúa filas de una tabla de predicciones para maximizar el número de comparaciones cerradas antes de una fecha límite. Cada etiqueta revelada puede resolver varias comparaciones a la vez, de modo que el orden de petición importa tanto como el número de peticiones.

Resulta relevante porque aplica aprendizaje activo a la selección de modelos sobre datos tabulares con un marco de garantías estadísticas explícitas: los intervalos de diferencia de error entre challenger y línea base acotan la dirección de la comparación sin depender del pronóstico. La versión 0.2 mejora a la 0.1 en un experimento interno con retrasos simulados (4,059 frente a 3,891 comparaciones resueltas de 5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP compartido de 20 → 64 → 32 → 1 con activación ReLU, salida lineal y desplazamiento log(vote share + 0,03) antes de softmax; aplicado por clase |
| Parametros totales | 3.457 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada es una matriz de predicciones por caso, no texto) |
| Tipos de cuantizacion | no disponible (los pesos son safetensors en precisión de entrenamiento) |
| Idiomas soportados | inglés (etiqueta `en` en el Hub); la entrada son valores numéricos de predicciones |
| Licencia | no disponible |
| Formato de pesos | safetensors (inferencia con módulo propio en NumPy); repo de 0,0 GB |

## Arquitectura y entrenamiento

La red aplica un MLP compartido de 20 a 64 a 32 a 1 entradas por clase, con salida lineal y un desplazamiento logarítmico de la cuota de votos antes de la softmax. Cuatro características adicionales resumen la distribución suavizada de clases para patrones de predicción idénticos, la cantidad de contexto que respalda el patrón, su frecuencia y la precisión observada del clasificador de apoyo más débil. El planificador pondera la evidencia restante necesaria para cada comparación por lo que aún puede obtenerse y asigna prioridad a las filas de forma proporcional a 1 + 3(q − p), donde p es la probabilidad implicada de respuesta en una ronda.

El entrenamiento usó 146.808 ejemplos, combinaciones de caso y contexto muestreadas con repetición: 124.306 provienen de predicciones liberadas en CIFAR-10, PACS, gas drift, EmoContext, CoLA, MNLI, MRPC, QNLI, QQP, RTE y SST-2 (200 paneles por tarea, con 0 %, 10 %, 25 %, 45 % o 65 % de etiquetas de desacuerdo reveladas), y 22.502 de 400 paneles de transacciones con tarjeta europeas (clasificadores entrenados en las horas 0-12 y alertas en las horas 12-24 a tasas de revisión del 0,25 %, 0,5 %, 1 % y 2 %). Se usó PyTorch con entropía cruzada, AdamW, tasa de aprendizaje 0,003, 12 épocas, lotes de 512 y semilla 260125; la entropía cruzada bajó de 0,4853 a 0,4278.

## Capacidades

- Planificación de peticiones de etiquetado bajo presupuesto (`budget`) y número de rondas restantes (`waves_left`).
- Ajuste por urgencia: incorpora una probabilidad condicional `q` de obtener respuesta antes de la fecha límite y penaliza las etiquetas costosas de posponer.
- Gestión de etiquetas pendientes para evitar peticiones repetidas (`pending`) y etiquetas no disponibles codificadas como -1.
- Cálculo de cotas sobre el exceso de errores: con k el error observado del challenger menos el de la línea base y r el número de casos sin etiquetar donde ambos difieren, la diferencia completa queda en [k − r, k + r].
- Veredicto por challenger con valores discretos: mejor, peor, empate o abierto (positive, negative, tie, open).
- Soporte de 2 a 32 clases, con ajuste de pesos limitado a un máximo de 10 clases.
- No dispone de generación de texto, razonamiento lingüístico, visión, audio ni tool calling: su entrada es una matriz numérica de predicciones.

## Casos de uso

- Selección de modelo en producción con etiquetado limitado: con un presupuesto de revisión humana por semana, el planificador ordena qué casos etiquetar para cerrar el mayor número de comparaciones challenger frente a la línea base antes del corte.
- Auditoría de clasificadores tabulares: en tareas como detección de fraude o scoring de riesgo, el intervalo [k − r, k + r] permite certificar que un challenger es mejor o peor sin etiquetar todos los casos de desacuerdo.
- Control de alertas con tasa de revisión fija: en el escenario de transacciones con tarjeta descrito por el autor, el modelo prioriza qué alertas revisar cuando solo se puede revisar entre el 0,25 % y el 2 % de los casos.
- Evaluación con anotadores de latencia variable: si la probabilidad de respuesta por ronda es baja (por ejemplo 0,35), el ajuste de urgencia favorece las etiquetas que desbloquean más comparaciones antes de la fecha límite.
- Campañas de etiquetado por oleadas: con `waves_left` mayor que 1 se activa la prima de planificación temprana; con `waves_left=1` se desactiva, útil cuando no hay más rondas.
- Integración en pipelines de evaluación continua: el módulo de inferencia en NumPy y los pesos safetensors permiten ejecutar la planificación dentro de un script de CI sin GPU ni dependencias de servidor.
- Priorización de casos para revisión experta: las cotas de error identifican primero los desacuerdos que más reducen la incertidumbre del veredicto de cada challenger.

## Benchmarks y rendimiento

El autor publica un experimento interno con retrasos simulados: 320 ejecuciones emparejadas en ocho tareas nuevas, paneles de 512 casos con una línea base (regresión logística) y cinco challengers (árbol de decisión, random forest, extra trees, histogram gradient boosting y Gaussian naive Bayes), límite de cinco rondas y probabilidades de respuesta por ronda de 0,35 o 0,85. La tabla reporta comparaciones resueltas de 5 antes de la fecha límite.

| Tarea | v0.2 | v0.1 | CDS | CODA adaptado |
|---|---:|---:|---:|---:|
| Banknote | 4,375 | 4,200 | 4,300 | 4,200 |
| Dry Bean | 2,875 | 2,700 | 2,575 | 1,875 |
| Letter | 4,950 | 4,950 | 4,700 | 4,275 |
| MAGIC | no disponible | no disponible | no disponible | no disponible |

Los datos de MAGIC y de las cuatro tareas restantes no figuran en la información proporcionada. El resumen agregado del autor indica una media de 4,059 comparaciones resueltas para v0.2 frente a 3,891 para v0.1.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los 3.457 parámetros en precisión de entrenamiento; el cuello de botella es la memoria de la matriz de predicciones (casos por 6 columnas), no los pesos.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluso sin GPU.
- Opciones de despliegue: módulo de inferencia propio en NumPy incluido en el repositorio (`from noosloop import NoosLoop`); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Comparaciones resueltas (media, 5 rondas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoosLoop Neural CDS 0.2 | 3.457 | Aprendizaje activo neuronal con cotas de error | 4,059 | no disponible | Hugging Face (repo nhdnhut) |
| NoosLoop Neural CDS 0.1 | no disponible | Versión anterior del mismo enfoque | 3,891 | no disponible | Hugging Face (revisión anterior) |
| CDS | no disponible | Política de etiquetado base | inferior a v0.2 en Banknote, Dry Bean y Letter | no disponible | Referencia en la model card |
| CODA adaptado | no disponible | Política de etiquetado adaptada | inferior a v0.2 en Banknote, Dry Bean y Letter | no disponible | Referencia en la model card |

No se dispone de datos de parámetros, licencia ni repositorio de los tres comparadores más allá de lo citado por el autor.

## Limitaciones y advertencias

- El propio autor advierte de que los resultados provienen de un experimento interno con retrasos simulados; no hay validación independiente publicada.
- La ventaja sobre líneas base depende de pronósticos de respuesta precisos; el ajuste de urgencia asume una probabilidad de respuesta constante por ronda.
- Las cotas [k − r, k + r] solo son válidas si las etiquetas devueltas son correctas y las predicciones permanecen congeladas entre rondas.
- La licencia no está indicada en el Hub: no se puede asumir uso comercial hasta que el autor la declare.
- El repo pesa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta; el código y el checkpoint deben descargarse de la misma revisión, y la inferencia se apoya en un módulo NumPy propio del autor en lugar de una librería estándar.
- La cobertura de evaluación publicada se limita a tareas tabulares y de texto de clasificación; no hay evidencia sobre otros dominios.
- El perfilado de patrones de predicción puede degradarse si los paneles son pequeños o si los clasificadores producen predicciones muy dispersas.
- La entrada no es texto: las etiquetas deben codificarse de 0 a C − 1 con C entre 2 y 32, y las etiquetas ausentes como -1; un uso incorrecto de esta codificación invalida las cotas.

## Enlaces

- [Hugging Face: nhdnhut/NoosLoop-Neural-CDS](https://huggingface.co/nhdnhut/NoosLoop-Neural-CDS)
- [Demo en inglés](https://huggingface.co/spaces/dangnhutnguyen/NoosLoop-Neural-CDS)
- [Repositorio del demo](https://huggingface.co/dangnhutnguyen/NoosLoop-Neural-CDS/tree/d594e3bbe5562fd13fee48ac4adaffad4457391b)
- [Predicciones liberadas (RobustML-Lab/model-selector)](https://github.com/RobustML-Lab/model-selector/tree/6aa57e5750153bccb04c9e96946b726d14f5d3f1)
- [Dataset de transacciones con tarjeta europeas (TensorFlow)](https://www.tensorflow.org/tutorials/structured_data/imbalanced_data)
- [Banknote Authentication (UCI)](https://archive.ics.uci.edu/dataset/267/banknote+authentication)
- [Dry Bean Dataset (UCI)](https://archive.ics.uci.edu/dataset/602/dry+bean+dataset)
- [Letter Recognition (UCI)](https://archive.ics.uci.edu/dataset/59/letter+recognition)
- [MAGIC Gamma Telescope (UCI)](https://archive.ics.uci.edu/dataset/159/magic+g)
