# SirScalpel/DeepSeek-V4.1-SharedHead-Drafter-v6-Research

## Resumen

DeepSeek-V4.1-Shared-Head-Drafter-v6-Research es un *drafter* especulativo externo de tipo EAGLE, desarrollado por SirScalpel para su uso con el modelo DeepSeek-V4.1-Flash. Se trata de una red de 3 capas y 1.024 dimensiones ocultas que comparte las *embeddings* y la cabeza LM congeladas del modelo objetivo, y cuyo propósito es acelerar la generación autoregresiva mediante decodificación especulativa. El repositorio publica los pesos (INT8 y BF16 en formato EGL2) junto con los registros de evaluación y un postmortem técnico.

La relevancia de esta ficha es inusual: el autor la publica explícitamente como un **resultado negativo**. El drafter no supera la puerta de promoción a producción definida por el propio autor (`val_general top-1 >= 52,0 %` y `dl_k5 >= 2,60`) y, en inferencia real con doble GPU, resulta entre un 30 % y un 75 % más lento que la autoespeculación integrada de DeepSeek-V4.1 (`dspark`, basada en 24 expertos reales del MoE de 384 expertos). El interés técnico reside en la diagnosis detallada de los errores de integración en C++ que provocaron una caída de aceptación del 52,29 % (offline) al 18 % (live) y en la corrección documentada hasta una concordancia coseno de 1,000000 entre rutas Python y C++.

