# SereneC/AHA-WAM-Pretrained

## Resumen

AHA-WAM-Pretrained es un repositorio de checkpoints preentrenados para la familia de modelos world-action (WAM) orientados al aprendizaje de politicas robóticas, publicados por el usuario SereneC. Incluye dos variantes: AHA-WAM y Fast-WAM, ambas desarrolladas sobre componentes del backbone Wan2.2-TI2V-5B (un modelo generativo de vídeo/imagen de 5.000 millones de parámetros) a los que se añade una rama de acción denominada ActionDiT. El preentrenamiento se realizó durante 27,5k pasos sobre un subconjunto seleccionado del conjunto de datos RoboCOIN.

El objetivo del release es servir como inicialización de pesos para ajuste fino y despliegue en robots reales, dentro del codebase público AHA-WAM. Los checkpoints están pensados para tareas de manipulación robótica con 14 dimensiones de acción y 14 dimensiones de propiocepción, observando tres cámaras (frontal/cabeza y dos muñecas) y trabajando con clips de 65 fotogramas.

Su relevancia actual reside en que expone pesos preentrenados de una arquitectura world-action basada en un modelo de difusión de vídeo para robótica, un enfoque emergente que unifica la predicción del futuro visual con la generación de acciones. El modelo se distribuye con licencia MIT, aunque no está pensado para carga directa con `transformers.from_pretrained()`, sino para el codebase específico de AHA-WAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) basado en Wan2.2-TI2V-5B con rama de acción ActionDiT |
| Parametros totales | No disponible (el backbone Wan2.2-TI2V-5B tiene 5.000 millones; el total no se indica) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (clips de 65 fotogramas con `action_video_freq_ratio=8`) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`AHA-WAM-pretrained.pt`, `Fast-WAM-pretrained.pt`) |

Datos adicionales relevantes: dimensión de acción 14, dimensión de propiocepción 14, tres cámaras de observación (frontal/cabeza, muñeca izquierda, muñeca derecha), 27,5k pasos de preentrenamiento. Tamaño del repositorio: 82,9 GB. Tamaños aproximados de fichero: `AHA-WAM-pretrained.pt` 13,7 GiB y `Fast-WAM-pretrained.pt` 11,2 GiB.

## Arquitectura y entrenamiento

Los modelos pertenecen a la familia Wan2.2-based world-action models, construidos sobre componentes del backbone Wan2.2-TI2V-5B (modelo text-to-image-to-video de 5.000 millones de parámetros) e integrando una rama de acción ActionDiT que produce comandos motores de 14 dimensiones. La entrada combina observaciones visuales de tres cámaras, estado de propiocepción de 14 dimensiones e instrucciones de lenguaje, y el modelo genera acciones junto con predicciones visuales del mundo, propia del paradigma world-action model.

El preentrenamiento se ejecutó durante 27,5k pasos tanto para AHA-WAM como para la reproducción de Fast-WAM, sobre un subconjunto seleccionado de RoboCOIN. Se emplean clips de 65 fotogramas con `action_video_freq_ratio=8`. No se detalla en la información proporcionada el número total de tokens, la composición completa del dataset, ni si hubo etapas de RLHF o DPO; no consta información sobre innovaciones técnicas específicas adicionales más allá de la integración de la rama de acción ActionDiT. El checkpoint Fast-WAM se ofrece como versión de reproducción propia del autor dentro de este codebase, y no como reproducción exacta del método original.

## Capacidades

- Generación de acciones robóticas de 14 dimensiones condicionada por observaciones visuales y estado propioceptivo.
- Aprendizaje por imitación (imitation learning) y ajuste fino para politicas de manipulación en robots reales.
- World modeling: predicción visual del futuro a partir del contexto observado, integrada con la generación de acciones.
- Entrada multimodal compuesta por tres cámaras (frontal/cabeza, muñeca izquierda y muñeca derecha), propiocepción de 14 dimensiones e instrucciones de lenguaje.
- Soporte de inicialización de pesos para ajuste fino mediante el campo `init_checkpoint` del codebase AHA-WAM.
- Compatibilidad con despliegue mediante configuración Hydra (`instantiate`) y `load_checkpoint()` en el codebase público.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso autónomos, matemáticas o razonamiento general en la información disponible.

## Casos de uso

