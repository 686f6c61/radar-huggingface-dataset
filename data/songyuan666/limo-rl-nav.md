# Songyuan666/LIMO-RL-Nav

## Resumen

LIMO-RL-Nav es un conjunto de pesos de política entrenados con PPO recurrente para navegación local de un robot móvil AgileX LIMO. Lo publica el usuario Songyuan666 en Hugging Face y el código fuente completo, junto con la evaluación del sistema, está disponible en el repositorio de GitHub susongyuan/LIMO-RL-Nav. No se trata de un modelo de lenguaje: es una política de control que recibe observaciones fusionadas de sensores y emite consignas de velocidad lineal y angular para la base móvil.

El modelo resuelve el problema de la navegación local reactiva: dado un vector de 129 valores construido por la función `build_observation` del sistema de fusión de sensores, la política propone un par de acciones normalizadas. La arquitectura es un actor-crítico recurrente con un estado GRU de 128 unidades, entrenado en simulación de aula (classroom simulation). No elige la ruta global por sí mismo; el enrutamiento A* y la recuperación ante bloqueos los gestiona un controlador separado en el sistema ROS 2.

Su relevancia es acotada y muy específica: es un ejemplo reproducible de despliegue de políticas PPO en un robot real con Jetson, con pesos en formato NumPy y PyTorch, licencia MIT y verificación de integridad mediante SHA256SUMS. No es un modelo generalista ni compite en benchmarks de lenguaje; su valor está en el pipeline completo de navegación con fusión de sensores, comprobación de colisiones y recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-crítico recurrente (PPO) con estado GRU de 128 unidades |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de entrada de 129 valores |
| Tipos de cuantizacion | no disponible; pesos en NumPy (.npz) y PyTorch (.pt) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | best_policy.npz (NumPy), ppo_best.pt (PyTorch state dict) |

## Arquitectura y entrenamiento

La política es un actor-crítico recurrente entrenado con PPO (Proximal Policy Optimization). El actor mantiene un estado oculto GRU de 128 unidades que se debe reiniciar entre episodios. La entrada es un vector de 129 valores ensamblado por `build_observation` del módulo `sensor_fusion.py`, que combina la información de los sensores de a bordo del LIMO. La salida son dos propuestas normalizadas de movimiento lineal y angular; el modelo card advierte explícitamente que nunca deben publicarse directamente a la base móvil sin el tratamiento correspondiente.

El entrenamiento se realizó en simulación de aula (classroom simulation). No se especifica en la información disponible el número de tokens, episodios, pasos de entrenamiento ni la composición exacta del dataset. Tampoco se documenta si hubo ajuste fino posterior con datos reales. La variante "Guarded v4" del sistema integrado usa este checkpoint con un margen de huella (footprint padding) configurado de 3 cm. El repositorio incluye el código de enrutamiento A*, fusión de sensores, comprobación de colisiones y recuperación, pero la política en sí no elige la ruta global.

## Capacidades

- Navegación local reactiva: genera consignas normalizadas de velocidad lineal y angular a partir de observaciones fusionadas de sensores.
- Mantenimiento de estado temporal: el GRU de 128 unidades permite integrar información a lo largo del episodio.
- Inferencia en dos entornos: NumPy puro (para el Jetson) y PyTorch (para entrenamiento o depuración).
- Integración con ROS 2: el sistema completo en GitHub cubre enrutamiento A*, fusión de sensores, comprobación de colisiones y recuperación ante bloqueos.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni visión genérica; su alcance es exclusivamente la navegación del LIMO.
- No incorpora modo de razonamiento ni etiquetas think.

## Casos de uso

- Navegación local de un robot AgileX LIMO en interiores: la política recibe el vector de 129 valores de sensores y propone velocidades; encaja en el sistema ROS 2 con A* para la ruta global y recuperación ante bloqueos.
- Despliegue en computación embebida: el formato NumPy permite ejecutar la inferencia en el Jetson del robot sin dependencias de PyTorch en producción.
- Reproducción de experimentos de aprendizaje por refuerzo: el state dict de PyTorch permite cargar el actor-crítico con `weights_only=True` y continuar el entrenamiento o evaluar variantes.
- Investigación en fusión de sensores para robótica móvil: sirve como referencia de cómo se ensambla una observación de 129 valores y cómo se acopla a una política recurrente.
- Prototipado de sistemas de navegación con recuperación: el código de GitHub incluye comprobación de colisiones y controlador de recuperación, útil para estudiar arquitecturas de seguridad en robots móviles.
- Docencia y validación de pipelines PPO: el par de pesos NumPy/PyTorch y el script de comprobación de forma permiten verificar la integración antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ningún benchmark independiente de colisión o de éxito, y que las observaciones de hardware se refieren al sistema integrado, no a la política aislada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros.
- GPU recomendadas: no disponible. El despliegue previsto es en el Jetson del robot, no en GPU de servidor.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del repositorio, pero no se confirma en la información disponible.
- Opciones de despliegue: inferencia NumPy con `policy_numpy.py` (prevista para el Jetson) y carga del state dict en PyTorch mediante `RecurrentActorCritic` con `weights_only=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de navegación local para el AgileX LIMO ni datos comparativos de rendimiento, contexto o licencia frente a alternativas.

## Limitaciones y advertencias

- La política se entrenó en simulación de aula; no se documenta una validación independiente en hardware real más allá del sistema integrado.
- No elige la ruta global: depende de A* y de un controlador de recuperación separados para funcionar.
- Las salidas son propuestas normalizadas de movimiento; publicarlas directamente a la base móvil es peligroso y el autor lo desaconseja explícitamente.
- El vector cero usado en el ejemplo de inferencia es solo una prueba de software, no una observación válida de operación.
- El estado GRU debe reiniciarse entre episodios; no hacerlo degrada la coherencia temporal.
- No se reclama ningún benchmark independiente de colisión o de tasa de éxito.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero la política puede producir acciones no seguras fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados; al entrenarse en un entorno concreto, el comportamiento puede no generalizar a otras geometrías o dinámicas.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el comportamiento del robot.
- La verificación de integridad del checkpoint se realiza mediante el archivo SHA256SUMS del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Songyuan666/LIMO-RL-Nav
- Código fuente y evaluación: https://github.com/susongyuan/LIMO-RL-Nav
- Módulo de fusión de sensores: https://github.com/susongyuan/LIMO-RL-Nav/blob/main/limo_rl_nav/sensor_fusion.py
