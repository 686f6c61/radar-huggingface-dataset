# samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT

## Resumen

Muse-Glimmer-1.5-30B-Basalt-INT es una conversión cuantizada del modelo base Muse-Glimmer-1.5-30B de Meta, publicada por el usuario samurai-hps bajo licencia Apache 2.0. Se trata de un paquete de pesos en formato Basalt (un motor de inferencia alternativo) que incluye cuantizaciones de los pesos MLP en INT8 o INT6, manteniendo las proyecciones de atención en BF16 o convirtiéndolas a INT8, junto con visión y decodificación especulativa DFlash 2.

El modelo está pensado para despliegue en GPUs Blackwell (RTX 5090 y 5070 Ti) con el motor Basalt parcheado (PR #4213), ya que la versión estable 0.11.0 no puede leer estos tipos de tensor. La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B parámetros con contexto configurado de hasta 524.288 tokens en hardware consumer de gama alta, con velocidades reportadas de hasta 130 tok/s en conversación y 478 tok/s agregados en ocho prompts de código (pack INT6-AT8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base Muse-Glimmer-1.5-30B; detalles internos no disponibles) |
| Parametros totales | 30B (según nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 524.288 tokens configurados en los benchmarks |
| Tipos de cuantizacion | INT8-ATBF16, INT8-AT8, INT6-ATBF16, INT6-AT8 (MLP en INT8/INT6; atención en BF16 o INT8; embeddings y head en BF16; escalas FP16 con 32 pesos por escala) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, número de capas, cabezas de atención, datos de entrenamiento, tokens vistos o si hubo RLHF/DPO). Lo que sí se documenta es el proceso de cuantización: las conversiones parten directamente de los pesos BF16 de Meta e incluyen visión y DFlash 2 (decodificación especulativa con ventana de 16). Los pesos MLP se cuantizan a INT8 o INT6, las proyecciones de atención se mantienen en BF16 (sufijo ATBF16) o se convierten a INT8 (sufijo AT8), y los embeddings y la cabeza de salida permanecen en BF16. Cada grupo de 32 pesos comparte una escala FP16.

La innovación técnica destacable es el uso de DFlash 2 como mecanismo de decodificación especulativa, que acelera la generación aceptando borradores de tokens. Los componentes de visión y DFlash provienen de las versiones NVFP4 del modelo base y de su asistente. El motor Basalt requiere una compilación con CMake en modo Release y con `BASALT_MODELS=museglimmer` para Blackwell.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (hasta 524.288 tokens configurados).
- Generación de código, con benchmarks internos sobre ocho prompts de código.
- Capacidades de visión (vision habilitada en los benchmarks reportados).
- Decodificación especulativa mediante DFlash 2 (ventana de 16).
- Soporte de KV cache cuantizada en INT8.
- Soporte de reparto de capas entre múltiples GPUs (`--gpu-mode split`).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Asistente de código en local: el pack INT6-AT8 alcanza 478,4 tok/s agregados en ocho prompts de código sobre RTX 5090 + 5070 Ti, lo que permite integrarlo en flujos de autocompletado y generación de parches sin depender de la nube.
- Conversación de contexto largo: con 524.288 tokens configurados y KV cache INT8, es adecuado para analizar repositorios completos, documentos extensos o historiales de conversación largos en una sola ventana.
- Procesamiento de documentos con visión: al incluir visión, puede extraer información de capturas, diagramas o páginas escaneadas dentro de pipelines de extracción de datos.
- Despliegue en estación de trabajo con dos GPUs consumer: el reparto automático de capas entre RTX 5090 y 5070 Ti permite servir el modelo en hardware de escritorio con un presupuesto energético de 575 + 300 W.
- Evaluación comparativa de cuantizaciones: los cuatro packs (INT8-ATBF16, INT8-AT8, INT6-ATBF16, INT6-AT8) permiten medir el compromiso entre tamaño en disco (28,47 a 37,17 GiB), velocidad y calidad en un mismo entorno.
- Investigación sobre decodificación especulativa: DFlash 2 con ventana de 16 y las mediciones de aceptación de borradores publicadas en el repositorio sirven para estudiar el rendimiento de técnicas especulativas en modelos de 30B.

## Benchmarks y rendimiento

Datos de velocidad publicados por el autor (RTX 5090 + 5070 Ti, 575 + 300 W, split, contexto 524.288, KV INT8, DFlash 2 ventana 16, visión activada):

| Pack | Tamano fichero (GiB) | Conversacion (tok/s) | Ocho prompts de codigo, agregado (tok/s) |
|---|---:|---:|---:|
| INT8-ATBF16 | 37,17 | 91,5 | 410,9 |
| INT8-AT8 | 33,30 | 114,1 | 456,2 |
| INT6-ATBF16 | 32,34 | 115,2 | 462,6 |
| INT6-AT8 | 28,47 | 130,4 | 478,4 |
| MXFP8 referencia | 30,14 | 119,4 | 374,8 |
| NVFP4 referencia | 17,98 | 248,4 | 807,4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor indica que el informe de calidad emparejada está en progreso.

## Requisitos de hardware

- VRAM estimada: entre 28,47 y 37,17 GiB de pesos según el pack, más espacio para activaciones y KV cache (el autor recomienda reservar margen adicional).
- GPU recomendadas: Blackwell (RTX 5090 y 5070 Ti en configuración split de dos tarjetas); el motor debe compilarse para Blackwell.
- Cabe en GPU consumer: sí, en RTX 5090 sola o en pareja RTX 5090 + 5070 Ti con reparto de capas.
- Opciones de despliegue: exclusivamente el motor Basalt parcheado (PR #4213); la versión estable 0.11.0 no lee estos tipos de tensor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91,5 a 130,4 tok/s en conversación y 410,9 a 478,4 tok/s agregados en ocho prompts de código según el pack; las cifras dependen de la aceptación de borradores y del reparto automático de capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Basalt-INT (este) | 30B | hasta 524.288 configurado | Apache 2.0 | Basalt | Cuantizado INT8/INT6, requiere motor Basalt parcheado |
| Muse-Glimmer-1.5-30B (base, BF16) | 30B | no disponible | no disponible | BF16 | Pesos originales de Meta; mayor huella de memoria |
| Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | no disponible | NVFP4 | Referencia de 17,98 GiB; 248,4 tok/s en conversación según las mediciones del autor |
| MXFP8 referencia | 30B | no disponible | no disponible | MXFP8 | Referencia de 30,14 GiB incluida en las mediciones del autor |

## Limitaciones y advertencias

- Requiere el motor Basalt parcheado (PR #4213); la versión estable 0.11.0 no es compatible con estos tipos de tensor.
- Solo se ha probado en Blackwell; no hay datos de funcionamiento en otras arquitecturas de GPU.
- No hay informe de calidad emparejada publicado: las ventajas de velocidad de INT6 frente a INT8 no están acompañadas de métricas de degradación de calidad.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: es una conversión comunitaria sin validación externa amplia.
- El modelo base es de Meta y la licencia declarada es Apache 2.0, pero no se detallan restricciones adicionales del modelo original en la información disponible.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- El contexto de 524.288 tokens está configurado en los benchmarks, pero no se documenta la ventana nativa de entrenamiento del modelo base ni su degradación en contextos extremos.
- Las velocidades reportadas dependen de la aceptación de borradores DFlash 2 y del reparto automático de capas, por lo que pueden variar en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT
- Evidencias y tests CUDA: https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT/tree/main/evidence
- Motor Basalt (rama parcheada): https://github.com/hermes-pimentel/basalt/tree/58ea1a1573bd342d53ba0aa47a7f19cfffd14ca7
- PR #4213 de Basalt: https://github.com/jesdga95/basalt/pull/4213
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