- Manipulación robótica de birazo/articulación: usar el checkpoint como inicialización para ajustar un robot que manipula objetos con pinzas; la rama ActionDiT de 14 dimensiones cubre brazo y pinza.
- Teleoperación asistida con doble muñeca: las tres cámaras (cabeza y ambas muñecas) permiten al modelo predecir acciones de manipulación coordinadas en tareas bimanuales.
- Investigación en world-action models: comparar AHA-WAM frente a la reproducción de Fast-WAM bajo las mismas condiciones de datos, preprocesado y entrenamiento para estudiar el impacto de la formulación.
- Punto de partida para benchmark propio: el checkpoint permite a grupos con datos limitados iniciar ajustes finos en tareas RoboCOIN o RobotWin y evaluar el rendimiento de transferencia.
- Simulación a real (sim-to-real): preentrenar en simulación con configuraciones `robotwin_ahawam` y luego ajustar en robot real, usando el checkpoint como base común.
- Desarrollo de pipelines de evaluación de políticas robóticas: cargar el modelo con Hydra y usarlo como referencia estable en comparativas internas de arquitecturas world-action.
- Investigación académica reproducible: con licencia MIT, sirve para publicar resultados reproducibles en manipulación robótica basada en modelos de difusión de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index oficial declara una entrada vacía (`"results": []`) para AHA-WAM-Pretrained, por lo que no hay métricas oficiales que reproducir.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints pesan 13,7 GiB (AHA-WAM) y 11,2 GiB (Fast-WAM) en `bfloat16`; en la práctica se requiere además cargar los componentes base Wan2.2 y el codificador de texto (el ejemplo oficial usa `model_dtype=torch.bfloat16` y `device="cuda"`). Como referencia conservadora, se recomienda al menos 24-40 GB de VRAM para el conjunto completo en `bfloat16`.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue y ajuste fino cómodos; en ajuste fino se usa entrenamiento distribuido con `train_zero1.sh 8` (8 GPU).
- ¿Cabe en consumer GPU?: no se documenta; por el tamaño de los pesos y los componentes base adicionales, una RTX 4090 (24 GB) sería el mínimo ajustado y no está garantizado en `bfloat16`.
- Opciones de despliegue: codebase público AHA-WAM (PyTorch 2.7.1 + CUDA 12.8), DiffSynth para componentes Wan (`DIFFSYNTH_MODEL_BASE_PATH`), Hydra para composición de configuración. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AHA-WAM-Pretrained | Wan2.2-TI2V-5B + ActionDiT | No disponible (base 5B) | No disponible | MIT | Repo HF SereneC/AHA-WAM-Pretrained |
| Fast-WAM-Pretrained (reproducción propia) | Wan2.2-TI2V-5B + ActionDiT | No disponible | No disponible | MIT | Mismo repo HF |
| Wan2.2-TI2V-5B | Video/image diffusion | 5B | No disponible | No disponible en esta ficha | Repo HF Wan-AI/Wan2.2-TI2V-5B |

No se dispone de datos comparativos de rendimiento (benchmarks) entre estas variantes ni frente a otros modelos world-action como pi0, OpenVLA o RDT, por lo que la comparativa se limita a la información estructural disponible. Para comparar Fast-WAM reproducido frente al método original, el autor advierte de la necesidad de controlar datos, preprocesado, arquitectura, planificación de entrenamiento y protocolo de evaluación.

## Limitaciones y advertencias

- Los checkpoints son específicos del codebase AHA-WAM y no se cargan con `transformers.from_pretrained()`.
- El checkpoint Fast-WAM es una reproducción propia del autor dentro de este codebase; no es equivalente exacto del método original y su comparación directa puede ser engañosa si no se controlan variables.
- Dependencia fuerte del backbone Wan2.2 y de los componentes base: es necesario configurar correctamente `DIFFSYNTH_MODEL_BASE_PATH` y los assets de Wan.
- Restricción de dominio: dimensión de acción fija de 14 y propiocepción de 14, con configuración de tres cámaras concreta; el ajuste a otros robots requiere adaptar dimensiones, normalización y formato de instrucciones.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación; al no publicarse benchmarks, no existen garantías cuantitativas de rendimiento.
- Advertencia de reproducción: los resultados de otros modelos world-action no pueden transferirse; los datos de preentrenamiento son un subconjunto seleccionado de RoboCOIN, no el dataset completo.
- Riesgo para producción: al ser un checkpoint de rodaje experimental y con pocas descargas (15) y un like, conviene validar extensamente antes de usar en despliegues reales.
- Licencia MIT: permite uso comercial, pero no se documentan restricciones adicionales de los datos de entrenamiento (RoboCOIN) ni de los componentes base Wan2.2; conviene revisar la licencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SereneC/AHA-WAM-Pretrained
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Codebase AHA-WAM: https://github.com/serene-sivy/AHA-WAM
- Artículo arXiv referenciado en los tags: https://arxiv.org/abs/2606.09811
