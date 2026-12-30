# VixoStudio/WinLLM-Ember-2.0-GGUF

## Resumen

WinLLM Ember 2.0 es un modelo de lenguaje de 0,5B parámetros publicado por VixoStudio en el Hub de Hugging Face, distribuido en formato GGUF cuantizado en Q4_0 para su ejecución local con llama.cpp y runners compatibles. Deriva de `huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3`, una versión "abliterada" de la Instruct de Qwen2.5, y surge de un pipeline propio del autor (QLoRA, fusión de pesos y cuantización GGUF) sobre una mezcla de datos WinLLM de 5.474 ejemplos.

El modelo está concebido como asistente conversacional local y privado, sin rechazos plantilla ni disclaimers, con soporte declarado de ruso e inglés y respuestas orientadas a matemáticas, física, química, idiomas, historia y programación. Su interés práctico no está en capacidades frontera, sino en su tamaño extremo: 352.160.032 bytes en un único archivo GGUF que puede correr en CPU o en GPU de gama de entrada con 2–3 GB de RAM.

Se trata de un lanzamiento muy reciente (30 de diciembre de 2026) con 0 descargas y 0 likes, licencia Apache-2.0 y contexto limitado a 1.024 tokens por defecto (máximo 2.048). El propio autor advierte en sus notas de versión que la base de 0,5B sigue siendo débil en razonamiento largo y propensa a repeticiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen2.5 (decodificador denso), según el modelo base declarado |
| Parámetros totales | 494.032.768 (metadatos del Hub); ~0,5B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens por defecto; máximo 2.048 |
| Tipos de cuantización | Q4_0 (GGUF) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo principal `WinLLM-Ember-2.0-Q4_0.gguf`, 335,85 MiB / 352.160.032 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3`, es decir, un transformer de decodificador denso de Qwen2.5 con ~0,5B parámetros, sin mecanismos MoE ni capas de estado. Sobre esa base, VixoStudio aplica un ajuste QLoRA y posterior fusión de pesos, seguido de cuantización a GGUF Q4_0 (una única variante en el repositorio).

El ajuste se realizó sobre 5.474 ejemplos de la mezcla de datos WinLLM, con 446 pasos y 1,3 épocas, alcanzando un `eval_loss` de 1,0428 según las notas de versión del autor. No se documenta el número total de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El formato de prompt recomendado es ChatML, con soporte opcional de plantilla Jinja (`--jinja` en llama.cpp).

## Capacidades

- Generación de texto conversacional en turnos, orientada a asistente local privado.
- Respuestas declaradas en matemáticas, física, química, idiomas, historia y programación.
- Soporte multilingüe limitado a ruso e inglés; responde en el idioma del usuario según la model card.
- Estilo de respuesta sin rechazos plantilla ni avisos o disclaimers ("abliterated" en la base y ajuste posterior).
- Compatible con endpoints de tipo OpenAI vía `llama-server`.
- No se documenta soporte de tool calling, function calling, visión, audio, agentes o modo de razonamiento (`thinking`); no disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el tamaño de 352 MB en Q4_0 permite ejecutarlo con `llama-cli` o `llama-server` en portátiles modestos (2–3 GB de RAM), sin dependencia de API externa y manteniendo las conversaciones en local.
- Pruebas de integración de pipeline GGUF: útil como modelo de humo (smoke test) para validar plantillas ChatML, `--jinja`, endpoints OpenAI-compatibles y servidores de inferencia con un payload mínimo.
- Prototipado de chatbots domésticos en ruso e inglés: con contexto de 1.024 tokens cubre intercambios cortos de soporte o FAQs simples donde el coste por inferencia debe ser cero.
- Generación de respuestas breves para sistemas embebidos o Raspberry Pi: la cuantización Q4_0 y el bajo peso en disco lo hacen apto para dispositivos con poca memoria.
- Experimentación en ajuste fino ligero: al ser Apache-2.0 y 0,5B, sirve como base de partida para pruebas de QLoRA sobre dominios concretos o para comparar contra Qwen2.5-0.5B-Instruct canónico.
- Evaluación de seguridad y filtrado: por su base abliterada y la ausencia declarada de negativas plantilla, puede emplearse como caso de estudio en pipelines de moderación y benchmarking de políticas de contenido.
- Tareas educativas de motivación: ejercicios de matemáticas o física de nivel escolar en entornos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta el `eval_loss` de 1,0428 durante el ajuste, sin comparativas con MMLU, HumanEval, GSM8K u otras métricas.

## Requisitos de hardware

- VRAM/RAM estimada: 2–3 GB de RAM para inferencia en Q4_0 según el autor; el archivo pesa 335,85 MiB, por lo que cabe holgadamente en GPU de 4 GB o incluso 2 GB si se libera el contexto.
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060 y superiores) puede descargar todas las capas con `-ngl auto`; A100, H100 o RTX 4090 no son necesarias y el rendimiento quedará limitado por el tamaño minúsculo del modelo (overhead de kernel más que cómputo).
- Cabe en CPU pura: sí, es una de sus principales ventajas.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), cualquier runner compatible con GGUF (Ollama, LM Studio, Jan, KoboldCpp). vLLM y TGI no se mencionan en la documentación y requerirían conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización disponible | Idiomas | Licencia |
|---|---|---|---|---|---|
| WinLLM-Ember-2.0-GGUF | ~0,5B (494 M) | 1.024 (máx. 2.048) | Q4_0 (GGUF) | ru, en | Apache-2.0 |
| huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3 | ~0,5B | 32.768 (según familia Qwen2.5) | no disponible en esta ficha | no disponible | Apache-2.0 (base declarada) |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 | múltiples (según repo original) | multilingüe (29+ idiomas) | Apache-2.0 |
| WinLLM Spark / Pulse | no disponible | no disponible | no disponible | ru, en | no disponible |

Nota: los datos del modelo base se indican como referencia general de la familia Qwen2.5; en el repositorio consultado del base no se detallan cuantizaciones ni idiomas alternativos. WinLLM Spark y WinLLM Pulse se mencionan en las notas del autor como alternativas recomendadas para tareas complejas, sin especificaciones publicadas en esta información.

## Limitaciones y advertencias

- Tamaño de 0,5B: el propio autor advierte de debilidad en razonamiento largo y tendencia a repeticiones; apto solo para tareas simples.
- Contexto efectivo muy corto: 1.024 tokens por defecto y 2.048 como máximo, drásticamente inferior al contexto de 32.768 de la familia Qwen2.5 original.
- Riesgo de alucinación alto típico de modelos de este tamaño; verificar cualquier dato factual, cita o cálculo antes de usarlo.
- Base "abliterada": el ajuste previo elimina rechazos plantilla, por lo que el modelo puede generar contenido inapropiado o inexacto; responsabilidad de moderación recae en el usuario.
- Idiomas limitados a ruso e inglés; estabilidad desconocida en otros idiomas; el propio README admite "inestabilidad en idiomas raros y temas nicho" y pérdida de precisión por la cuantización Q4_0.
- Licencia Apache-2.0: permite uso comercial y redistribución con aviso de copyright y licencia; no hay restricciones adicionales documentadas, aunque la model card menciona condiciones de Gemma para modelos de esa familia (no aplicable aquí).
- Repositorio nuevo con 0 descargas y 0 likes: sin validación comunitaria ni tests reproducibles; peso de archivos incluye la responsabilidad de verificar el SHA-256 publicado (`8e871ef1…0d19`) antes de ejecutar.
- No sirve como asesoramiento médico, legal ni financiero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Ember-2.0-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3
- Ejecución con llama.cpp: https://github.com/ggml-org/llama.cpp (runner recomendado en la model card)
- No se han encontrado en la información disponible papers, blogs, demos ni releases adicionales del autor.
