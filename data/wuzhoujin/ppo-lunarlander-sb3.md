# wuzhoujin/ppo-lunarlander-sb3

## Resumen

`wuzhoujin/ppo-lunarlander-sb3` es una política de aprendizaje por refuerzo entrenada con PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3 para el entorno LunarLander-v2 de Gymnasium. El objetivo del entorno es controlar un módulo lunar y aterrizarlo de forma estable en una plataforma entre dos banderas, gestionando empuje del motor principal, propulsores laterales y orientación con recompensa densa. No es un modelo de lenguaje: es un agente de control continuo con 9797 parámetros en pesos, publicado en formato SafeTensors.

El entrenamiento se realizó sobre 16 entornos paralelos durante 1.015.808 transiciones usando LunarLander-v3, y la evaluación reportada emplea el simulador original LunarLander-v2 en Gymnasium 0.29.1 con acciones deterministas. La media de retorno reportada es de 248,51 ± 20,49 en 10 episodios, lo que sitúa al agente por encima del umbral clásico de resolución del entorno. Su relevancia es de tipo didáctico y experimental: reproduce el flujo de trabajo de la Unidad 1 del Hugging Face Deep RL Course y sirve como referencia mínima de un pipeline PPO completo, reproducible y de tamaño trivial (el repositorio ocupa 0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales fully-connected (actor-critic de PPO) con dos capas de 64 unidades y activación tanh, más cabeza de acción |
| Parametros totales | 9797 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; cada paso de decisión recibe el vector de estado del entorno LunarLander) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (archivo de política y valor con los parámetros de política y valor) |

## Arquitectura y entrenamiento

El agente sigue el esquema estándar de PPO en Stable-Baselines3: una red de política y una red de valor (actor-critic) con dos capas ocultas de 64 unidades y activación tanh, seguida de una cabeza de acción que produce la distribución sobre las cuatro acciones discretas del entorno (no hacer nada, encender motor principal, encender propulsor lateral izquierdo, encender propulsor lateral derecho). El entrenamiento usó PPO sobre 16 entornos paralelos, acumulando 1.015.808 transiciones en LunarLander-v3. Los pesos se congelaron antes de la transferencia de versión del entorno.

La evaluación se realizó en el simulador LunarLander-v2 de Gymnasium 0.29.1 con acciones deterministas, empleando Python 3.12, PyTorch 2.11, SafeTensors, NumPy 1.26.4, Box2D 2.3.10 y pygame. El script `evaluate.py` carga directamente las dos capas de 64 unidades tanh y la cabeza de acción. No se documentan en la información disponible detalles sobre composición del dataset (inexistente, al ser RL interactivo), número de iteraciones de optimización, hiperparámetros de PPO (learning rate, clip range, GAE, número de pasos por batch) ni recompensas de shaping adicionales.

## Capacidades

- Control de un agente en el entorno LunarLander-v2 mediante política discreta determinista o estocástica.
- Toma de decisiones paso a paso a partir del vector de estado de 8 dimensiones del simulador (posición, velocidad, ángulo, velocidad angular, contacto con suelo y estado de los dos soportes).
- Política y función de valor implementadas como redes fully-connected de 64 unidades, cargables con Stable-Baselines3 y con PyTorch directamente.
- Evaluación reproducible a través del script incluido y del archivo `evaluation.json` con los retornos por episodio y las semillas.
- No soporta tool calling, ni function calling, ni uso como agente de texto multi-paso, ni capacidades multilingües, ni visión, ni audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Docencia en aprendizaje por refuerzo: reproducir el flujo de la Unidad 1 del Hugging Face Deep RL Course y enseñar el ciclo entrenamiento-evaluación-exportación de PPO con Stable-Baselines3, usando los pesos congelados como punto de partida.
- Validación de pipelines de RL antes de escalar: el agente y su `evaluate.py` permiten comprobar que la versión de Gymnasium, Box2D, PyTorch y SafeTensors del entorno de ejecución funciona correctamente antes de lanzar experimentos grandes.
- Prueba de integración de librerías (SafeTensors, Stable-Baselines3, Gymnasium 0.29.1): al ser un artefacto de 9797 parámetros, se usa como caso de humo en CI para verificar que las librerías cargan y ejecutan una política sin errores.
- Análisis de transferencia entre versiones de entorno: permite estudiar cuánto degrada o mejora una política entrenada en LunarLander-v3 al evaluarse en LunarLander-v2, ya que el autor documenta explícitamente esa transferencia.
- Investigación sobre evaluación determinista: sirve como referencia para comparar métricas de retorno por episodio (media, desviación poblacional, media menos desviación) y reproducir el cálculo con los datos de `evaluation.json`.
- Benchmarking mínimo de motores de inferencia de RL: por su tamaño reducido se emplea para medir latencia por paso o throughput de evaluación en distintos backends sin que el coste de cómputo de la red sea dominante.

