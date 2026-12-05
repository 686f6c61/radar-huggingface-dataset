# sanaka87/i2vt-1.3b

## Resumen

I2VT-1.3B es un adaptador LoRA para edición de vídeo por instrucciones, desarrollado por el usuario sanaka87 (Xie, Jia, Yang, Ma, Xu, Cambria y Morency según la citación del paper) y derivado del modelo base ByteDance/Bernini-R-1.3B-Diffusers. Se trata de los pesos publicados junto al artículo *Improving and Expanding Video Editing Capabilities Without Videos*, cuyo objetivo es mejorar un editor de vídeo preentrenado y ampliarlo a nuevas tareas de edición sin necesidad de vídeos emparejados adicionales.

La innovación central de I2VT (Image-to-Video Transfer) es entrenar el editor usando únicamente imágenes: el editor de vídeo procesa cada imagen fuente como un vídeo de un solo fotograma y un editor de imagen congelado (JoyAI-Image-Edit) guía su predicción en cada paso de la trayectoria de denoising. No requiere cambios arquitectónicos ni nuevos pares de vídeo, y solo se ajusta un LoRA sobre el transformer DiT de Bernini-R-1.3B.

El resultado es un modelo que mejora las ediciones básicas del benchmark OpenVE-Bench y añade cuatro tareas nuevas recogidas en OpenVE++: cambio de acción, cambio de expresión, movimiento corporal y recambio de iluminación de escena. Es relevante ahora porque demuestra que es posible expandir las capacidades de un editor de vídeo sin recolectar costosos datasets de vídeo emparejado, abaratando el desarrollo de herramientas de posproducción asistida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer DiT de Bernini-R-1.3B (difusión, video-to-video) |
| Parametros totales | 1,3 mil millones (modelo base Bernini-R-1.3B); el adaptador LoRA es de rango 128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; 81 fotogramas por clip en la configuración de evaluación) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bernini_lora_step_200.safetensors) |

## Arquitectura y entrenamiento

El modelo base Bernini-R-1.3B es un editor de vídeo basado en transformer de difusión (DiT) que opera en modo video-to-video. Sobre él se aplica un LoRA de rango 128 y alpha 64 en todas las capas lineales del DiT, manteniendo el backbone congelado. El adaptador se entrena con el método I2VT: el editor de vídeo procesa cada imagen fuente como un vídeo de un fotograma y un editor de imagen congelado (JoyAI-Image-Edit) actúa como guía en cada paso de la trayectoria de denoising, lo que permite aprender tareas de edición sin disponer de vídeos emparejados.

El entrenamiento se realizó sobre el dataset I2VT-17K, con learning rate 2e-5, tamaño de lote de 48 imágenes fuente, 200 pasos y 10 pasos de rollout por imagen. La escala de guía del editor de imagen es 2 para acciones y movimientos corporales, y 1 para el pool de OpenVE, expresiones y recambio de iluminación. En inferencia se emplean los ajustes oficiales de Bernini-R: muestreador UniPC, 40 pasos, 81 fotogramas, guía APG (vídeo fuente 1.25, imagen 4.5, texto 4.0), time shift 5 y semilla 42.

## Capacidades

- Edición de vídeo guiada por instrucciones en lenguaje natural (video-to-video).
- Ediciones básicas: estilo global, cambio local, cambio de fondo, eliminación local y adición local.
- Tareas nuevas de OpenVE++: cambio de acción, cambio de expresión, movimiento corporal y recambio de iluminación de escena.
- Transferencia imagen-a-vídeo: capacidad de aprender tareas de edición a partir de imágenes sin vídeos emparejados.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modos de pensamiento.
- No se documentan capacidades de audio.

## Casos de uso

