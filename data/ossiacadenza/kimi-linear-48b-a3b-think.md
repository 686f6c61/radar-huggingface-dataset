# ossiaCadenza/Kimi-Linear-48B-A3B-Think

## Resumen

Kimi-Linear-48B-A3B-Think es un ajuste fino por destilación del modelo `moonshotai/Kimi-Linear-48B-A3B-Instruct`, desarrollado por el usuario independiente ossiaCadenza. El objetivo del proyecto es dotar a un modelo Kimi de tamaño medio (49.122.681.728 parámetros totales, unos 3B activos por token) de una capacidad de razonamiento explícito y de un uso juicioso de herramientas, comportamientos que el modelo Instruct original no incorporaba. Para ello se destiló el comportamiento de Kimi K3.1 Pro, un modelo open-weight de Moonshot de aproximadamente 1,5 TB de pesos.

El modelo conserva la arquitectura, el tokenizador y la disposición de ficheros del original, de modo que se ejecuta en cualquier entorno donde funcione el modelo base. Esto incluye su ventana de contexto de 1M de tokens, que se mantiene barata gracias a las capas de atención lineal. El resultado es un modelo con modo de razonamiento configurable (low, high, max) y capacidades de tool calling mejoradas, pensado para desplegarse en hardware de consumidor o estaciones de trabajo con cuantización.

