# rc-hack-team/rc-w-a1

## Resumen

rc-w-a1 es un modelo de política robótica (vision-language-action, VLA) publicado por el equipo rc-hack-team en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base lerobot/pi05_base, la política pi0.5 de Physical Intelligence integrada en el ecosistema LeRobot, y conserva el tokenizador PaliGemma en el subdirectorio `tokenizer/`. El modelo resuelve el problema de mapear observaciones visuales y consignas en lenguaje natural a acciones motoras continuas para control de robots manipuladores.

Con 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) y un repositorio de 9,4 GB en formato safetensors, se posiciona en la gama media de los modelos VLA, lo que permite desplegarlo en GPUs de centro de datos e incluso en estaciones de trabajo con suficiente VRAM. Su relevancia actual radica en que reutiliza una arquitectura consolidada (pi0.5) y la publica con la licencia Gemma, lo que facilita su evaluación por parte de desarrolladores que trabajan en robótica de manipulación con LeRobot.

El modelo tiene 23 descargas y ningún "like" en el momento de la consulta, lo que sugiere que es un artefacto reciente o de uso interno del equipo, más orientado a la experimentación que a la producción a gran escala. No se dispone de información sobre los datos de ajuste fino ni sobre los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5, con tokenizador PaliGemma |
| Parametros totales | 4.143.404.816 (aproximadamente 4,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de Physical Intelligence, un modelo visión-lenguaje-acción que combina un codificador visual, un modelo de lenguaje preentrenado y un cabezal de acciones que genera comandos motores continuos. El tokenizador PaliGemma incluido en el repositorio confirma el uso de la pila PaliGemma como base lingüística-visual. El ajuste fino se realizó sobre lerobot/pi05_base, el checkpoint base publicado por Hugging Face dentro del proyecto LeRobot.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni sobre si se aplicaron técnicas de RLHF, DPO o aprendizaje por imitación supervisado. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de pi0.5. La model card es extremadamente escueta y solo menciona la procedencia del modelo base y las condiciones de licencia.

## Capacidades

- Control de robots manipuladores: genera acciones motoras a partir de observaciones visuales y consignas en lenguaje natural.
- Percepción visual integrada: procesa imágenes de cámaras del robot mediante el codificador visual de PaliGemma.
- Comprensión de instrucciones en lenguaje natural: interpreta consignas textuales para guiar la política de acciones.
- Ajuste fino específico: al derivar de pi05_base, hereda las capacidades de la política pi0.5 original, aunque el alcance concreto del ajuste no está documentado.
- Integración con LeRobot: compatible con la librería lerobot para entrenamiento, evaluación y despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento explícito ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Manipulación robótica en laboratorio: el modelo puede ejecutar tareas de pick-and-place guiadas por instrucciones textuales, usando las imágenes de las cámaras del robot como entrada y generando trayectorias de acciones continuas. Es adecuado por su naturaleza VLA y su integración con LeRobot.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentos de fine-tuning sobre nuevos datasets de demostraciones, ya que parte de un checkpoint base consolidado (pi05_base).
- Evaluación de políticas VLA en entornos simulados: permite comparar el rendimiento de pi0.5 ajustado frente al modelo base en tareas estandarizadas de manipulación.
- Prototipado de asistentes robóticos de escritorio: con 4,14 mil millones de parámetros, puede desplegarse en una estación de trabajo con GPU consumer de gama alta para pruebas de concepto.
- Automatización de tareas repetitivas en líneas de montaje: el modelo puede adaptarse mediante fine-tuning a secuencias concretas de manipulación, aunque requiere validación exhaustiva antes de producción.
- Docencia y formación en robótica: útil para ilustrar el pipeline completo de un modelo VLA con LeRobot, desde la carga de pesos hasta la ejecución en un robot real o simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,14 mil millones de parámetros en precisión FP16, se requieren aproximadamente 8,3 GB solo para los pesos; en FP32, unos 16,6 GB. A esto hay que sumar la memoria del codificador visual y de las activaciones, por lo que se recomienda al menos 16 GB de VRAM en FP16.
- GPU recomendadas: A100 (40 GB o 80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en FP16.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con FP16. En GPUs de 16 GB podría requerir cuantización, aunque no se documentan formatos de cuantización soportados.
- Opciones de despliegue: la librería lerobot es el entorno natural; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que es un modelo de política robótica y no un LLM de texto convencional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rc-w-a1 | 4,14 mil millones | no disponible | Gemma | Hugging Face (rc-hack-team) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| OpenVLA | 7 mil millones | no disponible | no disponible | Hugging Face |
| RT-2 (no público) | no disponible | no disponible | propietaria | no disponible |

La comparación con OpenVLA es la más directa por tratarse de un modelo VLA de código abierto con tamaño comparable (7 mil millones frente a 4,14 mil millones). Sin embargo, no se dispone de datos de rendimiento de rc-w-a1 que permitan una comparación cuantitativa. RT-2 se incluye como referencia conceptual, pero no es públicamente accesible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al derivar de un modelo de lenguaje preentrenado, puede heredar sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinación: en el contexto de políticas robóticas, esto se traduce en acciones incorrectas o inseguras; se requiere validación en entornos controlados antes de cualquier despliegue real.
- Limitaciones de contexto e idioma: no se dispone de información sobre la longitud de contexto ni sobre los idiomas soportados.
- Restricciones de licencia: la licencia Gemma impone las Gemma Terms of Use, incluidas las restricciones de la Sección 3.2 y la Gemma Prohibited Use Policy, que aplican a todos los usuarios de los archivos. Es imprescindible revisar GEMMA_TERMS_OF_USE.md y NOTICE antes de cualquier uso comercial.
- El modelo es un fine-tuning de un checkpoint base con escasa documentación; no se especifican los datos de ajuste ni las tareas para las que fue optimizado, lo que limita su reproducibilidad.
- No se documentan formatos de cuantización ni soporte para herramientas de despliegue estándar en LLMs, lo que puede complicar la integración en pipelines existentes.
- El número de descargas (23) y la ausencia de "likes" sugieren que el modelo no ha sido validado por la comunidad; úsese con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rc-hack-team/rc-w-a1
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Librería LeRobot: https://github.com/huggingface/lerobot
