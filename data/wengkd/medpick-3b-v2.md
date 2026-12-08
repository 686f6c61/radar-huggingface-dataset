# wengkd/MedPick-3B-v2

## Resumen

MedPick-3B-v2 es un modelo de robótica basado en LeRobot GR00T, publicado por el usuario wengkd en Hugging Face. Se trata de un ajuste fino (finetune) del modelo wengkd/MedPick-3B-v1, orientado a tareas de manipulación robótica con nombre que sugiere aplicaciones de recogida en entornos médicos. El modelo tiene 3.144.016.000 parámetros totales y un tamaño de repositorio de 12,6 GB en formato safetensors.

El modelo resuelve el problema de traducir observaciones sensoriales (cámaras de escritorio y de muñeca, más estado articular de seis ejes) en acciones de control para un brazo robótico y una pinza. Se entrenó sobre un dataset fusionado de las configuraciones d08, d09 y d13, con 555 episodios de demostración en el split de entrenamiento y 65 en el de validación, hasta el paso 3.474. La predicción opera en horizontes de 16 pasos, con acciones relativas para el brazo y posición absoluta para la pinza.

Es relevante ahora por su encuadre dentro del ecosistema LeRobot y GR00T, que estandariza el entrenamiento y despliegue de políticas robóticas, y porque incluye los procesadores de pre y postprocesado junto con los pesos. No obstante, la información pública es escasa: no se declara licencia, el idioma declarado es únicamente chino y el acceso requiere permisos de lectura sobre dos repositorios privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeRobot GR00T (política robótica, ajuste fino) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino de LeRobot GR00T, la familia de políticas robóticas integrada en la librería LeRobot. La arquitectura subyacente corresponde a una política de imitación que consume observaciones multimodales (cámaras de escritorio y de muñeca) junto con el estado articular de seis ejes, y produce secuencias de acciones de control. El entrenamiento se realizó sobre un dataset fusionado de las configuraciones d08, d09 y d13, alcanzando el paso 3.474, con 555 episodios de demostración para entrenamiento y 65 para validación.

La configuración de control es explícita: cada inferencia predice 16 pasos de acción, el brazo emplea acciones relativas y la pinza utiliza posición absoluta. El repositorio incluye los procesadores de pre y postprocesado necesarios para el despliegue, lo que facilita la integración en pipelines de LeRobot. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni sobre si se aplicaron técnicas de RLHF o DPO, algo poco habitual en políticas robóticas de imitación.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales y de estado articular.
- Predicción de secuencias de 16 pasos de acción por inferencia.
- Control de brazo robótico mediante acciones relativas y de pinza mediante posición absoluta.
- Procesamiento de entradas de cámara de escritorio y de cámara de muñeca.
- Integración con el ecosistema LeRobot y el pipeline GR00T.
- Inclusión de procesadores de pre y postprocesado listos para despliegue.
- Soporte de idioma declarado: chino (zh).
- No se declara soporte de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de recogida de objetos en entornos clínicos o de laboratorio: el modelo traduce observaciones de cámara de escritorio y de muñeca en trayectorias de brazo y apertura/cierre de pinza, adecuado para tareas de pick-and-place repetitivas.
- Investigación en imitación robótica: sirve como punto de partida para experimentos de ajuste fino con nuevos datasets de demostración dentro de LeRobot, gracias a su base GR00T y a los procesadores incluidos.
- Prototipado de estaciones de manipulación con brazo de seis ejes: la predicción de 16 pasos y las acciones relativas del brazo facilitan el control continuo en entornos de laboratorio.
- Evaluación de políticas de manipulación en simulación y transferencia a hardware: el formato safetensors y la integración con LeRobot permiten cargar el modelo en pipelines de evaluación estandarizados.
- Docencia y formación en robótica de imitación: el modelo y sus procesadores asociados permiten reproducir el flujo completo de entrenamiento e inferencia con un caso concreto de manipulación.
- Benchmarking interno de políticas robóticas: al estar ajustado sobre un dataset concreto (d08, d09, d13), puede emplearse como referencia base en comparaciones controladas de nuevas políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.144 millones de parámetros, en precisión completa (fp32) se requieren aproximadamente 12,6 GB solo para pesos, y en fp16/bf16 alrededor de 6,3 GB, a lo que hay que sumar memoria para activaciones y procesadores.
- GPU recomendadas: no disponible; por tamaño, una GPU con 16 GB o más (por ejemplo, RTX 4090, A100 o H100) sería un punto de partida razonable, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 16-24 GB en precisión reducida, aunque no se dispone de confirmación oficial ni de requisitos de memoria declarados.
- Opciones de despliegue: LeRobot (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a una política robótica de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedPick-3B-v2 | 3.144.016.000 | no disponible | no disponible | no disponible | Hugging Face, acceso restringido |
| MedPick-3B-v1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Políticas GR00T de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- El acceso requiere permisos de lectura sobre dos repositorios privados, lo que limita la reproducibilidad y la auditoría externa.
- El idioma declarado es únicamente chino (zh), lo que puede afectar a instrucciones o metadatos en otros idiomas.
- El modelo está especializado en una tarea y un conjunto de configuraciones concretos (d08, d09, d13); su generalización a otros entornos o brazos no está documentada.
- No se han publicado benchmarks ni métricas de éxito en tareas, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación y de acciones erróneas inherente a las políticas de imitación; se recomienda validación en simulación y supervisión humana antes de uso en producción.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá de lo indicado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wengkd/MedPick-3B-v2
- Modelo base: https://huggingface.co/wengkd/MedPick-3B-v1
- LeRobot (librería): no disponible en la información proporcionada
- GR00T: no disponible en la información proporcionada
