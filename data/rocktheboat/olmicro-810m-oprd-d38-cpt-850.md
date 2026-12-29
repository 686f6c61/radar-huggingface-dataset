# RockTheBoat/olmicro-810m-OPRD-D38-CPT-850

## Resumen

Olmicro 810M · D38 · CPT step 850 es un checkpoint intermedio experimental del modelo de lenguaje olmicro-810m, desarrollado por el usuario RockTheBoat a partir del modelo base allenai/olmicro-810m-base de AI2 (Allen Institute for AI). Con 810.354.816 parámetros, se trata de un transformer de escala pequeña (sub-1000M) sometido a un proceso de destilación de conocimiento y preentrenamiento continuado (continued pretraining, CPT) sobre el dataset allenai/dolma3_mix-150B-1025.

El interés del modelo es metodológico más que de producto: documenta una fase concreta de una cadena de destilación (D37 mediante coincidencia de representaciones normalizadas por RMS sobre continuaciones del estudiante, seguida de D38 con entrenamiento por entropía cruzada de siguiente token) exportada tras 850 actualizaciones AdamW. Es un artefacto de investigación que permite inspeccionar la evolución del aprendizaje en una etapa intermedia concreta del proceso.

Su relevancia actual reside en que sirve como referencia reproducible para estudiar dinámicas de destilación en modelos de ~810M con contexto de 2048 tokens y lotes de 64 secuencias, dentro de un ecosistema (Olmo/OLMo) orientado a la apertura de artefactos de entrenamiento. La exportación no incluye evaluación específica en el paso 850, por lo que su rendimiento cuantitativo no está caracterizado.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (olmicro, código personalizado; detalles de capas y atención no disponibles) |
| Parámetros totales | 810.354.816 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (contexto usado durante el entrenamiento CPT) |
| Tipos de cuantización | No disponible (pesos safetensors; tamaño del repo 1,6 GB, compatible con pesos en bfloat16/float16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code` y requisito de `trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 810 millones de parámetros heredado de allenai/olmicro-810m-base, con módulos de código personalizado (`custom_code`) que obligan a revisar el código antes de habilitar `trust_remote_code`. El historial documentado describe dos fases: la variante D37 partió de bloques del checkpoint stage1-step0004000 junto con token embeddings, normalización final y head de salida del checkpoint stage1-step0191000, y se entrenó durante 2130 pasos sobre continuaciones generadas por el estudiante, optimizando una coincidencia de representaciones normalizada por RMS (distilación de conocimiento). Posteriormente, D38 actualizó todos los pesos mediante entropía cruzada de siguiente token sobre una muestra de Ai2 Dolma 3 Mix 150B (revisión `afa92bfb22366821c5e6cd427cdd036b34b713ef`).

La exportación concreta corresponde a 850 actualizaciones AdamW con lote de 64 secuencias, contexto de 2048 tokens, LR máximo de 1e-5, acumulando 54.400 secuencias y 111.411.200 tokens objetivo. No se realizó evaluación en el paso exactamente 850. El código de entrenamiento está publicado en el repositorio `adamo1139/OPRD-Link`, subdirectorio `olmicro`.

## Capacidades

- Generación de texto autorregresiva (modelo base, sin ajuste instructivo documentado).
- Razonamiento y continuación de texto en contexto corto (2048 tokens).
- Exposición de representaciones internas entrenadas mediante coincidencia de representaciones (útil para análisis de destilación).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo pensamiento, visión, audio, decodificación especulativa): no disponibles.

## Casos de uso

