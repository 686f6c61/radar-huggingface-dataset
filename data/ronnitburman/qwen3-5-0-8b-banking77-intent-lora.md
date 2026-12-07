# ronnitburman/qwen3.5-0.8b-banking77-intent-lora

## Resumen

El modelo `ronnitburman/qwen3.5-0.8b-banking77-intent-lora` es un adaptador LoRA (Low-Rank Adaptation) que convierte el modelo base Qwen3.5-0.8B en un clasificador de intenciones para atención al cliente bancaria. Lo desarrolla el usuario de Hugging Face ronnitburman y resuelve un problema muy concreto: mapear un mensaje libre de un cliente de banca minorista a una de las 77 intenciones del conjunto de datos Banking77, devolviendo exactamente un nombre de intención como salida.

El adaptador se entrena sobre el modelo Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros con capacidades multimodales (la model card usa `AutoModelForImageTextToText`). El LoRA se aplica únicamente a las proyecciones de atención y atención lineal del modelo de lenguaje, con rango 16, lo que resulta en solo 4,0 millones de parámetros entrenables. El resultado es un clasificador ligero que alcanza un 90,6% de accuracy y un 90,5% de macro-F1 en el conjunto de test de Banking77, frente al 38,9% y 36,6% del modelo base sin adaptador.

Su relevancia práctica reside en que demuestra cómo un modelo pequeño (0,8B) más un adaptador LoRA de bajo coste puede resolver una tarea de clasificación de intenciones con precisión cercana al estado del arte, con latencia de 97 ms por mensaje en un Apple M5 Pro y solo 6 GB de memoria pico durante el entrenamiento. Está pensado para despliegues de enrutamiento de tickets en centros de soporte, no como modelo generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-0.8B (atención y atención lineal) |
| Parametros totales | 4,0 M (adaptador LoRA); modelo base 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; base en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y formato mlx-vlm 0.8.0 en carpeta `mlx/` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las proyecciones de atención y atención lineal del modelo de lenguaje de Qwen3.5-0.8B. El entrenamiento se realizó con mlx-tune 0.6.0 sobre mlx-vlm 0.7.6, con 9.503 mensajes de entrenamiento (Banking77 train, con un 5% reservado para validación), 2 épocas, 1.188 pasos, optimizador AdamW con tasa 2e-4, schedule coseno y batch 4 con 4 acumulaciones. El entrenamiento consumió unas 4 horas en un Apple M5 Pro con 6 GB de memoria pico.

Un detalle técnico relevante es la escala del LoRA: la herramienta de entrenamiento dividía alpha por el rango dos veces, de modo que la escala efectiva aplicada fue 0,125 en lugar de la 2,0 prevista (alpha 32 / rango 16). El autor corrige esto en los ficheros publicados (`lora_alpha` 2 con r 16 en la configuración PEFT, y `scale` 0,125 en `mlx/adapter_config.json`) y documenta una verificación en `verification.json`: sobre 60 mensajes de test, el modelo original, la copia MLX y la copia PEFT dieron respuestas idénticas en los 60 casos.

## Capacidades

- Clasificación de intenciones de banca minorista: mapea un mensaje de cliente a una de las 77 etiquetas de Banking77.
- Salida restringida a un único nombre de intención, sin texto adicional (100% de nombres válidos en la salida según la model card).
- Inferencia con decodificación greedy y hasta 24 tokens nuevos, con thinking desactivado en la plantilla de chat (`enable_thinking=False`).
- Ejecución en transformers + PEFT y en MLX (mlx-vlm 0.8.0) sobre Apple Silicon.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador de una sola etiqueta.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Enrutamiento de tickets en atención al cliente bancaria: el modelo recibe el mensaje del cliente y devuelve la intención (por ejemplo, `card_arrival`), que se usa para asignar el ticket al equipo o flujo correspondiente. Su 90,6% de accuracy lo hace adecuado como primera capa de triaje.
- Clasificación en tiempo real en entornos de bajo recurso: con 97 ms de latencia mediana por mensaje en un Apple M5 Pro, puede procesar flujos de conversación en vivo sin GPU dedicada.
- Preetiquetado de datos para anotación humana: el 100% de salidas con nombre de intención válido permite generar etiquetas preliminares que los anotadores corrigen, reduciendo el coste de etiquetado.
- Despliegue en portátiles de desarrollo con MLX: el adaptador en formato mlx-vlm permite probar y servir el clasificador localmente en Macs sin infraestructura de GPU.
- Prototipado rápido de asistentes de banca: sirve como componente de intención dentro de un pipeline mayor (chatbot, IVR, correo) antes de invertir en un modelo mayor.
- Análisis de motivos de contacto: agregar las intenciones predichas sobre un lote de mensajes permite construir informes de volumen por tipo de consulta para equipos de operaciones.
- Filtrado y priorización de quejas: las intenciones relacionadas con tarjetas, transferencias o cargos pueden enrutarse a colas prioritarias según su criticidad.

