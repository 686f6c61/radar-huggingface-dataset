# SZLHOLDINGS/salad-frontier-r33-challenger-lora

## Resumen

salad-frontier-r33-challenger-lora es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B, orientado a generacion de texto. Se presenta como un "challenger" dentro de un marco interno de evaluacion denominado "governed-AI estate", en el que cada candidato se somete a una puerta de calidad bloqueada (gate) con umbral fijo. El adaptador obtuvo una puntuacion global de 0.9271 frente a un umbral de 0.9322, es decir, el 99.45 % del gate, y fue marcado como RED_EVAL_GATE_FAIL con el campeon vigente (r20-shrink25) retenido.

El interes del artefacto no es su rendimiento bruto, sino su publicacion deliberada como "near-miss" documentado: el autor sostiene que publicar un candidato fallido con las recepciones de puntuacion demuestra que los umbrales no se ajustan a conveniencia. El adaptador ocupa 31.465.896 bytes y se distribuye en formato PEFT/safetensors con licencia Apache 2.0. No se proporcionan datos sobre arquitectura interna del modelo base, contexto, idiomas o cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador de 31.465.896 bytes; parametros del base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repo | 0.0 GB (adaptador de ~31,5 MB) |
| SHA256 del adaptador | e5d5a9fc7a4441d20b82b8f8d60623a651cff0b4a8057af27339d5009075d2a4 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre el modelo base Qwen/Qwen3.5-9B. La model card no detalla el rango, los modulos objetivo, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset de entrenamiento. Tampoco se indica si hubo RLHF, DPO o cualquier otra etapa de alineamiento.

La innovacion declarada no es tecnica del adaptador en si, sino metodologica: el adaptador forma parte de una "challenger ladder" evaluada contra un gate bloqueado (0.9322) con protocolo de "measured truth doctrine". El veredicto fue RED_EVAL_GATE_FAIL porque el protocolo exige superar todos los pilares, no solo el numero global. El adaptador se conserva tambien byte-exacto en almacenamiento gratuito de GitHub mediante 61 chunks base64 con manifiesto sha256 y reensamblador incluido.

## Capacidades

- Generacion de texto (pipeline declarado: text-generation).
- Capacidad de razonamiento, codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- El adaptador esta pensado para cargarse junto al base Qwen/Qwen3.5-9B mediante PEFT; sus capacidades efectivas dependen del modelo base.

## Casos de uso

- Evaluacion de gobernanza de modelos: el adaptador sirve como caso de estudio reproducible de un candidato que no supera un umbral bloqueado, util para equipos que disenan pipelines de promocion con gates fijos y quieren auditar como se comporta un "near-miss".
- Auditoria de provenance: al publicarse con sha256 del adaptador y recepciones de puntuacion en un dataset separado, permite verificar integridad y trazabilidad de artefactos en entornos regulados.
- Investigacion sobre LoRA sobre Qwen3.5-9B: permite inspeccionar un adaptador real de ~31,5 MB para estudiar tecnicas de ajuste fino de bajo rango sobre ese base concreto.
- Reproduccion de evaluaciones: combinado con el dataset de recepciones (szl-frontier-receipts-holo), permite reproducir la puntuacion 0.9271 y compararla con el gate 0.9322.
- Pruebas de carga de adaptadores PEFT: util como fixture en tests de integracion de pipelines que cargan adaptadores LoRA sobre modelos Qwen.
- Docencia y divulgacion: ejemplo practico de publicacion honesta de resultados negativos en IA open source, con artefacto verificable byte a byte.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion global del adaptador | 0.9271 |
| Umbral del gate (bloqueado) | 0.9322 |
| Porcentaje del gate alcanzado | 99.45 % |
| Veredicto | RED_EVAL_GATE_FAIL - INCUMBENT RETAINED |
| Promocion | HOLD (campeon r20-shrink25 retenido) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la puntuacion interna del protocolo de evaluacion del autor, sin desglose por pilares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3.5-9B, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible (depende del base).
- Opciones de despliegue: carga mediante la libreria peft sobre el base Qwen/Qwen3.5-9B; no se indican opciones de servidor (vLLM, TGI, llama.cpp, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el adaptador en si ocupa ~31,5 MB, por lo que el coste de almacenamiento es minimo; el coste computacional recae integramente en el modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| salad-frontier-r33-challenger-lora | LoRA sobre Qwen3.5-9B | adaptador ~31,5 MB (base no disponible) | no disponible | 0.9271 vs gate 0.9322 (metrica interna) | Apache 2.0 | Hugging Face + GitHub (61 chunks base64) |
| r20-shrink25 (campeon vigente, citado en la card) | no disponible | no disponible | no disponible | supera el gate (campeon retenido) | no disponible | no disponible |
| Qwen/Qwen3.5-9B (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla de las referencias internas del propio autor.

## Limitaciones y advertencias

- El adaptador no supera el gate de evaluacion del autor (0.9271 < 0.9322) y su veredicto es RED_EVAL_GATE_FAIL; no esta promocionado como campeon.
- La metrica 0.9271 es interna del protocolo del autor; no es comparable con benchmarks publicos estandar y no se desglosa por pilares.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma; al no declararse idiomas, no puede asumirse cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso efectivo depende tambien de la licencia y condiciones del modelo base Qwen/Qwen3.5-9B, no detalladas aqui.
- El repositorio figura con tamano 0.0 GB en Hugging Face; el adaptador se referencia tambien como artefacto byte-exacto en GitHub, por lo que conviene verificar integridad con el sha256 publicado antes de usarlo en produccion.
- No hay informacion sobre cuantizaciones, contexto maximo ni requisitos de hardware; cualquier despliegue en produccion requiere evaluar primero el modelo base.
- La model card incluye elementos graficos (SVG) y referencias a un "estate" de gobernanza propio; parte del contenido es narrativo y no tecnico.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-frontier-r33-challenger-lora
- Dataset de recepciones y escalera de challengers: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
- Repositorio GitHub de evidencia (61 chunks base64 + manifiesto sha256): https://github.com/szl-holdings/szl-evidence-mandate
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
