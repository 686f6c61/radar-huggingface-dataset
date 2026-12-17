# UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw

## Resumen
Glistening-Citrus-31B-exl3-6.00bpw es una cuantizacion EXL3 de 6 bits por peso (6.00 bpw) del modelo Glistening-Citrus-31B, realizada por el usuario UnstableLlama mediante la herramienta exllamav3 (exllamav3 + ezexl3). No es un modelo entrenado desde cero, sino un artefacto de compresion derivado del modelo base Vortex5/Glistening-Citrus-31B, con etiqueta de arquitectura "gemma4" en los metadatos del Hub.

El objetivo de esta publicacion es ofrecer una version reducida del modelo original (que en bf16 ocupa 58,25 GiB) a 24,52 GiB, manteniendo la mayor fidelidad posible al modelo base. Segun los metadatos del Hub, el checkpoint contiene 13.162.655.980 parametros de pesos, aunque el nombre del repositorio indica "31B", lo que sugiere que la nomenclatura del modelo base puede referirse a parametros totales de otra variante o a una convencion del autor.

Su relevancia es practica: permite ejecutar un modelo de gran tamano en GPUs con menos VRAM que la version bf16, a costa de una perdida de calidad que el autor documenta mediante graficas de divergencia KL y perplejidad frente a bits por peso. El repo incluye revisiones alternativas (2.50, 3.00, 3.50, 5.00 bpw) para ajustar el compromiso tamano/calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (segun tag del Hub); detalles internos no disponibles |
| Parametros totales | 13.162.655.980 (metadatos de pesos del Hub); el nombre del repo indica 31B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6.00 bpw (existen revisiones a 2.50, 3.00, 3.50 y 5.00 bpw) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de exllamav3) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna del modelo base Vortex5/Glistening-Citrus-31B mas alla del tag "gemma4" en los metadatos del Hub, que sugiere una familia de arquitectura tipo transformer similar a Gemma. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

La innovacion tecnica de este repositorio es la cuantizacion EXL3 realizada con exllamav3, que reduce el modelo de 58,25 GiB (bf16) a 24,52 GiB con 6.00 bits por peso. El autor publica graficas de divergencia KL media frente a bpw, perplejidad frente a bpw y distribuciones de divergencia KL por token, lo que permite evaluar la degradacion introducida por la cuantizacion. El repo se genera automaticamente con ezexl3.

## Capacidades
- Generacion de texto y razonamiento: capacidades heredadas del modelo base, no documentadas explicitamente en la informacion disponible.
- Codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion eficiente en GPU mediante el runtime exllamav3, con cuantizacion EXL3 de 6 bits por peso.

## Casos de uso
- Despliegue en GPUs con VRAM limitada: la version de 6.00 bpw ocupa 24,52 GiB, lo que permite cargar el modelo en GPUs de 32 GB o 48 GB donde la version bf16 (58,25 GiB) no cabria. Es el caso de uso principal de esta cuantizacion.
- Servicio de generacion de texto en produccion: al reducir el peso a menos de la mitad del bf16, se abaratan los costes de memoria y se habilita el despliegue en hardware menos costoso, siempre que la perdida de calidad documentada en las graficas KL/perplejidad sea aceptable para la tarea.
- Evaluacion comparativa de cuantizaciones: las revisiones a 2.50, 3.00, 3.50, 5.00 y 6.00 bpw permiten al investigador medir el compromiso entre tamano y calidad usando las graficas de divergencia KL publicadas.
- Investigacion sobre compresion de modelos: el repo sirve como caso de estudio reproducible de cuantizacion EXL3 generada automaticamente con ezexl3, util para estudiar la relacion bpw-calidad.
- Prototipado local en estaciones de trabajo: con 24,52 GiB de pesos, el modelo puede ejecutarse en una estacion con una GPU de 32 GB para experimentos de prompting y ajuste de tareas antes de escalar a la version bf16.
- Integracion en pipelines de inferencia con exllamav3: el formato EXL3 esta pensado para el runtime exllamav3, por lo que encaja en despliegues que ya usen ese ecosistema para modelos cuantizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye graficas de divergencia KL media, perplejidad y distribuciones de divergencia KL por token frente a bits por peso, pero no se proporcionan valores numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 24,52 GiB solo para pesos en la revision de 6.00 bpw; hay que anadir memoria para el contexto KV y overhead del runtime, por lo que se recomienda al menos 32 GB de VRAM.
- GPU recomendadas: GPUs de 32 GB o 48 GB (por ejemplo, A100 40/80 GB, H100, L40S, RTX A6000) para ejecutar con margen de contexto; en GPUs de 24 GB no cabe la revision de 6.00 bpw con contexto apreciable.
- Cabe en consumer GPU: no en GPUs de 24 GB para esta revision; las revisiones menores (2.50 bpw con 12,42 GiB o 3.00 bpw con 14,12 GiB) podrian caber en GPUs de 16-24 GB.
- Opciones de despliegue: exllamav3 (runtime nativo del formato EXL3). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-6.00bpw | 13.162.655.980 (metadatos) | no disponible | EXL3 / safetensors | apache-2.0 | Hugging Face (61 descargas, 1 like) |
| Glistening-Citrus-31B (bf16) | 13.162.655.980 (metadatos) | no disponible | safetensors bf16 | apache-2.0 | Hugging Face |
| Glistening-Citrus-31B-exl3-5.00bpw | 13.162.655.980 (metadatos) | no disponible | EXL3 / safetensors | apache-2.0 | Hugging Face |
| Glistening-Citrus-31B-exl3-3.00bpw | 13.162.655.980 (metadatos) | no disponible | EXL3 / safetensors | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, salvo el tamano en GiB de cada revision.

## Limitaciones y advertencias
- La cuantizacion a 6.00 bpw introduce degradacion respecto al modelo bf16; el autor publica graficas de divergencia KL y perplejidad, pero no se ofrecen valores numericos concretos en la informacion disponible.
- El modelo base no documenta idiomas soportados, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas concretas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo cuantizado, puede amplificarse respecto al original.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Vortex5/Glistening-Citrus-31B y de los datos de entrenamiento subyacentes.
- El nombre del repo indica "31B" mientras que los metadatos de pesos indican 13.162.655.980 parametros; esta discrepancia debe tenerse en cuenta al planificar requisitos de hardware.
- El formato EXL3 requiere el runtime exllamav3; no es directamente compatible con otros motores de inferencia.
- El repositorio tiene muy baja adopcion (61 descargas, 1 like), por lo que no hay validacion comunitaria extensa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Revision 2.50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Revision 3.00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.00bpw
- Revision 3.50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Revision 5.00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- exllamav3: https://github.com/turboderp-org/exllamav3
- ezexl3: https://github.com/UnstableLlama/ezexl3
