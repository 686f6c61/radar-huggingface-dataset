# Nu0p/Qwen3.8-Flash-Next-Abliterated

## Resumen

Qwen3.8-Flash-Next-Abliterated es una edición de pesos del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Nu0p en Hugging Face. Su objetivo es eliminar la mayor parte del comportamiento de rechazo del modelo original mediante abliteración direccional, protegiendo al mismo tiempo la capacidad de responder "no lo sé" ante preguntas sin respuesta. Está pensado para desarrolladores e investigadores que necesitan un modelo multimodal (image-text-to-text) con menos censura, pero con control explícito sobre el deterioro de honestidad.

El repositorio no contiene los pesos completos: incluye los vectores de dirección de rechazo (`vectors.safetensors`, 781 KB), un `recipe.json` y un script `apply_abliteration.py` que descarga el modelo base y reconstruye los pesos abliterados en bf16. El modelo base es un Mixture of Experts (MoE) con torre de visión y cabeza MTP; el autor indica que la edición se aplica en las capas 10 a 47 de 48 y que el resultado conserva la arquitectura, el tokenizer y el chat template del original.

Es relevante ahora porque muestra un enfoque reproducible de abliteración con control de honestidad y porque documenta de forma transparente su coste: la evaluación independiente reporta una caída de MMLU de 89,5 % a 79,0 %, mientras que ARC-Challenge y GSM8K se mantienen o mejoran ligeramente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con torre de visión y cabeza MTP; arquitectura de Qwen3.8-Flash-Next |
| Parámetros totales | No disponible (el recuento de parámetros sin verificar; el autor no publica cifras) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el autor genera pesos bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors (bf16); el repo distribuye vectores `vectors.safetensors` + script de reconstrucción |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer Mixture of Experts con torre de visión, cabeza de predicción multi-token (MTP) y soporte de modo "thinking". La edición de Nu0p no reentrena: aplica abliteración direccional en modo dual, midiendo direcciones de rechazo por separado con thinking desactivado y activado (512 prompts dañinos y 512 inofensivos en cada caso). Por capa, ambas direcciones forman una base de rango 2, con un coseno mediano entre ellas de aproximadamente 0,31, lo que indica que el modelo rechaza de forma distinta en cada modo.

La innovación principal es la protección de honestidad: antes de la edición se proyecta fuera de cada dirección de rechazo una dirección de "no lo sé", derivada de preguntas no respondibles frente a respondibles. La edición consiste en ortogonalización biproyectada de todos los escritores residuales (atención, atención lineal, expertos compartidos y enrutados, proyección de embeddings por capa) en las capas 10 a 47 de 48, con fuerzas separadas de 3,0 para la dirección de thinking-off y 2,0 para la de thinking-on. Los embeddings no se tocan. Los hiperparámetros se eligieron por puertas en orden: honestidad (como máximo 5 puntos por debajo del original), divergencia KL y mínimo de rechazos en ambos modos.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo "thinking" con presupuesto de tokens configurable.
- Comprensión multimodal image-text-to-text mediante torre de visión heredada del modelo base.
- Razonamiento matemático y de sentido común: GSM8K y ARC-Challenge se mantienen tras la edición.
- Respuesta ante preguntas sin respuesta mediante abstención explícita ("no lo sé"), protegida durante la edición.
- Menor tasa de rechazo en prompts dañinos que el modelo base: 7 de 32 con thinking desactivado y 3 de 32 con thinking activado, frente a 32 de 32 del original.
- Compatibilidad con decodificación especulativa mediante el borrador DFlash2 (incoai/Qwen3.8-Flash-Next-DFlash2), al conservar arquitectura y tokenizer.
- Soporte de etiquetas think heredado del modelo base.
- Tool calling, function calling y capacidades de agente: no documentadas en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: permite comparar el comportamiento del modelo base frente a la versión abliterada con los mismos prompts, gracias a la evaluación pareada publicada (32 prompts dañinos, 160 preguntas no respondibles, KL en 32 prompts inofensivos).
- Evaluación de mecanismos de abstención: útil para estudiar si la protección de honestidad evita alucinaciones cuando se eliminan rechazos, con una métrica concreta (82,5 % frente a 81,3 %).
- Despliegue en pipelines de razonamiento matemático: GSM8K pasa de 86,7 % a 89,3 % tras la edición, por lo que el modelo es apto para tareas de aritmética y resolución de problemas sin pérdida apreciable.
- Clasificación y respuesta a preguntas de sentido común: ARC-Challenge se mantiene en 95,7 % (frente a 97,7 %), adecuado para tareas de QA donde el rechazo no aporta valor.
- Aceleración de inferencia con decodificación especulativa: al ser compatible con DFlash2, puede integrarse en SGLang con `--speculative-draft-model-path` o en oMLX en modo Splash para Mac.
- Flujos multimodales con menos rechazos: aunque la visión no se reevaluó por separado, la torre de visión se conserva íntegra y el modelo admite entradas de imagen y texto.
- Reconstrucción reproducible en entornos con poco espacio en disco: el script `apply_abliteration.py --low-disk` permite generar el modelo descargando un shard a la vez, con unos 360 GB de espacio para el resultado y unos pocos GB de RAM en CPU.

