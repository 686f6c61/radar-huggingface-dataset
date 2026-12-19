# ngoan/milmmt-46-1b-v128k-sm8850-exp

## Resumen

MiLMMT-46-1B v128k (4-Language Vocab Pruned: VI/EN/ZH/KO) es un paquete de inferencia LiteRT-LM experimental derivado de `xiaomi-research/MiLMMT-46-1B-v1.0`, un modelo de traduccion automatica de 1.000 millones de parametros desarrollado por Xiaomi Research. El paquete ha sido preparado por Team HexaVoice para evaluacion en dispositivos Snapdragon SM8850 (HTP v81) y en CPU de iOS y Android.

El trabajo principal es la poda del vocabulario del modelo base de 262.144 a 131.072 tokens (2^17), restringido a cuatro idiomas (vietnamita, ingles, chino y coreano), lo que reduce a la mitad el tamano de la `lm_head` y recorta el bundle en 160,3 MB respecto a la version de produccion de 262K. Se distribuyen tres variantes: un bundle CPU int8 de 886,9 MB, un bundle NPU a16w8 de 1.033,5 MB y un bundle NPU FP16 de 1.700,1 MB.

La relevancia de esta ficha reside en que documenta un flujo de despliegue de traduccion en el dispositivo con datos de calidad medidos (COMET-22, chrF++, precision numerica) frente al modelo de referencia en BF16, aunque los bundles NPU siguen siendo experimentales y no han sido medidos en silicio SM8850 real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traduccion, distribuido en formato LiteRT-LM) |
| Parametros totales | 1B (segun nombre del modelo base MiLMMT-46-1B-v1.0) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo v128k indica prefill 128 en los bundles) |
| Tipos de cuantizacion | dynamic_wi8_afp32 (int8 pesos, fp32 activaciones), a16w8 con float_norm, FP16 puro |
| Idiomas soportados | vietnamita (VI), ingles (EN), chino (ZH), coreano (KO) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`model.litertlm`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `xiaomi-research/MiLMMT-46-1B-v1.0` en la informacion proporcionada. Se trata de un modelo de traduccion de 1.000 millones de parametros, y los bundles distribuidos emplean el runtime LiteRT-LM con recetas de cuantizacion especificas para CPU y para el HTP v81 de Snapdragon SM8850.

La innovacion tecnica documentada es la poda de vocabulario de 262.144 a 131.072 tokens (2^17) limitada a VI/EN/ZH/KO, que reduce a la mitad la matriz `lm_head`. Ademas, el autor senala que separar el export puro de CPU (sin el escalado residual `s=1/32` usado en NPU FP16) recupero +0,12 de COMET y +1,29 de chrF en el par vi-ko respecto a exportar el int8 de CPU desde el checkpoint escalado con `s=1/32`. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traduccion automatica entre vietnamita, ingles, chino y coreano.
- Generacion de texto en el dominio de traduccion (pipeline `translation`).
- Preservacion de precision numerica en la traduccion (`number_acc` medido en 93,84% en el bundle CPU int8 v128k).
- Control de idioma de salida (`wrong_lang` medido en 0,00% en los bundles evaluados).
- Ejecucion en el dispositivo mediante LiteRT-LM en CPU de iOS/Android y en HTP v81 de Snapdragon SM8850.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion en el dispositivo en aplicaciones moviles: el bundle CPU int8 de 886,9 MB permite traducir texto entre VI, EN, ZH y KO sin conexion, con prefill configurable a 32/64/128 y calidad COMET-22 de 87,92 frente a 88,08 del modelo BF16 de referencia.
- Subtitulacion y traduccion de conversaciones en tiempo real: el modelo base esta orientado a traduccion y el bundle CPU mantiene 0,00% de idioma erroneo, adecuado para turnos cortos en apps de mensajeria.
- Traduccion de documentacion tecnica con cifras: la precision numerica medida (93,84%) lo hace apto para textos con cantidades, referencias o datos numericos que deben conservarse.
- Evaluacion de despliegue en Snapdragon SM8850: los bundles NPU v3i (a16w8) y v3h (FP16) estan preparados para validar el rendimiento en el HTP v81 antes de pasar a produccion.
- Traduccion integrada en asistentes de voz: la etiqueta `hexavoice` y el conjunto de evaluacion `hexavoice-dev-v1` de 768 turnos indican un enfoque en flujos conversacionales de voz.
- Prototipado de pipelines de traduccion multilingue en Android/iOS: al usar LiteRT-LM, se puede integrar en apps nativas sin servidor y comparar recetas de cuantizacion (int8, a16w8, FP16) con las metricas publicadas.

