# saki-suzuka/Qwen4-35B-A3B-langfix

## Resumen

Qwen4-35B-A3B-langfix es un artefacto correctivo publicado por el usuario saki-suzuka sobre el modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, una cuantizacion GGUF de un modelo Qwen4 de arquitectura Mixture of Experts con 35B parametros totales y 3B activos. No es un modelo completo: el repositorio contiene cabezas de salida (`output.weight`, 540 MB cada una) y un adaptador LoRA de rango 3 (3 MB) que corrigen la fuga de caracteres chinos simplificados, hangul coreano y palabras en latin minusculas en las respuestas generadas en japones. El problema que resuelve es concreto: el modelo base, al responder en japones, mezcla kanji no JIS (formas simplificadas chinas), hangul y terminos en ingles en minuscula, lo que degrada la calidad y la naturalidad del texto japones.

La innovacion tecnica es el metodo: la correccion se calcula en forma cerrada a partir de los estados ocultos del modelo, sin fine-tuning ni gradientes, modificando unicamente los logits de las filas correspondientes del vocabulo (21.986 filas ZH, 6.899 filas KO y 24.644 filas de palabras latinas en minuscula) y solo en contexto japones. Las filas japonesas y el resto de logits quedan bit-identicos. El artefacto se distribuye en dos formatos: cabezas GGUF para el motor Strata (version 0.1.77 o superior, con `--native-head-gguf`) y un LoRA para llama.cpp con cualquier cuantizacion.

El modelo es relevante para desarrolladores que despliegan Qwen4-35B-A3B en produccion para usuarios japoneses y necesitan respuestas limpias sin reentrenar ni cambiar el tokenizador. El coste es minimo: 123 MiB adicionales de VRAM en una RTX 3060 y sin penalizacion medible de velocidad (126,15 vs 131,6 tok/s en la prueba de seis prompts). La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); 751.104 en safetensors del repositorio (cabezas y LoRA) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO) y UD-Q4_K_XL (Unsloth) para las cabezas; LoRA compatible con cualquier cuantizacion |
| Idiomas soportados | japones (ja), chino (zh), coreano (ko), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cabezas `output.weight` de 540 MB y LoRA `langfix-r3.gguf` de 3 MB) |

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4 con 35B parametros totales y 3B activos por token. El artefacto langfix no reentrena el modelo: parte de los estados ocultos del modelo base y resuelve en forma cerrada una modificacion de la cabeza de salida (`output.weight`). Concretamente, calcula direcciones que empujan hacia abajo los logits de las filas de vocabulario correspondientes a caracteres chinos simplificados (21.986 filas), hangul (6.899 filas) y palabras latinas en minuscula de tres o mas letras (24.644 filas, patron `^[a-z]{3,}$`), pero solo cuando el contexto es japones. Las filas japonesas y el resto de logits permanecen bit-identicos.

No hay fine-tuning, ni gradientes, ni cirugia del tokenizador. El resultado se materializa de dos formas: una cabeza GGUF de 540 MB por cuantizacion (Q8_0) que sustituye a `output.weight` en el motor Strata, y un LoRA de rango 3 con alpha = r = 3 para llama.cpp. El repositorio incluye ademas los directorios `directions/` y `scripts/` para reconstruir la cabeza para otra cuantizacion (`scripts/make_langfix.py`, unos 2 minutos) y para auditar el comportamiento (`scripts/run_audit.py`, `scripts/lang_probe.py`). La version r3 se reemitió el 2026-12-10 con una correccion de etiquetas.

## Capacidades

- Generacion de texto en japones, chino, coreano e ingles, heredada del modelo base Qwen4-35B-A3B.
- Correccion especifica de fuga linguistica: elimina kanji no JIS, hangul y palabras latinas en minuscula en respuestas japonesas.
- Preservacion del idioma de respuesta: si la pregunta es en chino o coreano, el modelo sigue respondiendo en chino o coreano (la restriccion solo actua en contexto japones).
- Preservacion de codigo, identificadores, acronimos y numeros: las palabras latinas en mayuscula, los identificadores y los numeros no se ven afectados.
- Compatibilidad con decodificacion especulativa (probado con el drafter DFlash2).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades de vision o audio: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno con usuarios japoneses sin que aparezcan caracteres chinos simplificados ni hangul en las respuestas, lo que evita confusion y mejora la percepcion de calidad. La correccion solo actua en contexto japones, por lo que un mismo despliegue puede atender consultas en chino o coreano sin degradar esas respuestas.
- Generacion de documentacion tecnica en japones: para equipos que redactan manuales o notas de version en japones, el modelo evita la mezcla de terminos en ingles en minuscula y caracteres no JIS, manteniendo la coherencia tipografica del texto.
- Traduccion y localizacion JA-EN: al preservar los identificadores, acronimos y numeros intactos, el modelo es adecuado para pipelines de localizacion donde el codigo y los terminos tecnicos deben permanecer sin cambios.
- Chatbots de soporte multilinguue en produccion: con un unico despliegue en llama.cpp o Strata, el LoRA o la cabeza corrigen solo el japones, permitiendo atender a usuarios de las cuatro comunidades idiomaticas sin mantener variantes separadas del modelo.
- Auditoria de calidad linguistica: los scripts `run_audit.py` y `lang_probe.py` permiten medir de forma automatizada la tasa de kanji no JIS, hangul y palabras latinas en respuestas japonesas, integrable en pipelines de evaluacion continua.
- Despliegue en hardware de gama media: con 123 MiB adicionales de VRAM en una RTX 3060 y sin coste medible de velocidad, el artefacto es viable en estaciones de trabajo consumer para prototipado y pruebas de integracion.
- Investigacion sobre control de logits: el metodo de resolucion en forma cerrada y los directorios `directions/` sirven como referencia para experimentos de edicion de cabeza de salida en otros modelos y cuantizaciones.

