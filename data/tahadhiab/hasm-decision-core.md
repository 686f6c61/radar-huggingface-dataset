# tahadhiab/hasm-decision-core

## Resumen

Hasm-decision-core (v0.2.1, borrador privado) es un sistema de clasificación y toma de decisiones calibrado, orientado al árabe, desarrollado por el usuario tahadhiab y construido sobre el modelo base oddadmix/laya-arabic. Su objetivo es resolver tareas de decisión binaria y multietiqueta en árabe (incluyendo árabe estándar moderno y dialecto yemení) con probabilidades bien calibradas, es decir, con una fiabilidad de la confianza emitida (ECE bajo). Está pensado para integrarse en el proyecto Hasm_decide, un pipeline de decisión documental.

El modelo se distribuye como artefacto ONNX de 1,4 GB en el repositorio, con cabecera de clasificación entrenada sobre el backbone de laya-arabic. La model card reporta resultados de una suite de evaluación congelada de 300 ejemplos (hasm_eval_ar_v01.jsonl) con precisión media de 0,9178 ± 0,0123 en tres semillas y ECE de 0,0693, lo que lo hace relevante para despliegues en los que la confianza del clasificador debe ser explotable (triage documental, moderación, routing).

No hay información pública sobre número de parámetros ni longitud de contexto del backbone; la ficha marca esos campos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone oddadmix/laya-arabic) con cabecera de clasificación calibrada |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportado en ONNX; el repo pesa 1,4 GB) |
| Idiomas soportados | Árabe (MSA y dialecto yemení) e inglés (ar, en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.safetensors no incluido en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oddadmix/laya-arabic y añade una cabecera de clasificación entrenada específicamente para decisiones documentales en árabe. La model card distingue entre el modelo base con calibración zero-shot (`oddadmix_laya_arabic_zs_cal`) y las variantes con `head_only_cal` entrenadas con distintas semillas (s42, s102, s202), lo que indica un entrenamiento de la cabeza sobre features del backbone congelado. También se comparan contra un baseline más pequeño, silma_100m_head_only_cal.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. No consta ninguna innovación técnica adicional más allá de la calibración de probabilidades y la evaluación específica por dialecto (MSA frente a yemení) y por dominio (doc_triage).

## Capacidades

- Clasificación y toma de decisiones en árabe (estándar y dialecto yemení) con salidas probabilísticas calibradas.
- Soporte de documentos y triaje documental (categoría doc_triage en la suite de evaluación).
- Confianza calibrada utilizable para umbrales de decisión y routing entre etapas de un pipeline.
- Evaluación multi-seed reproducible (media y desviación estándar reportadas).
- Exportación a ONNX para inferencia portable.
- Soporte de inglés declarado en los metadatos (ar, en), aunque no se reportan métricas específicas para inglés.
- No hay evidencia de capacidades de generación de texto, tool calling, agentes, visión o audio en la información disponible.

## Casos de uso

- Triaje documental en árabe: clasificación de documentos entrantes en categorías de decisión con umbrales basados en la confianza calibrada (ECE ≈ 0,07), adecuado para pipelines que requieren derivar casos dudosos a revisión humana.
- Enrutamiento de tickets o solicitudes en árabe estándar y yemení: el modelo distingue entre variedades de árabe con precisión específica reportada (MSA ≈ 0,947, yemení ≈ 0,864), útil en sistemas de atención con usuarios de distintos dialectos.
- Moderación y filtrado de contenido en árabe: el bajo ratio de falsos positivos de algunas variantes (FAR 0,0833 en s102) permite reducir falsas alarmas en colas de moderación.
- Automatización de decisiones de negocio con umbral de confianza: la calibración de probabilidades permite fijar umbrales explícitos de aceptación/rechazo en lugar de depender de la etiqueta argmax.
- Integración en infraestructura ONNX ligera: el artefacto ONNX permite desplegar en entornos con TensorRT, ONNX Runtime o servicios de inferencia sin GPU de gran tamaño (dependiendo del tamaño real del backbone, no disponible).
- Evaluación comparativa de clasificadores árabes en investigación: la suite congelada hasm_eval_ar_v01.jsonl (n=300) y las métricas por variante (Acc, Macro-F1, ECE, FAR, MSA, yemení, mixed, doc_triage) facilitan la comparación con otros modelos árabes.

## Benchmarks y rendimiento

Suite A (`hasm_eval_ar_v01.jsonl`, n=300):

| Modelo | Acc | Macro-F1 | ECE | FAR | MSA | Yemeni | Mixed | doc_triage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| oddadmix_laya_arabic_zs_cal | 0,8000 | 0,8568 | 0,0825 | 0,2500 | 0,7833 | 0,7714 | 0,8667 | 0,4833 |
| laya_head_only_cal_s42 | 0,9033 | 0,9238 | 0,0691 | 0,2167 | 0,9417 | 0,8381 | 0,9333 | 0,8500 |
| laya_head_only_cal_s102 | 0,9333 | 0,9132 | 0,0769 | 0,0833 | 0,9583 | 0,8762 | 0,9733 | 0,8500 |
| laya_head_only_cal_s202 | 0,9167 | 0,9101 | 0,0619 | 0,1500 | 0,9417 | 0,8762 | 0,9333 | 0,8333 |
| silma_100m_head_only_cal | 0,8267 | 0,8354 | 0,0619 | 0,0000 | 0,8500 | 0,8286 | 0,7867 | 0,6833 |

Media ± desviación estándar en 3 semillas de `laya_head_only_cal`: Acc 0,9178 ± 0,0123; Macro-F1 0,9157 ± 0,0058; ECE 0,0693 ± 0,0061; MSA 0,9472 ± 0,0079; Yemeni 0,8635 ± 0,0180.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el repositorio pesa 1,4 GB en ONNX, por lo que la inferencia en CPU o GPU consumer es viable con cuantización, pero no se detalla el tamaño real del backbone.
- GPU recomendadas: no disponible. Al ser un artefacto ONNX de 1,4 GB, debería ejecutarse en GPUs consumer (RTX 3060/4090) y en entornos CPU; no se confirma.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del artefacto ONNX; no se especifica una cifra verificada.
- Opciones de despliegue: ONNX Runtime, TensorRT y servicios compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el archivo `model.safetensors` (~1,29 GB) no se subió por un fallo de descarga local (`IncompleteRead`); la versión 0.3 prevé exportar ONNX directamente en Kaggle.

## Comparativa con modelos similares

| Modelo | Confirmado base | Acc | ECE | Idiomas | Licencia | Disponibilidad |
| --- | --- | ---: | ---: | --- | --- | --- |
| hasm-decision-core (laya s102) | laya-arabic | 0,9333 | 0,0769 | ar, en | Apache-2.0 | ONNX en HF |
| oddadmix_laya_arabic_zs_cal | laya-arabic | 0,8000 | 0,0825 | ar | no disponible | baseline |
| silma_100m_head_only_cal | silma (100 M) | 0,8267 | 0,0619 | ar | no disponible | baseline |

Comparativa con modelos alternativos de la misma tarea fuera de la suite reportada: no disponible.

## Limitaciones y advertencias

- Es un borrador privado (v0.2.1): la model card indica que el `model.safetensors` no se subió y que la exportación ONNX definitiva está pendiente en v0.3.
- Sin información sobre sesgos específicos del modelo ni del backbone.
- Riesgo de alucinación no evaluado; el modelo es clásificador, pero las decisiones pueden ser erróneas en casos fuera de la distribución de entrenamiento.
- Las métricas se reportan solo sobre una suite congelada de 300 ejemplos; la generalización fuera de ese dominio (MSA/yemení/doc_triage) no está verificada.
- El idioma principal es árabe; las capacidades en inglés están declaradas en los metadatos pero no documentadas con métricas.
- No se especifican limitaciones de contexto ni longitud máxima de entrada.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar la licencia del modelo base oddadmix/laya-arabic, no disponible en la ficha.
- No hay información sobre número de parámetros, lo que impide dimensionar con precisión los requisitos de memoria.
- No se documentan integraciones con herramientas de despliegue estándar (vLLM, llama.cpp, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/hasm-decision-core
- Repositorio Hasm_decide: https://github.com/tahadeab-ai/Hasm_decide
- Modelo base: oddadmix/laya-arabic (referenciado como `base_model` en los metadatos)
