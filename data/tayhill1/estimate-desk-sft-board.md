# Tayhill1/estimate-desk-sft-board

## Resumen

Estimate Desk SFT Board es un ajuste supervisado (SFT) del modelo SmolLM3-3B de Hugging Face, desarrollado por el usuario Tayhill1 en el contexto del curso Smol. Se trata de un modelo de 3B parámetros especializado en una tarea muy acotada: seleccionar una herramienta de cálculo de presupuestos (quote calculator) cuando se dispone de cantidad y precio unitario, o bien solicitar mediante JSON la entrada que falta. El modelo emite un único objeto JSON y nunca ejecuta una orden.

El modelo parte de SmolLM3-3B, un transformer decoder-only con una ventana de contexto amplia (el config fija una base rotatoria de 5.000.000), y ha sido ajustado con 640 peticiones sintéticas originales usando pérdida de next-token solo sobre la completación y LoRA sobre las proyecciones query y value. El resultado es un checkpoint merged que preserva pesos, vocabulario, tokens especiales y plantilla de chat del modelo base.

Su relevancia es fundamentalmente didáctica y experimental: demuestra cómo un ajuste LoRA ligero puede llevar a un modelo pequeño a un rendimiento casi perfecto en una tarea estructurada de tool calling, pasando de 79/128 a 124/128 acciones exactas en la evaluación local. No está pensado para producción general ni para razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3-3B), ajuste LoRA merged |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion (config con base rotatoria 5.000.000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en la ficha de Hugging Face; el modelo base declara Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste del transformer decoder-only SmolLM3-3B. El entrenamiento emplea LoRA sobre las proyecciones query y value con rank 16 y alpha 32, batch size 8, 80 actualizaciones, learning rate pico de 2e-4 y semilla 331. La pérdida es next-token solo sobre la completación (completion-only), con 640 peticiones sintéticas originales. La entrada usa una instrucción de sistema fija y la plantilla non-thinking del modelo upstream (es decir, sin etiquetas think).

El checkpoint resultante es una copia standalone merged para el proyecto supervisado del curso Smol. La configuración incluye tanto los campos actuales como los antiguos de Transformers para BF16 y la base rotatoria de 5.000.000. El tokenizer usa el nombre portable PreTrainedTokenizerFast. El entrenamiento se ejecutó en CUDA con bfloat16. Existe además un adaptador DPO comparado por separado, que no mejoró los aciertos exactos respecto al SFT.

## Capacidades

- Generación de un único objeto JSON como salida estructurada.
- Selección de herramienta de cálculo de presupuesto (`estimate`) cuando hay cantidad y precio unitario.
- Solicitud de aclaración (`clarify`) indicando el campo que falta (`quantity`, `unit_price` o `both`).
- Tool calling restringido a un esquema fijo de dos herramientas.
- Manejo de correcciones: se le indica que ignore números de referencia y use la última corrección.
- Procesamiento de tipos de petición directos, con distractores, sin precio, sin cantidad, invertidos y con precio o cantidad corregidos.
- No soporta visión, audio, matemáticas abiertas ni razonamiento multi-paso general.
- Capacidad multilingüe limitada al inglés (el texto no inglés queda fuera de alcance).

## Casos de uso

- Prototipado de asistentes de presupuestación: el modelo convierte una frase en inglés con cantidad y precio en un JSON `{"name":"estimate","arguments":{"quantity":N,"unit_price":P}}` que un backend puede validar y ejecutar.
- Extracción de entidades numéricas controlada: en un pipeline de cotización, se usa como primer paso para parsear cantidad y precio unitario antes de aplicar reglas de negocio.
- Detección de datos faltantes: cuando el usuario no indica cantidad o precio, el modelo emite `clarify` con el campo ausente, lo que permite generar preguntas de seguimiento automáticas.
- Docencia y experimentación con SFT y LoRA: sirve como ejemplo reproducible de cómo ajustar un modelo de 3B con 640 ejemplos sintéticos y medir acciones exactas en un conjunto fijo de 128 prompts.
- Evaluación de pipelines de tool calling: al emitir JSON estricto, es útil para probar validadores de esquema, parsers y sistemas de corrección de errores.
- Manejo de correcciones en conversación: con la instrucción adecuada, el modelo prioriza la última corrección de cantidad o precio, útil en flujos de edición de pedidos.
- No es adecuado para atención al cliente abierta, generación de código en producción ni razonamiento matemático general.

## Benchmarks y rendimiento

Evaluación local sobre 128 prompts sintéticos con familias de ítems y redacciones no vistas, generación greedy limitada a 48 tokens nuevos, éxito solo si el objeto parseado es correcto en tipos y valores.

| Checkpoint | Accion exacta | Herramienta correcta | Esquema valido |
| --- | ---: | ---: | ---: |
| Modelo de instrucción sin adaptar | 79/128 | 96/128 | 120/128 |
| Adaptador supervisado | 124/128 | 128/128 | 128/128 |
| Adaptador DPO seleccionado | 124/128 | 128/128 | 128/128 |
| Este merged | 124/128 | 128/128 | 128/128 |

| Tipo de peticion | Este merged, exacto |
| --- | ---: |
| direct | 16/16 |
| distractor | 16/16 |
| neither | 16/16 |
| no price | 16/16 |
| no quantity | 16/16 |
| reverse | 16/16 |
| revised price | 16/16 |
| revised quantity | 12/16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica que una entrada en leaderboard requiere una evaluación separada en GSM8K y no reclama ninguna puntuación alojada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3B en BF16 se requiere en torno a 6-7 GB de pesos, y algo más con overhead de activaciones y caché KV. No se han publicado cifras por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un modelo de 3B en BF16 cabe en GPUs consumer con 8-12 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090); en A100/H100 sobra capacidad.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más en BF16; con cuantización a 4 bits cabría en GPUs de 4-6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (probado con Transformers 5.17.0, PyTorch 2.14.1 y PEFT 0.22.0 en Linux). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación se limita a 48 tokens nuevos en la evaluación, lo que sugiere respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Estimate Desk SFT Board | 3B | no disponible | Tool calling JSON acotado | no disponible (base Apache-2.0) | Hugging Face, 0 descargas |
| SmolLM3-3B (base) | 3B | no disponible | Generación general | Apache-2.0 | Hugging Face |
| Adaptador DPO del mismo proyecto | 3B | no disponible | Tool calling JSON acotado | no disponible | Referenciado en la model card |