El tamaño del repositorio es de 0,1 GB y el pipeline de Hugging Face no está disponible; no se trata de un modelo generativo desplegable de forma directa, sino de un artefacto de investigación para integrarse en un motor de inferencia compatible con el formato EAGL2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo EAGLE de 3 capas (transformer), con embeddings y cabeza LM compartidas y congeladas del modelo objetivo |
| Parametros totales | 39 tensores en el export EGL2; el archivo BF16 ocupa 94,08 MiB (98.651.140 B) y el INT8 47,21 MiB (49.505.284 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 y BF16 (formato de peso propietario EGL2); comparte embeddings `Q8_0` y cabeza LM `Q6_K` congeladas del objetivo |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | EGL2 (`ds_eagle_v6_full_int8.eagl2`, `ds_eagle_v6_full_bf16.eagl2`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El drafter sigue un diseño EAGLE de profundidad 3 (`3L`) con `d=1024`, `n_heads=16`, `n_kv_heads=4`, `head_dim=64` y `d_ff=2560`. En lugar de generar *tokens* desde cero, consume estados ocultos intermedios del modelo objetivo tomados de tres *taps* en las capas `[37, 38, 39]` de un objetivo con dimensión oculta `D=5120`. Las *embeddings* de entrada y la cabeza LM de salida no se entrenan: reutiliza la cabeza `Q6_K` del objetivo (`V=129.280`, 0,0 % OOV) y las *embeddings* `Q8_0` fijadas en memoria de host UVA (670,7 MiB) sin ocupar VRAM. El export EGL2 consta de 39 tensores con `flags=0xb`.

El entrenamiento se realizó durante 25 épocas (996,8 s de tiempo total, mejor checkpoint en la época 25) sobre 1.330.666 registros de profesor, combinando 867.406 del conjunto `v2` y 463.260 del conjunto `v3`, con prompts generales y trazas de agente Hermes. La pérdida combina destilación KL Top-64 del profesor, entropía cruzada, una pérdida de *rollout* de 4 pasos y alineamiento de estados ocultos. La progresión es monótona pero se estanca: la CE de entrenamiento baja de 6,9938 a 1,5748 y la KL de 7,1621 a 1,2890, mientras que la aceptación Top-1 en `val_general` solo alcanza el 40,86 % (`dl_k5=1,619`, `dl_k8=1,630`), lejos de la puerta de promoción. El postmortem documenta cuatro defectos de integración en C++: desajuste de *embedding* no atada (`output.weight` frente a `token_embd.weight`), sobrescritura acumulativa del residual en pasos `s >= 1`, reutilización asíncrona de punteros de host y ausencia de *clamping* de valores atípicos a `[-65000, 65000]` antes del almacenamiento BF16.

## Capacidades

- **Decodificación especulativa sobre DeepSeek-V4.1-Flash**: genera borradores de hasta 5 u 8 *tokens* (`dl_k5`, `dl_k8`) que el modelo objetivo verifica en un solo paso.
- **Aprovechamiento de estados ocultos intermedios**: consume los *taps* de las capas 37, 38 y 39 del objetivo, sin necesidad de reejecutar el modelo completo para generar el borrador.
- **Reutilización de vocabulario y cabeza del objetivo**: al compartir la cabeza `Q6_K` (`V=129.280`) garantiza un 0,0 % de *tokens* OOV en los conjuntos de validación.
- **Mayor aceptación en dominios estructurados y de agente**: 76,05 % en `tool_calls`, 78,17 % en `think` y 74,35 % en prosa dentro de `val_hermes`, frente a 45,54 % en `json` en ese mismo conjunto.
- **Soporte de *rollout* multitoken**: entrenado con pérdida de *rollout* de 4 pasos y verificado hasta `s=0..4`.
- **No es un modelo de chat ni de generación autónoma**: no dispone de capacidad de *tool calling*, visión, audio ni razonamiento propio; su única función es proponer *tokens* candidatos para el objetivo.

## Casos de uso

- **Investigación en decodificación especulativa para MoE de gran tamaño**: el repositorio sirve como referencia reproducible de un enfoque EAGLE externo que fracasa frente a la autoespeculación nativa; útil para investigadores que quieran evitar repetir el mismo camino muerto.
- **Estudio de errores de integración en motores de inferencia**: el postmortem y las correcciones documentadas (desajuste de *embedding* atada/no atada, sobrescritura de residual, carreras de punteros asíncronos, *clamping* de atípicos) son una guía concreta de verificación numérica entre rutas Python y C++.
- **Auditoría de paridad numérica entre implementaciones**: la metodología de comparación coseno por paso de *rollout* (`max_abs=0,0` en la búsqueda de *embedding* `Q6_K`) es reutilizable en cualquier integración de drafter especulativo.
- **Evaluación de puertas de promoción a producción**: la definición de métricas (`val_general top-1`, `dl_k5`, `dl_k8`) y su aplicación como criterio binario de aceptación puede adoptarse como plantilla de *gating* en equipos de inferencia.
- **Caracterización de dominios de aceptación**: los desgloses por dominio (`json`, `code`, `math_think`, `general_qa`, `prose`, `tool_calls`, `think`) permiten decidir en qué cargas de trabajo un drafter externo tiene sentido y en cuáles no.
- **Banco de pruebas de motores dual-GPU con memoria limitada**: el diseño con embeddings en host UVA (0 MiB de VRAM) y pesos INT8 de 47,21 MiB permite experimentar con especulación en configuraciones de doble GPU de 16 GB sin sacrificar VRAM al borrador.

## Benchmarks y rendimiento

Evaluación offline en el mejor checkpoint (época 25), con la puerta de promoción en **FAIL** (`hard_gate_gen_52_dl26: false`).

`val_general` (3.764 *tokens*, 0,0 % OOV):

| Dominio | Tokens | Top-1 | `dl_k5` | `dl_k8` |
| --- | ---: | ---: | ---: | ---: |
| **Global** | **3.764** | **40,86 %** | **1,619** | **1,630** |
| `json` | 361 | 58,45 % | 2,239 | n/a |
| `code` | 1.004 | 52,29 % | 1,677 | n/a |
| `math_think` | 764 | 44,11 % | 1,696 | n/a |
| `general_qa` | 634 | 30,60 % | 1,488 | n/a |
| `prose` | 1.001 | 27,07 % | 1,354 | n/a |

`val_hermes` (1.679 *tokens*, 0,0 % OOV):

| Dominio | Tokens | Top-1 | `dl_k5` | `dl_k8` |
| --- | ---: | ---: | ---: | ---: |
| **Global** | **1.679** | **63,25 %** | **2,556** | **2,783** |
| `tool_calls` | 263 | 76,05 % | 3,190 | n/a |
| `think` | 284 | 78,17 % | 3,123 | n/a |
| `prose` | 191 | 74,35 % | 3,114 | n/a |
| `code` | 436 | 61,47 % | 2,500 | n/a |
| `json` | 505 | 45,54 % | 1,552 | n/a |

Comparativa live en doble GPU (A/B frente a `dspark`):

| Motor / modo | Carga | Rendimiento | `dl` medio | Tasa de aceptación |
| --- | --- | ---: | ---: | ---: |
| `v6_full` INT8 | Código | 22,8 tok/s | 1,4 | 18 % |
| `v6_full` INT8 | Razonamiento | 27,4 tok/s | 1,3 | 34 % |
| `dspark` integrado (frío) | Código / razonamiento | 40,1 a 45,7 tok/s | 2,7 a 3,2 | 71 % a 79 % |
| `dspark` integrado (caliente) | Mezcla de producción | 90 a 190 tok/s | 5,1 a 7,7 | alta |

La caída del 52,29 % offline al 18 % live se atribuyó a los cuatro errores de integración en C++; tras corregirlos se verificó una concordancia coseno de 1,000000 entre Python y C++ (`max_abs=0,0`), pero los resultados numéricos del A/B posterior a la corrección están truncados en la información disponible.

## Requisitos de hardware

- **VRAM del drafter**: mínima. Los pesos INT8 ocupan 47,21 MiB y los BF16 94,08 MiB; las *embeddings* compartidas `Q8_0` (670,7 MiB) residen en memoria de host UVA con 0 MiB de VRAM adicional, y la cabeza LM `Q6_K` se dequantiza directamente en GPU desde el objetivo.
- **VRAM total del sistema**: la determina el modelo objetivo DeepSeek-V4.1-Flash, no el drafter. El A/B se ejecutó en dos GPU de consumo de 16 GB cada una.
- **GPU recomendadas**: el autor solo documenta el escenario de doble GPU de 16 GB; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- **Cabe en GPU de consumo**: sí en el caso del drafter (menos de 100 MiB de pesos), condicionado a la VRAM que exija el modelo objetivo.
- **Opciones de despliegue**: requiere un motor compatible con el formato EGL2 y con el objetivo DeepSeek-V4.1-Flash. El autor emplea un motor de inferencia propio para doble GPU. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 5,9 ms por borrador en la referencia v3; 22,8 tok/s (código) y 27,4 tok/s (razonamiento) en live con el drafter activo, frente a 40,1-45,7 tok/s en frío y 90-190 tok/s en caliente con `dspark`.
- **Requisito de integración**: al activarse, desactiva la autoespeculación integrada `dspark`, por lo que el rendimiento neto depende de superar a `dspark` en aceptación.

## Comparativa con modelos similares

| Criterio | Shared-Head Drafter v6 | `dspark` integrado (DeepSeek-V4.1) | Drafter EAGLE estándar |
| --- | --- | --- | --- |
| Origen | Externo, repositorio de investigación (SirScalpel) | Integrado en el modelo objetivo | Externo, implementación de referencia |
| Parámetros / estructura | 3 capas, `d=1024`, 39 tensores, 47,21 MiB INT8 | 24 expertos reales del MoE de 384 expertos | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Tasa de aceptación | 18 %-34 % live; 40,86 % Top-1 offline | 71 %-79 % en frío | No disponible |
| `dl` medio | 1,3-1,4 live | 2,7-3,2 (frío), 5,1-7,7 (caliente) | No disponible |
| Licencia | other | La del modelo objetivo | No disponible |
| Disponibilidad | Pública en Hugging Face (0 descargas, 1 like) | Integrada en el objetivo | No disponible |

No se dispone de datos de benchmarks de los drafters EAGLE de referencia en la información proporcionada, por lo que la comparación cuantitativa se limita a `dspark`.

## Limitaciones y advertencias

- **Resultado negativo declarado**: el autor indica explícitamente que el drafter no supera su puerta de promoción (`val_general top-1 >= 52,0 %` y `dl_k5 >= 2,60`) y no debe promocionarse a producción.
- **Caída de rendimiento en inferencia real**: 22,8-27,4 tok/s frente a 40,1-45,7 tok/s de `dspark` en frío; activar el drafter desactiva `dspark`, por lo que el rendimiento neto empeora.
- **Asimetría de aceptación por dominio**: muy baja en prosa (27,07 %) y `general_qa` (30,60 %) dentro de `val_general`; alta en `tool_calls` (76,05 %) y `think` (78,17 %) dentro de `val_hermes`. Los conjuntos no son directamente comparables entre sí.
- **Cifras live no cotejadas tras las correcciones**: el A/B posterior al arreglo de alineación C++ aparece truncado en la información disponible, de modo que no se conoce el rendimiento real definitivo.
- **Formato propietario**: los pesos solo existen como EGL2, lo que obliga a usar un motor compatible y limita la portabilidad frente a safetensors o GGUF.
- **Dependencia estricta del objetivo**: comparte *embeddings* y cabeza LM congeladas de DeepSeek-V4.1-Flash (`tap_layers=[37, 38, 39]`); no funciona con otro modelo objetivo y la profundidad asume un objetivo de al menos 40 capas con `D=5120`.
- **Idiomas y contexto no documentados**: no se indica cobertura lingüística ni longitud de contexto del drafter.
- **Licencia `other` sin términos detallados en la información disponible**: no puede asumirse uso comercial sin revisar el texto completo de la licencia.
- **Sesgos y alucinación**: no se documentan sesgos del drafter; al ser un modelo de borrador que el objetivo verifica, el riesgo de alucinación se traslada al mecanismo de verificación, que puede aceptar borradores sesgados en contextos de baja probabilidad.
- **Estado del repositorio**: 0 descargas y 1 like; es un artefacto de investigación sin mantenimiento ni soporte declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SirScalpel/DeepSeek-V4.1-Shared-Head-Drafter-v6-Research
- Sitio del autor: https://sirscalpel.pages.dev
- Modelo base: https://huggingface.co/SirScalpel/DeepSeek-v4.1-flash-1214-Oblit-Scalpel
