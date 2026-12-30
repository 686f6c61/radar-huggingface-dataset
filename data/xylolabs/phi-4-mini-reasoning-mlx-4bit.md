# Xylolabs/Phi-4-mini-reasoning-MLX-4bit

## Resumen

Phi-4-mini-reasoning-MLX-4bit es una cuantización en 4 bits del modelo Phi-4-mini-reasoning de Microsoft, preparada por Xylolabs para su ejecución con mlx-lm sobre Apple silicon. El modelo base es un transformer de la familia Phi-4-mini orientado a razonamiento, con 3.800 millones de parámetros y una ventana de contexto de 32.000 tokens. Esta versión cuantizada conserva la arquitectura phi3 pero reduce los pesos a 2,55 GB en memoria, un 38 % menos que la variante de 8 bits del propio autor.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 4.000 millones de parámetros en equipos Apple con memoria unificada moderada, usando el framework MLX de Apple en lugar de llama.cpp. El repositorio ocupa 2,6 GB y se distribuye bajo licencia MIT.

La información pública disponible sobre esta cuantización es limitada: no se documentan idiomas soportados ni resultados de benchmarks de tareas (MMLU, GSM8K, etc.). Lo único que el autor publica son métricas de fidelidad de la cuantización frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo phi3 (modelo base Phi-4-mini-reasoning) |
| Parametros totales | 3.800 millones (aprox.) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | 4 bits (MLX), frente a la variante de 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo subyacente, microsoft/Phi-4-mini-reasoning, emplea una arquitectura transformer de tipo phi3 con 3.800 millones de parámetros y contexto de 32.000 tokens. Se trata de un modelo de razonamiento de la serie Phi-4-mini, diseñado para generar cadenas de pensamiento antes de la respuesta. No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO.

La contribución de Xylolabs es exclusivamente de cuantización: convierte los pesos BF16 del modelo base a 4 bits con el formato MLX para ejecutarse en Apple silicon. Según la model card, los pesos ocupan 2,55 GB en memoria. El autor publica métricas de fidelidad frente a BF16 sobre WikiText-2 y prosa reservada: KL de 0,9416 y 0,6028, y acuerdo Top-1 del 66,4 % y 67,5 % respectivamente. La variante de 8 bits del mismo autor alcanza KL de 0,0519 y 0,0524 y acuerdo Top-1 del 90,5 % y 89,2 %, lo que indica una degradación apreciable en la cuantización a 4 bits.

## Capacidades

- Generación de texto conversacional en inglés (los idiomas no están documentados explícitamente en la ficha).
- Razonamiento de tipo cadena de pensamiento: el modelo base está orientado a problemas que requieren pasos intermedios, con etiquetas think para delimitar el razonamiento.
- Generación de código y matemáticas, según las capacidades del modelo base Phi-4-mini-reasoning.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades.
- Ejecución local en Apple silicon mediante mlx-lm, con integración en flujos de trabajo de agentes de código mediante instrucciones de arranque rápido.

## Casos de uso

- Razonamiento local en portátiles Mac: el modelo de 2,55 GB de pesos puede ejecutarse en un MacBook con memoria unificada de 16 GB, permitiendo cadenas de pensamiento sin depender de la nube.
- Asistencia de código en editores locales: el modelo puede integrarse en flujos de desarrollo en Apple silicon para autocompletado y explicación de fragmentos de código.
- Prototipado de agentes de razonamiento: la model card incluye un flujo de arranque rápido pensado para agentes de código, lo que facilita la evaluación inicial sin configuración manual.
- Desarrollo de aplicaciones MLX: sirve como modelo de referencia para validar pipelines de cuantización en MLX y comparar fidelidad frente a BF16 con las métricas KL y Top-1 publicadas.
- Educación y experimentación con cuantización: permite estudiar el compromiso entre tamaño (2,55 GB frente a 4,08 GB en 8 bits) y calidad (KL de 0,94 frente a 0,05) en un caso concreto.
- Inferencia offline en entornos con privacidad estricta: al ejecutarse localmente en Apple silicon, los datos no salen del dispositivo, lo que encaja en escenarios de documentación sensible.
- Evaluación comparativa de modelos pequeños de razonamiento: el contexto de 32.000 tokens permite alimentar documentos largos para análisis, aunque la degradación de la cuantización a 4 bits debe tenerse en cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16:

| Build | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,55 | 0,9416 | 66,4 % | 0,6028 | 67,5 % |
| Xylolabs MLX 8-bit | 4,08 | 0,0519 | 90,5 % | 0,0524 | 89,2 % |

KL menor indica mayor cercanía a BF16 sobre WikiText-2 y prosa reservada; Top-1 mide el acuerdo en el token más probable. Las cifras muestran una pérdida de fidelidad considerable al pasar de 8 a 4 bits.

## Requisitos de hardware

- VRAM/memoria estimada: 2,55 GB para los pesos en 4 bits, según la model card. Con la caché KV y el contexto de 32.000 tokens, la memoria total requerida será mayor, aunque el autor no publica una cifra concreta.
- GPU recomendadas: Apple silicon (serie M) con memoria unificada; MLX está diseñado específicamente para chips Apple.
- Compatibilidad con GPU de consumo: no está dirigido a GPU NVIDIA o AMD; la ejecución requiere Apple silicon mediante mlx-lm.
- Opciones de despliegue: mlx-lm (recomendado en la model card), con el comando `mlx_lm.generate --model Xylolabs/Phi-4-mini-reasoning-MLX-4bit --prompt "Hello"`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | 3.800 M | 32.000 | MLX 4-bit | MIT | 2,55 GB de pesos; KL 0,9416 en WikiText-2 |
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | 3.800 M | 32.000 | MLX 8-bit | MIT | 4,08 GB de pesos; KL 0,0519 en WikiText-2 |
| microsoft/Phi-4-mini-reasoning | 3.800 M | 32.000 | BF16 (safetensors) | MIT | Modelo base de referencia; fidelidad completa |

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de razonamiento de tamaño similar.

## Limitaciones y advertencias

- Degradación de calidad apreciable: el acuerdo Top-1 del 66,4 % frente a BF16 en WikiText-2 y un KL de 0,9416 indican una fidelidad notablemente inferior a la variante de 8 bits (90,5 % y 0,0519). Para tareas sensibles conviene evaluar la variante de 8 bits o el modelo BF16.
- Riesgo de alucinación: como todo modelo de lenguaje de 3.800 millones de parámetros, puede generar contenido incorrecto, especialmente tras la cuantización a 4 bits.
- Idiomas no documentados: la ficha no especifica los idiomas soportados; la cuantización no garantiza cobertura multilingüe más allá del modelo base.
- Dependencia de Apple silicon: los pesos MLX no son directamente compatibles con vLLM, llama.cpp, Ollama ni TGI; requieren mlx-lm y hardware Apple.
- Restricciones de licencia: MIT permite uso comercial, pero las condiciones del modelo base microsoft/Phi-4-mini-reasoning deben verificarse por separado.
- Información limitada del autor: no hay benchmarks de tareas ni pruebas de latencia/throughput publicadas, lo que dificulta estimar el rendimiento en producción.
- Modelo de razonamiento: el modelo base genera cadenas de pensamiento, lo que incrementa el coste de tokens en cada respuesta; en contextos de 32.000 tokens debe planificarse el presupuesto de longitud.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Metodología de benchmarks: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit/blob/main/BENCHMARKS.md
