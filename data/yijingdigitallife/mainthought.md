# YijingDigitalLife/MainThought

## Resumen

MainThought es una vista previa de investigación publicada por YijingDigitalLife en Hugging Face que estudia el compromiso entre presupuesto de memoria y capacidad de resolución de problemas en modelos de lenguaje. El objetivo declarado es aumentar la "densidad de inteligencia", es decir, qué tareas puede resolver un modelo dentro de un presupuesto de memoria fijo, midiendo también el tiempo y el cómputo empleados.

El modelo se construye sobre el backbone Qwen (la model card enlaza a Qwen/Qwen4-35B-A3B) y se evalúa en generación de código Python: según la model card, HumanEval pass@1 pasa del 43,90 % al 59,15 % (+15,24 puntos porcentuales) respecto al backbone de Qwen, con decodificación voraz y un límite de 512 tokens por respuesta.

Su relevancia actual es metodológica más que práctica: la página publica solo objetivos de investigación y puntuaciones preliminares. No se han liberado pesos, código de implementación ni datos de entrenamiento, y no hay fecha de publicación anunciada. La arquitectura concreta y el número de parámetros no se detallan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica que se parte del backbone Qwen/Qwen4-35B-A3B, sin detallar la arquitectura del modelo derivado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en evaluación se limita la generación a 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Indica únicamente que se construye sobre el backbone Qwen/Qwen4-35B-A3B y que la línea de trabajo consiste en permitir que el modelo dedique más tiempo de cómputo al problema manteniendo el mismo backbone, con el fin de obtener código más fiable. La evaluación se realizó en servidor con generación voraz, una única respuesta por problema y un límite de 512 tokens.

Sobre el entrenamiento, la información disponible es escasa: la model card menciona que el entrenamiento incluyó material derivado de GSM8K y que no se ha descartado el solapamiento con el conjunto de test. También advierte de que tanto el cómputo de entrenamiento como el de inferencia cambiaron respecto al backbone, por lo que no es posible atribuir las mejoras a un único factor. No se especifican número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en chino e inglés.
- Generación de código Python: la evaluación principal se centra en completar funciones a partir de firma y descripción.
- Razonamiento matemático: evaluado con GSM8K, aunque con un ligero descenso frente al backbone.
- Seguimiento de instrucciones: evaluado con IFEval, con un descenso notable frente al backbone.
- Conocimiento en chino: evaluado con C-Eval en formato de opción múltiple.
- No se documentan capacidades de visión, audio, tool calling, uso de agentes ni modo de razonamiento explícito.

## Casos de uso

- Completado de funciones Python en entornos de desarrollo: el modelo está orientado a generar la implementación de una función a partir de su firma y su descripción, con respuestas de hasta 512 tokens, lo que encaja con sugerencias de código de alcance acotado.
- Evaluación comparativa de estrategias de razonamiento: sirve como referencia para medir cuánto mejora la tasa de éxito en código al invertir más cómputo de inferencia sobre un mismo backbone.
- Investigación sobre eficiencia en memoria: el marco de "densidad de inteligencia" propuesto permite comparar éxito de tarea, memoria pico y latencia bajo un presupuesto fijo, lo que resulta útil para estudiar despliegues en equipos con memoria limitada.
- Preguntas de opción múltiple en chino: el modelo obtiene 80,16 % en C-Eval, por lo que es adecuado para tareas de selección de respuesta en ese idioma dentro de un contexto de investigación.
- Ejercicios de aritmética y problemas de palabras: con un 94,69 % en GSM8K, puede emplearse en evaluación de razonamiento matemático de nivel escolar, aunque no supera al backbone.
- Línea base para estudiar el compromiso entre instrucciones y código: al mostrar una mejora en código y un descenso en IFEval, es útil para investigar cómo el ajuste orientado a código afecta al seguimiento de instrucciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación interna, misma regla de puntuación para ambas versiones; C-Eval y GSM8K con extracción relajada de respuestas propia del proyecto, IFEval con puntuación oficial laxa a nivel de prompt; diferencias calculadas sobre puntuaciones sin redondear):

| Evaluación | Backbone Qwen | MainThought | Cambio (pp) |
|---|---:|---:|---:|
| HumanEval · generación de código | 43,90 % | 59,15 % | +15,24 |
| C-Eval · opción múltiple en chino | 72,59 % | 80,16 % | +7,58 |
| GSM8K · razonamiento matemático | 96,29 % | 94,69 % | −1,59 |
| IFEval · seguimiento de instrucciones | 84,29 % | 74,31 % | −9,98 |

La model card advierte de que el truncamiento afecta a los resultados de opción múltiple, que el entrenamiento incluyó material derivado de GSM8K sin descartar solapamiento con el test, y que no se puede aislar la causa de las variaciones porque cambiaron tanto el cómputo de entrenamiento como el de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se han publicado pesos ni especificaciones de tamaño del modelo derivado.
- GPU recomendadas: no disponible. La evaluación se realizó en servidor, sin detallar el hardware.
- Viabilidad en GPU de consumo: no verificada. La model card indica explícitamente que el despliegue en ordenador personal sigue sin validarse.
- Opciones de despliegue: no disponible. No hay pesos ni código de implementación publicados, por lo que no se puede usar vLLM, llama.cpp, Ollama ni TGI con este modelo.
- Latencia y throughput: no disponibles. La model card menciona que el tiempo de cómputo de inferencia cambió respecto al backbone y que el objetivo futuro es medir tiempo de espera y memoria pico bajo un presupuesto fijo, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| MainThought | No disponible | No disponible | 59,15 % (pass@1, evaluación interna) | No disponible | No publicados |
| Qwen/Qwen4-35B-A3B (backbone) | 35B totales, 3B activos según el identificador | No disponible en la información proporcionada | 43,90 % (misma evaluación interna) | No disponible en la información proporcionada | Público en Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a su propio backbone, Qwen/Qwen4-35B-A3B. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pesos, código de implementación y datos de entrenamiento no están publicados; no se ha fijado fecha de liberación. El modelo no es utilizable hoy.
- Los resultados de HumanEval miden la finalización de funciones individuales; la modificación de múltiples ficheros en repositorios grandes no se ha evaluado.
- Descenso de 9,98 puntos porcentuales en IFEval y de 1,59 en GSM8K respecto al backbone: el ajuste parece degradar el seguimiento de instrucciones y el razonamiento matemático.
- El entrenamiento incluyó material derivado de GSM8K y no se ha descartado solapamiento con el test, lo que puede inflar los resultados en esa prueba.
- El truncamiento de las respuestas afecta a las puntuaciones de opción múltiple (C-Eval).
- Al cambiar tanto el cómputo de entrenamiento como el de inferencia, no se puede atribuir la mejora a un solo factor; la comparación no aísla el efecto de dedicar más tiempo de razonamiento.
- Las reglas de puntuación de C-Eval y GSM8K son extracciones relajadas definidas por el proyecto, distintas de las métricas estándar, lo que limita la comparación con resultados publicados de terceros.
- Solo se declaran los idiomas chino e inglés; no hay datos sobre otros idiomas.
- Licencia no disponible, por lo que no se puede determinar si se permite el uso comercial.
- El objetivo de despliegue en ordenador personal no está verificado; no existen mediciones de memoria pico ni latencia en ese escenario.
- No se han documentado evaluaciones de sesgos ni de riesgo de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/YijingDigitalLife/MainThought
- Backbone Qwen referenciado en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B
