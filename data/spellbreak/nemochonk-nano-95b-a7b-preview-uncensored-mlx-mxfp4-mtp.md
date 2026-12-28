# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp es una cabeza borrador (draft head) independiente de decodificacion especulativa para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, extraida del fine-tuning sin censura de spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored. No es un modelo generativo completo: es un modulo auxiliar de tipo mistral5_mtp con profundidad 3 (depth-3) que se empareja con la variante cuantizada MXFP4 del modelo principal para acelerar la inferencia mediante decodificacion especulativa en la libreria mlx-vlm (version 0.8.6 o superior).

El artefacto ocupa 1,90 GB y contiene 582.391.296 parametros segun los metadatos del Hub. Los expertos enrutados del MTP (512 expertos) se conservan bit a bit en OCP MXFP4 nativo (group_size=32, bits=4), mientras que la atencion, las normalizaciones, la proyeccion lineal y los expertos compartidos se mantienen en BF16, con 29 de 29 claves de parametros verificadas. Su relevancia radica en que permite reducir la latencia de generacion del modelo grande en hardware Apple Silicon sin alterar los pesos del modelo objetivo.

Su publicacion (25 de diciembre de 2026, actualizada el 27 de diciembre de 2026) es muy reciente: cuenta con 93 descargas y 0 "likes". La model card no proporciona datos de arquitectura completa del modelo base, ni resultados de benchmarks, ni informacion sobre el proceso de entrenamiento o las capacidades del modelo base mas alla de sus etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza borrador de decodificacion especulativa mistral5_mtp, profundidad 3; expertos enrutados en OCP MXFP4 (512 expertos) y atencion, normalizaciones, proyeccion lineal y expertos compartidos en BF16 |
| Parametros totales | 582.391.296 (metadatos del Hub para el artefacto; el modelo base NemoChonk-Nano-95B-A7B-Preview no tiene cifra disponible en la informacion proporcionada) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 7B activos en una arquitectura MoE de 95B, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (group_size=32, bits=4) para expertos enrutados; BF16 para el resto de componentes |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or (etiquetas de la model card; el campo "Idiomas" del Hub figura como no disponible) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino una cabeza MTP (multi-token prediction) de profundidad 3 extraida del fine-tuning sin censura NemoChonk-Nano-95B-A7B-Preview-uncensored, que a su vez deriva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La cabeza mantiene los 512 expertos enrutados en formato OCP MXFP4 nativo con group_size=32 y 4 bits, y conserva en BF16 la atencion, las normalizaciones, la proyeccion lineal y los expertos compartidos. El autor indica que se han verificado 29 de 29 claves de parametros. El tokenizador, la arquitectura completa del transformer subyacente y los detalles de la atencion no se describen en la informacion proporcionada.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El etiquetado "uncensored" indica que el fine-tuning elimina o reduce las capas de rechazo del modelo original, pero no se documenta la metodologia de ese ajuste. La innovacion tecnica destacable es el uso de esta cabeza como borrador en decodificacion especulativa con mlx-vlm >= 0.8.6, emparejandola con spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 para proponer varios tokens por paso y validarlos con el modelo objetivo.

## Capacidades

- El artefacto es una cabeza borrador para decodificacion especulativa; no genera texto de forma autonoma y requiere el modelo objetivo emparejado.
- Prediccion de multiples tokens por paso (profundidad 3) para acelerar la decodificacion del modelo principal.
- Compatibilidad con el ecosistema mlx y mlx-vlm (>= 0.8.6) en Apple Silicon.
- El modelo base asociado declara etiquetas de 48 idiomas (entre ellos espanol, ingles, frances, aleman, arabe, chino, hindi y tailandes).
- Etiqueta "uncensored" en el fine-tuning del que procede, orientada a reducir rechazos.
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Aceleracion de la inferencia local en Apple Silicon: emparejar esta cabeza con NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 en mlx-vlm >= 0.8.6 para reducir la latencia de generacion en Mac con chip M mediante decodificacion especulativa de profundidad 3.
- Servicio de chat de baja latencia en estacion de trabajo: usar el par objetivo-borrador para conversaciones interactivas donde la percepción de velocidad es critica, manteniendo la calidad del modelo objetivo.
- Evaluacion de decodificacion especulativa en investigacion: medir la tasa de aceptacion de tokens propuestos por la cabeza MTP en distintos prompts y temperaturas para caracterizar el speedup real en MLX.
- Prototipado de asistentes multilingues sin censura en local: aprovechar las etiquetas de 48 idiomas y el ajuste "uncensored" del modelo base para pruebas internas de generacion en idiomas como espanol, arabe o hindi antes de desplegar en produccion.
- Integracion en pipelines de mlx-vlm: probar el flujo completo de carga del drafter junto al modelo objetivo en entornos de desarrollo para validar compatibilidad de versiones (mlx-vlm >= 0.8.6).
- Benchmarking interno de cuantizacion MXFP4: comparar la fidelidad de esta cabeza (expertos en MXFP4, resto en BF16) frente a variantes en otras precisiones para decisar el formato de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada para el borrador: aproximadamente 1,9 GB segun el tamano del repositorio, adicionales a la memoria requerida por el modelo objetivo.
- GPU recomendadas: no hay datos especificos; por la libreria mlx, esta pensado para Apple Silicon (chip M1/M2/M3/M4) con memoria unificada.
- No se indica compatibilidad con GPU NVIDIA ni consumer GPU de otros fabricantes; el formato MXFP4 via MLX sugiere ejecucion en Mac.
- Opciones de despliegue: mlx-vlm >= 0.8.6 emparejado con spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles (no se documenta speedup ni tasa de aceptacion).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del artefacto | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp (este) | Cabeza borrador MTP para MLX | 582.391.296 | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 93 descargas |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 | Modelo objetivo cuantizado MLX | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, referenciado en la model card |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | Fine-tuning sin censura (nativo) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, referenciado en la model card |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base | no disponible | no disponible | no disponible | Hugging Face, referenciado como base_model |

No se dispone de datos de benchmarks ni de otros mecanismos de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: sin el modelo objetivo emparejado y mlx-vlm >= 0.8.6 no puede generar texto util.
- El fine-tuning "uncensored" del que procede el modelo base puede producir contenido sensible y aumenta el riesgo de respuestas inapropiadas en produccion.
- No hay datos publicados de calidad, tasas de alucinacion, sesgos ni evaluacion de seguridad del modelo base o del ajuste.
- La informacion de idiomas procede solo de etiquetas de la model card y contradice el campo "Idiomas" del Hub (no disponible); no hay evaluacion multilingue publicada.
- La licencia mistral-5-ecosystem-open-weight-license condiciona el uso comercial; debe revisarse LICENSE.md antes de un despliegue en produccion.
- La extraccion parcial de pesos (29/29 claves verificadas) y la conservacion en MXFP4 podrian introducir diferencias frente al borrador original; no se documentan pruebas de equivalencia numerica.
- No se describen requisitos de memoria conjunta con el modelo objetivo ni pruebas de latencia; el speedup real no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Modelo objetivo emparejado: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Fine-tuning sin censura: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (en el repositorio): ./LICENSE.md
