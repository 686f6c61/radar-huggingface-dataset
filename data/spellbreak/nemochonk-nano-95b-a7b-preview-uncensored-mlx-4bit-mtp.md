# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp es una cabeza de borrador (drafter) de decodificacion especulativa independiente, de tipo `mistral5_mtp` y profundidad 3, extraida por el usuario spellbreak del finetune `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, y el artefacto esta pensado para emparejarse con la variante cuantizada del mismo finetune (`...-MLX-4bit`) en `mlx-vlm >= 0.8.6`.

No es un modelo de lenguaje completo: su funcion es proponer tokens candidatos para acelerar la generacion del modelo principal en hardware Apple Silicon mediante MLX. El repositorio ocupa 1,8 GB y contiene los pesos exclusivamente en formato safetensors.

Su relevancia ahora radica en que permite desplegar decodificacion especulativa sobre modelos de gran tamano cuantizados a 4 bits en equipos con memoria unificada, sin necesidad de reentrenar ni reempaquetar la cabeza MTP del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (`mistral5_mtp`) de profundidad 3 para decodificacion especulativa, con 512 expertos enrutados |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | MoE enrutado en OCP MXFP4 nativo (`group_size=32`, `bits=4`, `mode="mxfp4"`); proyecciones no expertas en 8-bit affine (`group_size=64`); variantes 4-bit y 8-bit referenciadas en tags |
| Idiomas soportados | 48 idiomas listados en la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El artefacto implementa una cabeza de decodificacion especulativa `mistral5_mtp` de profundidad 3, extraida del finetune uncensored `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`. La parte MoE de la cabeza (512 expertos enrutados) se ha preservado bit a bit en OCP MXFP4 nativo con `group_size=32` y `bits=4`; las proyecciones no pertenecientes a expertos se han cuantizado a 8-bit affine con `group_size=64`, con 53 de 53 claves de parametros verificadas segun la model card.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni el uso de RLHF o DPO, ni sobre el proceso concreto de finetune uncensored aplicado por spellbreak. La innovacion tecnica diferencial frente al modelo base es el reempaquetado de la cabeza MTP como componente independiente consumible por `mlx-vlm >= 0.8.6`, lo que permite activar decodificacion especulativa sobre el modelo principal en MLX sin reexportar el modelo completo.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa junto al modelo principal `...-MLX-4bit`.
- Reduccion de latencia por token en inferencia autoregresiva mediante verificacion especulativa de hasta 3 pasos.
- Integracion con la pila MLX y `mlx-vlm` para ejecucion en Apple Silicon.
- Soporte declarado de 48 idiomas, con predominio de lenguas europeas, asiaticas y de Oriente Medio.
- Variante "uncensored": el autor declara menor aplicacion de rechazos de contenido respecto a la version base, aunque no se detalla metodologia.
- No se declaran capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- No se especifica comportamiento de function calling ni de razonamiento multi-paso por parte de la cabeza MTP.

## Casos de uso

- Aceleracion de chatbots en Mac: emparejando esta cabeza MTP con `...-MLX-4bit` en `mlx-vlm >= 0.8.6`, se reduce la latencia por token de la decodificacion autoregresiva en equipos con memoria unificada, sin reentrenar el modelo base.
- Generacion de codigo asistida en local: la decodificacion especulativa de profundidad 3 agiliza respuestas largas y repetitivas tipicas de codigo, donde el drafter acierta con mayor frecuencia.
- Resumenes y traduccion multilingue en cliente: la lista de 48 idiomas cubre la mayoria de necesidades europeas y permite desplegar servicios de traduccion local con menor coste de latencia.
- Prototipado de agentes en I+D: el modelo permite probar pipelines de razonamiento en local sin depender de GPU en la nube, con una huella de 1,8 GB adicionales sobre el modelo principal.
- Evaluacion de tecnicas de decodificacion especulativa: util como componente de benchmark para comparar profundidades MTP, formatos MXFP4 frente a 8-bit affine y estrategias de verificacion.
- Servicios de generacion privados con requisitos de confidencialidad: al ejecutarse en MLX sobre silicio Apple, los datos no salen del equipo; el caracter uncensored resulta util en dominios creativos o de contenido sensible.
- Generacion creativa y roleplay: la variante uncensored reduce negativas del modelo en dominios de ficcion, con la cabeza MTP manteniendo la velocidad de generacion.
- Despliegue embebido en flujos internos de macOS: puede integrarse en aplicaciones nativas que consuman la API de MLX para generacion de texto con requisitos de respuesta interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se han facilitado cifras de MMLU, HumanEval, GSM8K ni de ratios de aceptacion de la decodificacion especulativa (por ejemplo, tokens aceptados por paso).

