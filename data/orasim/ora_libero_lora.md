# OraSim/ora_libero_lora

## Resumen

OraSim/ora_libero_lora es un adaptador LoRA de rango 32 sobre el modelo base `lerobot/ora`, desarrollado por OraSim y orientado a tareas de robótica mediante el pipeline vision-language-action (VLA). El adaptador está entrenado específicamente para el benchmark LIBERO, un conjunto de tareas de manipulación robótica, siguiendo la misma receta que el fine-tune completo `OraSim/ora_libero`: un códec de acciones de LIBERO (`OraSim/ora_libero_codec`), un paso por conversación, aumento de imagen de openpi y 6.000 pasos de entrenamiento.

Su relevancia radica en que ofrece un rendimiento casi idéntico al fine-tune completo en LIBERO (95,8 frente a 96,5) con un requisito de memoria GPU mucho menor durante el entrenamiento, lo que lo convierte en una alternativa práctica cuando los recursos de cómputo son limitados. El repositorio ocupa 0,4 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, integrado en la librería LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre modelo vision-language-action `lerobot/ora` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre el modelo base `lerobot/ora`, un modelo vision-language-action diseñado para robótica. El adaptador se entrena con la misma receta que el fine-tune completo `OraSim/ora_libero`: se utiliza un códec de acciones específico de LIBERO (`OraSim/ora_libero_codec`, cargado desde el Hub junto con el adaptador), un paso por conversación, aumento de imagen de openpi y 6.000 pasos de entrenamiento.

La innovación principal es la eficiencia en memoria: al tratarse de un adaptador LoRA, requiere mucha menos memoria GPU para entrenar que el fine-tune completo, manteniendo un rendimiento muy cercano en el benchmark LIBERO. La inferencia para los resultados publicados se realizó dibujando 8 chunks a temperatura 1,0 y promediándolos, con replanificación en cada paso.

## Capacidades

- Control robótico vision-language-action en tareas de manipulación del benchmark LIBERO (Spatial, Object, Goal y LIBERO-10).
- Procesamiento conjunto de entrada visual y lenguaje para generar acciones robóticas.
- Ejecución de políticas de acción mediante el códec de acciones de LIBERO.
- Inferencia con muestreo múltiple (8 chunks promediados) y replanificación por paso.
- Entrenamiento eficiente en memoria mediante adaptador LoRA de rango 32.
- Integración con la librería LeRobot y el ecosistema de Hugging Face.

## Casos de uso

- Evaluación de políticas robóticas en LIBERO: el adaptador permite reproducir los resultados del benchmark (95,8 de media en 2.000 episodios) con menor consumo de memoria que el fine-tune completo, útil para experimentación en entornos con GPU limitada.
- Entrenamiento con recursos reducidos: al ser un LoRA de rango 32, permite ajustar el modelo base `lerobot/ora` a tareas de manipulación robótica con una huella de memoria GPU mucho menor que el fine-tune completo.
- Investigación en vision-language-action: sirve como punto de partida para estudiar adaptaciones LoRA sobre modelos VLA en tareas de robótica manipulativa.
- Prototipado de pipelines de robótica con LeRobot: se integra directamente en la librería LeRobot y se carga desde el Hub junto con el códec de acciones, facilitando la puesta en marcha.
- Comparación de estrategias de ajuste: permite contrastar LoRA frente a fine-tune completo en el mismo benchmark (95,8 frente a 96,5 en LIBERO) para decidir el compromiso entre rendimiento y memoria.
- Evaluación en escenarios de generalización: aunque con menor rendimiento que el fine-tune completo en LIBERO-MAX Lite (42,2 / 30,6 frente a 60,4 / 46,9), permite analizar el comportamiento del adaptador en escenas no familiares.

## Benchmarks y rendimiento

| Benchmark | LoRA (este modelo) | Fine-tune completo |
|---|---|---|
| LIBERO, 2.000 episodios (media) | 95,8 | 96,5 |
| LIBERO Spatial | 98,0 | 97,6 |
| LIBERO Object | 98,6 | 99,6 |
| LIBERO Goal | 96,4 | 96,4 |
| LIBERO-10 | 90,2 | 92,4 |
| LIBERO-MAX Lite, Base | 42,2 | 60,4 |
| LIBERO-MAX Lite, Dynamic | 30,6 | 46,9 |

Inferencia para todos los números: 8 chunks dibujados a temperatura 1,0 y promediados, con replanificación en cada paso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo base es `lerobot/ora`; el adaptador LoRA añade una huella mínima sobre él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería LeRobot; evaluación mediante `python -m ora_ft.eval_libero` desde el repositorio github.com/yunbeiz/OraSim.
- Latencia y throughput estimados: no disponible.
- Nota: el autor indica que el adaptador requiere mucha menos memoria GPU para entrenar que el fine-tune completo, pero no se especifican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | LIBERO (media) | LIBERO-MAX Lite (Base / Dynamic) | Licencia |
|---|---|---|---|---|
| OraSim/ora_libero_lora (este) | LoRA rango 32 sobre lerobot/ora | 95,8 | 42,2 / 30,6 | Apache 2.0 |
| OraSim/ora_libero | Fine-tune completo sobre lerobot/ora | 96,5 | 60,4 / 46,9 | no disponible |

El autor recomienda el fine-tune completo salvo que la memoria sea la restricción, ya que ambos están casi empatados en LIBERO pero difieren en 18 puntos en las escenas no familiares de LIBERO-MAX. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento notablemente inferior al fine-tune completo en escenas no familiares: 42,2 / 30,6 frente a 60,4 / 46,9 en LIBERO-MAX Lite (Base / Dynamic), una diferencia de aproximadamente 18 puntos.
- El autor recomienda explícitamente preferir el fine-tune completo salvo que la memoria sea la restricción.
- Requiere cargar el códec de acciones `OraSim/ora_libero_codec` desde el Hub junto con el adaptador para funcionar correctamente.
- Es un adaptador LoRA, no un modelo autónomo: depende del modelo base `lerobot/ora`.
- Ámbito limitado a tareas de robótica del benchmark LIBERO; no se documentan capacidades de propósito general.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OraSim/ora_libero_lora
- Modelo base: https://huggingface.co/lerobot/ora
- Fine-tune completo: https://huggingface.co/OraSim/ora_libero
- Códec de acciones: https://huggingface.co/OraSim/ora_libero_codec
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Código: https://github.com/yunbeiz/OraSim
- Curvas de entrenamiento: https://wandb.ai/yunbei-zhang/OraSim
