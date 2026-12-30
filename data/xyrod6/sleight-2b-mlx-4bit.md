# xyrod6/Sleight-2B-MLX-4bit

## Resumen

Sleight-2B-MLX-4bit es una cuantización en 4 bits del modelo Sleight-2B de xyrod6, orientada a su ejecución en Macs con Apple silicon mediante la librería MLX. El modelo resuelve un problema muy concreto: interpretar el estado de la pantalla (imagen y jerarquía de accesibilidad) y decidir la siguiente acción de un agente de ordenador, como hacer clic en un control, escribir en un campo o pulsar un atajo de teclado.

Se trata de un modelo de 2.000 millones de parámetros (según el nombre del repositorio base), con arquitectura de la familia qwen3_5 según las etiquetas del repositorio, y con soporte de entrada imagen-texto (pipeline image-text-to-text). Su relevancia está en que ofrece un caso de uso de computer use en local, sobre macOS y Windows, con un peso de repositorio de 1,7 GB, lo que permite desplegarlo en hardware de consumo en lugar de depender de APIs en la nube.

La ficha se basa en la información pública del repositorio de Hugging Face, que es escasa: no se detallan datos de entrenamiento, benchmarks formales ni especificaciones completas de contexto. El autor recomienda la versión de 6 bits para uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (según etiquetas del repositorio); multimodal imagen-texto |
| Parámetros totales | 2B (según nombre del modelo y modelo base; el alcance del recuento de parámetros no está verificado) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1,7 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits del Sleight-2B original, generada con la librería MLX para Apple silicon. La etiqueta de arquitectura del repositorio apunta a la familia qwen3_5, con capacidad de procesamiento conjunto de imagen y texto (pipeline image-text-to-text) y etiquetas específicas de computer use y gui-agent. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable del modelo es su enfoque específico para agentes de GUI: combina la observación de la pantalla con la jerarquía de accesibilidad del sistema (controles con rol y nombre, como AXButton o AXRow) para seleccionar la siguiente acción. El paquete incluye un script auxiliar, `hand.py`, con una clase `Hand` que expone el método `next()` para obtener un paso de acción a partir de una instrucción en lenguaje natural y una lista de controles.

## Capacidades

- Generación de acciones para agentes de ordenador: selección de controles, clics, escritura y atajos de teclado.
- Comprensión de imagen y texto (entrada multimodal de captura de pantalla e instrucción).
- Uso de la jerarquía de accesibilidad del sistema operativo (roles y nombres de controles) como contexto estructurado.
- Soporte para macOS y Windows, según las etiquetas del autor.
- Capacidad conversacional (etiqueta conversational) y modo de instrucción en inglés.
- Cuantización optimizada para Apple silicon mediante MLX.
- No se indican capacidades de tool calling genérico, razonamiento multi-paso autónomo fuera del bucle de agente de GUI, visión general fuera de pantallas ni audio.

## Casos de uso

- Automatización de aplicaciones de escritorio en macOS: el modelo recibe una captura y la lista de controles de accesibilidad y devuelve la siguiente acción, permitiendo automatizar tareas como abrir notas, gestionar listas o rellenar formularios con un bucle de agente ligero.
- Asistentes de accesibilidad: personas con movilidad reducida pueden dictar instrucciones en lenguaje natural y el modelo traduce la intención al control correcto de la interfaz activa.
- Pruebas de interfaz automatizadas: en pipelines de QA de aplicaciones de escritorio, el modelo interpreta el estado de la ventana y ejecuta pasos guiados por intención en lugar de por coordenadas fijas.
- Soporte remoto asistido: integrado en una herramienta de escritorio, sugiere al usuario qué botón o campo debe usar a continuación según el objetivo declarado.
- Automatización de tareas administrativas repetitivas en Windows y macOS: apertura y edición de documentos, gestión de listas y navegación por menús con instrucciones sencillas.
- Prototipado de agentes de computer use en local: con 1,7 GB y 31 ms por paso en un Apple M5 Max según el autor, sirve para iterar sobre bucles de agente sin coste de API ni dependencia de la nube.
- Educación y demostraciones: permite enseñar cómo funcionan los agentes de GUI con un modelo pequeño ejecutándose íntegramente en un portátil Apple silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente una métrica propia: 650 de 700 pasos correctos en su test interno, con unos 31 ms por paso en un Apple M5 Max. No se proporcionan resultados comparativos con otros modelos.

| Métrica reportada por el autor | Valor |
|---|---|
| Pasos correctos en test propio | 650 de 700 |
| Latencia por paso (Apple M5 Max) | ~31 ms |
| Tamaño en disco (4-bit MLX) | 1,7 GB |

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 1,7 GB de pesos en 4 bits, más overhead de ejecución y del procesador de visión; no se especifica la cifra exacta de memoria total necesaria.
- GPU recomendadas: Apple silicon (el autor menciona Apple M5 Max). No se indican GPU NVIDIA soportadas, ya que la librería MLX está orientada a Apple silicon.
- Compatibilidad con GPU de consumo: sí, en Macs con Apple silicon; no se indica soporte para GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-vlm` (dependencia indicada por el autor), con los pesos descargados mediante `hf download`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 31 ms por paso en Apple M5 Max según el autor; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables (mismo tamaño o misma tarea de computer use) en la información proporcionada. La única comparación documentada es interna al propio proyecto: el autor recomienda la versión de 6 bits del mismo modelo, Sleight-2B-MLX-6bit, frente a esta de 4 bits.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Sleight-2B-MLX-4bit | 2B | No disponible | Apache 2.0 | MLX safetensors 4-bit | 650/700 pasos (test propio); ~31 ms/paso en M5 Max |
| Sleight-2B-MLX-6bit | 2B | No disponible | Apache 2.0 | MLX safetensors 6-bit | No disponible; el autor lo recomienda sobre la versión 4-bit |
| Sleight-2B (base) | 2B | No disponible | Apache 2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo está afinado y documentado para inglés; no se garantiza su comportamiento en castellano ni en otros idiomas.
- El alcance del recuento de parámetros del repositorio no está verificado, por lo que el tamaño de 2B procede del nombre del modelo y del modelo base.
- No se publican datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinación en la selección de controles: el propio autor reporta 50 errores en 700 pasos en su test, por lo que en producción se recomienda validación y mecanismos de recuperación.
- La cuantización a 4 bits puede degradar la precisión frente al modelo base o a la versión de 6 bits; el autor recomienda la de 6 bits.
- Dependencia de la jerarquía de accesibilidad del sistema: aplicaciones que no expongan controles AX correctamente pueden degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente.
- El formato MLX limita el despliegue a hardware Apple silicon; no se indica compatibilidad con CUDA ni con GPUs de servidor.
- No hay datos sobre longitud de contexto máxima, por lo que no se puede asumir el soporte de conversaciones largas o pantallas con muchos controles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xyrod6/Sleight-2B-MLX-4bit
- Modelo base: https://huggingface.co/xyrod6/Sleight-2B
- Versión de 6 bits recomendada: https://huggingface.co/xyrod6/Sleight-2B-MLX-6bit
