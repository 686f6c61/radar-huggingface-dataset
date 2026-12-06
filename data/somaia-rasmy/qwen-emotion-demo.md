# somaia-rasmy/qwen-emotion-demo

## Resumen

qwen-emotion-demo es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario somaia-rasmy y publicado en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit) y se ha reentrenado para producir pesos en FP16, empleando las herramientas de Unsloth y la librería TRL de Hugging Face. Por el nombre del repositorio, el ajuste parece orientado a tareas relacionadas con emociones, aunque la model card no documenta explícitamente el dataset ni el objetivo del entrenamiento.

Se trata de un modelo de arquitectura transformer decoder-only de la familia Qwen2, con 494.032.768 parámetros totales (aproximadamente 0,5 mil millones) y una ventana de contexto heredada de Qwen2.5, que en la versión base es de 32.768 tokens. Es, por tanto, un modelo muy pequeño, pensado para experimentación, prototipado rápido y despliegue en hardware modesto, no para tareas de producción de alta exigencia.

Su relevancia es limitada y de carácter demostrativo: el repositorio no registra descargas ni interacciones, la documentación es mínima y no se han publicado benchmarks ni detalles del proceso de entrenamiento. Resulta útil como ejemplo de flujo de trabajo con Unsloth para fine-tuning eficiente de modelos pequeños, pero no debe considerarse un modelo validado para uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5: 32.768 tokens en la versión base) |
| Tipos de cuantización | pesos publicados en FP16; el modelo base se entrenó desde una versión bnb-4bit; compatible con cuantizaciones estándar (GGUF, AWQ, GPTQ) mediante conversión |
| Idiomas soportados | inglés (según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 494 millones de parámetros. Se ha obtenido mediante fine-tuning supervisado del checkpoint unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit, que es la versión del modelo instruct de Qwen2.5 cuantizada en 4 bits por Unsloth. El resultado se ha exportado en FP16. El entrenamiento se realizó con Unsloth y la librería TRL, según indica la model card, lo que sugiere el uso de técnicas de ajuste eficiente en memoria (probablemente LoRA o QLoRA, aunque no se especifica).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el entrenamiento. La model card es una plantilla autogenerada por Unsloth y no aporta detalles sobre el corpus de ajuste ni sobre la tarea concreta (presumiblemente clasificación o generación relacionada con emociones, a juzgar por el nombre del repositorio).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo.
- Generación de código y matemáticas elementales, con fiabilidad reducida frente a modelos mayores.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no hay confirmación de que se conserve tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: la model card declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ajuste específico para emociones: presumible por el nombre del repositorio, pero no documentado.

## Casos de uso

- Prototipado de clasificación o generación de texto emocional: el modelo puede emplearse para experimentar con detección de sentimiento o generación de respuestas empáticas en inglés, dado su presunto ajuste en este dominio, aunque sin garantías de calidad al no haber benchmarks.
- Demostración de flujos de fine-tuning con Unsloth: sirve como ejemplo reproducible de cómo ajustar un modelo Qwen2.5-0.5B en 4 bits y exportarlo en FP16 para quienes aprenden técnicas de entrenamiento eficiente.
- Pruebas de integración con transformers y text-generation-inference: al estar etiquetado como compatible con endpoints, puede usarse para validar pipelines de despliegue en entornos de desarrollo.
- Generación de texto en entornos con recursos muy limitados: con 0,5 mil millones de parámetros, cabe en GPUs de consumo y permite experimentar en portátiles o instancias pequeñas.
- Evaluación comparativa de modelos pequeños: útil como línea base en estudios sobre el impacto del fine-tuning en modelos de menos de 1B de parámetros.
- Chatbot experimental de bajo coste: para demos internas en inglés donde la latencia y el coste importan más que la precisión, aunque con expectativas moderadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 1,5 y 2,5 GB según longitud de contexto y batch.
- VRAM estimada en cuantización 4 bits: alrededor de 0,3-0,5 GB para los pesos, con un total práctico de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe holgadamente en GPU de consumo, incluidas integradas con memoria compartida suficiente.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversión a GGUF).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera baja latencia (decenas de tokens por segundo en GPU de consumo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| somaia-rasmy/qwen-emotion-demo | 494M | no documentado (base: 32.768) | apache-2.0 | Hugging Face, 0 descargas | Fine-tuning comunitario sin benchmarks |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | apache-2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 | apache-2.0 | Hugging Face | Mayor capacidad, mismos requisitos moderados |
| SmolLM2-360M-Instruct | 360M | 8.192 | apache-2.0 | Hugging Face | Alternativa pequeña de Hugging Face |

La comparación directa con el modelo base es la más relevante: qwen-emotion-demo no aporta mejoras documentadas frente a Qwen2.5-0.5B-Instruct y carece de evaluación pública, por lo que en la práctica el modelo base oficial resulta más fiable para uso general.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del corpus original, agravados por un ajuste fino no auditado.
- Riesgo de alucinación: alto, típico de modelos de 0,5B de parámetros, especialmente en tareas de razonamiento y hechos.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no se especifica en la model card y podría haberse reducido durante el ajuste.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el dataset de ajuste, lo que introduce riesgo legal si el corpus tuviera restricciones no declaradas.
- Caveat para producción: sin benchmarks, sin descargas y con documentación mínima, no es recomendable para entornos productivos; úsese solo con fines experimentales o educativos.
- El proceso de entrenamiento (LoRA/QLoRA, hiperparámetros, dataset) no está documentado, lo que impide reproducir o auditar el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/somaia-rasmy/qwen-emotion-demo
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit
- Qwen2.5-0.5B-Instruct oficial: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
