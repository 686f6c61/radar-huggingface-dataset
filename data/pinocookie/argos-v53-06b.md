# PinoCookie/argos-v53-06b

## Resumen

ARGOS v5.3 0.6B (hnr2 arm) es un detector de texto generado por IA de 0,6 mil millones de parametros construido por PinoCookie sobre el backbone `Qwen/Qwen3-0.6B-Base` mediante un adaptador LoRA. Reproduce la metodologia de Pangram: corpus emparejados (mirrored paired corpora), clasificador ordinal, calibracion a una tasa fija de falsos positivos y puntuacion por ventanas.

El modelo resuelve la tarea de discriminacion humano/IA en documentos de texto, con un enfasis explicito en reducir la cola de falsos positivos sobre textos humanos. No es un modelo conversacional ni de generacion: produce una puntuacion binaria en `[0, 1]` por documento. El proyecto se presenta como un hillclimb abierto hacia un objetivo de T@1% en RAID-v4 de 0,846, que esta version todavia no alcanza (media de dos semillas: 0,8331).

Es relevante porque publica con inusual transparencia sus metricas, sus falsificaciones internas y sus propios caveats, incluyendo la invalidacion de una evaluacion (EditLens) que no debe usarse para puntuarlo. Licencia Apache-2.0 para codigo y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estandar (`Qwen3ForCausalLM`, 28 capas, hidden size 1024) con adaptador LoRA y cabeza personalizada MELD v2 de clasificacion binaria |
| Parametros totales | 0,6B en el backbone; adaptador LoRA con r=16, alpha=32 (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de puntuacion de 2048 tokens (`maxlen=2048`, `half=1024`, atencion `repeat2`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | PEFT/LoRA sobre `Qwen/Qwen3-0.6B-Base` (safetensors mediante la libreria `peft`) |

## Arquitectura y entrenamiento

El backbone es un `Qwen3ForCausalLM` convencional de 28 capas y dimension oculta 1024, no hibrido, con atencion multi-cabeza estandar. Sobre el se monta un adaptador LoRA de rango 16 y alpha 32. La cabeza de clasificacion es `MeldV2Head`, implementada en PyTorch: 8 anclas humanas, 256 dimensiones de estilo, contraste por token mediante `tanh(clip)` sobre una diferencia de LSE escalada, y pooling Top-Quantile Mean con mascara de tokens. La puntuacion es por ventanas con atencion `repeat2` (half=1024, maxlen=2048) y una cabeza binaria que devuelve `score` en `[0, 1]`.

El entrenamiento usa el metodo HALO (`using_halo=True`), 2 epocas, perdida de entropia cruzada y negativos duros `paired_hn`, ejecutado en GPUs L4. El commit base y la revision del adaptador quedan registrados en los arboles de procedencia `runs/_pull/`. Se publican dos semillas del brazo hnr2: `argos-v53-06b-hnr2-s17` y `argos-v53-06b-hnr2-s23`, porque el hillclimb se juzga por brazo y no por semilla. El puntuador de produccion (`score_adapter_v5.py`) aplica `canonicalise_v2` (colapso de espacios y NFKC) de forma inline por defecto, de modo que todas las metricas publicadas se midieron sobre texto canonizado.

## Capacidades

- Deteccion de texto generado por IA: puntuacion binaria `score` en `[0, 1]` con clasificador ordinal.
- Puntuacion por ventanas con `maxlen=2048`, pensada para documentos largos troceados.
- Calibracion a tasa fija de falsos positivos frente a un umbral congelado sobre el conjunto humano `human_v2_canon`.
- Robustez de diseno frente a reglas triviales basadas en formato: el auditor registra AUROC trivial peor de 0,5000 en `eval_raid_v4`, con cero saltos de linea en ambas clases.
- NO es un modelo generativo utilizable para chat, codigo, matematicas o razonamiento abierto: su salida es una etiqueta de deteccion.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar remisiones de texto enviadas por usuarios como sospechosas de generacion por IA antes de revision humana, usando la ventana de 2048 tokens por documento y el umbral calibrado a falsos positivos bajos.
- Control de originalidad en entornos academicos (triage): el modelo actua como primera capa que descarta el grueso de los textos humanos con baja tasa de falsos positivos (FP@0.5 sobre `human_v2` de 93 y 113 de 6319 en las dos semillas) y deriva los casos dudosos a revision.
- Triage en pipelines editoriales: filtrar remisiones externas para detectar texto generado antes de la edicion, priorizando no bloquear articulos humanos gracias al ajuste de precision a umbral fijo.
- Monitorizacion de farmas de contenido SEO: procesar lotes de URLs troceadas en ventanas de 2048 tokens y agregar las puntuaciones por documento.
- Investigacion sobre deteccion de texto IA: reproduccion metodologica de Pangram con corpus emparejados y codigo de evaluacion en el repositorio, util como comparador en estudios de calibracion.
- Evaluacion de calidad de datasets sinteticos: etiquetar mezclas de datos para auditar la proporcion de texto generado antes de reentrenar otros modelos.
- Filtrado en pipelines de recoleccion de datos: descartar documentos generados en crawls antes de incorporarlos a corpus de entrenamiento, integrando el puntuador como paso previo a la deduplicacion.

## Benchmarks y rendimiento

Metricas publicadas por semilla, medidas con el umbral fijado previamente sobre `human_v2_canon`:

| Metrica | argos 0.6B s17 | argos 0.6B s23 | baseline 3-seed mean |
|---|---:|---:|---:|
| RAID-v4 AUROC | 0.9705 | 0.9708 | 0.9695 |
| RAID-v4 T@1% (umbral propio) | 0.8549 | 0.8112 | 0.8252 |
| RAID-v4 T@1% (umbral compartido 0.8737) | 0.7972 | 0.7517 | 0.8234 |
| human_v2 FP@0.5 | 93 / 6.319 | 113 / 6.319 | 219 / 6.319 |
| hardpool2 FP@0.5 | 18 / 2.000 | 17 / 2.000 | 45,7 / 2.000 |
| sealed FP (39.826 docs, umbral 0.8737) | 70 (0,176%) | 72 (0,181%) | 155 (0,389%) |

La lectura primaria del autor son las filas de umbral fijo y el AUROC. El brazo hnr2 no es una mejora en T@1%: es un intercambio precision/recall a umbral fijo. La media de T@1% del brazo (0,8331) queda por debajo del umbral de parada de 0,846, y al recalibrar con un umbral compartido la ventaja del umbral propio se invierte (media del brazo 0,7745 frente a 0,8234 del baseline, delta -0,049). El efecto verificado es la reduccion de falsos positivos humanos: se halvea el FP@0.5 de baseline (219 a 103 de media en `human_v2`) y se recorta aproximadamente 2,6x en `hardpool2` (45,7 a 17,5).

## Requisitos de hardware

- VRAM estimada: un backbone de 0,6B en precision completa ocupa del orden de 2,4 GB de pesos en float32 y aproximadamente 1,2 GB en bf16/fp16; el adaptador LoRA y la cabeza MELD v2 anaden una cantidad marginal. No hay datos oficiales de VRAM publicados.
- GPU recomendadas: no hay requisitos publicados; el entrenamiento se hizo en GPUs L4. Para inferencia de un modelo de 0,6B basta cualquier GPU consumer reciente.
- Cabe en GPU consumer: si, con amplio margen (RTX 3060, 4060, 4090, etc.), y previsiblemente tambien en CPU con cuantizacion, aunque no se documenta soporte de cuantizacion.
- Opciones de despliegue: no hay receta publicada para vLLM, llama.cpp, Ollama o TGI; el repositorio usa la libreria `peft` y un script propio de puntuacion (`score_adapter_v5.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARGOS v5.3 0.6B (hnr2) | 0,6B + LoRA | 2048 por ventana | Deteccion de texto IA (clasificador ordinal + ventanas) | Apache-2.0 | Hugging Face |
| Pangram | No disponible | No disponible | Deteccion de texto IA (metodo de referencia que este modelo reproduce) | Propietario / no disponible | No abierto |
| Baseline v53-halo-06b (familia del mismo autor) | 0,6B + LoRA | 2048 por ventana | Deteccion de texto IA (comparador congelado del hillclimb) | Apache-2.0 | Hugging Face |
| `argos-v53-06b-hnr2-s23` (semilla hermana) | 0,6B + LoRA | 2048 por ventana | Misma receta, otra semilla | Apache-2.0 | Hugging Face |

No se han identificado otros detectores abiertos comparables con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- El hillclimb esta abierto: el umbral de parada fijado (RAID-v4 T@1% 0,846 con al menos 6 brazos y 2 semillas) no se alcanza; la media de dos semillas es 0,8331. Esta release es un checkpoint, no una victoria.
- EditLens esta declarado VOID y no debe usarse para puntuar este modelo. La evaluacion `eval_editlens_canon` premia una regla de cero parametros basada en saltos de linea (0,9601 AUROC sobre ese fichero, 0,9259 en RAID, auditado el 2026-12-06). Cualquier AUROC de EditLens en el rango 0,999x es un artefacto del fichero y no se cita.
- La celda invariante al formato se satisface por construccion: el puntuador aplica `canonicalise_v2` (colapso de espacios, NFKC) por defecto, y `eval_raid_v4` no contiene saltos de linea en ninguna de las dos clases (AUROC trivial peor de 0,5000). El 0,9259 retirado pertenece a otro fichero (`eval_raid_canon`) no citado.
- La dispersion dentro del brazo es real: la diferencia de 0,0437 en T@1% entre s17 y s23 supera la ganancia frente al baseline. Cualquier cifra de una sola semilla debe leerse como una sola semilla; la resolucion con 2 semillas es de aproximadamente 0,09.
- El intercambio precision/recall implica menor recall de deteccion de texto IA a umbral fijo; el modelo prioriza no marcar textos humanos.
- No hay informacion sobre sesgos, cobertura multilingue ni alucinacion (el modelo no genera texto, pero la calibracion de umbrales puede degradarse en dominios distintos de los corpus de evaluacion).
- La licencia Apache-2.0 permite uso comercial y modificacion, con mencion de derechos de autor y aviso de licencia.
- No existen resultados publicados en el repositorio sobre latencia, cuantizacion ni despliegue en servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/PinoCookie/argos-v53-06b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorios hermanos citados: `argos-v53-06b-hnr2-s17` y `argos-v53-06b-hnr2-s23` (URLs no disponibles en la informacion proporcionada)
- Analisis internos citados en la model card: `evidence/analysis/SHARED_BAR_REDERIVATION.md`, `evidence/analysis/TRIM_SENSITIVITY.md`, `evidence/analysis/TRIVIAL_RULE_AUDIT_V53.md`, `AUDIT-2026-12-06.md` (URLs no disponibles)
- Paper o blog de Pangram (metodo de referencia): no disponible en la informacion proporcionada
