# Nidhal101/Hy4-NVFP4-CLEER-k8

## Resumen

Hy4-NVFP4-CLEER-k8 es una variante cuantizada del modelo Hy4 de Tencent, publicada por el usuario Nidhal101 a partir del checkpoint ya cuantizado RedHatAI/Hy4-NVFP4. Se trata de un modelo de arquitectura hy_v4_vl (multimodal texto-vision, segun el tag de la model card) con 53.466.794.566 parametros totales segun los pesos en safetensors, distribuido en un repositorio de 73,6 GB. La model card es minima: solo declara la derivacion desde RedHatAI/Hy4-NVFP4 y remite a la licencia tencent-hy-license del modelo original.

La relevancia de esta publicacion es acotada: no aporta documentacion tecnica propia, ni datos de entrenamiento, ni benchmarks, ni detalles sobre el proceso de cuantizacion "CLEER-k8" que da nombre al checkpoint. Es, por tanto, un artefacto de pesos para evaluacion, no una release documentada. El interes practico esta en la cuantizacion NVFP4 (formato de 4 bits en coma flotante para GPU Blackwell) sobre un modelo de ~53B, que permite reducir el peso de los pesos a un cuarto del original en FP16.

Para cualquier uso en produccion, la referencia fiable es el modelo base RedHatAI/Hy4-NVFP4 y, en ultima instancia, el Hy4 original de Tencent, ya que esta variante no anade garantias ni informacion sobre fidelidad de la cuantizacion respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hy_v4_vl (tag de la model card); detalles internos no disponibles |
| Parametros totales | 53.466.794.566 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en coma flotante); variante "CLEER-k8" segun nombre del repo; resto no disponible |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | safetensors, formato compressed-tensors |
| Tamano del repositorio | 73,6 GB |
| Modelo base | RedHatAI/Hy4-NVFP4 |
| Descargas / likes | 26 / 0 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna (tipo de transformer, atencion, posible mezcla de expertos, modulos de vision) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO). El unico dato estructural es el tag `hy_v4_vl`, que apunta a una familia de modelos con capacidad de vision y lenguaje, y el numero de parametros totales (53,47 mil millones).

Respecto a esta variante concreta, se sabe que deriva de RedHatAI/Hy4-NVFP4, que a su vez es una cuantizacion NVFP4 del Hy4 de Tencent. El sufijo "CLEER-k8" no se explica en la model card; no se especifica que metodo de calibracion, que granularidad de cuantizacion (por canal, por grupo, k-block) ni que capas se han cuantizado. Los pesos usan el formato compressed-tensors, lo que sugiere compatibilidad con el ecosistema de vLLM y llm-compressor, pero no se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto y razonamiento: capacidad esperada por herencia del modelo base Hy4, aunque no verificada en esta variante.
- Vision y lenguaje: el tag `hy_v4_vl` indica soporte multimodal de imagen y texto; no se detalla resolucion, numero de imagenes por prompt ni tareas soportadas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluacion de cuantizacion NVFP4 en hardware Blackwell: cargar el checkpoint en vLLM sobre una GPU B200 o similar para medir la degradacion de calidad frente al Hy4 en FP16/BF16 en tareas de texto y vision.
- Investigacion de compresion de modelos: comparar esta variante "CLEER-k8" con otras cuantizaciones del mismo modelo base para estudiar el impacto del esquema de cuantizacion en benchmarks controlados.
- Prototipado de asistentes multimodales en entornos con VRAM limitada: los ~53B en 4 bits permiten desplegar el modelo en una sola GPU de 80 GB, algo inviable en precision completa.
- Experimentos academicos de vision-lenguaje: usar el checkpoint como sujeto de estudio en tareas de descripcion de imagenes o VQA, siempre validando contra el modelo original.
- Despliegue interno de bajo coste: servir el modelo con vLLM o SGLang en infraestructura propia para tareas de generacion de texto donde la fidelidad exacta respecto al original no sea critica.
- Base para futuras cuantizaciones o destilaciones: al estar en formato compressed-tensors, sirve como punto de partida para experimentos de compresion adicional o ajuste fino con QLoRA sobre pesos NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K, MMMU ni ninguna otra metrica, ni comparaciones con el modelo base o con la version sin cuantizar.

## Requisitos de hardware

- VRAM estimada: con pesos de 53,47B en NVFP4 (4 bits), el peso de los pesos ronda los 27-30 GB; sumando overhead de runtime, KV cache y buffers, se recomienda un minimo de 40-48 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) para soporte nativo de NVFP4; GPUs Hopper (H100, H200) y Ada (L40S) pueden requerir kernels de de-cuantizacion o conversion, con rendimiento no garantizado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin offloading a CPU o cuantizacion adicional; en RTX 5090 (32 GB) seria muy ajustado y solo para contextos cortos.
- Opciones de despliegue: vLLM con soporte de compressed-tensors y NVFP4 es la via natural; llama.cpp y Ollama no soportan NVFP4 de forma nativa, por lo que requeririan conversion a GGUF. TGI no esta confirmado para este formato.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-NVFP4-CLEER-k8 (este) | 53,47B | no disponible | NVFP4 | tencent-hy-license | Hugging Face, 26 descargas |
| RedHatAI/Hy4-NVFP4 | no disponible (mismo base) | no disponible | NVFP4 | tencent-hy-license | Hugging Face (modelo base) |
| tencent/Hy4 | no disponible | no disponible | original (BF16/FP16 presumiblemente) | tencent-hy-license | Hugging Face (modelo original) |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria; la comparativa se limita a la relacion de derivacion entre los tres checkpoints.

## Limitaciones y advertencias

- La model card no documenta el proceso de cuantizacion: se desconoce la perdida de calidad respecto al Hy4 original y no hay benchmarks que la respalden.
- El sufijo "CLEER-k8" no esta explicado; no se puede verificar que esquema de calibracion o granularidad se ha aplicado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publicada de esta variante, no se puede acotar su magnitud.
- Sesgos: no documentados; se heredan los del modelo original, que tampoco se detallan en la informacion disponible.
- Idiomas: no se especifica que lenguas soporta; no se debe asumir un rendimiento multilingue sin validacion.
- Licencia tencent-hy-license: es una licencia "other" con posibles restricciones de uso comercial; es imprescindible revisar el texto completo antes de cualquier despliegue en produccion.
- Repositorio con muy baja traccion (26 descargas, 0 likes, creado y actualizado el mismo dia): no hay evidencia de comunidad, mantenimiento ni validacion independiente.
- El formato NVFP4 limita el hardware compatible; en GPUs no Blackwell el despliegue puede requerir conversion y perder las ventajas de rendimiento.
- No se debe usar como sustituto del modelo base en evaluaciones de referencia sin verificar antes la fidelidad de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nidhal101/Hy4-NVFP4-CLEER-k8
- Modelo base (RedHatAI): https://huggingface.co/RedHatAI/Hy4-NVFP4
- Modelo original (Tencent): https://huggingface.co/tencent/Hy4
- Licencia tencent-hy-license: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