## Benchmarks y rendimiento

| Entorno | Métrica | Valor | Verificado |
|---|---|---|---|
| LunarLander-v2 | Mean reward | 248,51143431 ± 20,48712369 | No |
| LunarLander-v2 | Mean minus SD | 228,0243 | No |

Los datos proceden de la model card del autor: 10 episodios de evaluación en LunarLander-v2 (Gymnasium 0.29.1) con acciones deterministas. El autor aclara que se trata de una evaluación local de una única política entrenada y que repeticiones del entrenamiento o cambios de versión del entorno pueden producir resultados distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 10 MB; el modelo tiene 9797 parámetros, por lo que la memoria necesaria es despreciable incluso en fp32.
- GPU recomendadas: ninguna en particular; el entrenamiento y la evaluación se ejecutan sin problemas en CPU. La información disponible no reporta tiempos de entrenamiento ni hardware empleado.
- Ejecución en GPU de consumo: sí, en cualquier GPU consumer o integrada, aunque el cuello de botella será el simulador Box2D y Gymnasium, no la red neuronal.
- Opciones de despliegue: carga directa con Stable-Baselines3 (librería declarada), carga manual de los pesos SafeTensors con PyTorch tal como hace `evaluate.py`, o conversión a otros formatos si el pipeline lo requiere. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La categoría de referencia (agentes PPO para LunarLander-v2 con Stable-Baselines3) es común en el curso de Deep RL de Hugging Face y en repositorios didácticos, pero no hay cifras verificables en el material facilitado para incluir una comparativa con parámetros, contexto ni licencias de alternativas.

## Limitaciones y advertencias

- Dominio estrictamente acotado: la política solo es aplicable al simulador LunarLander; no generaliza a otros entornos ni tareas.
- Resultados no verificados: el benchmark del model-index está marcado como no verificado y procede de una única evaluación local de 10 episodios.
- Sensibilidad al entorno: los pesos se entrenaron en LunarLander-v3 y se evaluaron en LunarLander-v2; cambios de versión de Gymnasium o Box2D pueden alterar el retorno.
- Varianza en el entrenamiento: el autor advierte de que repeticiones del entrenamiento pueden producir resultados distintos; no hay múltiples semillas documentadas.
- Licencia no disponible: no se especifica término de uso, por lo que no puede asumirse permiso de explotación comercial sin consultar al autor.
- Sin información sobre sesgos, alucinación o multilingüismo, dado que no es un modelo de lenguaje y no genera texto libre.
- Reproducibilidad dependiente de versiones: el script exige versiones concretas (Python 3.12, PyTorch 2.11, Gymnasium 0.29.1, NumPy 1.26.4, Box2D 2.3.10 y pygame); desviaciones pueden invalidar la evaluación.
- Repositorio de tamaño 0,0 GB y con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wuzhoujin/ppo-lunarlander-sb3
- Curso de referencia citado por el autor: https://huggingface.co/learn/deep-rl-course/en/unit1/hands-on
