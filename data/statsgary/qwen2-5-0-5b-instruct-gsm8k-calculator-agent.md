# StatsGary/qwen2.5-0.5b-instruct-gsm8k-calculator-agent

## Resumen

La ficha describe `StatsGary/qwen2.5-0.5b-instruct-gsm8k-calculator-agent`, un modelo educacional de 494.032.768 parámetros derivado de Qwen2.5-0.5B-Instruct mediante ajuste fino supervisado para resolver problemas matemáticos de GSM8K mediante llamadas a una calculadora externa. El autor, StatsGary, lo publica como parte de la serie de tutoriales de post-entrenamiento `hug-and-tune`, concretamente en el cuaderno `PT07_multi_objective_constitutional_agents.ipynb`.

El modelo parte de su versión previa `StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft` y se entrena en dos fases: primero con 1.998 soluciones de GSM8K reescritas como llamadas a herramienta con la etiqueta de apertura y cierre de tipo calc (sin entrenar nunca la etiqueta de resultado de tipo result), y después con 380 de sus propios intentos exitosos de uso de herramienta extraídos de una ronda de práctica con recompensas moldeadas.

Su relevancia es didáctica: ilustra cómo convertir un modelo pequeño de razonamiento en un agente con bucle de herramientas, aunque sus propios resultados muestran que la calculadora elimina errores aritméticos pero no errores de razonamiento. Con 0,5B de parámetros, licencia Apache 2.0 y soporte solo de inglés, es un ejemplo reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2.5 (según la etiqueta `qwen2` y el modelo base) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B-Instruct declara 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos guardados en safetensors; la model card cita evaluación en bfloat16) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Qwen2, un transformer decoder-only con mecanismo de atención completa, y se obtiene por ajuste fino del checkpoint `StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft`, que a su vez deriva de Qwen2.5-0.5B-Instruct. La innovación no está en la arquitectura, sino en el formato de salida: el modelo emite etiquetas think para el razonamiento, etiquetas calc con la expresión aritmética a evaluar, y etiquetas answer con el número final. El bucle de herramienta lo gestiona el programa anfitrión, que detiene la generación con `stop_strings=["</calc>"]`, calcula la expresión con el `calculator.py` incluido en el repositorio y devuelve el resultado con etiquetas result antes de reanudar la generación.

El entrenamiento se hizo en dos etapas documentadas: una SFT sobre 1.998 soluciones de `openai/gsm8k` reformateadas como llamadas a herramienta, en las que las etiquetas result no se incluyen en la pérdida, y una segunda ronda con 380 intentos propios exitosos bajo una ronda de práctica con recompensas moldeadas. La model card menciona además que la serie cubre recompensas multiobjetivo y IA constitucional, pero no detalla técnicas como RLHF, DPO ni decodificación especulativa. El sistema de prompting exige un system prompt específico que instruye al modelo a escribir la suma dentro de etiquetas calc y detenerse.

## Capacidades

- Generación de texto en inglés con modo de razonamiento paso a paso en etiquetas think.
- Resolución de problemas matemáticos de primaria del tipo GSM8K mediante el formato calc, a razón de 2,9 llamadas a calculadora por problema de media.
- Uso de herramienta en bucle (tool calling): devuelve control al programa anfitrión en cada etiqueta calc cerrada y continúa tras recibir la etiqueta result.
- Emisión de la respuesta final numérica aislada en etiquetas answer.
- Razonamiento multietapa asistido por la herramienta externa en tareas de aritmética.
- No dispone de visión, audio, generación de código general, ni capacidades multilingües declaradas más allá del inglés.

## Casos de uso

- Evaluación pedagógica de agents: reproducir el cuaderno `PT07_multi_objective_constitutional_agents.ipynb` y medir el bucle de herramienta con la métrica proporcionada (0,367 de precisión en 400 problemas de test de GSM8K).
- Aprendizaje de formateo de tool calling: usar el modelo como referencia para enseñar a desarrolladores a diseñar etiquetas de delimitación de llamadas y a parar la generación con `stop_strings`.
- Tutor de problemas aritméticos de primaria en inglés: con el system prompt incluido y un `calculator.py` que evalúe las expresiones, el modelo descompone el problema en pasos y delega la aritmética.
- Generación de datos sintéticos de formato de agente: usar sus trazas think-calc-result como semilla para ajustar modelos más grandes con trazas similares.
- Investigación de post-entrenamiento con recompensas moldeadas: replicar la ronda de práctica autogenerada (380 intentos exitosos) como metodología de refinamiento iterativo.
- Estudio de límites de escala: compararlo con el PT-01 sin herramienta (0,360) y con la versión tool-SFT (0,345) para documentar que el uso de calculadora no mejora sustancialmente la precisión en modelos de 0,5B.
- Pruebas unitarias de pipelines de inferencia con tool calling: validar el bucle de parada y reanudación con `transformers.TextStreamer` o con TGI.

