# Xylolabs/gemma-4-12B-MLX-4bit

## Resumen

Xylolabs/gemma-4-12B-MLX-4bit es una cuantizacion a 4 bits en formato MLX de google/gemma-4-12B, el modelo multimodal de 12.000 millones de parametros de Google DeepMind dentro de la familia Gemma 4. La conversion la firma Xylolabs y esta pensada para ejecucion local en Apple Silicon mediante la libreria mlx-lm, con un peso de repositorio de 6,9 GB. El modelo base es un transformer denso con ventana de contexto de hasta 256K tokens, soporte de mas de 140 idiomas y capacidad nativa de razonamiento con modos de pensamiento configurables.

La relevancia de esta variante es practica: permite llevar a un portatil o estacion de trabajo Mac un modelo de 12B con contexto largo, function calling y razonamiento extendido, reduciendo el peso a una cuarta parte respecto al BF16. Un detalle importante es que esta conversion omite las torres de vision y audio del modelo original, de modo que aqui solo se conservan los pesos de texto: no es un modelo multimodal funcional, pese a que el modelo base si lo sea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, atencion hibrida con ventana deslizante local y atencion global) |
| Parametros totales | 12B (segun el nombre y el modelo base google/gemma-4-12B) |
| Parametros activos | No aplica (variante densa; la familia incluye tambien variantes MoE como 26B A4B) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia (el modelo base 12B pertenece a ese grupo) |
| Tipos de cuantizacion | 4-bit MLX (existe tambien una variante 8-bit del mismo autor) |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-12B, pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La arquitectura emplea un mecanismo de atencion hibrido que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE para reducir el consumo de memoria en contextos largos. La model card menciona ademas soporte nativo del rol `system` y modos de pensamiento configurables (etiquetas think).

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del base remite al informe tecnico (arXiv:2607.02770) para esos datos. Esta version concreta es una conversion de pesos a MLX con cuantizacion a 4 bits realizada por Xylolabs; segun su README, las torres de vision y audio se han omitido, por lo que el checkpoint conserva unicamente la parte de texto. El autor publica metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16: divergencia KL de 0,054240 en WikiText-2 con un 91,422% de coincidencia top-1, y 0,053412 de KL en el conjunto held-out con un 91,608% de top-1, ademas de una comprobacion de respuestas de 5/7.

## Capacidades

- Generacion de texto en mas de 140 idiomas.
- Razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Programacion y resolucion de tareas de codigo, con mejoras notables en benchmarks de coding segun la model card del base.
- Soporte nativo de function calling y flujos agenticos multi-paso.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multimodales (vision, audio, video) presentes en el modelo base pero NO disponibles en esta conversion, que omite las torres de vision y audio.

## Casos de uso

- Asistente local en Mac: ejecucion de un modelo de 12B cuantizado a 4 bits (6,9 GB) en Apple Silicon mediante mlx-lm, sin depender de la nube, para generacion de texto y razonamiento general.
- Analisis de documentos largos: el contexto de hasta 256K tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Agentes autonomos y automatizacion: el soporte nativo de function calling y el rol `system` facilitan construir agentes que invocan herramientas y encadenan pasos de razonamiento.
- Asistencia de programacion en local: generacion y revision de codigo en entornos de desarrollo sin conexion, aprovechando las mejoras en coding del modelo base.
- Prototipado e investigacion: evaluar el comportamiento de Gemma 4 12B en un portatil antes de desplegar la version completa en servidor, gracias a la fidelidad top-1 superior al 91% frente a BF16.
- Atencion al cliente multilingue: conversaciones multi-turno en mas de 140 idiomas con instrucciones de sistema persistentes para controlar el tono y las politicas.
- Procesamiento por lotes en estacion de trabajo: generacion de textos, clasificacion y extraccion de datos en pipelines locales donde la privacidad de los datos impide usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica metricas de fidelidad de cuantizacion frente a los pesos MLX BF16:

| Modelo | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,896 GB | 0,054240 | 91,422% | 0,053412 | 91,608% | 5/7 |
| Xylolabs MLX 8-bit | 12,652452 GB | 0,004048 | 97,451% | 0,003660 | 97,873% | 6/7 |

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 7-8 GB para los pesos a 4 bits (6,9 GB de checkpoint) mas overhead de contexto KV; con contexto muy largo el consumo crece de forma apreciable.
- Hardware objetivo: Apple Silicon (chips M-series) con memoria unificada de 16 GB o superior; la libreria mlx-lm solo funciona en macOS sobre Apple Silicon.
- No es directamente desplegable en GPU NVIDIA/AMD consumer con este formato: para esas plataformas habria que usar una conversion GGUF u otro runtime del modelo base.
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`), con soporte de servidor local de mlx-lm para API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-4bit | 12B | Hasta 256K (heredado del base) | MLX safetensors 4-bit | Apache 2.0 | Solo texto; 6,9 GB; requiere Apple Silicon |
| Xylolabs/gemma-4-12B-MLX-8bit | 12B | Hasta 256K | MLX safetensors 8-bit | Apache 2.0 | Misma conversion con mayor fidelidad (97,45% top-1) y 12,65 GB |
| google/gemma-4-12B | 12B | Hasta 256K | Safetensors BF16 (original) | Apache 2.0 | Modelo base multimodal completo (texto, vision, audio) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Esta conversion omite las torres de vision y audio: no puede procesar imagenes, audio ni video aunque el modelo base si pueda.
- La cuantizacion a 4 bits introduce perdida de fidelidad: la coincidencia top-1 con BF16 baja al 91,4% y la comprobacion de respuestas es de 5/7 frente a 6/7 en la version 8-bit; para tareas sensibles a la precision conviene la variante 8-bit o el modelo original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgo especificas para esta conversion.
- Dependencia de plataforma: mlx-lm solo se ejecuta en Apple Silicon; no sirve para servidores Linux con GPU NVIDIA sin reconvertir los pesos.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; el tamano de 12B proviene del nombre y del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y los terminos del modelo base de Google para obligaciones adicionales.
- No hay informacion sobre idiomas concretos evaluados en esta cuantizacion ni sobre el impacto de la cuantizacion en idiomas distintos del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