## Requisitos de hardware

- VRAM/ memoria unificada: el artefacto ocupa 1,8 GB en disco en formato safetensors, repartidos entre expertos MXFP4 y proyecciones 8-bit; debe sumarse a la memoria requerida por el modelo principal `...-MLX-4bit`.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), dado que la libreria es MLX y no se ofrece build CUDA en este repositorio.
- Compatibilidad con GPU NVIDIA/AMD en este formato: no disponible (requeriria conversion a otro runtime).
- Requisitos de runtime: `mlx-vlm >= 0.8.6`; la model card no declara versiones minimas de mlx ni de macOS.
- Capacidad en consumer: si, en Mac con memoria unificada suficiente para el modelo principal; el requisito exacto depende del tamano del modelo base, que no se debe inferir del nombre ni del recuento no verificado.
- Opciones de despliegue: MLX y mlx-vlm. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el beneficio de la decodificacion especulativa depende de la tasa de aceptacion de los tokens propuestos, no cuantificada en la ficha.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp (este) | Cabeza MTP de profundidad 3, MXFP4 + 8-bit affine | safetensors MLX | mistral-5-ecosystem-open-weight-license | 1,8 GB, para `mlx-vlm >= 0.8.6` |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit | Modelo principal cuantizado 4-bit | safetensors MLX | mistral-5-ecosystem-open-weight-license | Complementario al drafter |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | Finetune uncensored completo | no disponible | heredada del upstream | Origen del que se extrae la cabeza MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base oficial | no disponible | mistral-5-ecosystem-open-weight-license | Origen upstream |

No se han identificado en la informacion proporcionada otros productos directamente comparables en la categoria de cabezas MTP independientes para MLX con cuantizacion mixta MXFP4/8-bit.

## Limitaciones y advertencias

- La cabeza MTP no es un modelo autonomo: no debe usarse como generador principal, solo como drafter emparejado con la variante `...-MLX-4bit`.
- El campo de licencia es `other`, con licencia nominal `mistral-5-ecosystem-open-weight-license`; antes de uso comercial o redistribucion es imprescindible leer `LICENSE.md` y las obligaciones del modelo base oficial.
- El numero de parametros no esta verificado y el propio autor advierte de no inferir tamano de pesos ni VRAM a partir del recuento; cualquier estimacion debe apoyarse en el repo (1,8 GB) y en el modelo principal.
- La variante uncensored puede aumentar el riesgo de generar contenido inapropiado, sesgado o inseguro; en produccion se recomienda superponer filtros y evaluaciones propios.
- No hay datos sobre sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La ejecucion esta restringida a Apple Silicon con MLX y `mlx-vlm >= 0.8.6`; no hay soporte documentado en CUDA ni en herramientas como vLLM o llama.cpp.
- No se especifica la longitud de contexto efectiva del drafter; el comportamiento esperado depende del contexto que maneje el modelo principal.
- El modelo esta en estado "Preview"; el autor no garantiza estabilidad de interfaz ni de calidad.
- Los 48 idiomas proceden de la model card del base; no hay evaluaciones publicadas sobre calidad en idiomas de bajos recursos.
- No se debe utilizar el nombre del modelo para inferir un tamano de 95B ni un conteo de 7B activos sin verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Modelo principal MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Finetune uncensored de origen: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Los resultados de busqueda web recuperados corresponden al videojuego "Spellbreak" y no son relevantes para este modelo; se omiten como referencias tecnicas.
