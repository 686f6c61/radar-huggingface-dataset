# zoecitron/OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178

## Resumen

OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178 es un adaptador LoRA sobre el modelo fundacional OpenWAM-Alpha-Pretrain-Foundation-Model, desarrollado por el usuario zoecitron y publicado bajo licencia Apache 2.0. Se trata de un world-action model (WAM) orientado a robótica, concretamente afinado para el brazo robótico ARX-X5 en un escenario de evaluación sim2real (transferencia de simulación a realidad) que cubre cinco tareas. El modelo combina modelado del mundo (predicción de la evolución del entorno) con generación de acciones, un paradigma que está ganando tracción frente a las políticas puramente reactivas porque permite planificar y anticipar consecuencias antes de actuar.

El repositorio es de pequeño tamaño (0,2 GB), lo que es coherente con un adaptador LoRA y no con un modelo completo. Está etiquetado para los idiomas chino e inglés y se distribuye con acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La librería asociada es `openwam`, específica de este ecosistema.

La relevancia de esta ficha es acotada: se trata de un artefacto de evaluación muy específico (un checkpoint de un experimento sim2real sobre un robot concreto), sin descargas ni interacciones publicadas en el momento de redactarla. No obstante, sirve como ejemplo del ecosistema OpenWAM y de cómo se estructuran los adaptadores de tarea sobre un modelo fundacional robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | world-action model (WAM) sobre transformer; adaptador LoRA sobre OpenWAM-Alpha-Pretrain-Foundation-Model |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,2 GB en el repo; los parámetros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,2 GB, presumiblemente safetensors para el adaptador; no confirmado) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un adaptador LoRA (Low-Rank Adaptation) construido sobre OpenWAM-Alpha-Pretrain-Foundation-Model, un modelo fundacional de tipo world-action model. Los WAM combinan un módulo de predicción del estado futuro del entorno (world model) con un módulo de generación de acciones (action model), de modo que la política puede condicionarse en representaciones anticipadas del mundo. No se detalla en la información proporcionada la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención, etc.).

El entrenamiento del adaptador se orienta a cinco tareas sobre el brazo ARX-X5 en un régimen sim2real/real2sim, es decir, con datos y evaluación que cruzan el dominio de simulación y el físico. No se especifican el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del propio paradigma WAM y del uso de LoRA para especializar el modelo fundacional a un robot y conjunto de tareas específicos.

## Capacidades

- Generación de acciones robóticas para el brazo ARX-X5 en cinco tareas de manipulación definidas en el experimento.
- Modelado del mundo: predicción de la evolución del entorno para condicionar la política de acción.
- Transferencia sim2real y real2sim, evaluada explícitamente en el nombre del checkpoint.
- Especialización mediante LoRA sobre un modelo fundacional, lo que permite reutilizar el conocimiento del preentrenamiento.
- Soporte de los idiomas chino e inglés en las etiquetas del repositorio (relevante si el modelo base incluye componentes de lenguaje).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de políticas sim2real en investigación: el checkpoint sirve para medir la brecha entre simulación y realidad en cinco tareas concretas sobre el ARX-X5, comparando el rendimiento del adaptador frente al modelo base sin afinar.
- Prototipado de manipulación con un brazo ARX-X5: un laboratorio con este robot puede cargar el adaptador para probar de inmediato políticas especializadas en las tareas del experimento, sin entrenar desde cero.
- Punto de partida para fine-tuning adicional: al ser un LoRA sobre un modelo fundacional, es reutilizable como inicialización para nuevas tareas del mismo robot o de robots similares.
- Estudio de world-action models: permite analizar cómo el componente de predicción del mundo influye en la ejecución de acciones en un entorno físico real.
- Reproducción de experimentos: dado que el nombre codifica la ronda de evaluación (r178), facilita la replicación de resultados en publicaciones o informes internos.
- Integración en pipelines de la librería `openwam`: sirve como ejemplo funcional de cómo se empaqueta y carga un adaptador de tarea dentro de ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador LoRA ocupa 0,2 GB, pero el consumo real depende del modelo base, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No se puede determinar sin conocer el tamaño del modelo base.
- Opciones de despliegue: la librería indicada es `openwam`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178 | LoRA de world-action model para ARX-X5 | no disponible (adaptador 0,2 GB) | no disponible | Apache 2.0 | gated en Hugging Face |
| OpenWAM-Alpha-Pretrain-Foundation-Model | Modelo fundacional WAM (base) | no disponible | no disponible | no disponible en la información | Hugging Face |
| Políticas de imitación específicas por tarea (p. ej. ACT, Diffusion Policy) | Políticas reactivas | típicamente decenas de millones | ventana de observación corta | habitualmente permisivas | repositorios públicos |

La comparación con alternativas genéricas de robótica es cualitativa: no se dispone de datos de rendimiento del checkpoint ni del modelo base que permitan una comparación numérica rigurosa.

## Limitaciones y advertencias

- Artefacto muy específico: está afinado para un robot (ARX-X5) y cinco tareas concretas; su uso fuera de ese dominio probablemente dé resultados pobres.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad inmediata.
- Documentación mínima: no hay información sobre arquitectura interna, datos de entrenamiento, benchmarks ni requisitos de hardware, lo que dificulta evaluar su calidad.
- Sin tracción publicada: cero descargas y cero likes en el momento de redactar, por lo que no hay evidencia comunitaria de su funcionamiento.
- Riesgo de sobreajuste al simulador: al ser un checkpoint sim2real, el rendimiento en el mundo físico puede diferir del reportado en simulación.
- Idiomas limitados a chino e inglés en las etiquetas; no se garantiza un comportamiento multilingüe más amplio.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar las condiciones del modelo base, cuya licencia no se detalla en la información proporcionada.
- No se documentan sesgos, tasas de alucinación ni límites de contexto; en robótica, el riesgo principal es la ejecución de acciones inseguras, que debe mitigarse con capas de seguridad externas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/zoecitron/OpenWAM-ARX-X5-5Task-Sim2Real-Eval-r178
- Modelo base: https://huggingface.co/OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model
