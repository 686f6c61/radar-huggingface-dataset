# shailes-h/molmoact2-v3-pull-r0b

## Resumen

MolmoAct2 v3 pull r0b es un ajuste fino (LoRA fusionado) del modelo base allenai/MolmoAct2-BimanualYAM, publicado por el usuario shailes-h en Hugging Face. Se trata de un modelo de vision-lenguaje-accion (VLA) orientado a robótica bimanual, entrenado en simulación (ManiSkill / PhysX) para una tarea concreta: el brazo izquierdo sujeta el hub y el brazo derecho agarra el enchufe USB y lo extrae.

El modelo parte de la familia MolmoAct2 de AllenAI y hereda su arquitectura de modelo multimodal de imagen-texto-a-texto, adaptada aquí a la predicción de acciones robóticas. El ajuste se realizó sobre 1536 demostraciones expertas de la tarea, con un entrenamiento de una época sobre 354 000 fotogramas, 692 pasos, batch global de 512 y tasa de aprendizaje de 1,5e-4, partiendo del checkpoint r0.

Su relevancia es acotada: es un artefacto de investigación muy específico para una única tarea simulada, con métricas de éxito en torno al 52-54 % en episodios de 30 segundos, y sin licencia ni idiomas declarados en la model card. Resulta útil como referencia de ajuste fino de VLA bimanual, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MolmoAct2 (modelo multimodal imagen-texto-a-texto adaptado a VLA, con código personalizado) |
| Parámetros totales | no disponible (el recuento del repo es sin verificar y no se debe inferir el tamaño) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se basa en allenai/MolmoAct2-BimanualYAM, un VLA de la familia MolmoAct2 que toma entradas visuales (cámara superior y dos cámaras de muñeca) y un estado articular de 14 dimensiones, y produce fragmentos de acciones de posición articular también de 14 dimensiones. La adaptación se hizo mediante LoRA fusionado sobre el checkpoint r0.

El entrenamiento consistió en una época sobre las demostraciones expertas de r0 y r0b (354 000 fotogramas, 692 pasos, batch global de 512, LR 1,5e-4), con 1536 demostraciones de la tarea bimanual de extracción de enchufe USB en ManiSkill / PhysX. No se detallan en la información disponible datos sobre composición del dataset, RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Predicción de acciones robóticas bimanuales de 14 dimensiones a partir de observaciones visuales y estado articular.
- Procesamiento de múltiples cámaras (superior y dos de muñeca).
- Generación de fragmentos de acción (action chunks) de posición articular.
- Ejecución de una tarea simulada concreta: sujeción del hub con el brazo izquierdo y extracción del enchufe USB con el brazo derecho.
- Integración con el ecosistema transformers mediante código personalizado (`trust_remote_code=True`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento en la información disponible.

## Casos de uso

- Investigación en aprendizaje por imitación bimanual: el modelo sirve como punto de partida o referencia para estudiar ajustes finos de VLA sobre tareas de manipulación con dos brazos en simulación.
- Evaluación de pipelines de simulación ManiSkill / PhysX: permite reproducir la tarea de extracción de enchufe USB y medir tasas de éxito en episodios de 30 segundos.
- Benchmark interno de ajuste fino: al partir de un checkpoint r0 conocido y reportar métricas en dos conjuntos de semillas, es útil para comparar estrategias de entrenamiento (LoRA fusionado, épocas, LR).
- Generación de datos sintéticos de política: las predicciones de fragmentos de acción pueden emplearse para estudiar el comportamiento de la política en distintos estados iniciales.
- Docencia y prototipado en robótica: ejemplo reproducible de cómo adaptar un modelo multimodal a una tarea VLA concreta con entradas multi-cámara y estado articular.
- Análisis de robustez: las métricas por semillas (54 % en seed 42 y 52 % en semillas 100-115) permiten estudiar la varianza de la política entre episodios.

## Benchmarks y rendimiento

| Evaluación (episodios de 30 s) | Éxito |
|---|---|
| 50 episodios, semilla 42 | 27/50 (54 %) |
| 944 episodios, semillas 100-115 | 492/944 (52 %) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repo es de 21,8 GB, lo que da una cota superior del espacio en disco necesario para los pesos en safetensors; la VRAM de inferencia no está documentada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shailes-h/molmoact2-v3-pull-r0b | no disponible | no disponible | 52-54 % éxito en tarea simulada | no disponible | Hugging Face |
| allenai/MolmoAct2-BimanualYAM (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA bimanuales (p. ej. familias OpenVLA, π0) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en una única tarea simulada (extracción de enchufe USB bimanual); no es un modelo de propósito general.
- Tasa de éxito moderada (52-54 %), insuficiente para despliegue en producción sin mejoras.
- Entrenado en simulación (ManiSkill / PhysX); el rendimiento en el mundo real no está validado.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Idiomas no declarados; no hay información sobre capacidades lingüísticas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- El recuento de parámetros del repo no está verificado y no debe usarse para estimar VRAM.
- Sin documentación sobre sesgos, alucinación o límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/shailes-h/molmoact2-v3-pull-r0b
- Modelo base: https://huggingface.co/allenai/MolmoAct2-BimanualYAM
