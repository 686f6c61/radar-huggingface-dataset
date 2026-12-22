# turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por turboderp. El modelo base es un modelo de tipo mixture-of-experts (MoE) con 95.000 millones de parametros totales y 7.000 millones de parametros activos, orientado a generacion de texto e image-text-to-text, con soporte para mas de 50 idiomas.

La relevancia de esta ficha radica en que ofrece una via para ejecutar un modelo MoE de 95B en hardware de consumo o en GPUs con VRAM limitada, gracias a las cuantizaciones EXL3 de 2,12 a 4,12 bits por peso (bpw). El repositorio ocupa 202 GB en total al alojar varias ramas de cuantizacion, y requiere ExLlamaV3 v1.7.5 o la rama `dev`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), multimodal (image-text-to-text) |
| Parametros totales | 95B (segun nomenclatura del modelo) |
| Parametros activos | 7B (segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 2,12 / 2,60 / 3,12 / 3,60 / 4,12 bits por peso (bpw) |
| Idiomas soportados | 50+ idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 95B de parametros totales y 7B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. La modalidad declarada es image-text-to-text, lo que indica capacidad de procesar imagenes junto con texto. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

Esta publicacion concreta es una cuantizacion EXL3 realizada por turboderp, no un entrenamiento nuevo. ExLlamaV3 aplica cuantizacion de pesos de bajo bit (2,12 a 4,12 bpw) con el objetivo de reducir la huella de VRAM manteniendo la calidad del modelo base. Se ofrecen cinco niveles de cuantizacion en ramas separadas del repositorio, lo que permite elegir el compromiso entre calidad y memoria.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento y generacion de codigo (capacidades esperables en un modelo de 95B MoE, no verificadas en la informacion disponible).
- Capacidad multilingue amplia: mas de 50 idiomas listados en la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en GPUs de consumo: con la cuantizacion de 2,12 bpw, el modelo puede cargarse en GPUs con VRAM limitada, permitiendo experimentar con un modelo de gran tamano sin infraestructura de datacenter.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede usarse para extraer informacion de capturas, formularios o graficos combinando texto e imagen en la misma peticion.
- Asistencia multilingue: con mas de 50 idiomas soportados, es adecuado para traduccion, atencion al cliente o generacion de contenido en mercados internacionales.
- Despliegue en servidores con VRAM restringida: los niveles de 3,12 y 4,12 bpw permiten servir el modelo en una unica GPU de gama alta manteniendo mayor fidelidad que las cuantizaciones de 2 bits.
- Evaluacion comparativa de cuantizaciones: las cinco ramas (2,12 a 4,12 bpw) permiten medir el impacto de la cuantizacion en perplejidad y calidad, util para decidir el nivel optimo en produccion.
- Prototipado de aplicaciones multimodales: integrable con ExLlamaV3 para construir demos de vision-lenguaje antes de escalar a modelos mayores o a infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye graficas de perplejidad y KLD frente a VRAM (`qb_kld_vram` y `qb_ppl_vram`), pero no se proporcionan valores numericos de MMLU, HumanEval, GSM8K u otros benchmarks en el texto disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida. Con 95B de parametros totales, la cuantizacion de 2,12 bpw ocupa aproximadamente 25 GB de pesos (95B x 2,12 bits / 8), la de 3,12 bpw unos 37 GB y la de 4,12 bpw unos 49 GB, sin contar overhead de contexto y activaciones.
- GPU recomendadas: las cuantizaciones de 2,12 y 2,60 bpw pueden caber en GPUs de 24-32 GB (RTX 4090, A6000); las de 3,12 bpw en adelante requieren GPUs de 40-80 GB (A100 80GB, H100).
- Cabe en consumer GPU: si, en el nivel de 2,12 bpw con GPUs de 24 GB o superiores, segun el contexto utilizado.
- Opciones de despliegue: ExLlamaV3 v1.7.5 o rama `dev` (requisito explicito de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3 | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | EXL3 | Cuantizacion de turboderp, multimodal |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (base) | Modelo base sin cuantizar |
| Otros MoE de ~100B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 2,12 bpw puede degradar la calidad respecto al modelo base; se recomienda validar la tarea concreta antes de usar niveles bajos en produccion.
- Requiere ExLlamaV3 v1.7.5 o la rama `dev`; no es compatible con otros runners sin conversion previa.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md del repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de datos especificos de evaluacion de fiabilidad.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de casos de uso con ventanas largas.
- El tamano del repositorio (202 GB) implica un coste de almacenamiento y descarga considerable si se clonan todas las ramas; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Rama 2,12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_2.12bpw
- Rama 2,60 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_2.60bpw
- Rama 3,12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_3.12bpw
- Rama 3,60 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_3.60bpw
- Rama 4,12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_4.12bpw
- Licencia: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/blob/main/LICENSE.md