- Investigación sobre destilación de conocimiento: el checkpoint permite comparar representaciones intermedias entre las fases D37 y D38, al haber sido entrenado con coincidencia de representaciones normalizada por RMS sobre continuaciones del estudiante.
- Reproducción de experimentos de preentrenamiento continuado: sirve como punto de control fijo (850 pasos, lote 64, contexto 2048, LR 1e-5) para replicar exactamente la trayectoria de optimización y comparar con otras tandas.
- Estudio de dinámica de optimización: al acumular 54.400 secuencias y 111.411.200 tokens objetivo, es un ejemplo rastreable para analizar la evolución de la pérdida de entropía cruzada por token a lo largo del tiempo.
- Base para validaciones internas de destilación: se puede evaluar el checkpoint en tareas concretas de dominio (por ejemplo, perplejidad sobre Dolma 3 Mix) para decidir si continuar el entrenamiento desde aquí.
- Pruebas de cuantización y despliegue de modelos pequeños: con 810M de parámetros y pesos safetensors de 1,6 GB, permite validar pipelines de inferencia de bajo coste en GPU de consumidor con dos bytes por parámetro en полуprecisión.
- Docencia sobre arquitecturas Olmo/OLMo: permite inspeccionar el código personalizado del modelo y los componentes (embeddings, norma final, head) para entender la construcción de modelos ligados a la familia Olmo.
- Uso como referencia negativa o línea base en comparativas de destilación: al ser un checkpoint intermedio sin evaluación publicada, es útil como diversidad experimental en estudios que analicen qué fase de CPT aporta mayor señal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo no ha sido evaluado en el paso exactamente 850 según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en precisión de 2 bytes por parámetro (bfloat16/float16), unos 0,8 GB en cuantización de 8 bits y unos 0,5 GB en 4 bits, más activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM dedicada; RTX 3060 (12 GB), RTX 4060, RTX 4090 y A100/H100 funcionan con holgura. También es viable en CPU.
- ¿Cabe en GPU de consumidor? Sí, con margen amplio en cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: inferencia en PyTorch con Transformers y `trust_remote_code=True`; conversión a GGUF para llama.cpp y Ollama si el código personalizado es compatible; vLLM y TGI solo si la arquitectura custom está soportada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/olmicro-810m-OPRD-D38-CPT-850 | 810.354.816 | 2048 | No evaluado | No disponible | Hugging Face (0 descargas) |
| allenai/olmicro-810m-base | ~810M (familia Olmo) | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Qwen2.5-0.5B / 1.5B | 0,5B / 1,5B | 32K en Qwen2.5 | Benchmarks públicos | Licencia Apache 2.0 (Qwen) | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8192 | Benchmarks públicos | Licencia Apache 2.0 | Hugging Face |

La comparativa con Qwen2.5 y SmolLM2 se ofrece únicamente como referencia de escala; no se dispone de evaluación directa de este checkpoint frente a esos modelos.

## Limitaciones y advertencias

- Checkpoint intermedio experimental: no ha sido evaluado en el paso 850, por lo que su calidad real no está caracterizada.
- Riesgo elevado de alucinación y generaciones incoherentes: al ser un checkpoint a mitad de entrenamiento, es improbable que compita con un modelo base completamente entrenado.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del inglés ni en otros idiomas.
- Licencia no disponible en la información proporcionada: verificar condiciones de uso comercial antes de cualquier despliegue.
- Requiere `trust_remote_code=True` por el uso de `custom_code`; revisar el código personalizado antes de ejecutarlo en entornos de producción.
- Ventana de contexto limitada a 2048 tokens en la fase de entrenamiento; no se documenta extensión de contexto ni atención lineal.
- Disponibilidad baja: 0 descargas y 0 likes en el momento de la consulta; no hay pipeline ni documentación de uso típico publicada.
- El dataset de entrenamiento (Dolma 3 Mix 150B) se hizo sobre muestra, no sobre el conjunto completo; el modelo puede no capturar la distribución íntegra del corpus.
- No se documentan evaluaciones de seguridad, sesgos ni alineación (sin RLHF/DPO citados).

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D38-CPT-850
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Dataset: https://huggingface.co/datasets/allenai/dolma3_mix-150B-1025/tree/afa92bfb22366821c5e6cd427cdd036b34b713ef
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/main/olmicro
