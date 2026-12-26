# nokeepai/Inkling-2-Mini-Honed

## Resumen

Inkling-2-Mini-Honed es un ajuste fino (finetune) del modelo multimodal de razonamiento Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario nokeepai bajo el identificador `nokeepai/Inkling-2-Mini-Honed`. El modelo base acepta texto e imágenes y genera razonamiento privado antes de responder, tarea que se corresponde con el pipeline `image-text-to-text`. La arquitectura es de tipo Mixture of Experts (MoE) según las etiquetas del repositorio, y la model card describe el ajuste como un LoRA adapter entrenado sobre tareas consideradas inocuas, manteniendo la misma arquitectura, archivos y plantilla de chat que el modelo original.

La ficha pública principal de nokeepai para esta familia se presenta como «Inkling-2-Mini-Prime v1.1», una sustitución directa del modelo base pensada para agentes y trabajo multi-turno, con el objetivo declarado de reducir el «sobrepensamiento» (thinking más corto y más decidido), favorecer que escriba código en lugar de solo hablar de él y reducir bucles repetitivos. No obstante, la model card también indica que este ajuste no elimina las restricciones de seguridad del modelo original y que sigue rechazando solicitudes sensibles con una frecuencia similar (y en v1.1 ligeramente más cauta que en v1.0).

El modelo es relevante porque ilustra una tendencia de 2025-2026: ajustes finos ligeros sobre modelos de razonamiento open-weights para corregir problemas prácticos de producción (bucles en sesiones de agente, thinking excesivamente largo, llamadas repetidas a herramientas) sin cambiar el formato de pesos ni los requisitos de despliegue. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el repositorio pesa 39,7 GB y los datos concretos de tamaño de parámetros y longitud de contexto no se exponen en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal texto-imagen; tipo exacto de capas (transformer, híbrido, etc.) no disponible |
| Parametros totales | no disponible (el recuento de parámetros de la plataforma está sin verificar y no debe usarse para inferir tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona sesiones de agente evaluadas con 30k, 80k y 110k tokens, pero no declara el máximo oficial) |
| Tipos de cuantizacion | 8-bit (etiqueta `modelopt`), más GGUF comprimidos mencionados en la model card |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); también se mencionan GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Inkling-2-Mini de Thinking Machines Lab y se describe como un modelo open-weights de razonamiento multimodal que procesa texto e imágenes y genera un bloque de pensamiento privado antes de la respuesta final. Las etiquetas del repositorio indican arquitectura MoE (`moe`) y un tipo de módulo denominado `inkling2_loop`, sin más detalle técnico sobre número de expertos, dimensiones o mecanismo de atención.

