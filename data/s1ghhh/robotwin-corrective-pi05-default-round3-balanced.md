# s1ghhh/robotwin-corrective-pi05-default-round3-balanced

## Resumen

robotwin-corrective-pi05-default-round3-balanced es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario s1ghhh en Hugging Face y empaquetado en formato LeRobot. Se trata de un ajuste fino de π0.5 (pi05) entrenado sobre 10 tareas del benchmark RoboTwin 2.0, orientado a la ejecución de políticas de manipulación a partir de observaciones visuales e instrucciones. Con 4.143.404.816 parámetros y un repositorio de 9,4 GB en safetensors, es un modelo de tamaño medio-grande que no está pensado para generación de texto general, sino para control robótico.

El modelo corresponde a la ronda 3 de la cadena de demostraciones "default" con un muestreador balanceado: se entrenó desde el modelo default de la ronda 2, durante 3000 pasos, con la mitad de las muestras procedentes de clean_50 y la otra mitad de las nuevas demostraciones default, con un 5 % por tarea. Es el control emparejado de la variante corrective-round3-balanced, lo que lo hace útil para comparar el efecto de datos correctivos frente a datos default en el mismo régimen de entrenamiento.

Su relevancia es acotada pero clara para la comunidad de investigación en robótica: ofrece un punto de referencia reproducible sobre RoboTwin 2.0 con una lista fija de 1000 episodios de test (10 tareas × clean/randomized × 50 semillas fijas), reportando un 81,2 % de éxito en escenas clean, un 19,8 % en randomized y un 50,5 % global. La caída drástica entre clean y randomized es el dato más informativo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), empaquetada con LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo se basa en π0.5, una arquitectura de visión-lenguaje-acción que combina un backbone de visión-lenguaje con un cabezal de políticas de acción, empaquetada en el ecosistema LeRobot. El autor indica que los pesos se publican "as trained", es decir, sin modificaciones respecto al entrenamiento. El tokenizador referenciado en `policy_preprocessor.json` es `google/paligemma-3b-pt-224`, lo que sugiere que el componente de visión-lenguaje deriva de PaliGemma. No se detalla en la información disponible la composición exacta del dataset ni si hubo RLHF o DPO; en robótica VLA el entrenamiento típico es de imitación supervisada sobre demostraciones.

El entrenamiento consistió en 3000 pasos partiendo del modelo default de la ronda 2, con un muestreador balanceado: 50 % de muestras de clean_50 y 50 % de las nuevas demostraciones default, con un 5 % asignado a cada una de las 10 tareas. El modelo se evalúa sobre una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento). En los JSON de configuración se sustituyeron las rutas locales de entrenamiento: `pretrained_path` en `config.json` es null y `tokenizer_name` apunta al hub id `google/paligemma-3b-pt-224`. No se incluye `train_config.json`.

## Capacidades

- Ejecución de políticas de manipulación robótica a partir de observaciones visuales e instrucciones, sobre 10 tareas de RoboTwin 2.0.
- Control visuomotor condicionado por lenguaje (visión-lenguaje-acción).
- Generalización limitada a variaciones de escena: 81,2 % en clean frente a 19,8 % en randomized.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, generación de texto general ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en manipulación robótica sobre RoboTwin 2.0: sirve como punto de referencia (baseline) reproducible para comparar variantes de datos (default frente a corrective) bajo el mismo régimen de 3000 pasos y muestreador balanceado.
- Evaluación controlada de generalización: la separación clean/randomized permite medir la robustez ante cambios de escena con una lista fija de 1000 episodios y semillas fijas.
- Ablaciones de datos de entrenamiento: al ser el control emparejado de corrective-round3-balanced, permite aislar el efecto de añadir datos correctivos frente a datos default.
- Reproducción de pipelines LeRobot: el modelo se carga y evalúa con las herramientas estándar de LeRobot, útil para validar infraestructura de entrenamiento y evaluación.
- Estudio de políticas VLA basadas en PaliGemma: permite analizar el comportamiento de un backbone visión-lenguaje concreto en tareas de control.
- Docencia y experimentación en robótica: adecuado para laboratorios que quieran partir de un checkpoint ya entrenado en 10 tareas en lugar de entrenar desde cero.

## Benchmarks y rendimiento

Evaluación del autor sobre lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escena | Éxito |
|---|---|
| clean | 81,2 % |
| randomized | 19,8 % |
| all | 50,5 % |

No se han publicado en la información disponible resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) ni comparativas numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.143.404.816 parámetros, en fp16/bf16 se requieren aproximadamente 8,3 GB solo para pesos; en fp32, unos 16,6 GB. A ello hay que sumar memoria para el backbone de visión (PaliGemma) y buffers de inferencia.
- GPU recomendadas: A100 o H100 para evaluación a gran escala y entrenamiento; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en fp16.
- Cabe en GPU de consumo: sí, en fp16 en tarjetas con 16 GB o más (RTX 4080/4090, RTX A4000 16 GB con margen ajustado); en cuantización de 8 bits podría caber en 12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: LeRobot (librería nativa del modelo); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-default-round3-balanced | 4.143.404.816 | no disponible | 81,2 % clean / 19,8 % randomized / 50,5 % global (RoboTwin 2.0) | no disponible | Hugging Face (s1ghhh) |
| corrective-round3-balanced (mismo autor) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (s1ghhh) |
| default-round3 (mismo autor) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (s1ghhh) |

No se dispone de datos suficientes para comparar con otros modelos VLA de la misma categoría (por ejemplo, π0.5 original u otras políticas RoboTwin); se indica "no disponible".

## Limitaciones y advertencias

- Brecha de generalización muy marcada: 81,2 % en clean frente a 19,8 % en randomized, lo que indica baja robustez ante cambios de escena, iluminación u objetos.
- Entrenado exclusivamente sobre 10 tareas de RoboTwin 2.0; no se espera transferencia directa a otros entornos o tareas sin ajuste.
- Evaluación con una sola semilla de entrenamiento, lo que limita la significación estadística de las diferencias entre variantes.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas y comportamiento multilingüe no documentados.
- Riesgo de alucinación en el sentido de ejecutar acciones no válidas fuera de la distribución de entrenamiento; no aplica el concepto de alucinación textual al no ser un modelo generativo de texto.
- Los JSON de configuración tienen rutas locales sustituidas (`pretrained_path` null, tokenizer apuntando al hub); no se incluye `train_config.json`, lo que dificulta la reproducción exacta del entrenamiento.
- Sin descargas ni likes en el momento de la consulta: modelo muy reciente y sin validación externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-default-round3-balanced
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- LeRobot (librería): https://github.com/huggingface/lerobot
- RoboTwin 2.0 (benchmark): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
