# Piotrekdg88/sample-factory-doom_health_gathering_supreme

## Resumen

`Piotrekdg88/sample-factory-doom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de VizDoom, dentro del marco Sample Factory. Lo publica el usuario Piotrekdg88 como un checkpoint experimental de un entrenamiento local ejecutado en CPU y reanudado hasta los 4.001.792 fotogramas. No es un modelo de lenguaje: es una política neuronal que controla al agente en un escenario de videojuego 3D con observaciones visuales.

El problema que aborda es el de la recolección de objetos de salud en un mapa de Doom con enemigos y recursos dispersos, una tarea clásica de benchmark en RL porque exige exploración, navegación y gestión de recursos bajo incertidumbre. La relevancia del artefacto es limitada: se trata de un resultado reproducible de un único entrenamiento (semilla inicial de evaluación 95821, 10 episodios), útil como referencia de hiperparámetros y como ejemplo de flujo de trabajo en Sample Factory más que como política lista para producción.

El modelo declara una recompensa media de 12,37 ± 6,25 en la evaluación publicada, sin verificación externa. El repositorio ocupa 0,0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar presentes o son de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo profundo (agente APPO sobre observaciones de VizDoom); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente RL con observaciones por fotograma; ventana temporal no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample Factory (`checkpoint_p0` y `config.json`); no se especifica formato estándar como safetensors o GGUF |

## Arquitectura y entrenamiento

El agente se entrena con APPO, el algoritmo de optimización de política implementado en Sample Factory, que combina PPO con ejecución asíncrona de actores y aprendices para maximizar el rendimiento de muestreo. La política procesa observaciones del entorno VizDoom `doom_health_gathering_supreme`, un escenario de recolección de botiquines en un laberinto con presencia de enemigos. La model card no detalla la arquitectura de la red (tipo de codificador visual, número de capas, dimensión de las capas ocultas ni función de valor), por lo que esos datos deben considerarse no disponibles.

El entrenamiento se realizó localmente en CPU y se reanudó hasta alcanzar 4.001.792 fotogramas, según indica la model card. La configuración publicada refleja el objetivo final de entrenamiento y utiliza rutas relativas. No se documenta el número de tokens (no aplica), la composición del dataset (generado por interacción con el entorno) ni el uso de técnicas de ajuste como RLHF o DPO, que no son pertinentes en este paradigma. La evaluación se hizo con el último checkpoint y 10 episodios con semilla inicial 95821, obteniendo una recompensa media de 12,370 con desviación estándar poblacional de 6,246 y una diferencia de 6,124; los retornos crudos están en `evaluation.json`.

## Capacidades

- Control de agente en el entorno VizDoom `doom_health_gathering_supreme` mediante política entrenada con APPO.
- Procesamiento de observaciones visuales del entorno para seleccionar acciones discretas.
- Navegación y recolección de objetos de salud en un mapa 3D con enemigos.
- Evaluación reproducible mediante el script `enjoy_vizdoom` de Sample Factory.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas ni capacidades multilingües.
- No soporta tool calling, function calling, agentes multi-paso ni modos de pensamiento.
- No dispone de capacidades de visión general fuera del dominio del entorno de entrenamiento.

## Casos de uso

- Reproducción de experimentos de RL: el checkpoint y la configuración permiten reproducir la evaluación con `python -m sf_examples.vizdoom.enjoy_vizdoom --env=doom_health_gathering_supreme --experiment=hf8cpu --device=cpu --load_checkpoint_kind=latest --no_render --max_num_episodes=10`, útil para validar pipelines de Sample Factory en CPU.
- Punto de partida para ajuste fino en VizDoom: sirve como inicialización para continuar el entrenamiento con más fotogramas o variantes del escenario, aunque la recompensa media de 12,37 indica un rendimiento moderado.
- Referencia de hiperparámetros: la configuración publicada documenta una ejecución real de APPO en CPU hasta 4 millones de fotogramas, útil como línea base para comparar configuraciones.
- Docencia y formación en RL: ejemplo práctico de entrenamiento asíncrono con APPO y de flujo de evaluación con checkpoints en Sample Factory.
- Investigación en entornos VizDoom: base para estudiar sensibilidad a semillas y varianza de retornos (desviación estándar de 6,25 sobre media de 12,37 en 10 episodios).
- Integración en pipelines de experimentación: el formato de checkpoint de Sample Factory permite cargar el agente en scripts de evaluación automática y registrar métricas por episodio.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,37 ± 6,25 | No |

La model card añade que la evaluación usó el último checkpoint, 10 episodios y semilla inicial 95821, con recompensa media 12,370, desviación estándar poblacional 6,246 y diferencia 6,124. Los resultados son específicos de esta ejecución. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el propio autor evalúa con `--device=cpu`, por lo que el agente es ejecutable sin GPU; el coste depende de la arquitectura de la red, no disponible.
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere pesos de tamaño reducido o ausencia de los mismos.
- GPU recomendadas: no disponibles; al ser una política RL de VizDoom, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente en principio, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, sin datos confirmados.
- Opciones de despliegue: Sample Factory (`sf_examples.vizdoom.enjoy_vizdoom`) con checkpoint `checkpoint_p0` y `config.json` en `train_dir/hf8cpu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, otros agentes APPO de Sample Factory sobre entornos VizDoom comparten paradigma y formato de checkpoint, pero no se han incluido métricas de alternativas en la documentación disponible, por lo que la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Los resultados provienen de un único entrenamiento y de 10 episodios de evaluación, con una desviación estándar de 6,25 sobre una media de 12,37; la varianza es alta y la estimación es poco robusta.
- El autor indica explícitamente que los resultados son específicos de esta ejecución y no están verificados externamente.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución de los pesos.
- El repositorio ocupa 0,0 GB, lo que puede indicar que los pesos no están subidos o que el artefacto está incompleto; conviene verificar la presencia de `checkpoint_p0` antes de usarlo.
- La arquitectura de la red no está documentada, lo que dificulta estimar requisitos de cómputo y memoria.
- El agente está especializado exclusivamente en `doom_health_gathering_supreme`; no generaliza a otros entornos sin reentrenamiento.
- No hay información sobre sesgos, riesgos de alucinación ni limitaciones de idioma, que no aplican a un agente RL de este tipo.
- Para producción en un escenario distinto de VizDoom sería necesario reentrenar o ajustar la política; el checkpoint no está pensado como componente de sistemas reales.

## Enlaces

- Hugging Face: https://huggingface.co/Piotrekdg88/sample-factory-doom_health_gathering_supreme
- Repositorio Sample Factory (referencia del framework): no incluido en la información proporcionada
- Documentación de VizDoom (referencia del entorno): no incluida en la información proporcionada
- Paper de APPO / Sample Factory: no incluido en la información proporcionada