## Benchmarks y rendimiento

Evaluación con decodificación voraz sobre 400 problemas de test de GSM8K (los mismos del resto de la serie), con intervalos bootstrap del 95%:

| Modelo | Precisión |
|---|---|
| PT-01 sin herramienta | 0,360 (0,315 a 0,407) |
| Tool-use SFT | 0,345 (0,300 a 0,393) |
| Uso de herramienta tras ronda de práctica | 0,375 (0,328 a 0,422) |
| Agente con calculadora (guardado, bfloat16) | 0,367 (0,323 a 0,415) |

Frente al modelo de la parte 1 resolviendo su propia aritmética, la diferencia es +0,008 con IC 95% de −0,040 a +0,052, es decir, no distinguible de cero. Media de 2,9 llamadas a calculadora por problema.

## Requisitos de hardware

- VRAM estimada para inferencia: improbablemente por debajo de 1 GB en bf16 para los 494M de parámetros, más el margen del activaciones; la model card no reporta cifras.
- GPU recomendadas: cualquier GPU consumer con más de 2 GB de VRAM es suficiente para un modelo de este tamaño; no se han publicado mediciones específicas de A100, H100 ni RTX 4090.
- Cabe holgadamente en GPUs consumer: RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB y tarjetas integradas con 4 GB o más.
- Opciones de despliegue: `transformers` con `stop_strings=["</calc>"]` y un bucle controlado en el código anfitrión; el repositorio es compatible con `text-generation-inference` y `endpoints_compatible`; no hay confirmación de GGUF ni de plantillas de Ollama o llama.cpp.
- Latencia y throughput: no disponibles. Como referencia cualitativa, un modelo de 0,5B con decodificación voraz suele ser muy rápido en cualquier GPU moderna, pero la latencia efectiva está dominada por las 2,9 llamadas medias a la calculadora y la iteración del bucle.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K u otra medición | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `StatsGary/qwen2.5-0.5b-instruct-gsm8k-calculator-agent` | 494M | no disponible (base 32.768) | 0,367 en 400 problemas (IC 0,323 a 0,415) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft` | ~494M | no disponible (base 32.768) | no reportado en la ficha | Apache 2.0 (presumible por base) | Hugging Face |
| Qwen2.5-0.5B-Instruct (modelo base) | ~494M | 32.768 | no determinado en esta búsqueda | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2B | 131.072 | no determinado en esta búsqueda | Licencia comunitaria Llama | Hugging Face / ollama |

Las cifras de GSM8K de la fila del modelo base y de Llama 3.2 no se han extraído de la información proporcionada, por lo que no deben usarse como comparativa numérica directa; la única comparación concluyente está dentro de la serie del autor, donde la versión con calculadora obtiene 0,367 frente al 0,360 del PT-01 sin herramienta.

## Limitaciones y advertencias

- Es un modelo pequeño de 0,5B pensado para enseñar: la calculadora corrige errores aritméticos, no errores de razonamiento, y la propia model card advierte que el uso de herramienta no mejora claramente la precisión sobre el mismo modelo sin ella.
- Sin el bucle de calculadora el modelo escribir,etiquetas calc y se detiene o acierta el resultado a suerte; debe ejecutarse siempre con el programa anfitrión y su system prompt.
- No soporta otros idiomas que el inglés, lo cual limita su uso en contextos hispanohablantes sin traducción adicional.
- Riesgo de alucinación en los pasos de razonamiento intermedios marcados en etiquetas think, que no se verifican contra la calculadora.
- El `calculator.py` incluido evalúa solo aritmética y nunca ejecuta código; la seguridad del bucle depende de la implementación del programa anfitrión.
- Licencia Apache 2.0 permisiva, sin restricciones conocidas de uso comercial, aunque el modelo se distribuye como material didáctico.
- Disponibilidad y mantenimiento limitados: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado en diciembre de 2026, y su contexto real no está confirmado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-calculator-agent
- Modelo base en la serie: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft
- Repositorio de la serie de post-entrenamiento: https://github.com/StatsGary/hug-and-tune
- Dataset de evaluación citado: https://huggingface.co/datasets/openai/gsm8k
