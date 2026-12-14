# pawanpaudel93/xr0-libero-fp16-ov

## Resumen

xr0-libero-fp16-ov es un paquete de política (policy package) en formato OpenVINO del modelo vision-language-action Xiaomi-Robotics-0-LIBERO, desarrollado originalmente por Xiaomi Robotics y convertido por el usuario pawanpaudel93. El modelo resuelve el problema de control robótico de manipulación en el benchmark LIBERO: recibe una imagen de cámara base, una imagen de muñeca, el estado del robot y una instrucción en lenguaje natural, y genera una secuencia de acciones motoras de 7 dimensiones. Su relevancia radica en que permite ejecutar un VLA sobre hardware Intel (CPU e iGPU) sin necesidad de GPU dedicada, mediante el motor ov-policy de Cascadia.

La conversión no es un simple export: corrige un error del port de PyTorch de Intel, que denoizaba las 32 dimensiones de acción en inferencia en lugar de aplicar la máscara de inferencia nativa de Xiaomi (que conserva 7 de 32 dimensiones). El paquete incorpora además el chunk nativo de 10 acciones del modelo original y sustituye el ruido en grafo por una entrada `noise`. El resultado es un grafo en float32 con pesos fp16 de 18,5 GB.

La arquitectura subyacente es la del checkpoint Xiaomi-Robotics-0-LIBERO, un modelo de difusión de acciones condicionado por visión y lenguaje; los detalles de parámetros y contexto del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con difusión de acciones; detalles del backbone no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada: instrucción de tarea, sin límite documentado) |
| Tipos de cuantizacion | fp16 (pesos) con grafo float32; no se documentan otras variantes |
| Idiomas soportados | no disponible (instrucciones de tarea en inglés en los ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (grafo float32, pesos fp16); tamaño del repo 18,5 GB |
| Entradas | `state` [8], `images.base` [3, 256, 256], `images.wrist_left` [3, 256, 256], `task` [] |
| Salidas | `action` [10, 7] (10 acciones por llamada, 7 dimensiones reales de LIBERO, desnormalizadas) |
| Modelo base | XiaomiRobotics/Xiaomi-Robotics-0-LIBERO (revision fc04bbdcc53e498695cfad95d1199091396ef55b) |
| Motor de servicio | Cascadia `ov-policy` (kind `xr0`), build no incluido en release |

## Arquitectura y entrenamiento

El modelo base es un VLA de Xiaomi Robotics que combina percepción visual (dos cámaras: base y muñeca izquierda, a 256×256), estado proprioceptivo de 8 dimensiones e instrucción textual, y genera acciones mediante un proceso de difusión sobre un espacio de 32 dimensiones. La máscara de inferencia nativa de Xiaomi selecciona las 7 dimensiones con desviación típica superior a 1e-5 en `action_config.libero_all`, y el evaluador oficial ejecuta las 10 acciones de cada llamada.

La conversión a OpenVINO parte del exportador de Intel (physical-ai-studio, commit 8f1324161ece) y aplica tres cambios: inserción de la máscara de acción de inferencia de Xiaomi antes del proyector de acciones, chunk de 10 acciones en los grafos `noise` y `action`, y sustitución del ruido en grafo por una entrada `noise` explícita. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción de 7 dimensiones (posición y orientación del efector) a partir de instrucciones en lenguaje natural.
- Percepción visual multimodal: procesa simultáneamente imagen de cámara base e imagen de muñeca a 256×256 píxeles RGB.
- Condicionamiento por lenguaje: acepta una instrucción de tarea por llamada, formateada como `task.capitalize() + "."` según el evaluador de Xiaomi.
- Generación de chunks de acción: produce 10 acciones por inferencia, lo que reduce la frecuencia de llamadas al modelo.
- Integración con estado proprioceptivo: consume un vector de estado de 8 dimensiones.
- Ejecución en hardware Intel: soporta CPU e iGPU mediante OpenVINO, sin requerir GPU dedicada.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni audio.

## Casos de uso

- Manipulación robótica en laboratorio con LIBERO: ejecutar tareas de `libero_spatial` (por ejemplo, colocar un cuenco sobre un plato) sobre un robot real o simulado, usando el paquete como política de control con el motor Cascadia.
- Prototipado en hardware de consumo Intel: desplegar un VLA en un portátil con Intel Core Ultra 7 258V y Arc 140V iGPU para experimentar con políticas robóticas sin comprar GPU NVIDIA; el paquete reporta unos 216 ms por llamada en GPU f16.
- Evaluación comparativa de exports: usar el paquete como referencia corregida frente al export previo de Intel, verificando la alineación con el modelo PyTorch de Xiaomi (diferencia de 5,5e-4 normalizado en CPU f32).
- Investigación en conversión de modelos VLA: servir como ejemplo de cómo aplicar máscaras de acción y chunks nativos al portar un modelo de difusión de acciones a OpenVINO IR.
- Despliegue en entornos con CPU dedicada: escenarios donde no hay GPU disponible y la latencia de 5,5–7 s por llamada en CPU f32 es aceptable, por ejemplo en evaluación offline por lotes.
- Replicación de experimentos LIBERO: reproducir los resultados del evaluador de Xiaomi (27/30 en `libero_spatial`, 10 tareas × 3 episodios, seed 7) con el formato de tarea verbatim.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| LIBERO `libero_spatial` (10 tareas × 3 episodios, seed 7, Arc 140V GPU f16) | 27/30 con tarea verbatim; 26/30 con formato `task.capitalize() + "."` |
| Diferencia vs. PyTorch f32 de Xiaomi (CPU f32, OpenVINO) | 5,5e-4 normalizado (2,1e-4 en unidades de acción servidas) |
| Diferencia vs. PyTorch f32 de Xiaomi (mismo export con pesos f32) | 7,0e-7 |
| Diferencia vs. referencia PyTorch f32 (GPU f16, Arc 140V) | 1,2e-3 en unidades servidas |
| Latencia por llamada (Arc 140V iGPU, f16) | ~216 ms |
| Latencia por llamada (CPU f32) | ~5,5–7 s |
| Error del export previo de Intel | Hasta 0,55 normalizado en las 7 dimensiones reales de LIBERO |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 18,5 GB; el grafo es float32 con pesos fp16, por lo que la huella en memoria es del orden de decenas de GB si se carga completo en RAM o memoria unificada.
- GPU recomendadas: iGPU Intel Arc 140V (probada, ~216 ms por llamada); no se documentan pruebas en A100, H100 ni RTX 4090.
- CPU: Intel Core Ultra 7 258V probado con OpenVINO 2026.4.1 (~5,5–7 s por llamada en f32); otras CPU Intel no documentadas.
- Cabe en hardware de consumo Intel con memoria unificada; no se especifica requisito mínimo de RAM.
- Despliegue: motor Cascadia `ov-policy` (`cascadia run ./xr0-libero-fp16-ov --engine ov-policy --device GPU`), que requiere un build de Cascadia con este tipo de política, aún no incluido en release (labscommunity/cascadia, en revisión). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de robótica y no de texto generativo.
- Throughput: no disponible más allá de la latencia por llamada indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xr0-libero-fp16-ov (este) | no disponible | no disponible | 27/30 en `libero_spatial` (GPU f16) | Apache-2.0 | Hugging Face, requiere Cascadia con `ov-policy` |
| Xiaomi-Robotics-0-LIBERO (base) | no disponible | no disponible | Referencia del evaluador de Xiaomi; no se publican cifras en la información disponible | Apache-2.0 | Hugging Face |
| Export previo de Intel (physical-ai-studio) | no disponible | no disponible | Hasta 0,55 de error normalizado en acciones | no disponible | no disponible |

No se dispone de datos de otros VLA comparables (por ejemplo, OpenVLA o π0) en la información proporcionada.

## Limitaciones y advertencias

- El paquete requiere un build de Cascadia con el motor `ov-policy` que aún no está en release; no es desplegable con herramientas estándar de inferencia.
- La latencia en CPU f32 (5,5–7 s por llamada) es incompatible con control robótico en tiempo real; solo la iGPU alcanza ~216 ms.
- El formato de la instrucción de tarea afecta al rendimiento: el formato verbatim dio 27/30 frente a 26/30 con el formato de Xiaomi, una diferencia de una tarea sobre 30.
- El modelo está especializado en tareas LIBERO de manipulación; no se documentan capacidades de texto general, código ni matemáticas.
- No se dispone de información sobre sesgos, riesgo de alucinación en instrucciones ambiguas ni comportamiento fuera de distribución.
- Los idiomas soportados no están documentados; los ejemplos de tarea están en inglés.
- Es una copia modificada del modelo base: los resultados pueden diferir de los del checkpoint original de Xiaomi en otros entornos.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue depende de Cascadia, cuyo estado de release conviene verificar antes de producción.
- Solo se han validado 7 de las 32 dimensiones de acción; las 25 restantes se descartan por máscara y no deben interpretarse como salidas útiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pawanpaudel93/xr0-libero-fp16-ov
- Modelo base: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-0-LIBERO
- Repositorio Cascadia: https://github.com/labscommunity/cascadia
- Exportador de Intel (physical-ai-studio): no disponible como URL directa en la información proporcionada
