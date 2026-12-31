# yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1234r-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-F32k-s1234r-epoch2 es un checkpoint de investigación publicado en Hugging Face por el usuario `yyuanuw`. Se trata de una exportación de pesos (sin estado del optimizador) del run `objrelfail32k_s1234r`, en su época 2, correspondiente a una política PEAR (policy) ajustada con pérdidas de predicción de observación y rejection sampling. El modelo está etiquetado con la arquitectura `qwen3_5`, lo que indica que parte de un backbone tipo Qwen 3.5 de 48 capas y ventana de contexto de 32 000 tokens (según la nomenclatura `L48-F32k`).

El modelo está orientado a evaluación con el arnés PEAR sobre los entornos LIBERO-Plus y LIBERO-PRO (variante `ext3500_p3k`), es decir, tareas de robótica manipulativa simulada, y el autor recomienda evaluarlo con un "low reasoning effort". No es un modelo de propósito general para uso en producción: se publica como material de investigación reproducible de un experimento concreto, con 27 356 728 560 parámetros totales y un repositorio de 54,7 GB en formato safetensors.

Su relevancia es acotada pero específica: permite reproducir o continuar la investigación sobre políticas robóticas condicionadas a observaciones dentro del ecosistema LIBERO, y sirve como referencia de hiperparámetros (48 capas, 32k de contexto, seed 1234, epoch 2). Al ser un checkpoint de investigación con cero descargas y sin métricas publicadas, no existe todavía evidencia externa de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (familia Qwen 3.5); nomenclatura `L48-F32k` sugiere 48 capas y ventana de 32 000 tokens |
| Parametros totales | 27 356 728 560 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | inferida en 32 000 tokens por el sufijo `F32k`; no confirmada en la model card |
| Tipos de cuantizacion | no disponible (solo safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repositorio | 54,7 GB |
| Run / checkpoint | `objrelfail32k_s1234r`, epoch 2 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura más allá de la etiqueta `qwen3_5` y del nombre del checkpoint: `L48-F32k-s1234r-epoch2`. El sufijo `L48` apunta a 48 capas del transformer y `F32k` a una ventana de 32 000 tokens, coherentes con los 27,36 mil millones de parámetros declarados en los metadatos del Hub. No hay información sobre ratio de cabezas de atención, dimensiones ocultas ni si existe mezcla de expertos; la ausencia de un campo de parámetros activos sugiere que no se trata, o al menos no se declara, como modelo MoE.

En cuanto al entrenamiento, el autor indica que es una "PEAR LIBERO policy" ajustada con pérdidas de predicción de observación (observation-prediction losses) y rejection sampling, dentro del run `objrelfail32k_s1234r`, en su época 2. PEAR es, según la propia model card, un arnés de evaluación (PEAR harness) para entornos LIBERO-Plus y LIBERO-PRO en su configuración `ext3500_p3k`. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o supervisión preferencial. Tampoco se publica estado del optimizador: el repositorio contiene únicamente pesos.

## Capacidades

- Política condicionada a observaciones para tareas de manipulación robótica en entornos simulados LIBERO (LIBERO-Plus y LIBERO-PRO, configuración `ext3500_p3k`).
- Aprendizaje/ajuste con rejection sampling y pérdidas de predicción de observación, tal como describe el autor.
- Backbone de tipo `qwen3_5`, lo que sugiere capacidades de generación de texto heredadas del modelo base; no obstante, no se documentan explícitamente.
- Evaluación recomendada en modo de "low reasoning effort" con el arnés PEAR.
- No se indica soporte documentado de tool calling, function calling, uso de agentes, modo thinking, visión ni audio.
- No disponible información sobre capacidades multilingües ni cobertura de idiomas.

## Casos de uso

- Reproducción de experimentos PEAR sobre LIBERO: cargar el checkpoint con el arnés PEAR oficial y evaluar el rendimiento en LIBERO-Plus/PRO (`ext3500_p3k`) en modo de bajo esfuerzo de razonamiento, para comparar con otros checkpoints del mismo run (epoch 1, epoch 3, otras semillas).
- Investigación en aprendizaje por refuerzo con rejection sampling: usar este checkpoint como estado inicial o como material de referencia para estudiar cómo evoluciona la política entre épocas en el run `objrelfail32k_s1234r`.
- Estudio de ablación de hiperparámetros (48 capas, ventana de 32k, seed 1234): replicar el run con cambios controlados y comparar curvas de rendimiento en el mismo benchmark simulado.
- Análisis de fallos en políticas robóticas: al provenir de un run denominado `objrelfail32k`, puede servir para caracterizar modos de fallo en tareas de relación objeto-entorno (`objrel`) a 32k de contexto.
- Base para fine-tuning posterior específico: los pesos safetensors pueden inicializarse para ajustes supervisados en tareas robóticas o de razonamiento dentro de un entorno de investigación, siempre que la licencia (no publicada) lo permita.
- Referencia interna en un pipeline de evaluación de checkpoints: integración en un script de evaluación masiva que recorra checkpoints del Hub y registre métricas por época y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 54,7 GB solo para pesos (2 bytes × 27,36 mil millones de parámetros), más memoria de activaciones y KV cache, por lo que se recomienda partir de 64-80 GB.
- En cuantización de 8 bits (si se generase): del orden de 27-30 GB de pesos, apto para una A100 40 GB o dos RTX 4090.
- En cuantización de 4 bits (si se generase): del orden de 14-16 GB de pesos, apto para una RTX 4090 24 GB; no obstante, el autor no publica cuantizaciones.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; H100/A100 40 GB con cuantización; RTX 4090 solo con cuantización agresiva y no disponible oficialmente.
- No cabe en GPUs de consumo en BF16 sin cuantización.
- Opciones de despliegue: al estar en safetensors y sin pipeline declarado, el despliegue estándar sería con `transformers` o vLLM si la arquitectura `qwen3_5` está soportada; no hay adaptadores GGUF, Ollama ni TGI publicados.
- Latencia y throughput: no disponibles; no hay datos publicados.

## Comparativa con modelos similares

No se han identificado modelos directamente comparables en la información proporcionada. Como referencia conceptual, podría compararse con otros checkpoints de política para LIBERO (por ejemplo, políticas de la familia PEAR), pero no hay datos públicos de sus parámetros, contexto o rendimiento en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-F32k-s1234r-epoch2 | 27,36 B | 32 000 (inferido) | no publicado | no disponible | Hugging Face (0 descargas) |
| Otros checkpoints LIBERO/PEAR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo describe explícitamente como "research checkpoint", no como modelo listo para producción.
- Cero descargas y cero likes en el Hub; no hay evidencia de uso o validación externa.
- Licencia no especificada: no es posible determinar si se permite uso comercial; conviene asumir restricciones hasta aclararlo con el autor.
- No se documentan idiomas ni capacidades multilingües; no debe asumirse comportamiento fiable fuera de inglés o de las tareas LIBERO.
- Es un modelo orientado a políticas robóticas; usarlo para generación de texto general es una extrapolación no validada.
- El sufijo `objrelfail32k` sugiere que el run tiene fallos conocidos en tareas de relación objeto, por lo que puede exhibir modos de fallo específicos.
- Evaluación recomendada con "low reasoning effort": el comportamiento con alto esfuerzo de razonamiento no está caracterizado.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- No se publica estado del optimizador, por lo que el checkpoint no es reanudable para entrenamiento sin reinicializar el optimizador.
- Requiere 54,7 GB de disco y del orden de 64 GB de VRAM en BF16, lo que restringe su uso a infraestructura de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1234r-epoch2
- Repositorio asociado / paper de PEAR: no disponible en la información proporcionada.
- Documentación de LIBERO-Plus / LIBERO-PRO: no disponible en la información proporcionada.
