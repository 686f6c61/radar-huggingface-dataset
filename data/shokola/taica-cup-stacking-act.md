# shokola/taica-cup-stacking-act

## Resumen

`shokola/taica-cup-stacking-act` es un checkpoint de política de imitación basado en ACT (Action Chunking with Transformers) entrenado para la tarea de apilado de vasos (*cup stacking*) en simulación con un robot Franka Panda. Lo publica el usuario shokola en Hugging Face dentro de la librería LeRobot, con pesos en formato safetensors y un total de 51.673.736 parámetros.

El modelo aprende una política de control robótico a partir de 82 demostraciones exitosas (48.790 fotogramas): tras un entrenamiento inicial de 12.000 pasos, se afinó durante 24.000 pasos adicionales con un optimizador nuevo, seleccionando un horizonte de predicción de 100. El resultado reportado es de 15/50 episodios exitosos (30%) en un conjunto de validación independiente.

Su relevancia es acotada pero útil como referencia reproducible de políticas ACT en LeRobot: documenta explícitamente semillas, métricas y el SHA-256 de los pesos, lo que permite auditar resultados en un ámbito (manipulación robótica simulada) donde la reproducibilidad escasea. No hay evaluación en robot físico ni datos de licencia o idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y decoder transformer |
| Parámetros totales | 51.673.736 |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (horizonte de acción seleccionado: 100 pasos) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa según metadatos) |
| Idiomas soportados | no aplica (modelo de robótica, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación que predice bloques de acciones futuras (*action chunks*) en lugar de una sola acción por paso, lo que reduce el error de acumulación en tareas de manipulación. El modelo procesa observaciones visuales del entorno simulado junto con el estado del robot y genera una secuencia de acciones para el brazo Franka Panda.

El entrenamiento se realizó sobre el dataset `shokola/taica-cup-stacking-strict82`, compuesto por 82 demostraciones exitosas y 48.790 fotogramas. Se ejecutaron 12.000 pasos iniciales y un afinado posterior de 24.000 pasos con un optimizador reiniciado. No se documentan detalles de aumentación de datos, composición del dataset ni uso de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Generación de trayectorias de acción para el brazo robótico Franka Panda en entorno simulado.
- Ejecución de la tarea específica de apilado de vasos (*cup stacking*).
- Aprendizaje por imitación a partir de demostraciones (behavior cloning con action chunking).
- Predicción de bloques de acciones con horizonte de 100 pasos.
- Integración con el ecosistema LeRobot para carga de políticas y evaluación en simulación.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: es un modelo especializado de control robótico.

## Casos de uso

- Evaluación reproducible de políticas ACT: sirve como punto de referencia con semillas y hashes documentados para comparar variantes de entrenamiento en simulación.
- Investigación en aprendizaje por imitación: permite estudiar el efecto del número de pasos de entrenamiento y del afinado con optimizador reiniciado sobre la tasa de éxito (pasa de 2/50 a 15/50 en semillas distintas, no comparación causal emparejada).
- Desarrollo de pipelines de robótica en LeRobot: se carga directamente como política y se evalúa con el evaluador estándar del framework.
- Base para fine-tuning en tareas de manipulación similares: los 51,7 M de parámetros permiten reentrenar en GPU de consumo con datasets de decenas de miles de fotogramas.
- Validación de protocolos de evaluación: el modelo documenta semillas de desarrollo (17699) y holdout (26012174), útil para diseñar particiones de test en proyectos propios.
- Docencia y prototipado en manipulación simulada: ejemplo completo de extremo a extremo (dataset, entrenamiento, checkpoint, métricas) sin necesidad de robot físico.

## Benchmarks y rendimiento

| Conjunto / semilla | Horizonte | Resultado |
|---|---|---|
| Holdout oficial independiente, semilla 26012174 | 100 | 15/50 (30%) |
| Semilla de desarrollo 17699 | 100 | 4/10 (40%) |
| Modelo inicial (antes de afinado), holdout distinto | 100 | 2/50 (4%) |

Nota del autor: evaluador sin cambios; las distintas semillas no constituyen una comparación causal emparejada. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) porque no son aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors el peso ronda unos 0,2 GB en fp32, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB libres, incluyendo el codificador visual.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para evaluación lenta.
- Cabe en GPU de consumo: sí, sin cuantización.
- Opciones de despliegue: LeRobot (carga nativa del checkpoint), PyTorch directo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shokola/taica-cup-stacking-act` | 51,7 M | horizonte 100 | 15/50 (30%) en holdout | no disponible | Hub HF, LeRobot |
| Políticas ACT estándar de LeRobot (p. ej. `lerobot/act_aloha_*`, `lerobot/act_*`) | del orden de decenas de millones | variables | no disponible en esta ficha | mayoritariamente Apache-2.0 en los repos de LeRobot | Hub HF |
| Políticas diffusion policy de LeRobot (`lerobot/diffusion_*`) | del orden de decenas de millones | no disponible | no disponible | Apache-2.0 en los repos de LeRobot | Hub HF |

La comparación directa de rendimiento con otras políticas ACT no está disponible porque las tareas y los protocolos de evaluación difieren; la única referencia interna es la comparación con el modelo inicial (2/50 frente a 15/50 en semillas distintas, no emparejadas).

## Limitaciones y advertencias

- Solo evaluado en simulación: no hay evaluación en robot físico, por lo que la transferencia a hardware real no está demostrada.
- Tasas de éxito bajas: 30% en el holdout oficial y 40% en la semilla de desarrollo; no es apto para producción sin más entrenamiento o validación.
- Comparación con el modelo inicial no causal: las semillas de holdout son distintas entre mediciones, el propio autor advierte de que no es una comparación emparejada.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Tarea y dominio muy acotados: apilado de vasos con Franka Panda en simulación; no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Dataset pequeño (82 demostraciones): riesgo de sobreajuste y sensibilidad a la distribución de las demostraciones.
- No hay documentación sobre sesgos, robustez ante variaciones visuales ni comportamiento ante fallos de percepción.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones erróneas en el robot si se despliega fuera del entorno simulado previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shokola/taica-cup-stacking-act
- Dataset de entrenamiento: https://huggingface.co/datasets/shokola/taica-cup-stacking-strict82
- Código del proyecto: https://github.com/Shokola1130/taica-cup-stacking
- SHA-256 de los pesos: `337ed94470e1b0a15f8b041803a66bbe5b96bce7266d3ec81934686fc1a1d115`
