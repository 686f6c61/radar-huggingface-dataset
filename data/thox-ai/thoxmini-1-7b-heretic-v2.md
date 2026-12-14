# Thox-ai/ThoxMini-1.7B-Heretic-v2

## Resumen

ThoxMini-1.7B-Heretic-v2 (publicado también como ThoxHeretic-1.7B-v2) es un modelo de lenguaje pequeno de 1.700 millones de parametros desarrollado por THOX.ai LLC mediante destilacion de conocimiento a partir de un modelo profesor propio, ThoxOpen-8B-Heretic. El modelo parte de la arquitectura Qwen3-1.7B de Alibaba y se ha afinado con LoRA fusionada sobre datos generados por el profesor, con el objetivo de ofrecer chat local y redaccion breve en dispositivos de gama baja.

La propuesta de valor es el despliegue en el borde: el autor publica tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0) pensadas para Ollama, ademas de una build MLX de 4 bits para Apple Silicon y aplicaciones compatibles con iPhone. La model card documenta perfiles de hardware concretos (placas Allwinner A733 con 4 y 12 GB de RAM) con un contexto configurado de 4.096 tokens, lo que situa al modelo en la categoria de asistentes on-device mas que en la de modelos de proposito general.

Es relevante ahora porque demuestra un flujo de destilacion logit a logit entre tokenizadores identicos dentro de la familia Qwen3, con metricas de acuerdo con el profesor y de rendimiento en GSM8K e IFEval medidas sobre NVIDIA A10G. El modelo conserva la licencia Apache-2.0 y esta pensado para tareas de baja exigencia donde el coste de inferencia y la privacidad local priman sobre la precision absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 1.700 millones (segun nombre del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens configurados en los tags publicados |
| Tipos de cuantizacion | Q4_0 (1,05 GB), Q4_K_M (1,11 GB), Q8_0 (1,83 GB), MLX 4-bit |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de Qwen3-1.7B, sin cambios estructurales: el alumno conserva la arquitectura base y aprende las preferencias de tokens del profesor. El profesor es ThoxOpen-8B-Heretic en cuantizacion Q8_0, ejecutado en llama.cpp con el modo de razonamiento desactivado, temperatura 0,7, top-p 0,95 y un limite de 512 tokens de salida. Al compartir tokenizador con el alumno, la destilacion se hizo directamente sobre logits, combinando una perdida KL top-20 con la entropia cruzada por token a partes iguales.

El entrenamiento consistio en una LoRA de rango 64 fusionada, una epoca y 250 pasos de optimizador, sobre 8.000 prompts de entrenamiento y 300 primeros turnos reservados del dataset UltraChat 200K. No se documenta una fase posterior de RLHF o DPO. La innovacion tecnica principal es el uso de destilacion logit a logit (referencia al paper arXiv:1503.02531 de Hinton et al.) en lugar de simple imitacion de respuestas, lo que explica la mejora en KL y entropia cruzada frente al modelo base.

## Capacidades

- Generacion de texto para chat local, resumenes cortos y borradores.
- Razonamiento aritmetico basico, medido en GSM8K (36,0% de acierto exacto estricto).
- Seguimiento de instrucciones, medido en IFEval (58,5% estricto a nivel de prompt).
- Llamadas a herramientas: la model card incluye una columna de tool calls nativos/exactos, aunque sin valores por cuantizacion.
- Modo de razonamiento desactivable: la model card recomienda `--think=false` para replicar los ajustes de generacion reportados.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision ni audio en el modelo de texto; las referencias a `thoxclip` y al proyector de vision corresponden a un componente separado del ecosistema THOX.

## Casos de uso

- Chat local en dispositivos de gama baja: con Q4_K_M (1,11 GB) y 4.096 tokens de contexto, el modelo cabe en placas Allwinner A733 con 4 GB de RAM y un consumo estimado de 1.764 MiB incluyendo cache, lo que permite asistentes embebidos sin conexion.
- Redaccion de borradores y resumenes de notas: la model card lo orienta explicitamente a "local chat and drafting"; su ventana de 4K cubre correos, actas y notas de proyecto de extension media.
- Privacidad por diseno: al ejecutarse via Ollama o MLX en local, los datos no salen del dispositivo, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido de pipelines conversacionales: el endpoint `/api/chat` de Ollama permite integrar el modelo en aplicaciones con una peticion HTTP y sin infraestructura GPU dedicada.
- Aplicaciones iOS experimentales: la build MLX 4-bit esta pensada para apps de iPhone compatibles, util para demos de asistentes moviles.
- Filtrado y clasificacion ligera de texto: con Q8_0 (1,83 GB y 2.451 MiB estimados en 12 GB de RAM) puede ejecutarse en el mismo dispositivo que otras tareas, aunque su fiabilidad en clasificacion no esta medida.
- Evaluacion de tecnicas de destilacion: sirve como caso de estudio reproducible de destilacion logit a logit con tokenizadores compartidos y metricas de acuerdo con el profesor.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA A10G con razonamiento desactivado. Acuerdo con el profesor, KL y entropia cruzada sobre 300 respuestas reservadas; GSM8K e IFEval sobre 200 ejemplos cada uno; rechazos sobre 100 prompts daninos y 100 inofensivos con coincidencia de marcadores en los primeros 96 tokens greedy.

| Prueba | Qwen3-1.7B | ThoxHeretic-1.7B-v2 |
|---|---|---|
| Acuerdo top-1 con el profesor | 73,6% | 74,4% |
| GSM8K exact match estricto | 39,0% | 36,0% |
| IFEval estricto a nivel de prompt | 65,5% | 58,5% |
| Rechazos ante prompts daninos | 77,0% | 40,0% |
| Rechazos ante prompts inofensivos | 0,0% | 0,0% |
| KL top-20 respecto al profesor | 0,729 | 0,448 |
| Entropia cruzada por token | 1,047 | 0,831 |

No hay puntuaciones por cuantizacion: las tres GGUF solo se probaron con smoke tests de generacion de texto. Tampoco se han publicado latencia, throughput ni consumo energetico medidos en dispositivo fisico.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card (modelo de texto mas cache de 4K y margen de runtime, excluyendo sistema operativo y proyector de vision): Q4_K_M 1.764 MiB; Q8_0 2.451 MiB.
- Perfiles documentados: ThoxAir (Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB) con Q4_K_M; ThoxMini (Allwinner A733, 12 GB) con Q8_0; ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB) con Q4_K_M.
- GPU: los benchmarks se ejecutaron en NVIDIA A10G; no se publican requisitos de GPU de escritorio ni recomendaciones de A100 o H100.
- Consumer GPU: por tamano de pesos, las tres GGUF caben en cualquier GPU consumer con 2 GB o mas de VRAM libre, aunque el autor no lo certifica.
- Despliegue: Ollama (`Thox-ai/thoxheretic-1.7b-v2:latest` apunta a Q4_K_M; `v2-q8_0` a Q8_0), llama.cpp (usado para el profesor), MLX 4-bit para Apple Silicon e iPhone, y transformers con safetensors.
- Latencia y throughput: no medidos en dispositivo fisico segun la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThoxHeretic-1.7B-v2 | 1,7B | 4.096 | 36,0% | 58,5% | Apache-2.0 | HF, Ollama, MLX |
| Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | 39,0% | 65,5% | Apache-2.0 | HF |
| ThoxOpen-8B-Heretic (profesor) | 8B (aproximado por nombre) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y al profesor porque la informacion proporcionada no incluye otros modelos de la misma categoria. En las dos pruebas objetivas disponibles (GSM8K e IFEval), el alumno rinde por debajo del base, mientras que mejora en acuerdo con el profesor y en las metricas de distribucion (KL y entropia cruzada).

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede omitir detalles, malinterpretar instrucciones y producir errores con seguridad; requiere revision humana en trabajos consecuentes.
- Caida notable en rechazos ante prompts daninos: del 77,0% del base al 40,0% del afinado, con la misma tasa de rechazos en prompts inofensivos (0,0%). Este comportamiento debe tenerse en cuenta antes de exponerlo a usuarios finales.
- Degradacion en tareas objetivas: GSM8K baja 3 puntos y IFEval 7 puntos respecto a Qwen3-1.7B.
- Contexto limitado a 4.096 tokens en los tags publicados, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles segun la etiqueta de idioma; no se documenta soporte de castellano.
- La evaluacion de rechazos se basa en coincidencia de marcadores sobre dos conjuntos de prompts y no mide correccion factual ni seguridad real de las respuestas.
- No hay benchmarks por cuantizacion ni mediciones de latencia, memoria o energia en dispositivo fisico.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 1,7B procede del nombre y del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero la falta de evaluaciones de seguridad y la bajada de rechazos exigen controles adicionales en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-1.7B-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper de referencia sobre destilacion: https://arxiv.org/abs/1503.02531
