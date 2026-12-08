# OpenMOSS-Team/ETA0-preview-27B-1204-DFlash2

## Resumen

ETA0-preview-27B-1204-DFlash2 es un modelo borrador (draft) de decodificación especulativa del tipo DFlash2, desarrollado por OpenMOSS-Team como acompañante de los modelos objetivo ETA0-preview-27B-1204 (en BF16) y ETA0-preview-27B-1204-NVFP4. No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo de 27B verifica, acelerando la decodificación sin cambiar el modelo principal. Con 1.924.404.480 parámetros en BF16 (3,85 GB en un único fichero safetensors), cinco capas de borrador y tamaño oculto 5120, se carga junto al objetivo en un runtime compatible con DFlash2.

El modelo parte de ETA0-preview-27B-DFlash2, a su vez adaptado de incoai/Qwen3.8-27B-DFlash2, y ha sido reentrenado sobre el objetivo ETA0-preview-27B-1204 congelado, regenerando continuaciones de razonamiento y XML sobre prompts multimodales reales de robótica. La validación publicada en una NVIDIA H200 reporta aceleraciones de 2,79x a 3,44x en tokens por segundo agregados, con tasas de aceptación de tokens borrador en torno al 37-40 %. Es relevante para despliegues de robótica y agentes multimodales donde la latencia de decodificación del modelo de 27B es el cuello de botella.

La licencia es Apache 2.0 y los pesos se distribuyen en safetensors BF16. El modelo conserva metadatos de `max_position_embeddings` de 262.144 tokens, aunque las pruebas de servicio en H200 usaron un límite de runtime de 65.536 tokens y los ejemplos de entrenamiento cacheados no superaron los 24.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2 (decodificación especulativa), 5 capas, hidden size 5120, target feature taps [5, 19, 33, 47, 61], block size 8, 7 tokens especulativos |
| Parametros totales | 1.924.404.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en metadatos (`max_position_embeddings`); validado en runtime a 65.536 tokens en H200; entrenamiento con ejemplos de hasta 24.576 tokens |
| Tipos de cuantizacion | El borrador es BF16 en todos los casos, incluso cuando el objetivo usa NVFP4; `quantization: null` en la configuración de servicio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 81 tensores, 1 fichero de ~3,85 GB) |

## Arquitectura y entrenamiento

El borrador es un transformer de cinco capas con tamaño oculto 5120 que consume características intermedias del modelo objetivo en las capas [5, 19, 33, 47, 61], con block size de 8 y 7 tokens especulativos por paso. Se integra mediante el método `dflash` en runtimes compatibles (validado con vLLM 0.33.0, PyTorch 2.14.0 y Transformers 5.20.2). El tokenizador y el procesador de imágenes se toman del repositorio del objetivo, no del borrador.

La adaptación partió de ETA0-preview-27B-DFlash2 (revisión `015e795645c74b1a0eeef3b570031fb62e769bc5` de incoai/Qwen3.8-27B-DFlash2) con el objetivo ETA0-preview-27B-1204 en BF16 congelado. Se regeneraron continuaciones completas de razonamiento y XML sobre prompts multimodales reales de robot y se cachearon las características del objetivo antes del entrenamiento del borrador. El conjunto consta de 1.535 ejemplos de entrenamiento (1.321.562 tokens de respuesta del objetivo) y 32 de validación, sin solapamiento de episodios ni de imágenes seleccionadas; un ejemplo solicitado se descartó por no cumplir las reglas de elegibilidad de características. El entrenamiento usó la ruta SpecForge DFlash2 existente: 1.000 pasos de optimizador en dos H200, BF16, batch size 1 por rank, acumulación de gradiente 4 y learning rate 2e-5. El checkpoint final se exportó sin conversión numérica: los 81 tensores BF16 coinciden exactamente con el checkpoint de entrenamiento y 75 cambiaron respecto al warm start. Los pesos del objetivo no se incluyeron ni modificaron.

## Capacidades

- Decodificación especulativa como borrador DFlash2: propone hasta 7 tokens por paso que el objetivo de 27B verifica.
- Compatibilidad con objetivos en BF16 y en NVFP4 (W4A16 en la validación), manteniendo el borrador en BF16 en ambos casos.
- Aceleración de generación multimodal: los prompts de validación son imágenes reales con salida XML y razonamiento habilitado.
- Soporte de modo thinking heredado del objetivo (las continuaciones de razonamiento se regeneraron con thinking activado).
- Integración con vLLM mediante `--speculative-config` con método `dflash`.
- No es un modelo autónomo: no genera texto por sí solo, requiere el objetivo y un runtime con soporte DFlash2 para la familia Qwen.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de robótica multimodal de baja latencia: emparejar el borrador con ETA0-preview-27B-1204 en un servidor vLLM para reducir el tiempo de decodificación de instrucciones y salidas XML de acciones; la validación en H200 muestra 3,18x con concurrencia 1 en BF16.
- Servicio con objetivo cuantizado NVFP4: usar el mismo borrador BF16 junto al objetivo NVFP4 para obtener 3,44x de aceleración con concurrencia 1, sin reentrenar el borrador por cambio de cuantización del objetivo.
- Agentes multi-paso con razonamiento: el borrador acelera continuaciones de thinking y XML, adecuado para pipelines donde el modelo de 27B encadena pasos de planificación y ejecución.
- Inferencia con concurrencia moderada en una sola GPU: con concurrencia 2 en una H200 se midieron 124,14 TPS (BF16) y 105,26 TPS (NVFP4), útil para servir varias sesiones por GPU.
- Evaluación de latencia en investigación: el borrador permite comparar decodificación especulativa frente a decodificación estándar sobre los mismos prompts y la misma GPU física.
- Prototipado de pipelines de percepción-acción: al compartir tokenizador y procesador de imágenes con el objetivo, se puede integrar sin duplicar preprocesado en entornos de investigación robótica.
- Pruebas de consistencia de salida: útil para medir la tasa de igualdad exacta de tokens frente a decodificación sin DFlash (9/10 en BF16, 8/10 en NVFP4 en la primera repetición de diez prompts).

