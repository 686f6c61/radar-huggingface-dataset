# sari-abdan/vial-sort-isaac05-ws212-expert-15750

## Resumen

Este repositorio contiene un checkpoint de investigación de Isaac 0.5, un modelo visión-lenguaje-acción (VLA) de tipo mezcla de expertos desarrollado por Perceptron, afinado para una única tarea robótica: trasladar un vial de una ranura concreta a otra, o a un contenedor, usando un brazo de bajo coste SO-101. El modelo base tiene 35.700 millones de parámetros totales con unos 2.500 millones activos por token; en este ajuste solo se ha entrenado el experto de acción de 0,58B de parámetros, mientras que el codificador visual y el backbone de lenguaje permanecen congelados en bfloat16.

El interés de la ficha es doble. Por un lado, documenta un flujo de trabajo poco habitual: el repositorio no contiene el checkpoint completo (72 GB), sino únicamente la parte entrenada (2,3 GB), los ficheros pequeños de configuración y el estado del optimizador, junto con un script que reconstruye el checkpoint completo bit a bit a partir del modelo base público. Por otro, ofrece una evaluación offline honesta y reproducible sobre 8 demostraciones retenidas, con error articular medio de 2,79 grados y acierto de pinza de 19 sobre 21.

Es importante subrayar que se trata de un checkpoint de investigación y no de un producto: el autor indica explícitamente que el modelo todavía no se ha ejecutado sobre el robot físico, por lo que la única evidencia disponible es la prueba offline en lazo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA de mezcla de expertos (transformer de flow matching para el experto de acción) sobre backbone visión-lenguaje congelado |
| Parametros totales | 35.700 millones (modelo base completo); 579.186.496 en el experto de acción entrenado |
| Parametros activos | Aproximadamente 2.500 millones por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del experto en float32; backbone congelado en bfloat16) |
| Idiomas soportados | no disponible (prompts en inglés, una frase por movimiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (expert.safetensors, 588 tensores, float32, 2,3 GB) |

## Arquitectura y entrenamiento

El modelo base Isaac 0.5 es un VLA de mezcla de expertos con unos 35,7B de parámetros totales y unos 2,5B activos por token. La política final combina un codificador visual y un backbone de lenguaje congelados con un experto de acción de 0,58B de parámetros implementado como transformer de flow matching, que genera trozos de 60 pasos de acción a 30 fps. Las entradas son dos cámaras de 640×480 (muñeca mapeada al slot `top` de Isaac y cámara cenital `top_down` mapeada al slot `side`), las 6 posiciones articulares y el prompt en lenguaje natural; la salida son 6 objetivos articulares absolutos.

El ajuste se realizó sobre 212 de las 220 demostraciones del dataset `sari-abdan/vial-sort-slots-220`, con recorte de inicio y fin inactivos (108.253 fotogramas), fotogramas iniciales sin operario en la cámara de muñeca, una frase por movimiento y aumento de imagen. Se entrenaron 15.750 pasos de una tirada prevista de 21.000 (batch 12, aproximadamente 2,3 pasadas), con AdamW (β 0,9/0,95, sin weight decay, recorte de gradiente 1,0), tasa de aprendizaje del experto de 5e-05 tras 200 pasos de calentamiento y decaimiento coseno hasta 5e-06, en bfloat16. El entrenamiento se ejecutó en una RTX PRO 6000 Blackwell de 96 GB a 2,24 s por paso (88 GiB de memoria, 13 horas para los 21.000 pasos). El autor tuvo que eliminar la comprobación que restringe la carga a GPU H100 en el cargador de Perceptron, por lo que los resultados obtenidos en su hardware no están verificados por el fabricante.

Una innovación destacable del repositorio es el mecanismo de reconstrucción: `expert_export.py` recompone el checkpoint completo a partir del modelo base público y del experto entrenado, y el autor verificó que la reconstrucción es idéntica bit a bit para los cuatro checkpoints de la tirada (1616 tensores cada uno), además de reproducir las mismas predicciones en el test retenido.

## Capacidades

- Generación de acciones robóticas de manipulación: 6 objetivos articulares absolutos en trozos de 60 pasos a 30 fps para un brazo SO-101.
- Comprensión de instrucciones en lenguaje natural con gramática restringida de origen y destino ("Move the vial from position 3 of the right rack to slot 6 of the left rack").
- Percepción visual multimodal con dos cámaras simultáneas (muñeca y cenital).
- Condicionamiento en el estado articular actual (6 posiciones) además de las imágenes y el prompt.
- Control de pinza: el modelo aprende aperturas y cierres con precisión de unos 2 grados de error medio en la articulación de pinza.
- No dispone de tool calling, function calling, razonamiento multi-paso explícito ni modo de pensamiento; es una política VLA pura, no un asistente conversacional.
- Capacidades multilingües: no disponibles; los prompts de entrenamiento están en inglés.

## Casos de uso

- Clasificación automatizada de viales en laboratorio: el modelo mueve un vial desde una ranura nombrada de una bandeja a otra o a un contenedor, lo que encaja en flujos de preparación de muestras con brazos de bajo coste SO-101.
- Investigación en ajuste eficiente de VLA: sirve como referencia de cómo entrenar solo el experto de acción (0,58B) manteniendo congelado un backbone de 35,7B, reduciendo el estado de entrenamiento de unos 572 GB a un tamaño manejable.
- Reproducibilidad de pipelines robóticos: el script de reconstrucción y el estado del optimizador permiten reanudar el entrenamiento desde el paso 15.750 y verificar que los pesos reconstruidos coinciden bit a bit con el checkpoint original.
- Evaluación offline de políticas antes de despliegue físico: el protocolo de 76 momentos cada 2 segundos sobre demostraciones retenidas permite comparar checkpoints sin arriesgar hardware.
- Docencia y prototipado en robótica de manipulación: con una sola GPU de 96 GB se puede reproducir el ajuste completo en 13 horas, lo que lo hace viable en entornos académicos con acceso a GPU profesional.
- Benchmark de prompts con gramática controlada: útil para estudiar cómo generaliza un VLA a combinaciones de ranuras no vistas (las ranuras 2 y 5 se excluyeron deliberadamente del entrenamiento).
- Integración en cadenas LeRobot: al cargarse con el fork de LeRobot de Perceptron, puede incorporarse a pipelines existentes de evaluación y despliegue de políticas.

## Benchmarks y rendimiento

Evaluación offline en lazo abierto sobre 8 demostraciones retenidas, en 76 momentos (cada 2 segundos), comparando el primer segundo predicho con la acción posterior del operario. La columna "pinza" cuenta, sobre 21 momentos con cambio de pinza superior a 5 grados, cuántas veces el modelo movió la pinza en la misma dirección.

| Modelo / condición | Error articular medio | Acierto de pinza |
|---|---|---|
| Isaac 0.5 antes del ajuste | 8,4° | 3 / 21 |
| Política estática (mantener quieto) | 5,2° | – |
| Checkpoint a 5.250 pasos | 2,93° | 16 / 21 |
| Checkpoint a 10.500 pasos | 2,81° | 17 / 21 |
| Checkpoint a 15.750 pasos (este) | 2,79° | 19 / 21 |
| Checkpoint a 21.000 pasos | 2,79° | 19 / 21 |

Error por articulación de este checkpoint (hombro panorámico, hombro elevación, codo, flexión de muñeca, giro de muñeca, pinza): 2,6°, 3,3°, 2,5°, 3,6°, 2,7°, 2,0°. El autor advierte que la prueba es en lazo abierto: el modelo nunca ve el resultado de sus propias acciones, por lo que dice poco sobre si un agarre tiene éxito. No hay benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- Entrenamiento: una RTX PRO 6000 Blackwell de 96 GB, con 88 GiB ocupados y 2,24 s por paso; 13 horas para 21.000 pasos con batch 12.
- Almacenamiento: 7 GB para este repositorio, 143 GB para el modelo base completo (revisión `4626bb8`) y 68 GB adicionales para el checkpoint reconstruido.
- Inferencia: no se han publicado requisitos de VRAM para inferencia; el experto entrenado ocupa 2,3 GB en float32, pero la política completa requiere cargar el backbone de 35,7B, por lo que se necesita una GPU profesional con decenas de GB de memoria.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada por el autor); el cargador original de Perceptron solo acepta H100, restricción que el autor eliminó, por lo que el soporte en otras GPU no está verificado por el fabricante.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) sin cuantización del backbone, y no se han publicado recetas de cuantización.
- Despliegue: fork de LeRobot de Perceptron (`perceptron-ai-inc/isaac`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política VLA de este tipo.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Isaac 0.5, experto afinado) | 35,7B totales / 0,58B entrenados | no disponible | 2,79° error articular, 19/21 pinza (offline) | apache-2.0 | Hugging Face |
| PerceptronAI/Isaac-0.5-SO100_101 (base) | 35,7B totales | no disponible | 8,4° error articular, 3/21 pinza en esta tarea | no disponible en la información | Hugging Face |
| Política estática (mantener quieto) | 0 | – | 5,2° error articular | – | – |

