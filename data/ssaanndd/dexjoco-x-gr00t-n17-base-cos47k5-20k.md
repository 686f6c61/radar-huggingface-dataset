# ssaanndd/dexjoco-x-gr00t-n17-base-cos47k5-20k

## Resumen

`dexjoco-x-gr00t-n17-base-cos47k5-20k` es un ajuste fino completo (full fine-tune) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo-X, empleando la mano Inspire y un espacio de acción de 12 dimensiones para tres tareas concretas. La nomenclatura del repositorio indica que se trata de la variante "base" (sin el módulo SaND) entrenada con un schedule coseno de 47,5k pasos y detenida en el paso 20k.

El interés de esta ficha radica en que documenta un punto de control intermedio de una receta reproducible, pensado para compararse con los checkpoints finales de la misma colección (`base-47k5` y `sand-47k5`). Se distribuye en formato safetensors con un tamaño de repositorio de 6,9 GB e incluye las configuraciones de entrenamiento (`experiment_cfg/`) y las estadísticas de normalización (`processor/`).

Al ser un modelo de política robótica y no un modelo de lenguaje, sus entradas y salidas son observaciones sensoriales y acciones motoras, no texto. La información pública disponible es limitada y no incluye métricas de éxito ni detalles del dataset más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (modelo fundacional de robótica con backbone y action head); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, pero no se verifica en la información proporcionada) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No aplica (modelo de robótica; no disponible) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional orientado a control robótico y manipulación, y se ajusta completamente (backbone y action head) sobre el benchmark DexJoCo-X con la mano Inspire y un espacio de acción de 12 dimensiones repartido en tres tareas. El entrenamiento sigue un schedule coseno de 47,5k pasos con un batch global de 128; este checkpoint corresponde al paso 20.000 de su propia ejecución y se detuvo ahí para servir como punto de partida de las variantes `sand-headonly-cos-47k5` y `sand-headonly-nowarp-cos-47k5`.

La model card no detalla la composición del dataset, el número de tokens o episodios, ni si hubo fases de RLHF/DPO (poco habitual en políticas robóticas). Tampoco se especifican innovaciones técnicas internas del backbone. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con las rutas locales sustituidas por relativas. Las variantes SaND requieren código específico del action head que se publicará junto con el paper; esta variante "base" no lo necesita.

## Capacidades

- Generación de acciones motoras para manipulación diestra con la mano Inspire en el entorno DexJoCo-X (espacio de acción de 12-D).
- Ejecución de tres tareas específicas definidas en el benchmark DexJoCo-X.
- Control de política entrenada mediante imitación (fine-tune completo sobre el modelo base GR00T-N1.7-3B).
- Integración con el pipeline de GR00T: carga de `experiment_cfg/` y `processor/` para preprocesado y normalización.
- No dispone de capacidades de generación de texto, visión general, tool calling, agentes o multilingüismo; es un modelo de robótica.
- No incluye modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en manipulación diestra: usar el checkpoint como política de referencia en el benchmark DexJoCo-X para medir tasas de éxito en las tres tareas con la mano Inspire y comparar contra los checkpoints `base-47k5` y `sand-47k5`.
- Estudio de schedules de entrenamiento: al ser un punto intermedio (paso 20k de 47,5k), permite analizar la curva de aprendizaje y el efecto de detener el fine-tune antes de completar el schedule coseno.
- Punto de partida para ablaciones con SaND: la model card indica explícitamente que este checkpoint es el inicio de las variantes `sand-headonly-cos-47k5` y `sand-headonly-nowarp-cos-47k5`, por lo que sirve como línea base controlada en experimentos de comparación.
- Reproducción de recetas: el repositorio incluye `experiment_cfg/` y `processor/` con rutas relativas, lo que facilita reproducir el preprocesado y la normalización en un entorno local con el pipeline de GR00T.
- Evaluación de transferencia del modelo fundacional: permite medir cuánto del rendimiento en DexJoCo-X proviene del preentrenamiento de GR00T-N1.7-3B frente al ajuste específico en el benchmark.
- Desarrollo de políticas para manos diestras en simulación: el espacio de acción de 12-D y la configuración con la mano Inspire pueden reutilizarse como base para adaptar la política a otros entornos de manipulación diestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (6,9 GB en safetensors) da una cota inferior aproximada del espacio en disco de los pesos, pero no se confirma el número de parámetros ni la VRAM exacta.
- GPU recomendadas: no disponible. Al derivar de un modelo de la familia GR00T-N1.7-3B, es razonable esperar que requiera GPU con suficiente memoria para un modelo de aproximadamente 3B parámetros, pero no se especifica en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; no se indica en la model card.
- Opciones de despliegue: carga mediante el pipeline de GR00T (configuraciones en `experiment_cfg/` y `processor/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-base-cos47k5-20k` (este) | No disponible (base 3B según nombre) | No aplica | No disponible | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No aplica | No disponible | NVIDIA Open Model License | Hugging Face (misma colección, checkpoint final) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No aplica | No disponible | NVIDIA Open Model License | Hugging Face (misma colección, variante SaND) |
| `nvidia/GR00T-N1.7-3B` | No disponible (nombre indica 3B) | No aplica | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

La comparación directa con estos modelos es la más relevante porque comparten benchmark, receta y modelo base. No se dispone de métricas numéricas para establecer diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo de robótica especializado: no es un modelo de lenguaje ni un asistente general; no debe usarse para tareas de texto, visión general o razonamiento simbólico.
- Especialización estrecha: entrenado únicamente en tres tareas del benchmark DexJoCo-X con la mano Inspire y un espacio de acción de 12-D; su generalización fuera de ese dominio no está documentada.
- Checkpoint intermedio: se detuvo en el paso 20k de un schedule de 47,5k, por lo que no representa el modelo convergido; para comparaciones de rendimiento final deben usarse los checkpoints `-47k5`.
- Licencia restrictiva: sujeto a la NVIDIA Open Model License, con condiciones específicas para uso comercial y redistribución; es necesario revisar el texto de la licencia antes de desplegar en producción.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni curvas de aprendizaje en la información disponible, lo que impide validar el rendimiento sin evaluar el modelo uno mismo.
- Repositorio de bajo uso: 21 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Idiomas y contexto: no aplican; no se dispone de información sobre sesgos porque el modelo no procesa texto.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo equivalente es la ejecución de acciones erróneas en el entorno físico, que debe mitigarse con límites de seguridad externos.
- Dependencia del pipeline de GR00T: la carga correcta requiere `experiment_cfg/` y `processor/`; las variantes SaND necesitan además código del action head aún no publicado.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-cos47k5-20k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint final de la misma receta: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante SaND: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
