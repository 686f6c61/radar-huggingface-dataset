# yweslakarep/flowpolicy_on_franka-kitchen

## Resumen

FlowPolicy on Franka Kitchen (low-dim) es un checkpoint de política robótica entrenado con el método FlowPolicy, basado en consistency flow matching condicional, sobre demostraciones multitarea del entorno Franka Kitchen en MuJoCo. Lo publica el usuario yweslakarep en Hugging Face y se apoya en el código y el paper originales de FlowPolicy (arXiv:2412.04987). El modelo resuelve el problema de generar trayectorias de acción rápidas y robustas para manipulación robótica, aprendiendo de demostraciones mediante imitación en lugar de refuerzo.

El backbone es una U-Net condicional 1D de aproximadamente 252 millones de parámetros que consume observaciones de baja dimensión (no nubes de puntos, a diferencia del setup original del paper). El checkpoint corresponde a la época 2800 de un entrenamiento de 3000 épocas sobre 424 episodios de entrenamiento, con 121 de validación y 60 de test extraídos de los 605 episodios de `kitchen_demos_multitask`. La licencia Apache 2.0 facilita su reutilización como punto de partida para investigación en políticas generativas.

Su relevancia ahora es metodológica más que de rendimiento: ilustra el uso de consistency flow matching para reducir los pasos de integración en políticas basadas en flujos, pero el propio autor advierte de que no se ha reportado ninguna tasa de éxito en rollout, por lo que no debe interpretarse como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net condicional 1D con consistency flow matching condicional |
| Parametros totales | ~252 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de 4 pasos con 2 pasos de observación y 4 de acción |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.ckpt`), 4,03 GB |

## Arquitectura y entrenamiento

La política emplea consistency flow matching condicional: un modelo generativo de flujos que aprende a mapear ruido hacia distribuciones de acción condicionadas por el estado observado, con la propiedad de consistencia que permite integrar en menos pasos que un flow matching estándar. El backbone es una U-Net condicional 1D de unos 252 millones de parámetros, con embedding de paso de difusión de dimensión 128 y una MLP de estado de tamaño oculto 64. La entrada son observaciones de baja dimensión del entorno Franka Kitchen, no nubes de puntos como en la configuración original de FlowPolicy.

El entrenamiento se realizó durante 3000 épocas con learning rate 1e-4, batch size 128, horizonte 4, 2 pasos de observación, 4 pasos de acción, 2 segmentos y valores `eps` y `delta` de 0,01. El modo de búsqueda registrado en la configuración es Hyperband (eta = 3, máximo 3000 épocas), y los valores citados corresponden a la entrada `baseline`. Los datos son 605 episodios de `kitchen_demos_multitask` en formato MJL, divididos con semilla 12345 en 424 de entrenamiento (70 %), 121 de validación (20 %) y 60 de test (10 %). No se menciona RLHF ni DPO: es aprendizaje por imitación puro.

## Capacidades

- Generación de secuencias de acción de baja dimensión para control robótico en simulación (MuJoCo, entorno Franka Kitchen multitarea).
- Aprendizaje por imitación a partir de demostraciones, con condicionamiento en observaciones de estado.
- Integración rápida por consistency flow matching, que reduce el número de pasos de muestreo frente a flow matching estándar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: ninguna adicional a la generación de políticas; no hay visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en políticas generativas para manipulación: usar el checkpoint como referencia reproducible de consistency flow matching sobre Franka Kitchen y comparar curvas de pérdida y pasos de integración frente a flow matching estándar.
- Punto de partida para fine-tuning en tareas de baja dimensión: el checkpoint de 252M parámetros con licencia Apache 2.0 se puede reentrenar sobre demostraciones propias en simuladores MuJoCo con observaciones de estado.
- Evaluación comparativa de métodos de imitación: sirve como baseline entrenado para medir cómo afecta el número de pasos de consistencia a la pérdida de acción en validación, antes de lanzar rollouts.
- Estudio de la brecha entre pérdida de acción y éxito en bucle cerrado: el propio autor señala que una pérdida de 1,44e-6 en validación no garantiza éxito, por lo que el checkpoint es útil para analizar esa disociación experimentalmente.
- Reproducción de experimentos con Hyperband: la configuración registrada (eta = 3, 3000 épocas, baseline) permite reproducir el barrido de hiperparámetros y comparar semillas y divisiones de validación cruzada.
- Desarrollo de scripts de inferencia y evaluación: al no incluirse `infer_kitchen_lowdim.py`, el checkpoint obliga a reconstruir el pipeline de evaluación con el código de FlowPolicy, un caso práctico de integración de artefactos de investigación en entornos propios.
- Formación y demostración en cursos de robótica: ejemplo tangible de aprendizaje por imitación con modelos generativos y de las precauciones necesarias (checkpoints PyTorch que ejecutan código al cargarse).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay tasa de éxito en rollout y que el `test_mean_score=-0.000` del nombre del fichero no debe leerse como una medida de éxito. Solo constan las pérdidas finales de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Pérdida final de entrenamiento | 1,23e-7 |
| Pérdida final de validación | 1,44e-6 |
| Tasa de éxito en rollout | no reportada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el checkpoint ocupa 4,03 GB en disco y el backbone tiene ~252M parámetros, por lo que en precisión completa el modelo ronda 1 GB de pesos y en float16 unos 0,5 GB, más el overhead de activaciones de la U-Net 1D.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos 4-8 GB de VRAM debería poder cargar los pesos, aunque no hay cifras verificadas.
- Cabe en GPU consumer: previsiblemente sí, dada la horquilla de 1-2 GB de pesos, pero no está confirmado por el autor.
- Opciones de despliegue: carga mediante PyTorch con el repositorio de FlowPolicy (https://github.com/zql-kk/FlowPolicy) y una configuración kitchen low-dim coincidente; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowPolicy on Franka Kitchen (low-dim) | ~252M | Horizonte 4, 2 pasos de observación | Solo pérdidas de entrenamiento y validación; sin éxito en rollout | Apache 2.0 | Hugging Face (este repo) |
| FlowPolicy original (point cloud) | no disponible | no disponible | Reportado en el paper arXiv:2412.04987, no reproducido aquí | no disponible | Código en GitHub |
| Otras políticas de imitación para Franka Kitchen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo está entrenado y pensado para simulación; no ha sido validado en un robot Franka físico.
- No se ha reportado rendimiento en rollout; la pérdida de acción baja no garantiza éxito en control en bucle cerrado.
- El nombre del fichero contiene `test_mean_score=-0.000`, que el autor aclara que no es una tasa de éxito medida.
- No se incluye el script de evaluación `infer_kitchen_lowdim.py`, por lo que la reproducibilidad requiere reconstruir el pipeline con el código de FlowPolicy.
- Los checkpoints de PyTorch pueden ejecutar código arbitrario al cargarse; solo deben cargarse de fuentes de confianza.
- El modelo consume observaciones de baja dimensión, no nubes de puntos ni imágenes; no es intercambiable con la configuración original de FlowPolicy.
- Sin capacidades de lenguaje, visión, tool calling ni agentes; no debe usarse fuera de su dominio de control robótico simulado.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgo hacia las trayectorias y distribuciones de estado presentes en `kitchen_demos_multitask`.
- Licencia Apache 2.0: permite uso comercial, pero no hay validación de producción ni garantías de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/yweslakarep/flowpolicy_on_franka-kitchen
- Código de FlowPolicy: https://github.com/zql-kk/FlowPolicy
- Paper: https://arxiv.org/abs/2412.04987
- Descarga con CLI: `hf download yweslakarep/flowpolicy_on_franka-kitchen --local-dir ./flowpolicy_kitchen`