La comparación con otros modelos de la misma categoría (tool calling estructurado a pequeña escala) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: solo cantidades enteras positivas y precios unitarios en dólares enteros. Precios con céntimos, descuentos, unidades de medida, impuestos, texto no inglés y múltiples productos quedan fuera de alcance.
- Fallo documentado: en 4 de 16 casos de cantidad revisada el modelo devuelve cantidad 1 en lugar del valor corregido (ejemplo: pedido cambiado de 50 a 35 con precio 43). Hay que contrastar las correcciones con el texto fuente.
- El DPO no mejoró los aciertos exactos respecto al SFT.
- La evaluación usa 128 prompts sintéticos con repetición de redacciones dentro de familias, por lo que es menos diversa que 128 peticiones reales independientes.
- Riesgo de alucinación en valores numéricos y en la elección de herramienta fuera del dominio entrenado.
- Solo inglés; no se garantiza comportamiento en otros idiomas.
- Licencia no indicada en la ficha de Hugging Face; el modelo base declara Apache-2.0 y se incluye copia de licencia upstream y aviso de cambios. Verificar antes de uso comercial.
- No ejecuta órdenes: solo emite JSON; cualquier acción debe validarse y ejecutarse en un sistema externo.
- No se reclama puntuación de leaderboard ni crédito de curso; es un modelo didáctico.
- Compatibilidad de entorno sensible: probado con versiones concretas de Transformers, PyTorch y PEFT; usar la misma revisión fijada en evaluación y envío.

## Enlaces

- Hugging Face: https://huggingface.co/Tayhill1/estimate-desk-sft-board
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B/tree/a07cc9a04f16550a088caea529712d1d335b0ac1
- Repositorio de recetas del autor: scripts en `recipe/` y `metrics.json` dentro del repositorio del modelo (no se proporciona URL externa)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