- Posproducción audiovisual: el modelo permite aplicar cambios de estilo global o de fondo a clips existentes mediante una instrucción textual, reduciendo el trabajo manual de rotoscopia y corrección de color.
- Edición de actuaciones en vídeo: el cambio de expresión y el movimiento corporal permiten ajustar la interpretación de un sujeto en un clip sin regrabar, útil en prototipado de escenas.
- Recambio de iluminación: se puede reiluminar una escena para adaptarla a distintas horas del día o ambientes, un caso habitual en publicidad y cine de bajo presupuesto.
- Eliminación y adición de objetos: la edición local y la eliminación/adición local sirven para limpiar planos de elementos no deseados o insertar objetos en escenas ya rodadas.
- Generación de variantes para pruebas A/B: a partir de un mismo clip se pueden producir versiones con distinto estilo o fondo para testear recepción de audiencia.
- Investigación en edición de vídeo: el adaptador y el dataset I2VT-17K permiten reproducir y extender el método I2VT sobre otros editores de vídeo base, al no requerir vídeos emparejados.
- Prototipado rápido en pipelines de difusión: al integrarse en diffusers sobre Bernini-R-1.3B, se puede cargar el LoRA y encadenar con el resto del pipeline de inferencia.

## Benchmarks y rendimiento

Los resultados se puntúan de 1 a 5 por un juez (Gemini 2.5 Pro para OpenVE-Bench; Gemini 2.5 Pro y Gemini 3.8 Flash para OpenVE++) en cumplimiento de instrucción, consistencia con la fuente y calidad visual. Sin prompt enhancement.

OpenVE-Bench (ediciones básicas):

| Modelo | Global Style | Local Change | Background Change | Local Remove | Local Add | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-1.3B | 3.27 | 4.01 | 2.94 | 2.88 | 2.41 | 3.10 |
| I2VT-1.3B | 3.93 | 4.01 | 3.12 | 3.45 | 2.59 | 3.42 |

OpenVE++ (tareas nuevas):

| Modelo | Juez | Action Change | Expression Change | Body Movement | Scene Relighting | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-1.3B | Gemini 3.8 Flash | 1.43 | 1.50 | 1.10 | 2.11 | 1.54 |
| I2VT-1.3B | Gemini 3.8 Flash | 3.35 | 3.67 | 2.90 | 3.65 | 3.39 |
| Bernini-R-1.3B | Gemini 2.5 Pro | 1.83 | 2.00 | 1.14 | 2.43 | 1.85 |
| I2VT-1.3B | Gemini 2.5 Pro | 3.47 | 3.47 | 2.32 | 3.21 | 3.12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 1,3 mil millones de parámetros en bf16, por lo que cabe previsiblemente en GPUs de consumo, pero no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del modelo base (1,3B) sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: librería diffusers (carga del LoRA sobre el transformer de Bernini-R-1.3B); scripts de inferencia en el repositorio de código. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / fotogramas | Rendimiento (OpenVE-Bench Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I2VT-1.3B | 1,3B (base) + LoRA r128 | 81 fotogramas | 3.42 | Apache 2.0 | Hugging Face |
| Bernini-R-1.3B | 1,3B | 81 fotogramas | 3.10 | Apache 2.0 | Hugging Face |
| JoyAI-Image-Edit | no disponible | no aplica (imagen) | no disponible | no disponible | no disponible |

No se dispone de datos de otros editores de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de uso indebido: los pesos pueden alterar acciones y expresiones de personas reales en vídeos; el autor recomienda no generar contenido engañoso sobre personas reales ni sin su consentimiento, y etiquetar los vídeos editados como editados.
- Dependencia del modelo base: requiere cargar el LoRA sobre ByteDance/Bernini-R-1.3B-Diffusers; no es un modelo autónomo.
- Sesgos: no documentados en la información disponible.
- Riesgo de alucinación visual: no cuantificado; los benchmarks muestran puntuaciones medias en consistencia con la fuente, lo que indica que pueden aparecer artefactos.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0, la misma que el modelo base; no se documentan restricciones adicionales para uso comercial.
- Caveat de producción: la evaluación se realizó con ajustes concretos (UniPC, 40 pasos, 81 fotogramas, APG, semilla 42); otros ajustes pueden degradar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/sanaka87/i2vt-1.3b
- Página del proyecto: https://i2v-transfer.github.io/
- Código: https://github.com/HorizonWind2004/i2v-transfer
- Paper: https://arxiv.org/abs/2611.34941
- Dataset I2VT-17K: https://huggingface.co/datasets/sanaka87/I2VT-17K
- Benchmark OpenVE++: https://huggingface.co/datasets/sanaka87/OpenVEPP-Bench
- Modelo base: https://huggingface.co/ByteDance/Bernini-R-1.3B-Diffusers
- OpenVE-3M (paper relacionado): https://eccv.ecva.net/virtual/2026/poster/3261
