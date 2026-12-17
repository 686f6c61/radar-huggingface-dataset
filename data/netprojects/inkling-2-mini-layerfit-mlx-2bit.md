# netprojects/Inkling-2-Mini-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-LayerFit-MLX-2bit es una cuantización de precisión mixta en formato MLX del modelo Thinking Machines Inkling-2-Mini, publicada por el usuario netprojects. El modelo base es un transformer con mezcla de expertos (MoE) de tipo *looped*: 26,4 mil millones de parámetros totales con unos 3,4 mil millones activos por token, 24 capas de las que las doce centrales se ejecutan tres veces (48 pasadas de capa por token), entrada de texto e imagen y hasta 1 millón de tokens de contexto. Esta versión está pensada para Macs Apple Silicon con 16 GB de memoria, y reduce los pesos a 9,5 GB más 0,64 GB del borrador de decodificación especulativa DSpark.

La cuantización utiliza una receta por capas denominada LayerFit, que asigna a cada bloque de capas un número de bits y un tamaño de grupo distintos según su sensibilidad medida frente al modelo original. Los expertos enrutados se recuantizan desde sus valores originales NVFP4/MXFP8 a 2 o 3 bits (grupo 128), la atención va de 4 a 6 bits (grupo 64 o 128) y el codificador de visión queda en 2 bits (grupo 128). El resultado se carga en MLX-VLM estándar (0.8.1 o superior) sin runtime personalizado, con soporte de llamadas a herramientas y decodificación especulativa opcional mediante inkling2-mlx.

