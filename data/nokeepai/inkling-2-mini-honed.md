# nokeepai/Inkling-2-Mini-Honed

## Resumen

Inkling-2-Mini-Honed es un ajuste fino (finetune) del modelo de razonamiento multimodal Inkling-2-Mini de Thinking Machines Lab, desarrollado por nokeepai. El modelo base toma texto e imágenes y "piensa" de forma privada antes de responder; esta variante se entrena para reducir el sobrepensamiento (over-thinking), producir razonamiento más corto y decisivo, y escribir código en lugar de limitarse a describirlo.

La arquitectura es un transformer de tipo Mixture-of-Experts (MoE) según las etiquetas del repositorio, con pipeline image-text-to-text y soporte conversacional en inglés. El repositorio ocupa 39.7 GB e incluye pesos en formato safetensors con cuantización de 8 bits mediante ModelOpt. La licencia es Apache 2.0.

Su relevancia actual radica en que ofrece una alternativa "drop-in" al modelo original: misma arquitectura, archivos y plantilla de chat, por lo que cualquier infraestructura que ejecute Inkling-2-Mini puede ejecutar esta variante. Está orientada a agentes y trabajo multi-turno, donde el modelo completa depuración multi-paso en lugar de estancarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), etiqueta `inkling2_loop` |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (las sesiones de agente evaluadas llegan a 110k tokens) |
| Tipos de cuantización | 8-bit (ModelOpt); el autor menciona archivos GGUF comprimidos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo de razonamiento multimodal de pesos abiertos que procesa texto e imágenes y genera razonamiento privado antes de la respuesta. La arquitectura es MoE según las etiquetas del repositorio, aunque no se detallan el número de parámetros totales ni los activos por token.

El ajuste fino de nokeepai consiste en un paso adicional de entrenamiento denominado "Prime add-on": un adaptador LoRA entrenado únicamente sobre tareas inocuas (harmless tasks), sin modificar el resto del modelo. La versión v1.1 del add-on se entrenó 20 pasos más con el objetivo específico de reducir bucles (loops), es decir, repeticiones de fragmentos de razonamiento o llamadas repetidas a la misma herramienta con los mismos argumentos. Los bucles se atribuyen al modelo base, no a los archivos GGUF comprimidos, y persisten en los pesos de precisión completa. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" privado antes de responder.
- Comprensión de imágenes (pipeline image-text-to-text).
- Generación de código: el ajuste busca que escriba código en lugar de solo hablar de él.
- Soporte de tool calling / function calling, con evaluación específica en sesiones de agente largas.
- Razonamiento multi-paso y uso en agentes multi-turno.
- Capacidad conversacional con plantilla de chat compatible con el modelo base.
- Capacidades multilingües: limitadas al inglés según la model card.
- Sin modo "uncensored": mantiene las negativas del modelo original.

## Casos de uso

- Agentes de depuración multi-paso: el modelo completa tareas de debugging con herramientas en sesiones largas (30k, 80k y 110k tokens) en lugar de estancarse, lo que lo hace adecuado para agentes autónomos de ingeniería.
- Generación de código en producción: al escribir código en vez de solo describirlo, puede integrarse en pipelines que requieren parches o scripts funcionales.
- Asistentes de arquitectura y planes de build: el ajuste reduce los bucles en prompts de arquitectura y planes de construcción, escenarios donde el modelo base fallaba.
- Atención al cliente automatizada: soporta conversaciones multi-turno con contexto largo, aunque limitado al inglés.
- Análisis de capturas o diagramas técnicos: al aceptar entrada de imagen, puede interpretar diagramas de arquitectura o capturas de errores junto con texto.
- Sustitución directa en infraestructuras existentes: al compartir arquitectura, archivos y plantilla de chat con Inkling-2-Mini, permite desplegarse sin cambios en cualquier stack que ya ejecute el original.
- Evaluación de razonamiento controlado: útil para experimentos que comparan tasas de bucle y longitud de razonamiento entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas propias de tasa de bucles (loops) comparando v1.0 y v1.1:

| Comprobación | Prime v1.0 | Prime v1.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts held-out, temperatura 0.6 | 1.6% [0.8, 2.9] | 0.8% [0.3, 1.8] | -0.8 [-1.9, +0.2] | 640 |
| Prompts held-out, temperatura 1.0 | 1.2% [0.6, 2.5] | 0.2% [0.0, 0.9] | -1.1 [-2.0, -0.3] | 640 |
| Prompts held-out propensos a bucles, ambas temperaturas | 19.3% [12.4, 28.8] | 4.5% [1.8, 11.1] | -14.8 [-23.9, -6.8] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 5.6% [2.2, 13.4] | 2.8% [0.8, 9.6] | -2.8 [-8.3, +2.8] | 72 |
| Sesiones de agente largas: turno con texto en bucle | 0.0% [0.0, 5.1] | 0.0% [0.0, 5.1] | +0.0 [+0.0, +0.0] | 72 |
| Sesiones de agente largas: detenido en el límite de thinking | 0.0% [0.0, 5.1] | 0.0% [0.0, 5.1] | +0.0 [+0.0, +0.0] | 72 |

Un bucle se define como una respuesta cuyo razonamiento o texto repite un fragmento de 32 palabras 3 veces, una frase de 30 palabras 20 veces, o que alcanza el límite de thinking. El autor indica que la regla de publicación exigía menos bucles en held-out y ninguna métrica de release peor que v1.0; el resultado no pasó del todo, ya que una métrica de release quedó por debajo de v1.0 más allá del ruido, y la versión se publicó con esa advertencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 39.7 GB en safetensors con cuantización de 8 bits; el tamaño exacto de los pesos no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según las etiquetas, y archivos GGUF comprimidos mencionados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Honed (este) | No disponible (MoE) | No disponible | Métricas de bucles propias; sin benchmarks estándar | Apache 2.0 | Hugging Face, 1934 descargas, 26 likes |
| thinkingmachines/Inkling-2-Mini | No disponible (MoE) | No disponible | Modelo base de referencia | No disponible | Hugging Face |
| nokeepai/Inkling-2-Mini-Prime v1.1 | No disponible (MoE) | No disponible | Tasa de bucles reducida frente a v1.0 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo genera razonamiento privado antes de responder.
- Bucles: el modelo base y esta variante pueden repetir fragmentos de razonamiento o llamadas a herramientas; v1.1 reduce la tasa pero no la elimina (0.8% en held-out a temperatura 0.6, 4.5% en prompts propensos a bucles).
- Idioma: solo inglés.
- Licencia: Apache 2.0, permite uso comercial con atribución y avisos correspondientes.
- Censura: no es "uncensored"; rechaza peticiones sensibles de forma similar al original, y v1.1 es ligeramente más cauteloso que v1.0.
- Una métrica de release quedó por debajo de v1.0 más allá del ruido; el autor lo declara explícitamente.
- Los resultados de "Everyday prompts" del run de bucles no se usaron por problemas de verificación del setup de serving.
- No se han publicado benchmarks estándar, por lo que la evaluación comparativa con otros modelos es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- API del autor: https://nokeep.ai/api?ref=hf-prime
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
