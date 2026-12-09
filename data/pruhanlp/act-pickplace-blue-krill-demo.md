# PruhaNLP/ACT-pickplace-blue-krill-demo

## Resumen

ACT-pickplace-blue-krill-demo es un checkpoint de política robótica basado en el algoritmo ACT (Action Chunking with Transformers), publicado por PruhaNLP como parte del proyecto RoboSim at Home. El modelo resuelve una tarea concreta de manipulación: coger una botella de aceite de krill azul y colocarla dentro de una bandeja azul, simulada sobre un brazo SO-ARM100 en el entorno MuJoCo. Es, por tanto, un modelo de imitación visual-motora, no un modelo de lenguaje.

Técnicamente se trata de una arquitectura ACT personalizada que combina un extractor visual ResNet18 con un decodificador transformer, sin componente de lenguaje. El modelo consume dos cámaras (frontal y de muñeca) y produce acciones en trozos (chunks) de 50 pasos. Con 49.530.822 parámetros y un repositorio de 0,2 GB, es un modelo ligero pensado para control de robots de bajo coste.

Su relevancia es acotada pero clara: sirve como demostración de referencia y punto de partida para quien quiera reproducir o extender el pipeline RoboSim at Home, y como contrapunto de un modelo SmolVLA complementario publicado por el mismo autor. No es un modelo de propósito general ni está entrenado para conversación, código o razonamiento simbólico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (ResNet18 + decodificador transformer), sin lenguaje |
| Parámetros totales | 49.530.822 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa chunk size de 50 acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un ACT personalizado: un backbone visual ResNet18 procesa las imágenes de las cámaras `front` y `wrist`, y un decodificador transformer genera secuencias de acciones en chunks de 50 pasos. No incorpora codificador de lenguaje ni instrucciones textuales; la tarea está fijada por el entrenamiento. El entorno es un SO-ARM100 simulado en MuJoCo.

El entrenamiento es un SFT (supervised fine-tuning) de imitación sobre el dataset PruhaNLP/pickplace-blue-krill-demo. El checkpoint publicado corresponde al paso 6140, descrito por el autor como el último de la ejecución. No se especifican en la información disponible el número de episodios, la composición exacta del dataset ni si hubo etapas adicionales de refinamiento.

## Capacidades

- Control robótico de manipulación para una tarea única: pick-and-place de una botella de aceite de krill azul en una bandeja azul.
- Percepción visual multi-cámara (frontal y de muñeca) fusionada en la política.
- Generación de acciones en chunks de 50 pasos, lo que reduce la frecuencia de replanificación.
- Ejecución en simulación MuJoCo sobre el brazo SO-ARM100.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso simbólico.
- Sin capacidades multilingües (no hay módulo de lenguaje).
- Sin modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Reproducción de la demo RoboSim at Home: ejecutar el checkpoint en el entorno MuJoCo del proyecto para validar el pipeline completo de simulación a política.
- Punto de partida para fine-tuning: reentrenar o adaptar el modelo sobre un dataset propio de pick-and-place con el mismo formato de cámaras y brazo.
- Comparación de políticas: usar este ACT como referencia frente al SmolVLA complementario del mismo autor para evaluar coste y comportamiento en la misma tarea.
- Docencia y divulgación: ejemplo didáctico de imitación visual-motora con arquitectura ligera y reproducible en hardware modesto.
- Pruebas de robustez visual: evaluar cómo responde la política ante cambios de iluminación, posición de cámara o distracciones en la escena simulada.
- Integración en pipelines de simulación a gran escala: al ser un modelo pequeño, permite ejecutar muchos rollouts en paralelo para generar datos o validar controladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~49,5 M de parámetros el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí por tamaño, pero sin confirmación del autor.
- Opciones de despliegue: librería lerobot; ejecución en MuJoCo para la simulación. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT-pickplace-blue-krill-demo | 49,5 M | no aplica (chunk 50) | Pick-and-place simulado | Apache 2.0 | Hugging Face |
| PruhaNLP/SmolVLA-pickplace-blue-krill-demo | no disponible | no disponible | Misma tarea, enfoque VLA | no disponible | Hugging Face |
| Otros checkpoints ACT públicos | no disponible | no disponible | Manipulación robótica | variable | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: no generaliza a otras tareas ni objetos fuera del pick-and-place entrenado.
- Entrenado en simulación (MuJoCo); el traslado a un robot físico requiere validación y probablemente ajuste fino.
- Sin componente de lenguaje: no acepta instrucciones en texto ni mantiene conversación.
- Riesgo de sobreajuste al entorno y a las condiciones visuales del dataset de entrenamiento.
- No hay datos publicados de sesgos, robustez ni tasas de éxito, por lo que no se puede avalar su uso en producción sin evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de seguridad desaconseja su despliegue directo en entornos reales sin pruebas adicionales.
- El repositorio es pequeño (0,2 GB) y con pocas descargas (24) y cero likes en el momento de la consulta; es un artefacto de demo, no un modelo mantenido a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PruhaNLP/ACT-pickplace-blue-krill-demo
- Dataset: https://huggingface.co/datasets/PruhaNLP/pickplace-blue-krill-demo
- Modelo SmolVLA complementario: https://huggingface.co/PruhaNLP/SmolVLA-pickplace-blue-krill-demo
- Repositorio RoboSim at Home: https://github.com/PruhaNLP/robosim-at-home