El ajuste Honed se construye añadiendo un único paso de entrenamiento al modelo original: un LoRA adapter entrenado exclusivamente sobre tareas consideradas inocuas, según la model card. Para la versión v1.1, ese adapter se entrenó 20 pasos adicionales dirigidos específicamente a reducir bucles (repetición de pasajes de 32 palabras tres veces o de frases de 30 palabras veinte veces, o agotamiento del límite de thinking). No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni hiperparámetros del LoRA.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento privado (etiquetas think en el formato de chat del modelo base).
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`).
- Generación de código y resolución de problemas de depuración multi-paso.
- Soporte de tool calling y uso de herramientas en sesiones de agente largas.
- Razonamiento multi-turno con conversaciones de hasta 110k tokens en las evaluaciones del autor.
- Capacidad de escribir código ejecutable en lugar de describirlo, según el objetivo declarado del ajuste.
- Idiomas: inglés únicamente.

## Casos de uso

- Agentes de depuración de código: el ajuste está orientado a que el modelo complete tareas de debugging multi-paso en lugar de quedarse bloqueado, y la reducción de bucles v1.1 disminuye el riesgo de consumir contexto repitiendo reasoning.
- Sesiones de agente con herramientas en contextos largos: las evaluaciones del autor cubren conversaciones de 30k, 80k y 110k tokens con llamadas a herramientas, lo que lo hace adecuado para agentes con historial extenso.
- Asistentes de desarrollo integrados en IDE: la capacidad de generar código junto con tool calling permite invocar linters, ejecutar tests o consultar documentación desde el propio modelo.
- Automatización de tareas con imágenes: al aceptar entrada de imagen y texto, puede usarse para interpretar capturas de pantalla, diagramas o documentos escaneados y generar código o texto asociado.
- Pipelines de atención al cliente con contexto largo: la ventana extensa permite mantener conversaciones multi-turno con historial amplio, aunque solo en inglés.
- Evaluación de estrategias de razonamiento en investigación: el modelo permite comparar thinking corto frente a largo y medir tasas de bucles con prompts held-out y temperaturas 0.6 y 1.0, como hace el propio autor.
- Despliegue como sustitución directa del modelo base: al compartir arquitectura, archivos y plantilla de chat con Inkling-2-Mini, cualquier infraestructura que ya sirva el modelo original puede cambiar los pesos sin reconfigurar el stack.

## Benchmarks y rendimiento

La model card publica tasas de bucles (loops) comparando Prime v1.0 frente a v1.1, no benchmarks de calidad tipo MMLU o HumanEval:

| Comprobacion | Prime v1.0 | Prime v1.1 | Diferencia apareada (puntos) | n |
|---|---|---|---|---|
| Prompts held-out, temperatura 0.6 (recomendada) | 1.6% [0.8, 2.9] | 0.8% [0.3, 1.8] | -0.8 [-1.9, +0.2] | 640 |
| Prompts held-out, temperatura 1.0 | 1.2% [0.6, 2.5] | 0.2% [0.0, 0.9] | -1.1 [-2.0, -0.3] | 640 |
| Prompts held-out propensos a bucles, ambas temperaturas | 19.3% [12.4, 28.8] | 4.5% [1.8, 11.1] | -14.8 [-23.9, -6.8] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 5.6% [2.2, 13.4] | 2.8% [0.8, 9.6] | -2.8 [-8.3, +2.8] | 72 |
| Sesiones de agente largas: turno cuyo texto entra en bucle | 0.0% [0.0, 5.1] | 0.0% [0.0, 5.1] | +0.0 [+0.0, +0.0] | 72 |
| Sesiones de agente largas: detenido en el límite de thinking | 0.0% [0.0, 5.1] | 0.0% [0.0, 5.1] | +0.0 [+0.0, +0.0] | 72 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parámetros de la plataforma está sin verificar y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él. El repositorio ocupa 39,7 GB, dato que no permite estimar VRAM de forma directa.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPUs de consumo: no disponible; con pesos 8-bit y GGUF comprimidos sería desplegable en hardware de consumo solo si el tamaño real de parámetros lo permite, dato que no se ha publicado.
- Opciones de despliegue: al usar `transformers` y safetensors, es compatible con stacks estándar (vLLM, TGI, llama.cpp/Ollama mediante los GGUF mencionados). La tarjeta indica `endpoints_compatible` y etiqueta `modelopt` para cuantización 8-bit.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokeepai/Inkling-2-Mini-Honed (Prime v1.1) | no disponible (MoE) | no disponible (evaluado hasta 110k) | Tasas de bucle publicadas; sin benchmarks de calidad | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | No disponible en la información aportada | No disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es el propio modelo base, del que Honed es un finetune directo con los mismos archivos y plantilla de chat.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación aportada.
- Riesgo de alucinación: no se han publicado métricas al respecto; el modelo tiene un modo de razonamiento privado y puede generar reasoning incorrecto, por lo que requiere validación en producción.
- Bucles: v1.1 reduce la tasa de bucles (de 19,3% a 4,5% en prompts propensos a bucles), pero sigue presentándolos en algunos casos, especialmente en tareas de código, arquitectura y planes de construcción.
- Idiomas: únicamente inglés; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y redistribución de la licencia, pero conviene revisar que el modelo base Inkling-2-Mini mantenga compatibilidad de licencia para el uso derivado.
- Censura: el ajuste mantiene las restricciones del modelo original y v1.1 es ligeramente más cauta que v1.0 en solicitudes sensibles.
- Datos faltantes: no se han publicado tamaño de parámetros, contexto máximo oficial, benchmarks de calidad ni requisitos de hardware; la ficha no debe usarse para capacidades de despliegue sin verificar los pesos.
- El modelo no está disponible a través de la API de nokeep, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Página del autor: https://nokeep.ai/?ref=huggingface
- API del autor: https://nokeep.ai/api?ref=hf-prime
- X del autor: https://x.com/nokeepai
- X de colaboradores: https://x.com/nikshepsvn · https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Perfil en Hugging Face: https://huggingface.co/nokeepai
- Gráfico de tasas de bucles: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/loops_prime_v31.png
