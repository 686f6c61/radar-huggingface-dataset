# PGRG/Ling-3.0-tiny-KK-Gp-step100

## Resumen

Ling-3.0-tiny-KK-Gp-step100 es un ajuste fino (checkpoint intermedio) del modelo inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. Se trata de un experimento de entrenamiento sobre el acertijo lógico "Knights and Knaves" (caballeros y escuderos), en el que únicamente los gradientes de las posiciones de prompt contribuyen a la actualización de Adam (alpha = 1). El modelo tiene 7.893.392.800 parámetros (aproximadamente 7,9 mil millones) y se distribuye en formato safetensors con arquitectura `bailing_hybrid`, lo que indica un diseño híbrido propio del ecosistema Ling.

El interés de esta publicación es principalmente metodológico: documenta una etapa de 100 pasos con tasa de aprendizaje 1e-6 y semilla 42, reportando una precisión in-domain del 92,76% promediada sobre tres semillas de evaluación. No es un modelo de propósito general pulido, sino un artefacto de investigación reproducible con checksums SHA256 incluidos.

Su relevancia radica en que permite estudiar cómo el ajuste selectivo de gradientes en posiciones de prompt afecta al razonamiento lógico en modelos híbridos, y en que sirve como ejemplo de publicación responsable de checkpoints intermedios con trazabilidad (revisión fijada del modelo base, pesos separados por rango y sin código Python personalizado alojado en el repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (híbrida, implementación oficial en el modelo base) |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con 59 tensores conservados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato sharded de Transformers en la raíz y archivos por rango en `rank_shards/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `bailing_hybrid` de inclusionAI/Ling-3.0-tiny, una topología híbrida cuya implementación oficial reside en el repositorio del modelo base (revisión fijada `9a98e35fe1c9ee255f78dd64771c7ae15a799481`). Los tensores mantienen sus nombres, formas y tipos originales; la inferencia se realiza en BF16 conservando 59 tensores en FP32. El repositorio no aloja código Python propio y requiere `trust_remote_code=True` contra la revisión fijada del modelo base.

El entrenamiento consiste en una etapa de 100 pasos sobre datos del dominio "Knights and Knaves", con tasa de aprendizaje 1e-6 y semilla 42. La innovación metodológica declarada es que solo los gradientes de las posiciones de prompt contribuyen a la actualización de Adam (alpha = 1). No se documentan datos sobre el número total de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en esta fase.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento lógico restringido al dominio de Knights and Knaves, con una precisión in-domain reportada del 92,76% sobre tres semillas de evaluación.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre ajuste selectivo de gradientes: el checkpoint permite reproducir el experimento de contribución únicamente de posiciones de prompt a Adam y comparar la evolución frente al modelo base en una etapa corta de 100 pasos.
- Evaluación de razonamiento lógico en acertijos: sirve como referencia para medir hasta qué punto un ajuste mínimo sobre Knights and Knaves mejora la precisión in-domain (92,76%) sin degradar otras capacidades.
- Estudio de dinámica de entrenamiento con LR bajo: con 1e-6 y semilla 42, es un punto de partida útil para analizar curvas de pérdida y estabilidad en arquitecturas híbridas.
- Reproducibilidad y auditoría de checkpoints: los checksums SHA256 en `checksums.json` y la separación en `rank_shards/` facilitan verificar la integridad de los pesos en entornos de investigación.
- Benchmark interno de eficiencia de inferencia en BF16: útil para medir consumo de VRAM y latencia de un modelo híbrido de ~7,9B con 59 tensores en FP32 preservados.
- Base para sondear transferencia de dominio: permite estudiar si un ajuste muy breve en un dominio lógico afecta a tareas generales de generación de texto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión in-domain (Knights and Knaves, media de 3 semillas de evaluación) | 92,76% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,8 GB solo para pesos (7,89B × 2 bytes), más overhead de activaciones y KV-cache; en la práctica se necesita una GPU con 24 GB o más para secuencias largas.
- Cuantización: no se publican versiones GGUF ni AWQ/GPTQ; la conversión a 8 bits reduciría los pesos a unos 8 GB y a 4 bits a unos 4 GB, pero no está verificada para esta arquitectura híbrida.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen ajustado.
- ¿Cabe en consumer GPU? En BF16, en RTX 4090/3090 de 24 GB con contexto moderado; en GPUs de 16 GB solo tras cuantización no oficial.
- Opciones de despliegue: carga manual con `transformers` + `safetensors` tal como indica la model card (requiere `trust_remote_code=True` y revisión fijada del modelo base). vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura híbrida.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.0-tiny-KK-Gp-step100 | ~7,9B | no disponible | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| inclusionAI/Ling-3.0-tiny (base) | ~7,9B | no disponible | no disponible en la información proporcionada | Hugging Face |
| Alternativas de ~7B de propósito general | no disponible | no disponible | no disponible | no disponible |

La única comparación rigurosa posible es frente al modelo base inclusionAI/Ling-3.0-tiny: comparten arquitectura y tamaño de pesos, y la diferencia es el ajuste de 100 pasos sobre Knights and Knaves. No se dispone de datos de benchmarks de terceros para una comparativa más amplia.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una etapa de 100 pasos, no un modelo final; su uso fuera del dominio de entrenamiento no está evaluado.
- La precisión del 92,76% es in-domain y sobre tres semillas; no hay evidencia de generalización a otras tareas.
- Riesgo de alucinación no medido; no se han publicado evaluaciones de robustez ni de seguridad.
- Idiomas soportados no declarados; no se garantiza un buen rendimiento en castellano.
- Requiere ejecutar código remoto (`trust_remote_code=True`) contra la revisión fijada del modelo base; revisar la implementación oficial antes de habilitarlo.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones generales desaconseja producción sin validación previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso.
- Longitud de contexto y tipos de cuantización no disponibles, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-KK-Gp-step100
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión fijada del modelo base: 9a98e35fe1c9ee255f78dd64771c7ae15a799481 (en el repositorio inclusionAI/Ling-3.0-tiny)
- Checksums del repositorio: `checksums.json` (en el propio repositorio de Hugging Face)
