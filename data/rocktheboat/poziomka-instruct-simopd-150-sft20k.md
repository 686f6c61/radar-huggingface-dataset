# RockTheBoat/poziomka-instruct-SimOPD-150-SFT20k

## Resumen

Poziomka Instruct · SimOPD-150 + SFT20k es un modelo de lenguaje experimental de tipo Mixture-of-Experts (MoE) desarrollado por el usuario RockTheBoat, derivado de su propio checkpoint RockTheBoat/poziomka-instruct-SimOPD-150 mediante un ajuste fino supervisado (SFT) adicional sobre 20.000 conversaciones en polaco del conjunto Polskie Sprawy v8. El modelo emplea la arquitectura `bailing_moe` con un total de 4.119.797.632 parámetros según los metadatos del Hub, y está orientado exclusivamente al idioma polaco (`pl`).

El entrenamiento consistió en 313 actualizaciones de AdamW con ocho etapas de pipeline, tamaño de lote 64, cinco pasos de calentamiento y una tasa de aprendizaje máxima de 1e-5, con los routers congelados. La validación arrojó una pérdida de 0,60907 sobre 128 ejemplos, y tres ejecuciones de evaluación con Łodyga obtuvieron puntuaciones de 2,47, 2,58 y 2,44 (media 2,50), con una tasa de polaco del 91% y ningún turno vacío.

Es relevante ahora como pieza experimental dentro de una línea de investigación sobre destilación de conocimiento y SFT (SimOPD) aplicada a modelos MoE en polaco, aunque sus propios resultados no aíslan el efecto de SimOPD frente al entrenamiento supervisado adicional. El modelo no tiene descargas ni likes registrados y su licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe` (Mixture-of-Experts, transformer) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `bailing_moe`, una variante de transformer con capas de mezcla de expertos (MoE). Los metadatos del Hub indican 4.119.797.632 parámetros totales, aunque no se especifica el número de parámetros activos por token ni el número de expertos. El modelo requiere `trust_remote_code`, lo que implica código personalizado incluido en el repositorio.

El entrenamiento partió del checkpoint RockTheBoat/poziomka-instruct-SimOPD-150 y aplicó un ajuste fino supervisado sobre 20.000 conversaciones en polaco (Polskie Sprawy v8, calidad 50, sin etiquetas think). Se realizaron 313 actualizaciones de AdamW en ocho etapas de pipeline, con tamaño de lote 64, cinco pasos de calentamiento y tasa de aprendizaje máxima de 1e-5. Los routers permanecieron congelados durante el SFT. La pérdida de validación fue 0,60907 sobre 128 ejemplos. El autor advierte explícitamente que los resultados no aíslan el efecto de SimOPD del entrenamiento supervisado adicional.

## Capacidades

- Generación de texto y conversación multi-turno en polaco.
- Ajuste orientado a instrucciones mediante SFT sobre conversaciones en polaco.
- Destilación de conocimiento (knowledge-distillation) como parte del pipeline SimOPD previo.
- Evaluación con el framework Łodyga, con puntuaciones medias de 2,50 y tasas de polaco del 91%.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (las conversaciones de entrenamiento son "nothink", sin etiquetas think).
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para polaco.

## Casos de uso

- Chat conversacional en polaco: el modelo puede gestionar diálogos multi-turno en polaco gracias a su SFT sobre 20.000 conversaciones de Polskie Sprawy v8, con una tasa de polaco del 91% en evaluación.
- Investigación sobre destilación de conocimiento en MoE: sirve como punto de comparación experimental frente a su checkpoint base SimOPD-150 y frente a LINK v03 con la misma receta de SFT.
- Evaluación de pipelines SFT en modelos MoE: el modelo documenta una receta reproducible (313 pasos AdamW, lote 64, lr 1e-5, routers congelados) útil para estudiar el efecto del SFT en arquitecturas `bailing_moe`.
- Prototipado de asistentes en polaco: adecuado para pruebas internas de generación de texto en polaco, aunque su carácter experimental desaconseja su uso en producción.
- Análisis comparativo de checkpoints: permite comparar métricas de Łodyga (2,47 / 2,58 / 2,44) frente a SimOPD-150 (1,19 antes de la recuperación) y LINK v03 (2,47).
- Base para experimentos de ajuste adicional: al ser un checkpoint intermedio con routers congelados, puede servir de punto de partida para nuevos experimentos de SFT o destilación en polaco.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Perdida de validacion (128 ejemplos) | 0,60907 |
| Łodyga run 1 | 2,47 |
| Łodyga run 2 | 2,58 |
| Łodyga run 3 | 2,44 |
| Łodyga media | 2,50 |
| Łodyga media por turno | 2,72 y 2,27 |
| Tasa de polaco | 91% |
| Turnos vacios | 0 |
| Run15 | 2,25 |
| SimOPD-150 antes de recuperacion | 1,19 |
| LINK v03 tras la misma receta SFT | 2,47 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.119.797.632 parámetros totales, en precisión completa (fp32) serían ~16,5 GB de pesos, en bf16/fp16 ~8,2 GB (coincide con el tamaño del repo de 8,2 GB) y en cuantización de 8 bits ~4,1 GB; en 4 bits ~2,1 GB (estimaciones calculadas a partir del número de parámetros, no datos del autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) en bf16, y en GPUs de menor VRAM con cuantización.
- Cabe en GPU consumer: sí, previsiblemente en bf16 en GPUs de 16-24 GB y en cuantización en GPUs de 8-12 GB, aunque no hay datos oficiales.
- Opciones de despliegue: no disponible; el modelo requiere `trust_remote_code` y código personalizado (`bailing_moe`), por lo que la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poziomka Instruct SimOPD-150 + SFT20k | 4.119.797.632 | no disponible | no disponible | Hugging Face, experimental |
| RockTheBoat/poziomka-instruct-SimOPD-150 (base) | no disponible | no disponible | no disponible | Hugging Face |
| LINK v03 (misma receta SFT) | no disponible | no disponible | no disponible | no disponible |
| Run15 | no disponible | no disponible | no disponible | no disponible |

Los únicos modelos comparables documentados en la información disponible son los de la misma línea experimental del autor (SimOPD-150, LINK v03 y Run15); no se dispone de comparativas con modelos externos de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como `experimental`; no hay descargas ni likes registrados.
- Licencia no disponible: no se especifican restricciones ni permisos de uso comercial; debe consultarse antes de cualquier uso en producción.
- Solo polaco: el modelo está etiquetado únicamente para `pl`; no se documenta soporte multilingüe.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de fiabilidad ni de tasas de alucinación.
- Sesgos conocidos: no documentados.
- Limitación de contexto: la longitud de contexto no está especificada.
- Requiere `trust_remote_code`: el autor recomienda revisar el código incluido antes de habilitarlo, lo que implica riesgo de seguridad si no se audita.
- Los resultados no aíslan el efecto de SimOPD del entrenamiento supervisado adicional, según el propio autor, y la diferencia entre modelos recuperados está dentro de la variación observada.
- La tasa de polaco del 91% implica que aproximadamente un 9% de las respuestas pueden no estar en polaco.
- No hay información sobre cuantizaciones disponibles, latencia, throughput ni compatibilidad con motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-SimOPD-150-SFT20k
- Modelo base: https://huggingface.co/RockTheBoat/poziomka-instruct-SimOPD-150
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link
