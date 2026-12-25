# ThakiCloud/MetisRCA-E4B

## Resumen

MetisRCA-E4B es un modelo especializado en diagnóstico de causa raíz (root-cause analysis, RCA) de incidentes, publicado por ThakiCloud como un fine-tune de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. El modelo recibe un síntoma, una lista de causas candidatas provenientes de un runbook y un conjunto de observaciones de solo lectura con identificadores, y responde con un único objeto JSON que contiene la causa raíz demostrable, los identificadores de las observaciones que la deciden, la siguiente herramienta a invocar o `INSUFFICIENT_EVIDENCE` cuando la evidencia no basta.

Su relevancia radica en el diseño explícito para la abstención y el anclaje en evidencia: está pensado como capa de selección de evidencia dentro de un bucle de agente de diagnóstico de incidentes, no como un modelo de propósito general. El checkpoint BF16 original almacena 8.000 millones de parámetros totales (7.520 millones en los ficheros GGUF, que excluyen las torres de audio y visión del checkpoint original) y está orientado a despliegue on-device, con tres cuantizaciones GGUF publicadas.

La familia incluye otros especialistas sobre la misma base (FleetWorker-E4B y KO-VoicePersona-E4B) con licencia OpenMDW-1.1 y el mismo esquema de ficheros: adaptador PEFT, pesos BF16 fusionados y tres GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Nemotron 3.5 Bolt E4B; etiqueta `gemma4` en los tags) |
| Parametros totales | 8,00 B en el checkpoint BF16 original; 7,52 B en los GGUF (sin torres de audio y visión) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (fusionado), Q4_K_M, Q4_K_M-NV, Q8_0, adaptador PEFT (LoRA) |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` y se obtiene mediante un fine-tune con LoRA (adaptador publicado en `adapter/`). Se usa con la plantilla de chat del checkpoint base y con el modo de razonamiento desactivado (`enable_thinking=False`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es el contrato de salida estricto: una llamada por estado de diagnóstico, con un objeto JSON de cuatro campos (`root_cause`, `evidence_ids`, `next_tool`, `confidence_state`). Las etiquetas de entrenamiento provienen de ground truth de benchmark y de reglas, no de un modelo de lenguaje. Además, se publica una política de abstención en tiempo de inferencia (`abstain_policy.py`, calibrada como v4) que opera sobre los mismos pesos y eleva el top-1 en mecanismos nunca vistos de 0,783 a 0,824 en Cloud-OpsBench, reduciendo la sobre-abstención del 15 % al 9,4 % sin aumentar las causas fabricadas.

## Capacidades

- Generación de texto estructurada: devuelve exactamente un objeto JSON con causa raíz, evidencia, siguiente herramienta y estado de confianza.
- Diagnóstico de causa raíz sobre candidatos de runbook y observaciones de solo lectura.
- Selección de evidencia decisiva mediante identificadores de observación.
- Abstención explícita: responde `INSUFFICIENT_EVIDENCE` y propone la siguiente herramienta de solo lectura cuando la evidencia no determina la causa.
- Soporte de bucles de agente multi-paso: cada llamada corresponde a un estado de diagnóstico y el agente puede iterar tras recibir `next_tool`.
- Capacidad multilingüe: solo inglés (en).
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`) en la plantilla del checkpoint base.
- No se documentan capacidades de visión, audio ni tool calling genérico; el campo `next_tool` es parte del contrato JSON del dominio.

## Casos de uso

- Diagnóstico de incidentes en Kubernetes: el modelo recibe el síntoma de una alerta y las observaciones recogidas (estado de pods, eventos, métricas) y devuelve la causa raíz con los identificadores de las observaciones que la demuestran, lo que permite a un agente cerrar el diagnóstico o pedir más evidencia.
- Capa de abstención en un pipeline de RCA: integrado antes de un modelo mayor o de un revisor humano, filtra los casos en los que la evidencia es insuficiente y evita veredictos inventados (tasa de causas fabricadas de 0,0026 en el split interno).
- Bucles de agente con herramientas de solo lectura: el campo `next_tool` indica al orquestador qué inspeccionar a continuación, de modo que el agente itera hasta obtener `RESOLVED` o agotar el presupuesto de llamadas.
- Plataformas de IA con GPU y bases de datos: el prompt del sistema está orientado a plataformas Kubernetes/GPU/DB, por lo que encaja en alertas de entrenamiento, inferencia o almacenamiento con runbooks propios.
- Punto de partida para fine-tunes de dominio: el adaptador PEFT y los pesos fusionados permiten reentrenar sobre otro runbook o formato de telemetría manteniendo el contrato JSON.
- Investigación sobre abstención en modelos pequeños: la política `abstain_policy.py` y las métricas de sobre-abstención y causas fabricadas sirven como base reproducible para estudiar calibración de evidencia.
- Despliegue on-device o en el borde: las cuantizaciones Q4_K_M (5,34 GB) y Q4_K_M-NV (6,18 GB) permiten ejecutar el diagnóstico en equipos con recursos limitados cerca de la telemetría.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split interno `test_unseen` (1.566 filas; top-1 calculado sobre las 754 filas determinables):