No se dispone de datos de otros modelos VLA comparables (por ejemplo, variantes de OpenVLA o π0) en la información proporcionada, por lo que la comparativa se limita al modelo base y a la línea base estática.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor indica que no se ha ejecutado sobre el robot físico; la única evidencia es la prueba offline en lazo abierto.
- La prueba en lazo abierto no mide si los agarres tienen éxito, solo la coincidencia con la acción del operario en el primer segundo.
- Cobertura de tareas muy estrecha: una sola tarea (mover viales entre ranuras o al contenedor) con gramática de prompt fija; las ranuras 2 y 5 se excluyeron deliberadamente del entrenamiento, por lo que no hay evidencia de generalización a ellas.
- Dependencia de dos cámaras calibradas (muñeca y cenital) y de la convención articular de Isaac, con conversión de signos y offsets en inferencia; errores de calibración degradarán el rendimiento.
- El cargador original solo admite H100 y el autor eliminó esa comprobación: los resultados en otras GPU no están verificados por Perceptron.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser una política de acción, el riesgo se manifiesta como acciones incorrectas más que como texto inventado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y el fork de LeRobot pueden tener condiciones propias que conviene revisar antes de producción.
- El estado del optimizador y la configuración guardada contienen inconsistencias conocidas (por ejemplo, `train_expert_only` figura como `false` pese a que el lanzador forzó el entrenamiento solo del experto).
- Idiomas: no disponibles; los prompts están en inglés y no se ha evaluado el comportamiento en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-15750
- Modelo base: https://huggingface.co/PerceptronAI/Isaac-0.5-SO100_101
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-sort-slots-220
- Fork de LeRobot de Perceptron: https://github.com/perceptron-ai-inc/isaac
- Checkpoint a 5.250 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-5250
- Checkpoint a 10.500 pasos: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-10500
