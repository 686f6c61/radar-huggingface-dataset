# rariruluis/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2xRTX-PRO-6000-hybrid

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2xRTX-PRO-6000-hybrid es una mezcla (merge) no oficial publicada por el usuario rariruluis que combina dos checkpoints cuantizados de la familia DeepSeek V4.1 Flash 1214: los expertos enrutados a 2,5 bpw del checkpoint EXL3-2xRTX-PRO-6000 de Mia-AiLab y las 26 proyecciones de salida de atención (`attn.wo_b`) a 5 bpw `mul1` del checkpoint DERISKED-EXL3-v3-2.9bpw. El objetivo es doble: reducir el error de reconstrucción de pesos en las proyecciones de atención y mantener el conjunto total dentro de dos GPU de 96 GB.

El modelo está pensado para inferencia con ExLlamaV3 (EXL3) sobre dos RTX PRO 6000 y conserva la arquitectura MoE, el modo multimodal (image-text-to-text) y el tokenizador del checkpoint base. No es una cuantización nueva de extremo a extremo: es un transplante directo de matrices cuantizadas, por lo que las puntuaciones de benchmarks publicadas por los modelos de origen no son aplicables a este híbrido.

Su relevancia es práctica: demuestra una técnica de fusión selectiva de capas entre cuantizaciones con distinto bit-width para mejorar la fidelidad de pesos sin salir del presupuesto de VRAM de un par de GPU profesionales de 96 GB, e incluye verificación criptográfica de los tensores modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), multimodal image-text-to-text |
| Parametros totales | 91.905.110.354 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con pesos fraccionales (`mul1`); expertos enrutados a 2,5 bpw, proyecciones `attn.wo_b` a 5 bpw, DSpark a 3 bpw, visión en BF16; media 2,53 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), 41 shards (171,28 GiB) + 2 shards externos FP8 Engram (189,13 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DeepSeek V4.1 Flash 1214: un transformer con mezcla de expertos (MoE) en 40 capas enrutadas, una pila de atención con proyecciones de salida `attn.wo_b`, un módulo DSpark y una torre de visión en BF16. La cuantización es EXL3 (ExLlamaV3), con pesos fraccionales `mul1` que permiten bit-widths no enteros por tensor.

Este checkpoint concreto no ha sido entrenado ni cuantizado desde cero: es un merge por transplante de matrices. Los 40 expertos enrutados a 2,5 bpw, DSpark a 3 bpw, visión BF16, tokenizador y codificación provienen de Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000; las 26 proyecciones `layers.14..39.attn.wo_b` a 5 bpw `mul1` provienen de Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw. Las capas inferiores conservan la calibración del checkpoint base.

La verificación publicada indica que, de 192.457 tensores, solo cambiaron 78 (los marcadores `mul1` de las 26 proyecciones, junto con `suh`, `svh` y `trellis`), y que los SHA-256 de los 41 shards confirman que el resto de bytes coincide con el base. Frente a las matrices FP8 de referencia de Blackfrost, el error de Frobenius relativo mediano bajó del 7,2064 % al 4,0911 %, con mejora en las 26 capas; esta métrica mide fidelidad de pesos, no calidad de respuesta.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Procesamiento multimodal de imagen y texto (torre de visión en BF16).
- Razonamiento y mezcla de expertos con 40 capas MoE enrutadas.
- Ejecución en ExLlamaV3 con pesos EXL3 fraccionales (`mul1`).
- Soporte de la arquitectura 1214 y de la tabla Engram externa en el runtime.
- Tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia multimodal en dos RTX PRO 6000: el híbrido está dimensionado para 2×96 GB (171,28 GiB de modelo + 189,13 GiB de Engram externo), por lo que encaja en estaciones de trabajo con dos GPU profesionales para tareas de visión-lenguaje.
- Despliegue de chat conversacional con contexto largo: al conservar el tokenizador y la arquitectura del base DeepSeek V4.1 Flash 1214, puede servir conversaciones multi-turno en ExLlamaV3, siempre que el runtime soporte la arquitectura 1214 y los pesos `mul1` fraccionales.
- Evaluación de técnicas de merge de cuantizaciones: sirve como caso de estudio reproducible para medir cómo un transplante selectivo de proyecciones de atención a mayor bit-width reduce el error de Frobenius sin ampliar el presupuesto de VRAM.
- Investigación de fidelidad de pesos: los ficheros `wo_b-digests.json`, `wo_b-fidelity.json` y `SHA256SUMS` permiten auditar qué tensores cambiaron y comparar el error frente a la referencia FP8 de Blackfrost.
- Prototipado de asistentes sobre imagen y texto en entornos con GPU de 96 GB: al mantener la torre de visión en BF16, es adecuado para tareas de descripción, extracción y razonamiento sobre imágenes en investigación aplicada.
- Base para futuras mezclas: los 41 shards ya contienen los tensores de reemplazo sin adaptador, lo que facilita experimentar con otras combinaciones de bit-width por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las puntuaciones publicadas por los modelos de origen no son aplicables a este híbrido. La única métrica disponible es el error de Frobenius relativo mediano frente a las matrices FP8 de referencia, que baja del 7,2064 % al 4,0911 % en las 26 proyecciones `attn.wo_b`.

## Requisitos de hardware

- VRAM estimada: 171,28 GiB para los 41 shards del modelo más 189,13 GiB de almacenamiento para los dos shards externos FP8 Engram; el diseño apunta a 2×96 GB.
- GPU recomendadas: dos RTX PRO 6000 de 96 GB (escenario objetivo declarado).
- GPU de consumo: no cabe en GPU de consumo (el volumen de pesos supera con holgura 24 GB y 48 GB).
- Opciones de despliegue: ExLlamaV3 (EXL3) con soporte de la arquitectura 1214 y pesos `mul1` fraccionales; vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponible.
- Descarga: `hf download` del repositorio y de los shards `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` de Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 (revisión `aa4197369d1c97db667bf5ae2f0cdd40b8489311`) en un directorio `engram/` separado de `model/`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este híbrido (rariruluis) | 91.905.110.354 | EXL3 mixta, media 2,53 bpw | no disponible | MIT | Merge de 2 checkpoints; requiere Engram FP8 externo |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 | no disponible | EXL3, expertos 2,5 bpw | no disponible | no disponible | Checkpoint base de los expertos y la visión |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw | no disponible | EXL3, 2,9 bpw | no disponible | no disponible | Fuente de las 26 proyecciones `attn.wo_b` a 5 bpw |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | FP8 | no disponible | no disponible | Referencia FP8 y Engram externo |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | original | no disponible | no disponible | Modelo original de DeepSeek AI |

## Limitaciones y advertencias

- Merge no oficial: no es una cuantización de extremo a extremo y las puntuaciones de benchmarks de los modelos de origen no aplican.
- Las capas inferiores conservan la calibración del checkpoint base, por lo que puede haber desajustes de calibración entre capas fusionadas y no fusionadas.
- Requiere dos shards FP8 Engram externos (189,13 GiB adicionales) y un runtime que soporte la arquitectura 1214 y pesos `mul1` fraccionales; sin ellos no es ejecutable.
- La métrica de fidelidad de Frobenius no mide calidad de respuesta; no hay evaluación de comportamiento publicada.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (no hay evaluación publicada).
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- Licencia MIT declarada en el repositorio, pero los checkpoints de origen no especifican su licencia en la información disponible; conviene verificar los términos de uso comercial de los modelos base antes de producción.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/rariruluis/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2xRTX-PRO-6000-hybrid
- Checkpoint base (EXL3-2xRTX-PRO-6000): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000/tree/49a6c3634382ef9d707419d9491aefce83f7256e
- Checkpoint DERISKED (2.9 bpw): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw/tree/74ebd4e12d3ab35b9ff3e4c9eb0f81baab623049
- Referencia FP8 y Engram externo: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8/tree/aa4197369d1c97db667bf5ae2f0cdd40b8489311
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Ficheros de verificación en el repo: `./wo_b-digests.json`, `./wo_b-fidelity.json`, `./SHA256SUMS`