## Benchmarks y rendimiento

Resultados en el split de test de Banking77 (3.080 mensajes), con el mismo prompt para ambos modelos:

| Medida | Este adaptador | Mismo base sin adaptador |
|---|---|---|
| Accuracy | 90,6% | 38,9% |
| Macro-F1 | 90,5% | 36,6% |
| Nombre de intención válido en la salida | 100% | 93,0% |
| Latencia mediana por mensaje (Apple M5 Pro) | 97 ms | 75 ms |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,8B y en bf16 ocupa aproximadamente 1,6 GB, más el adaptador de 4,0 M de parámetros.
- GPU recomendadas: no especificadas en la model card; el modelo base de 0,8B cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) y en Apple Silicon.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en bf16; no se documentan cifras exactas.
- Opciones de despliegue: transformers + PEFT (código de ejemplo incluido) y mlx-vlm 0.8.0 mediante `python -m mlx_vlm.server` con `--adapter-path ./mlx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 97 ms de latencia mediana por mensaje en un Apple M5 Pro con decodificación greedy y hasta 24 tokens nuevos. Throughput no disponible.
- Memoria de entrenamiento: 6 GB pico en Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-0.8B + LoRA) | 4,0 M adaptador / 0,8B base | no disponible | 90,6% accuracy, 90,5% macro-F1 | apache-2.0 | Hugging Face (PEFT y MLX) |
| Qwen3.5-0.8B sin adaptador | 0,8B | no disponible | 38,9% accuracy, 36,6% macro-F1 | apache-2.0 | Hugging Face |
| Otros clasificadores sobre Banking77 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de una sola etiqueta: no genera texto libre, no razona ni soporta conversaciones multi-turno; fuera de la tarea de intención su utilidad es nula.
- Dominio restringido: solo cubre las 77 intenciones de Banking77 (banca minorista en inglés); mensajes fuera de ese catálogo o de otros dominios producirán etiquetas incorrectas.
- Idiomas no documentados: la información disponible no especifica capacidades multilingües; el conjunto de datos de entrenamiento es en inglés.
- Riesgo de alucinación de etiqueta: aunque la model card reporta un 100% de nombres válidos en la salida, nada garantiza que la etiqueta sea semánticamente correcta en casos ambiguos o fuera de distribución.
- Sesgos: no documentados en la información disponible; al entrenarse sobre Banking77 hereda los sesgos de composición de ese corpus.
- Licencia: el adaptador es apache-2.0; los datos de entrenamiento y evaluación (PolyAI/banking77) son CC BY 4.0 y requieren atribución (Casanueva et al., NLP4ConvAI 2020).
- Detalle de configuración: la escala efectiva del LoRA durante el entrenamiento fue 0,125 en lugar de la 2,0 prevista; los ficheros publicados ya incorporan el valor real, pero conviene revisar `verification.json` si se reproduce el entrenamiento.
- En producción: conviene monitorizar la tasa de etiquetas inválidas o de baja confianza y definir un umbral de derivación a revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronnitburman/qwen3.5-0.8b-banking77-intent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de referencia (Casanueva et al., Efficient Intent Detection with Dual Sentence Encoders, NLP4ConvAI 2020): no disponible como enlace directo en la información proporcionada
- Repositorio mlx-vlm: no disponible como enlace directo en la información proporcionada
- Repositorio mlx-tune: no disponible como enlace directo en la información proporcionada