## Benchmarks y rendimiento

Mediciones del autor sobre 2× Tesla T4 con Strata 0.1.77, 24 prompts japoneses × 2 semillas, temperatura 1.0, top_p 0.95, top_k 40, 512 tokens. El contador de kanji no JIS usa `euc_jis_2004` y el de hangul los rangos U+AC00–D7A3, U+1100–11FF y U+3130–318F; segun el autor, este contador no detecta formas simplificadas validas JIS como `无`.

| Build | Kanji no JIS | Hangul | Palabras latinas |
|---|---|---|---|
| IQ3_XXS stock | 29 / 48 | 4 / 48 | 794 |
| + cabeza (sin termino ingles) | 0 / 48 | 0 / 48 | 692 |
| + cabeza (final: c 45/35, c3 12) | 0 / 48 | 0 / 48 | 552 |

Prueba de seis prompts con el drafter DFlash2 (temperatura 0, ±7% por prompt):

| Hardware | Cabeza stock | Cabeza langfix | Prefill a 7,1K |
|---|---|---|---|
| RTX 3060 | 126,15 tok/s | 131,6 tok/s | 1.729 tok/s en ambos |
| 2× T4 | 82,85 tok/s | 83,9 tok/s | 1.038 vs 1.024 tok/s |

Sonda de idioma: JA→JA (156 kana), ZH→ZH (263 kanji no JIS, 0 kana), KO→KO (152 hangul; 12 kana). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional: +123 MiB medidos en RTX 3060 (VRAM libre con y sin cabeza: 7,88 → 7,76 GiB). La cabeza sustituye a `output.weight`, no se suma a ella.
- Disco: 540 MB por cuantizacion para la cabeza; 3 MB para el LoRA.
- GPU recomendadas: RTX 3060 (probada), 2× Tesla T4 (probada), A100 y H100 para despliegues de mayor throughput (no medidas en la informacion disponible).
- Cabe en GPU consumer: si, en RTX 3060 con la cuantizacion IQ3_XXS o UD-Q4_K_XL.
- Opciones de despliegue: motor Strata 0.1.77 o superior con `--native-head-gguf`; llama.cpp con `--lora lora/langfix-r3.gguf` y `-ngl 99`. El adaptador debe configurarse antes del primer decode (`llama_adapter_lora_init` + `llama_set_adapters_lora`, alpha = r = 1).
- Latencia y throughput: sin coste medible segun el autor; la cabeza se lee una vez por token. En RTX 3060, 131,6 tok/s con langfix frente a 126,15 tok/s stock; en 2× T4, 83,9 frente a 82,85 tok/s.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria (correccion linguistica sobre cabezas de salida en modelos MoE Qwen4) ni benchmarks estandar que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: los `.gguf` son cabezas de salida (`output.weight`, 540 MB) y un LoRA; requieren el modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF.
- La correccion solo actua en contexto japones; no corrige fugas linguisticas en respuestas en otros idiomas.
- El contador de kanji no JIS del autor no detecta formas simplificadas validas JIS como `无`, por lo que las metricas de auditoria pueden subestimar la fuga real.
- El metodo modifica logits de filas concretas del vocabulario; puede afectar a terminos legitimos que coincidan con los patrones restringidos (por ejemplo, palabras latinas en minuscula que el usuario quiera en japones).
- Riesgo de alucinacion: no documentado en la informacion proporcionada; heredado del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los idiomas soportados son ja, zh, ko y en.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas aqui.
- Requiere versiones concretas de motor: Strata 0.1.77 o superior, o llama.cpp con soporte de LoRA y scales array. El adaptador debe configurarse antes del primer decode.
- El modelo fue creado el 2026-12-08 y actualizado el 2026-12-10; la version r3 reemitió cabezas y LoRA con correccion de etiquetas, por lo que versiones anteriores pueden tener etiquetas incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cabeza para GSQ-RCO IQ3_XXS: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix/blob/main/heads/gsq-rco-iq3_xxs/head-langfix.gguf
- Cabeza para UD-Q4_K_XL: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix/blob/main/heads/ud-q4_k_xl/head-langfix.gguf
- LoRA para llama.cpp: https://huggingface.co/saki-suzuka/Qwen4-35B-A3B-langfix/blob/main/lora/langfix-r3.gguf