| Metrica | Valor |
|---|---|
| Top-1 | 0,8727 |
| Evidence F1 | 0,8183 |
| Fabricated-cause rate (menor es mejor) | 0,0026 |

Comparaciones declaradas en la model card:

| Escenario | Metrica | MetisRCA-E4B | Qwen3.5-4B |
|---|---|---|---|
| Mecanismos nunca vistos, sin política de abstención | Cloud-OpsBench like-for-like | 0,783 | 0,831 |
| Mecanismos nunca vistos, con política v4 | Cloud-OpsBench like-for-like | 0,828 | 0,831 |
| Mecanismos nunca vistos, con política v4 | Top-1 | 0,824 | no disponible |
| Sobre-abstención en filas determinables de mecanismos no vistos | Tasa | ~15 % sin política; 9,4 % con política v4 | no disponible |

## Requisitos de hardware

- Tamaño de los ficheros GGUF: Q4_K_M 5,34 GB (5,68 bits por peso sobre 7,52 B) y Q4_K_M-NV 6,18 GB (6,58 bits por peso); Q8_0 y BF16 fusionado también publicados, sin tamaño detallado en la información disponible.
- El repo completo ocupa 35,7 GB, pero solo es necesario descargar el formato que se vaya a usar.
- No se dispone de cifras de VRAM por cuantización más allá del tamaño de fichero; el modelo está etiquetado como `on-device`, lo que sugiere viabilidad en GPU de consumo con las cuantizaciones de 4 bits.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y servidores compatibles con GGUF (los ficheros incluyen matriz de importancia `imatrix`); el adaptador PEFT se carga sobre el checkpoint base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetisRCA-E4B | 8,00 B (7,52 B en GGUF) | no disponible | RCA de incidentes con abstención | OpenMDW-1.1 | Hugging Face, 2.039 descargas |
| Qwen3.5-4B | no disponible | no disponible | propósito general; referencia en Cloud-OpsBench like-for-like (0,831) | no disponible | no disponible |
| FleetWorker-E4B | misma base (8,00 B) | no disponible | etiquetado de flujo de trabajo en tableros de tareas | OpenMDW-1.1 | Hugging Face |
| KO-VoicePersona-E4B | misma base (8,00 B) | no disponible | persona hablada en coreano y tool calls (preview) | OpenMDW-1.1 | Hugging Face |

## Limitaciones y advertencias

- En mecanismos nunca vistos durante el entrenamiento rinde por debajo de Qwen3.5-4B (0,783 frente a 0,831 en Cloud-OpsBench like-for-like).
- Sobre-abstiene en aproximadamente el 15 % de las filas determinables de mecanismos no vistos; la política v4 reduce esa cifra al 9,4 %.
- Solo soporta inglés.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial, ya que la model card la declara como `other`.
- Los benchmarks son internos y no verificados (`verified: false`), sobre un split propietario de 1.566 filas; no son directamente comparables con evaluaciones públicas.
- El contrato de salida exige la plantilla de chat del checkpoint base con el razonamiento desactivado; desviarse de ese formato puede degradar la calidad del JSON.
- Los ficheros GGUF no incluyen las torres de audio y visión del checkpoint original.
- La tasa de causas fabricadas es baja pero no nula (0,0026), por lo que se recomienda revisión humana o de un modelo mayor en producción.
- El modelo está pensado para observaciones de solo lectura; no debe usarse para ejecutar acciones correctivas directamente.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ThakiCloud/MetisRCA-E4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Colección de especialistas Bolt E4B: https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0
- FleetWorker-E4B: https://huggingface.co/ThakiCloud/FleetWorker-E4B
- KO-VoicePersona-E4B: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Model card en coreano: https://huggingface.co/ThakiCloud/MetisRCA-E4B/blob/main/MODEL_CARD.ko.md