La relevancia del proyecto radica en que traslada parte de las capacidades de razonamiento de un modelo de frontera open-weight a un modelo que cabe en una sola máquina, sin depender de la destilación de modelos cerrados. El autor documenta explícitamente el método, los costes en GPU y las limitaciones del experimento, incluyendo aquello que no se transfirió correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kimi Linear (transformer híbrido con capas de atención lineal) |
| Parametros totales | 49.122.681.728 |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio complementario con sufijo `-GGUF`; el resto de cuantizaciones no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code`); GGUF en repo complementario |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Kimi Linear del modelo base: un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B de sus 49,1B parámetros por token, combinado con capas de atención lineal que reducen el coste computacional en contextos largos y permiten una ventana de 1M de tokens. El tokenizador y la disposición de ficheros son idénticos a los del modelo original, por lo que no hay cambios estructurales respecto a `moonshotai/Kimi-Linear-48B-A3B-Instruct`.

El entrenamiento consistió en destilación de comportamiento desde Kimi K3.1 Pro: se ejecutó el profesor en GPUs alquiladas y se grabaron token a token sus trazas de razonamiento sobre aproximadamente 50.000 prompts, que después se usaron para enseñar al estudiante a razonar antes de responder. Parte de los prompts provienen de conjuntos públicos (por ejemplo, 9.578 preguntas de UltraChat generadas originalmente con ChatGPT, usadas solo como entradas). El autor declara explícitamente que no se destiló ningún modelo cerrado y que las únicas respuestas objetivo son las de K3.1 Pro o del propio Kimi-Linear. El proyecto se ejecutó en GPUs en la nube durante unos pocos días y contó con asistencia de un agente de código (Claude Fable 5.2) para supervisar entrenamientos, escribir el pipeline y ejecutar evaluaciones.

## Capacidades

- Generación de texto conversacional con bloque de razonamiento previo: cada respuesta abre con un bloque delimitado por etiquetas think.
- Modo de razonamiento configurable con tres niveles de esfuerzo (`low`, `high`, `max`) que controlan la extensión del bloque de razonamiento.
- Razonamiento matemático mejorado, especialmente en problemas de dificultad alta (niveles 4-5 de MATH).
- Uso de herramientas con criterio: el modelo tiende a consultar hechos en lugar de responder de memoria cuando dispone de una herramienta de búsqueda.
- Tool calling y function calling.
- Destilado específicamente para conversaciones con herramientas multi-turno.
- Capacidad de contexto largo (1M de tokens) gracias a las capas de atención lineal.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Asistente local con razonamiento en estación de trabajo: al caber cuantizado en una sola máquina, permite ejecutar un modelo con modo de razonamiento y contexto de 1M de tokens sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Resolución de problemas matemáticos de competición: el modo de razonamiento `max` y la mejora documentada en MATH niveles 4-5 lo hacen útil para tutoría o generación de soluciones paso a paso en plataformas educativas.
- Agentes con búsqueda web: el comportamiento entrenado de consultar hechos en lugar de responder de memoria encaja en pipelines de agentes que combinan un LLM con herramientas de búsqueda y verificación.
- Análisis de documentos extensos: la ventana de 1M de tokens permite procesar contratos, informes o bases de código completas en una sola pasada sin técnicas de troceado.
- Automatización de soporte técnico multi-turno: el soporte de tool calling permite integrar el modelo en flujos que consultan bases de conocimiento internas o APIs antes de responder.
- Prototipado de investigación sobre destilación: al ser un experimento documentado con método, datos y costes, sirve como referencia reproducible para estudiar transferencia de comportamiento entre modelos de la misma familia.

## Benchmarks y rendimiento

La model card reporta resultados parciales de evaluación:

| Benchmark | Modelo original | Kimi-Linear-48B-A3B-Think |
|---|---|---|
| MATH niveles 4-5 (10.000 tokens por respuesta) | 69,5% | 81,0% |
| MATH niveles 4-5 (32.768 tokens por respuesta) | 77,5% | 87,5% |

El autor atribuye la mejora principalmente a que las respuestas ahora llegan a una conclusión dentro del límite de tokens, mientras que el modelo original continuaba generando hasta agotarlo. No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones numéricas completas con Qwen3.8-27B o Inkling-2-Mini más allá de la mención cualitativa en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta en la información proporcionada; con 49,1B parámetros totales, una cuantización de 4 bits requeriría del orden de 25-30 GB, aunque este cálculo no está confirmado por el autor.
- El autor indica que, una vez cuantizado, el modelo cabe en una sola estación de trabajo.
- GPU recomendadas: no disponible; el modelo base se ejecuta en entornos de estación de trabajo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumidor: plausible con cuantización GGUF, pero no confirmada con cifras en la información disponible.
- Opciones de despliegue: requiere `custom_code` (carga con `trust_remote_code`); hay ficheros GGUF en el repositorio complementario, lo que habilita llama.cpp y derivados como Ollama. Compatibilidad con vLLM o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Think | 49,1B totales / ~3B activos | 1M | MIT | Hugging Face |
| Kimi-Linear-48B-A3B-Instruct (base) | 49,1B totales / ~3B activos | 1M | MIT | Hugging Face |
| Qwen3.8-27B | no disponible en la información | no disponible | no disponible | mencionado por el autor |
| Inkling-2-Mini | no disponible en la información | no disponible | no disponible | mencionado por el autor |

El autor menciona Qwen3.8-27B e Inkling-2-Mini como modelos abiertos de tamaño similar usados en su comparación, pero la información disponible no incluye sus especificaciones ni resultados numéricos comparativos.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Es un ajuste fino por destilación realizado por un autor individual en pocos días; no ha pasado por un proceso de evaluación extenso ni por auditorías independientes.
- Riesgo de alucinación inherente al modelo base; el entrenamiento busca mitigar la respuesta de memoria cuando hay herramientas, pero no elimina el problema.
- El autor reconoce explícitamente que parte del comportamiento objetivo no se transfirió correctamente.
- Requiere `trust_remote_code` por el código personalizado de la arquitectura Kimi Linear, lo que implica ejecutar código del repositorio.
- Aunque la licencia es MIT, el uso comercial debe verificar las condiciones del modelo base y de los datos de destilación.
- El repositorio tiene pocas descargas (295) y likes (4); es un artefacto de investigación, no un modelo con validación comunitaria amplia.
- El rendimiento con contextos cercanos a 1M de tokens no está cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ossiaCadenza/Kimi-Linear-48B-A3B-Think
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Repositorio GGUF complementario: no disponible como URL directa; el autor indica que se encuentra en el repositorio con sufijo `-GGUF`
