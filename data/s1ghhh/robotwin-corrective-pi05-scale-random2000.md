# s1ghhh/robotwin-corrective-pi05-scale-random2000

## Resumen

robotwin-corrective-pi05-scale-random2000 es un modelo de vision-lenguaje-accion (VLA) para control robótico, publicado por el usuario s1ghhh en Hugging Face y empaquetado en formato LeRobot. Se trata de un ajuste fino de π0.5 (pi05) sobre el conjunto de datos RoboTwin 2.0, orientado a resolver diez tareas de manipulación bimanual en entornos simulados. El modelo no es un LLM de propósito general: su salida son acciones motoras condicionadas por observaciones visuales e instrucciones en lenguaje natural.

El interés del checkpoint es metodológico: documenta una curva de escalado de datos en la que se parte del modelo base y se entrena con 3000 demostraciones (500 de escena limpia oficiales, 500 limpias adicionales y 2000 de escena aleatorizada), con 9000 pasos de entrenamiento (3 por demostración). Sobre una lista fija de evaluación de 1000 episodios alcanza un 77,0 % de éxito en escenas limpias, un 73,6 % en escenas aleatorizadas y un 75,3 % agregado, lo que permite estudiar la degradación por aleatorización del entorno.

El repositorio ocupa 9,4 GB y contiene 4143 millones de parámetros en safetensors. La model card no especifica licencia, idiomas ni detalles de arquitectura más allá de la referencia a π0.5 y al formato LeRobot, por lo que buena parte de las especificaciones técnicas debe marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en π0.5, empaquetada en LeRobot; detalles internos no disponibles |
| Parametros totales | 4.143.404.816 (4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados como entrenados, sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot, 9,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la familia π0.5, una arquitectura VLA que combina un codificador visual y de lenguaje con un cabezal de acciones, integrada en el ecosistema LeRobot. La model card no detalla la composición interna (número de capas, atención, mecanismo de difusión o flujo de acciones), por lo que estos extremos quedan como no disponibles. El tokenizador declarado en la configuración del preprocesador es google/paligemma-3b-pt-224, lo que vincula el componente lingüístico-visual a la familia PaliGemma.

El entrenamiento parte del modelo base π0.5 y utiliza 3000 demostraciones de RoboTwin 2.0: 500 demostraciones limpias oficiales (clean_50, 50 por tarea), 500 demostraciones limpias adicionales y 2000 demostraciones de escena aleatorizada (200 por tarea). Se ejecutan 9000 pasos, equivalentes a 3 pasos por demostración. No se documenta el uso de RLHF, DPO ni ninguna fase de alineación posterior; los pesos publicados son los resultantes directamente del entrenamiento supervisado. En los ficheros JSON se sustituyeron las rutas locales de entrenamiento: pretrained_path queda a null en config.json y tokenizer_name apunta al id de hub google/paligemma-3b-pt-224. El fichero train_config.json no se incluye en el repositorio.

## Capacidades

- Control robótico bimanual en simulación: genera secuencias de acciones para diez tareas de RoboTwin 2.0 a partir de observaciones visuales e instrucciones.
- Condicionamiento por lenguaje natural: interpreta la instrucción de tarea junto con la imagen para producir la acción.
- Generalización a escenas aleatorizadas: mantiene un 73,6 % de éxito cuando el entorno no es limpio, frente al 77,0 % en escenas limpias.
- Ejecución de políticas multi-paso: el modelo produce trayectorias de acción, no una única predicción puntual.
- Integración con LeRobot: los pesos y la configuración son cargables mediante la librería lerobot.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de curvas de escalado de datos en robótica: sirve como punto de la curva (3000 demos, 2000 aleatorizadas) para comparar con otros checkpoints de la misma serie y medir el efecto de añadir datos aleatorizados sobre el éxito en escena limpia y aleatorizada.
- Investigación en generalización de políticas VLA: el par de métricas clean/randomized (77,0 % frente a 73,6 %) permite analizar la brecha de robustez ante cambios de escena con una lista fija de 1000 episodios y semillas deterministas.
- Reproducción de experimentos en RoboTwin 2.0: al fijarse las 50 semillas por tarea y escena, el checkpoint es adecuado como referencia reproducible en comparaciones internas del laboratorio.
- Desarrollo de pipelines de entrenamiento con LeRobot: el repositorio en formato LeRobot, con configuración de preprocesador y tokenizador corregidos para el hub, facilita reutilizar el modelo como inicialización en nuevos ajustes finos.
- Benchmarking de manipulación bimanual: puede emplearse como baseline de 4,14 mil millones de parámetros en tareas de dos brazos dentro de simulador, antes de transferir a hardware real.
- Estudio de robustez ante aleatorización visual: comparar el rendimiento del modelo en escenas limpias y aleatorizadas ayuda a decidir cuánta aleatorización introducir en el dataset de entrenamiento de un robot de producción.

## Benchmarks y rendimiento

Evaluación sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escena | Tasa de éxito |
|---|---|
| Clean | 77,0 % |
| Randomized | 73,6 % |
| Global | 75,3 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,14 mil millones de parámetros en safetensors (fp32/bf16 según el checkpoint original), la carga completa requiere del orden de 8 a 17 GB según precisión; no se dispone de cifras oficiales.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 16-24 GB (RTX 4090, A5000, L4) sería suficiente para inferencia en bf16; A100/H100 para entrenamiento o evaluación a gran escala.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y posiblemente en RTX 4080 (16 GB) en bf16; no confirmado por el autor.
- Opciones de despliegue: LeRobot como vía principal; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint (son herramientas orientadas a LLM, no a políticas VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-scale-random2000 | 4,14 mil millones | no disponible | 75,3 % global en RoboTwin 2.0 (1000 episodios) | no disponible | Hugging Face (s1ghhh) |
| π0.5 base | no disponible en la información | no disponible | no disponible | no disponible | Referenciado como modelo base |
| Otros checkpoints de la serie robotwin-corrective-pi05 | no disponible | no disponible | no disponible | no disponible | No verificados en la información |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros VLA como OpenVLA, RT-2 o π0) dentro de la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigación en simulador: entrenado y evaluado en RoboTwin 2.0; no hay evidencia de transferencia a robot físico.
- Evaluación con una única semilla de entrenamiento: los resultados (77,0 / 73,6 / 75,3 %) pueden no ser representativos de la varianza entre semillas.
- Idiomas no declarados: el soporte lingüístico de las instrucciones no está documentado.
- Riesgo de sobreajuste a las diez tareas de RoboTwin 2.0: no se ha validado en tareas fuera de ese conjunto.
- Configuración modificada respecto al entrenamiento original (pretrained_path a null, tokenizer_name apuntando al hub, train_config.json ausente), lo que puede complicar la reproducción exacta del pipeline.
- Sin datos de benchmarks estándar de lenguaje ni de robustez fuera de distribución más allá de la comparación clean/randomized.
- Riesgo de alucinación en el sentido de acciones no válidas o inconsistentes con la instrucción: no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-scale-random2000
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (librería): no disponible en la información proporcionada
- RoboTwin 2.0 (dataset/entorno): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