La relevancia de esta ficha es doble: por un lado, muestra hasta dónde se puede comprimir un MoE de 26,4B manteniendo un comportamiento razonable en tareas de matemáticas (47/50 en GSM8K con 50 preguntas), a costa de una divergencia apreciable frente al modelo original (KL 0,1066, mismo siguiente token en el 90,2 % de las posiciones); por otro, documenta un enfoque de cuantización mixta reproducible y verificable, con receta por capas publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de tipo looped (24 capas, las 12 centrales se ejecutan 3 veces; 48 pasadas de capa por token) |
| Parametros totales | 26,4 mil millones (modelo base) |
| Parametros activos | Aproximadamente 3,4 mil millones por token |
| Longitud de contexto | Hasta 1 millón de tokens |
| Tipos de cuantizacion | MLX affine de precisión mixta por capas (LayerFit): expertos 2-3 bits (grupo 128), atención 4-6 bits (grupo 64 o 128), embeddings 4 bits (grupo 128), capa de salida 4 bits (grupo 64), codificador de visión 2 bits (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), con borrador de decodificación especulativa DSpark en `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, desarrollado por Thinking Machines, emplea una arquitectura de mezcla de expertos con reutilización de capas: de las 24 capas totales, las doce intermedias se ejecutan tres veces por token, lo que da 48 pasadas de capa y explica que, con 26,4B parámetros totales, solo unos 3,4B estén activos en cada paso. El modelo acepta texto e imagen y soporta contextos de hasta 1 millón de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta publicación concreta no es un modelo entrenado desde cero, sino una cuantización MLX del modelo base (revisión `6e7c824`) realizada con la receta LayerFit. El proceso parte de los expertos enrutados en sus valores originales NVFP4/MXFP8 y los recuantiza a 2 o 3 bits según la capa: los expertos enrutados de las capas 0-5, 14 y 19 quedan en 2 bits (grupo 128) y los de las capas 20-23 en 3 bits (grupo 128); en las capas 6-13 y 15-17 las proyecciones gate y down van a 3 bits y la proyección up a 2 bits, salvo la capa 9, donde las tres son de 3 bits; la capa 18 queda en 2 bits con proyecciones down de 3 bits. La atención se cuantiza a 6 bits (grupo 64) en las capas 6-8 y 12, a 5 bits (grupo 64) en las capas 9-11 y 13-17 y a 4 bits (grupo 128) en las capas 0-5 y 18-23. La receta completa está en `quant-recipe.json`. Como innovación técnica destacable, el paquete incluye el borrador DSpark de decodificación especulativa (`mtp.safetensors`, 0,64 GB) y el codificador de visión, lo que permite acelerar la generación con inkling2-mlx v0.2.9 de forma opcional.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think) heredado del modelo base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con codificador de visión incluido en el paquete, aunque cuantizado a 2 bits.
- Llamadas a herramientas y funciones (tool calling), compatibles con MLX-VLM 0.8.1 o superior desde PyPI.
- Decodificación especulativa mediante el borrador DSpark incluido, opcional y compatible con inkling2-mlx v0.2.9.
- Contexto largo de hasta 1 millón de tokens en el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Matemáticas: el modelo cuantizado obtiene 47/50 en GSM8K (50 preguntas), según la model card.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 9,5 GB de pesos más 0,64 GB de borrador, por lo que puede ejecutarse en un MacBook con 16 GB de memoria unificada usando MLX-VLM estándar, con la advertencia de cerrar otras aplicaciones y limitar el prompt a unos pocos miles de tokens.
- Atención al cliente automatizada: el modelo base soporta hasta 1 millón de tokens de contexto, lo que permite mantener conversaciones multi-turno con historial largo y documentos adjuntos; en esta cuantización el contexto práctico queda limitado por la memoria del equipo, pero sigue siendo adecuado para hilos extensos en local.
- Automatización de agentes con tool calling: al soportar llamadas a herramientas en MLX-VLM 0.8.1 o superior, puede integrarse en flujos de agente que consulten APIs, ejecuten búsquedas o manipulen archivos en un entorno local sin enviar datos a la nube.
- Análisis de imágenes en local: el codificador de visión incluido permite responder preguntas sobre imágenes; la cuantización a 2 bits reduce la exactitud (en la comprobación de visión el modelo acertó colores y posiciones pero confundió un círculo con un óvalo), por lo que es adecuado para tareas descriptivas gruesas y no para lectura precisa de detalles.
- Prototipado de investigación sobre cuantización: la receta LayerFit por capas y las métricas publicadas (KL 0,1066, coincidencia de siguiente token del 90,2 %) permiten reproducir y comparar estrategias de compresión en un MoE looped sin necesidad de GPUs dedicadas.
- Generación de código asistida en local: el modelo base es conversacional y soporta tool calling, por lo que puede usarse en editores o scripts que invoquen herramientas de compilación y pruebas; la cuantización de 2 bits introduce divergencia frente al original, así que conviene validar la salida en tareas críticas.
- Evaluación comparativa de builds: la model card publica una tabla de cinco builds (2, 2.5, 3, 4 y 4/8 bits) con tamaño, KL, coincidencia de siguiente token y puntuación en GSM8K, lo que permite elegir el equilibrio entre memoria y fidelidad para cada Mac.

## Benchmarks y rendimiento

| Metrica | 2-bit (esta build) | 2.5-bit | 3-bit | 4-bit | 4/8-bit |
|---|---|---|---|---|---|
| Tamano de pesos | 9,5 GB + 0,64 GB borrador | 10,8 GB + 0,64 GB | 14,1 GB + 0,64 GB | 16,5 GB + 0,64 GB | 19,5 GB + 0,64 GB |
| Mismo siguiente token que el codigo de Thinking Machines | 90,2 % | 91,0 % | 95,9 % | 98,6 % | 98,4 % |
| KL frente al codigo de Thinking Machines | 0,1066 | 0,0656 | 0,0157 | 0,0023 | 0,0018 |
| GSM8K (50 preguntas) | 47/50 | 46/50 | 48/50 | 48/50 | 47/50 |
| Memoria pico con prompt de 8K tokens | 17,05 GB | 18,25 GB | 21,4 GB | 23,6 GB | 27,8 GB |

La referencia "codigo de Thinking Machines" es su implementación en Transformers de Inkling 2 Mini ejecutada sobre los pesos originales. Según la model card, en las respuestas greedy la build de 2 bits sigue al original durante los primeros 6, 10 y 5 de 24 tokens en tres pruebas, frente a 6, 14 y 24 en la build de 2,5 bits. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,5 GB de pesos más 0,64 GB de borrador; memoria pico de 17,05 GB con un prompt de 8K tokens, lo que exige un Mac de 16 GB como mínimo y en modo "stretch".
- GPU recomendadas: Apple Silicon con 16 GB de memoria unificada (objetivo de esta build); para más margen, la model card recomienda la build de 2,5 bits en Macs de 24 GB, la de 3 bits en 32 GB y la de 4 bits en 32-48 GB.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 16 GB o más; no está pensada para GPUs NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: MLX-VLM 0.8.1 o superior desde PyPI (incluye tool calls); opcionalmente inkling2-mlx v0.2.9 para decodificación especulativa más rápida; la model card menciona compatibilidad con LM Studio.
- Ajuste recomendado en 16 GB: cerrar otras aplicaciones, mantener prompts de unos pocos miles de tokens y ejecutar `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (el ajuste dura hasta reiniciar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini LayerFit MLX 2-bit (esta build) | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX safetensors | 9,5 GB, para Macs de 16 GB, KL 0,1066, GSM8K 47/50 |
| Inkling-2-Mini LayerFit MLX 2.5-bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX safetensors | 10,8 GB, para Macs de 24 GB, KL 0,0656, GSM8K 46/50 |
| Inkling-2-Mini LayerFit MLX 3-bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX safetensors | 14,1 GB, para Macs de 32 GB, KL 0,0157, GSM8K 48/50 |
| Inkling-2-Mini LayerFit MLX 4-bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX safetensors | 16,5 GB, recomendada para 32-48 GB, KL 0,0023, GSM8K 48/50 |
| Inkling-2-Mini MLX 4/8-bit | 26,4B totales, ~3,4B activos | Hasta 1M tokens | Apache 2.0 | MLX safetensors | 19,5 GB, para 64 GB o más, menor error, KL 0,0018, GSM8K 47/50 |

La comparativa se limita a las distintas builds del mismo modelo base publicadas por netprojects, ya que en la información disponible no se describen modelos alternativos de otros autores con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantización de 2 bits introduce una divergencia notable frente al modelo original: KL de 0,1066 y coincidencia de siguiente token del 90,2 %, con respuestas greedy que solo siguen al original durante los primeros 6, 10 y 5 de 24 tokens en tres pruebas.
- El codificador de visión está cuantizado a 2 bits, por lo que las respuestas sobre imágenes son menos exactas; en la comprobación de visión el modelo confundió un círculo con un óvalo.
- En Macs de 16 GB la build es de tipo "stretch": requiere cerrar aplicaciones, limitar el prompt a unos pocos miles de tokens y ampliar el límite de memoria cableada de la GPU; con prompts de 8K tokens la memoria pico llega a 17,05 GB, por encima de los 16 GB nominales.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base en la documentación proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual para esta cuantización; la divergencia frente al original sugiere precaución en tareas sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y de la receta LayerFit antes de redistribuir.
- El modelo está orientado a Apple Silicon y al runtime MLX; no es directamente desplegable en GPUs NVIDIA ni en servidores con vLLM o TGI sin conversión adicional.
- El recuento de parámetros del repositorio figura como no verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- La build está etiquetada como 4-bit en los tags de Hugging Face pese a ser una cuantización mixta de 2 bits en la mayoría de bloques; conviene guiarse por la receta y la model card, no por la etiqueta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio de inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Listado de builds de netprojects: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