## Benchmarks y rendimiento

Evaluacion sobre `hexavoice-dev-v1` (768 turnos, texto limpio):

| Modelo | Tamano | COMET-22 macro | chrF++ macro | number_acc macro | wrong_lang |
|---|---:|---:|---:|---:|---:|
| MiLMMT-46-1B BF16 262K (ref) | ~2,0 GB | 88,08 | 44,76 | 91,85% | 0,00% |
| cpu_int8 262K (produccion) | 1.047,2 MB | 87,93 | 44,23 | 93,60% | 0,00% |
| cpu_int8_v128k (puro, sin s=1/32) | 886,9 MB | 87,92 | 44,25 | 93,84% | 0,00% |

El bundle `cpu_int8_v128k` pierde 0,013 puntos de COMET-22 respecto al BF16 de referencia y gana 0,24 puntos de precision numerica. Los bundles NPU (`npu_v3i_res32_v128k_a16w8_fl` y `npu_v3h_res32_v128k_pure_fp16`) no tienen resultados de calidad publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 886,9 MB (bundle CPU int8 v128k), 1.033,5 MB (bundle NPU a16w8) y 1.700,1 MB (bundle NPU FP16).
- GPU recomendadas: no aplica; los bundles estan orientados a CPU de iOS/Android y al HTP v81 de Snapdragon SM8850.
- Cabe en dispositivos moviles consumer: si, con el bundle CPU int8 de 886,9 MB; los bundles NPU requieren hardware Snapdragon SM8850.
- Opciones de despliegue: runtime LiteRT-LM (`model.litertlm`); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El bundle CPU fue medido en Mac con `CLiteRTLM` sobre 768 turnos de `hexavoice-dev-v1`, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (COMET-22 macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiLMMT-46-1B BF16 262K (ref) | 1B | no disponible | 88,08 | Gemma Terms of Use | Hugging Face |
| cpu_int8 262K (produccion) | 1B | no disponible | 87,93 | Gemma Terms of Use | Hugging Face |
| cpu_int8_v128k (este bundle) | 1B | no disponible | 87,92 | Gemma Terms of Use | Hugging Face |
| npu_v3i / npu_v3h (este repo) | 1B | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos de otros modelos de traduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los bundles NPU (`v3i` y `v3h`) son experimentales y no han sido medidos en silicio SM8850 real; su calidad y rendimiento en el HTP v81 no estan verificados.
- El vocabulario esta podado a cuatro idiomas (VI/EN/ZH/KO); cualquier traduccion fuera de ese conjunto no esta soportada.
- La licencia es Gemma Terms of Use, con restricciones de uso comercial que deben revisarse antes de desplegar en produccion (ver `NOTICE` en el repositorio).
- El modelo es de traduccion; no se documentan capacidades de razonamiento, codigo, tool calling ni agentes.
- No se publican datos de sesgos, riesgo de alucinacion ni comportamiento en dominios fuera de `hexavoice-dev-v1`.
- El repositorio tiene 31 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion externa.
- El bundle CPU se midio en Mac con `CLiteRTLM`; el rendimiento en CPU de iOS/Android real no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ngoan/milmmt-46-1b-v128k-sm8850-exp
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v1.0