## Benchmarks y rendimiento

Validación en una NVIDIA H200, TP1, ejecución eager, prefix caching deshabilitado, máximo 262.144 píxeles por imagen. TPS es el total agregado de tokens de salida por segundo tras warmup. La carga cronometrada usó seis prompts imagen/XML reservados, thinking activado, 256 tokens de salida forzados y dos repeticiones.

| Objetivo | Peticiones concurrentes | TPS sin DFlash | TPS con este borrador | Aceleración | Aceptación de tokens borrador |
|---|---:|---:|---:|---:|---:|
| BF16 | 1 | 24,23 | 77,07 | 3,18x | 37,59 % |
| BF16 | 2 | 44,54 | 124,14 | 2,79x | 37,61 % |
| NVFP4 | 1 | 16,92 | 58,27 | 3,44x | 38,21 % |
| NVFP4 | 2 | 31,50 | 105,26 | 3,34x | 39,60 % |

Consistencia de salida: igualdad exacta de tokens frente a decodificación sin DFlash en la primera repetición de diez prompts de finalización natural: 9/10 en BF16 y 8/10 en NVFP4. Las diferencias incluyeron elecciones o parámetros de acción. Estas fracciones de muestra pequeña no son estimaciones de éxito de tarea ni de retención de precisión. No se ejecutó comparación con el borrador antiguo sobre los mismos prompts; el denominador de la aceleración es la decodificación con DFlash deshabilitado. El objetivo NVFP4 usó un fallback W4A16, por lo que no miden W4A4 nativo de Blackwell ni rendimiento en RTX 5090.

## Requisitos de hardware

- VRAM del borrador: ~3,85 GB en BF16, independientemente de la cuantización del objetivo.
- VRAM total: la del objetivo de 27B más los ~3,85 GB del borrador; en BF16 el objetivo requiere aproximadamente 54 GB de pesos, y en NVFP4 sustancialmente menos.
- GPU validadas: NVIDIA H200 (TP1) para ambos objetivos.
- RTX 5090: el despliegue no se ha medido en esta release; el autor advierte de que el límite de contexto, los presupuestos de imagen y la concurrencia deben configurarse según la VRAM disponible.
- Despliegue: vLLM 0.33.0 con soporte DFlash2, PyTorch 2.14.0 y Transformers 5.20.2; configuración `{"method":"dflash","model":"OpenMOSS-Team/ETA0-preview-27B-1204-DFlash2","num_speculative_tokens":7,"draft_tensor_parallel_size":1,"quantization":null}`.
- Throughput medido: 77,07 TPS (BF16, concurrencia 1) y 124,14 TPS (BF16, concurrencia 2) en H200; 58,27 y 105,26 TPS con objetivo NVFP4.
- Latencia: no disponible de forma desagregada; solo TPS agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-DFlash2 (este) | 1,92B (borrador) | 262.144 en metadatos; 65.536 validado en runtime | Borrador especulativo DFlash2 para objetivo de 27B | Apache 2.0 | Hugging Face |
| ETA0-preview-27B-DFlash2 | no disponible | no disponible | Borrador DFlash2 previo (warm start) | Apache 2.0 (heredada) | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Borrador DFlash2 original de la familia Qwen | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos borradores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo ETA0-preview-27B-1204 (BF16 o NVFP4) y un runtime con soporte DFlash2; no puede usarse solo para generación.
- Equivalencia de decodificación no establecida: la igualdad exacta de tokens fue 9/10 en BF16 y 8/10 en NVFP4, con diferencias en elecciones y parámetros de acción; no hay estimación de retención de éxito de simulación.
- Las continuaciones de thinking de longitud fija no fueron idénticas entre modos.
- Muestras pequeñas: las métricas de consistencia y de aceptación provienen de seis prompts y diez casos, no de una evaluación estadísticamente robusta.
- El contexto de 262.144 tokens es solo metadato; no se ha validado inferencia a esa longitud ni su encaje en RTX 5090.
- Los resultados NVFP4 usan fallback W4A16 y no representan W4A4 nativo de Blackwell ni RTX 5090.
- Sin datos de sesgos, idiomas soportados ni riesgos de alucinación específicos del borrador; al heredar del objetivo, los sesgos del modelo de 27B pueden propagarse a las propuestas de tokens.
- Licencia Apache 2.0 conservada, pero los pesos han sido modificados mediante entrenamiento de adaptación; verificar la licencia del objetivo y del borrador upstream para uso comercial.
- No se ejecutó comparación con el borrador anterior sobre los mismos prompts, por lo que la mejora frente a la versión previa no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204-DFlash2
- Modelo objetivo BF16: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Modelo objetivo NVFP4: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204-NVFP4
- Borrador previo (warm start): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-DFlash2
- Borrador upstream: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Resultados estructurados: evaluation_results.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
