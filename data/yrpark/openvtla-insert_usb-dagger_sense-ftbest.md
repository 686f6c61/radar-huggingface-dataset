# yrpark/openvtla-insert_USB-dagger_sense-ftbest

## Resumen

`openvtla-insert_USB-dagger_sense-ftbest` es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el usuario yrpark, orientado a la tarea concreta de inserción de un conector USB. Deriva del modelo `openvtla-insert_USB-dagger-r1` y se construye sobre la base `openpi`/`pi0.5` combinada con el componente táctil `openvitac`, incorporando una arquitectura de mezcla de expertos (MoE) por cada modalidad sensorial. El entrenamiento se ha realizado con DAgger (imitation learning iterativo) sobre datos de demostración y corrección, con un total de 3000 pasos adicionales.

El modelo no es un LLM de propósito general, sino un artefacto de investigación para control robótico con entrada multimodal (visión y señales táctiles) y salida de acciones. Su relevancia es acotada: sirve como referencia reproducible para experimentos de manipulación fina con tacto y para comparar variantes de entrenamiento (DAgger frente a solo demostraciones, número de pasos, esquemas MoE por sentido).

El repositorio ocupa 9,7 GB e incluye pesos, estadísticas de normalización, estado del optimizador para reanudar el entrenamiento y scripts de análisis de contribución de cada sentido. La evaluación en simulador está pendiente según la model card, y no se han publicado resultados de benchmarks ni métricas de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en openpi/pi0.5 con componente táctil openvitac y MoE por sentido |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE por sentido, sin cifras publicadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (ver repositorio para términos) |
| Formato de pesos | no disponible (checkpoint con directorios `params/`, `assets/`, `2999/train_state/`) |

## Arquitectura y entrenamiento

El modelo sigue el linaje `openpi`/`pi0.5` para políticas VLA, con una extensión táctil denominada `openvitac` y una capa de mezcla de expertos "per-sense" descrita en `docs/moe.md` del repositorio `YuriPark0123/tactile_base`. Esta configuración asigna expertos especializados a cada modalidad sensorial (visión, tacto y otras señales), de modo que la política puede combinar información táctil y visual de forma modular durante la inserción del USB.

El entrenamiento parte del checkpoint `yrpark/openvtla-insert_USB-dagger-r1` (paso 4999), que ya había sido entrenado con DAgger, y aplica 3000 pasos adicionales con un schedule coseno de learning rate de 2,5e-5 a 2,5e-6. Esto difiere del protocolo estándar de `docs/moe.md`, que parte de la base solo con demostraciones y entrena 5000 pasos, por lo que los resultados no son directamente comparables con esas ejecuciones. El repositorio conserva el estado del optimizador en `2999/train_state/` para poder reanudar hasta 5000 pasos, aunque la model card advierte que el LR vuelve a subir a aproximadamente 1,1e-5 al cambiar el `decay-steps`, de modo que el resultado no equivale a una ejecución continua de 5000 pasos.

## Capacidades

- Control robótico de manipulación fina: genera acciones para la tarea de inserción de un conector USB a partir de observaciones visuales y táctiles.
- Fusión multimodal visión-tacto mediante expertos por sentido (MoE), lo que permite ponderar de forma separada cada fuente de información.
- Aprendizaje por imitación iterativo con DAgger, incorporando correcciones humanas sobre las trayectorias del modelo.
- Análisis de contribución por sentido: el repositorio incluye `contribution/` con scripts (`sense_contribution.py`) para medir el peso de cada modalidad sobre fotogramas de entrenamiento.
- Reanudación de entrenamiento: el estado del optimizador permite continuar el ajuste fino desde el paso 3000.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes conversacionales ni multilingüismo; el modelo es específico de robótica.

## Casos de uso

- Investigación en manipulación fina con tacto: usar el checkpoint como referencia para estudiar cómo la señal táctil mejora la inserción de conectores en comparación con políticas solo visuales.
- Reproducción de experimentos DAgger: reanudar desde `2999/train_state/` hasta 5000 pasos para comparar el efecto de un entrenamiento continuo frente a uno interrumpido y reanudado.
- Análisis de ablación por modalidad: emplear `contribution/` y `sense_contribution.py` para cuantificar cuánto aporta cada experto sensorial en distintas fases de la tarea.
- Punto de partida para ajuste fino en tareas de ensamblaje similares (inserción de conectores, cables o piezas de precisión) reutilizando los pesos y las estadísticas de normalización.
- Evaluación en simulador de políticas VLA: integrar el checkpoint en el pipeline de `openpi` para medir tasas de éxito antes de transferir a un robot real.
- Docencia y divulgación: ejemplo reproducible de arquitectura MoE multimodal aplicada a robótica, con scripts de entrenamiento y análisis incluidos.
- Desarrollo de sistemas de control con retroalimentación táctil: usar la política como componente de percepción-acción en bancos de prueba de pinzas y efectores con sensores de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 9,7 GB e incluye pesos, estadísticas de normalización y estado del optimizador, por lo que la inferencia requiere solo `params/` y `assets/` (menos que el total).
- GPU recomendadas: no disponible. Por el tamaño del artefacto, se necesita una GPU con memoria suficiente para cargar los pesos completos; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; depende del número de parámetros, que no se publica.
- Opciones de despliegue: el flujo documentado usa `scripts/train.py` del repositorio `tactile_base` para entrenamiento y reanudación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openvtla-insert_USB-dagger_sense-ftbest` (este) | no disponible | no disponible | Inserción USB con visión y tacto | other | Hugging Face, 0 descargas |
| `yrpark/openvtla-insert_USB-dagger-r1` | no disponible | no disponible | Inserción USB con DAgger (checkpoint base del ajuste) | other | Hugging Face |
| Base `openpi`/`pi0.5` con `openvitac` | no disponible | no disponible | Política VLA general con extensión táctil | según proyecto openpi | Repositorios públicos |

No se dispone de datos de rendimiento comparables entre estas variantes; la model card solo señala que este checkpoint no es directamente comparable con ejecuciones de 5000 pasos desde la base.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (inserción de USB) y no es reutilizable tal cual en otras tareas sin ajuste fino.
- Sin evaluación publicada: la evaluación en simulador está pendiente y no hay métricas de éxito ni comparaciones cuantitativas.
- Entrenamiento no estándar: parte de un modelo ya entrenado con DAgger y usa 3000 pasos en lugar de 5000, por lo que los resultados no son comparables con el protocolo de `docs/moe.md`.
- Reanudación no equivalente: al reanudar con `decay-steps 5000`, el LR se recupera a ~1,1e-5 y decae de nuevo, de modo que el resultado difiere de una ejecución continua.
- Licencia "other": es necesario revisar los términos del repositorio antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Idiomas y sesgos: no aplica en el sentido habitual de LLM, pero no hay información sobre sesgos de percepción ni sobre robustness ante cambios de iluminación, textura o posición del conector.
- Riesgo de sobreajuste a las condiciones de recogida de datos (cámara, sensor táctil, robot concretos); la transferencia a otro hardware no está validada.
- Artefacto de investigación: sin pipeline declarado en Hugging Face, 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_sense-ftbest
- Checkpoint base del ajuste: https://huggingface.co/yrpark/openvtla-insert_USB-dagger-r1
- Repositorio de código y documentación MoE: https://github.com/YuriPark0123/tactile_base
