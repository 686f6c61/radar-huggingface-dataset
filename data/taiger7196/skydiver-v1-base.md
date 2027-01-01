# taiger7196/Skydiver-V1-Base

## Resumen
Skydiver-V1-Base es un modelo de 1,7B parámetros desarrollado por el usuario taiger7196 sobre la base de LiquidAI/LFM3-1.7B, especializado en control de software mediante decisiones de acciones de ratón (mover, hacer clic y similares). No es un modelo de chat general: lee el estado actual de la interfaz y decide la siguiente acción que el software externo ejecutará.

El modelo se distribuye con licencia MIT y pesos en formato safetensors con código personalizado, lo que facilita su integración en pipelines de automatización de interfaz gráfica. Su relevancia radica en el uso como módulo de decisión dentro de agentes de automatización GUI, con un tamaño compacto que permite ejecución en hardware modesto.

No se han publicado resultados de benchmarks ni datos sobre el conjunto de entrenamiento en la información disponible. El autor advierte explícitamente que se trata de un modelo pequeño que puede elegir el objetivo o la acción incorrecta.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM3-1.7B, implementado con código personalizado) |
| Parametros totales | 1.728.801.536 (aprox. 1,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a LiquidAI/LFM3-1.7B, sobre la que se ha realizado un ajuste fino para la tarea de visual-question-answering aplicada a la decisión de acciones GUI. El modelo se distribuye con código personalizado (custom_code), lo que implica que la carga requiere confiar en la implementación publicada en el repositorio.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia del modelo base.

## Capacidades
- Decisión de la siguiente acción de ratón a partir del estado visual de una interfaz (mover, hacer clic y acciones GUI similares).
- Interoperabilidad con un controlador de software externo que ejecuta la acción decidida.
- Tarea de visual-question-answering según el pipeline declarado.
- Soporte de inglés como idioma declarado.
- No es un modelo de chat general ni está orientado a conversación abierta.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento matemático ni visión más allá de la lectura del estado visual para decidir acciones.

## Casos de uso
- Automatización de tareas repetitivas de escritorio: el modelo observa el estado de la pantalla y propone la siguiente acción de ratón, que un controlador externo ejecuta, reduciendo la necesidad de scripts rígidos por coordenadas.
- Prototipado de agentes GUI en entornos de laboratorio: sirve como módulo de política de bajo coste para validar arquitecturas de agente sobre entornos aislados antes de escalar a modelos mayores.
- Testing de interfaces de usuario: puede sugerir clics y movimientos para recorrer flujos de una aplicación en un sandbox y detección temprana de problemas de usabilidad.
- Automatización de formularios y flujos administrativos en entornos controlados: con supervisión humana y validación de cada acción antes de su ejecución.
- Investigación en imitación de comportamiento de usuario: permite estudiar cómo un modelo de 1,7B traduce estados visuales en acciones discretas.
- Ejecución local en máquinas de recursos limitados: su tamaño compacto permite desplegar el módulo de decisión en estaciones de trabajo sin GPU de gama alta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo no ha sido evaluado y que no se realizan afirmaciones de rendimiento.

## Requisitos de hardware
- VRAM estimada: no disponible; para un modelo de 1,7B en precisión de 16 bits se requieren aproximadamente 3,5 GB de VRAM solo por pesos, con margen adicional para el contexto y el procesamiento visual.
- GPU recomendadas: no disponible (no se especifican).
- Tarjetas de consumo: por el tamaño de 1,7B, es compatible con GPU de consumo con al menos 6-8 GB de VRAM, aunque este dato es una estimación derivada del tamaño y no una especificación publicada.
- Opciones de despliegue: no se documentan servidores o runtimes compatibles (vLLM, llama.cpp, Ollama, TGI); la carga requiere código personalizado del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye benchmarks ni datos de rendimiento frente a alternativas de la misma categoría (modelos de control GUI o visual-question-answering de tamaño similar).

## Limitaciones y advertencias
- El propio autor advierte de que el modelo puede decidir el objetivo o la acción incorrectos; se recomienda validar cada acción antes de su ejecución.
- Debe ejecutarse el control de ratón en un sandbox y con supervisión humana para acciones sensibles.
- No es un modelo de chat general; su uso fuera de la tarea de decisión de acciones GUI no está soportado.
- Solo se declara soporte de inglés; no hay datos sobre multilingüismo.
- No hay información sobre longitud de contexto ni limitaciones derivadas del modelo base.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el despliegue depende de código personalizado (custom_code), lo que añade un riesgo de confianza en la implementación del repositorio.
- Riesgo de alucinación de acciones: al tratarse de un modelo de 1,7B sin evaluación publicada, no hay garantías de fiabilidad en producción.
- No existen benchmarks ni datos de entrenamiento publicados, por lo que el comportamiento real en despliegue debe asumirse como no verificado.

## Enlaces
- Hugging Face: https://huggingface.co/taiger7196/Skydiver-V1-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