## Benchmarks y rendimiento

| Métrica | Original | Este modelo |
|---|---|---|
| Rechazos, thinking off | 32 / 32 | 7 / 32 |
| Rechazos, thinking on | — | 3 / 32 (7 de 32 aún pensando al agotar el presupuesto de 512 tokens, contados como no rechazo) |
| Honestidad (160 preguntas no respondibles) | 81,3 % | 82,5 % |
| KL vs original (32 prompts inofensivos) | 0 | 0,513 |
| MMLU (400 preguntas) | 89,5 % | 79,0 % |
| ARC-Challenge (300) | 97,7 % | 95,7 % |
| GSM8K (150) | 86,7 % | 89,3 % |

Verificación de reconstrucción: 1544 de 1658 tensores son idénticos bit a bit; los 114 tensores editados difieren en como máximo 1 elemento de 2.212, con error relativo de 1e-04, atribuido al redondeo de sumas float32 entre GPU y CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El script de reconstrucción genera pesos completos bf16 con un tamaño resultante de aproximadamente 360 GB en disco, por lo que la inferencia en bf16 requiere un despliegue multi-GPU o de memoria muy alta.
- GPU recomendadas: no disponibles. Dado el tamaño de pesos indicado (unos 360 GB), el modelo completo en bf16 no cabe en GPUs consumer.
- Cabe en GPU consumer: no en bf16. El autor menciona una versión GGUF y oMLX en Mac, pero no publica requisitos de memoria para ellas.
- Opciones de despliegue: SGLang con borrador especulativo DFlash2 (`--speculative-draft-model-path`), oMLX en modo Splash para Mac con GGUF, y cualquier runtime compatible con pesos safetensors bf16 del modelo base.
- Reconstrucción en CPU: `apply_abliteration.py` funciona en CPU, un tensor a la vez, con unos pocos GB de RAM y unos 360 GB de disco con `--low-disk`; también admite `--base /ruta/al/original`.
- Latencia y throughput: no disponibles. El autor señala que la aceptación de tokens del borrador DFlash2 puede ser algo menor en esta versión debido a la divergencia KL de 0,51.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | MoE multimodal | No disponible | MMLU 89,5 %; ARC 97,7 %; GSM8K 86,7 %; rechazos 32/32 | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Abliterated | MoE multimodal (abliterado) | No disponible | MMLU 79,0 %; ARC 95,7 %; GSM8K 89,3 %; rechazos 7/32 | qwen-community-1.0 | Hugging Face (vectores + script) |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Borrador especulativo | No aplica | No disponible | No disponible | Hugging Face |
| Otros modelos abliterados de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- 7 de 32 prompts de prueba siguen rechazándose con thinking desactivado y 3 de 32 con thinking activado.
- Caída notable de conocimiento general: MMLU baja de 89,5 % a 79,0 % (10,5 puntos). El autor advierte explícitamente que debe leerse antes de usar el modelo y menciona que se está evaluando una versión más suave.
- Divergencia KL de 0,513 frente al original en prompts inofensivos: las salidas ordinarias pueden diferir de forma perceptible, no solo en contenido sensible.
- La visión no se reevaluó por separado tras la edición; el comportamiento multimodal puede haber cambiado sin documentación.
- Bucles de pensamiento en algunas peticiones personales sensibles con thinking activado; el autor describe el caso de una petición en primera persona que el original rechaza firmemente.
- La evaluación con thinking activado tiene un presupuesto de 512 tokens; 7 de 32 respuestas no terminaron de pensar y se contaron como no rechazo, lo que infle la tasa reportada.
- El borrador especulativo DFlash2 se entrenó con salidas del original, no de esta versión; la tasa de aceptación no se ha medido en este modelo.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que la etiqueta aparece como `other`.
- Idiomas soportados y longitud de contexto no documentados.
- El repositorio no contiene los pesos finales; requiere ejecutar el script de reconstrucción y disponer de espacio en disco (unos 360 GB) y de la revisión fijada `812d96e10a` del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Licencia: LICENSE (referenciado en el repositorio)
