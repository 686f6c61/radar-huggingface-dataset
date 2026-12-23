# Xylolabs/phi-4-GGUF

## Resumen

Xylolabs/phi-4-GGUF es una distribucion cuantizada en formato GGUF del modelo microsoft/phi-4, un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) desarrollado originalmente por Microsoft Research. Xylolabs se encarga unicamente de la conversion de los pesos a GGUF y de su cuantizacion con llama.cpp, usando una matriz de importancia (imatrix) propia de 10,70 MB para mejorar la fidelidad de las cuantizaciones de 4 bits.

El modelo resuelve el problema de ejecutar un LLM de ~14,7B en hardware de consumo: los ficheros cuantizados van desde 8,187 GB (IQ4_XS-imat) hasta 10.500 GB (Q5_K_M), lo que permite inferencia en GPUs de 16 GB o superiores y en Macs con Apple Silicon, con contexto de hasta 16K tokens segun la model card. La relevancia practica esta en que ofrece una alternativa local, con licencia MIT, a modelos de tamano similar servidos por API.

La model card reporta metricas de fidelidad frente a BF16 (KL de WikiText-2 y held-out, y acuerdo top-1), no benchmarks de tareas. El repo ocupa 36,0 GB y acumula 8.713 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4); no disponible mas detalle en la informacion proporcionada |
| Parametros totales | 14.659.507.200 (~14,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 16K tokens segun la model card (ejemplo de ejecucion con `-c 8192`); contexto nativo del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat (con imatrix propia de 10,70 MB) |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria `gguf`, ejecutable con llama.cpp) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversion, no a un entrenamiento. Xylolabs toma los pesos de microsoft/phi-4, los convierte a GGUF y los cuantiza con llama.cpp; la model card indica explicitamente que ellos solo convirtieron y cuantizaron los pesos, y remite a la release original de Microsoft para la citation. Los detalles de arquitectura interna, composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF o DPO no aparecen en la informacion proporcionada y deben consultarse en la model card de microsoft/phi-4.

La innovacion tecnica destacable de esta distribucion es el uso de una imatrix propia (`phi-4.imatrix`, 10,70 MB) para las cuantizaciones IQ4_XS, junto con la publicacion de curvas de divergencia KL frente a BF16 por tamano de fichero. La model card indica que la referencia de precision es BF16 y que el fichero Q4_K_M fue reemplazado el 2026-12-07.

## Capacidades

- Generacion de texto conversacional en ingles y coreano (idiomas declarados en la model card).
- Razonamiento y matematicas: capacidades heredadas de phi-4; no se detallan en la informacion proporcionada.
- Generacion de codigo: no se detalla en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card; el ejemplo de ejecucion usa `--jinja`, lo que sugiere soporte de plantillas de chat compatibles con llama.cpp, pero no se confirma tool calling.
- Agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: limitadas a en y ko segun los metadatos.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Compatibilidad: `endpoints_compatible` en los tags del Hub; ejecutable en CUDA, Metal y CPU via llama.cpp.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con 8,2-10,5 GB de pesos cuantizados cabe en una GPU de 16 GB, lo que permite desplegar un chatbot de uso interno sin depender de APIs externas; el ejemplo de la model card usa `llama-server` con `-c 8192` y `-ngl 99` para descargar todas las capas en GPU.
- Generacion de texto en portatiles con Apple Silicon: la model card confirma que los ficheros caben en Macs con Apple Silicon hasta 16K de contexto con Q5_K_M, adecuado para resumen y redaccion offline en movilidad.
- Prototipado rapido de aplicaciones de texto: el formato GGUF y la libreria `llama-cpp` permiten integrar el modelo en scripts y servicios con `llama-cli` o `llama-server`, sin infraestructura de servidor de inferencia dedicada.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 frente a BF16 permiten elegir el compromiso tamano/precision (por ejemplo, IQ4_XS-imat de 8,187 GB frente a Q5_K_M de 10,500 GB) segun el presupuesto de VRAM disponible.
- Despliegue en CPU para entornos sin GPU: llama.cpp soporta ejecucion en CPU, util para tareas por lotes de baja concurrencia donde no hay acelerador disponible.
- Base para fine-tuning o destilacion sobre pesos cuantizados: los ficheros GGUF y la imatrix publicada sirven como referencia de fidelidad al convertir a otros formatos o al validar una cuantizacion propia frente a la de Xylolabs.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q5_K_M | 10.500 GB | 0.005030 | 96.270% | 0.003265 | 97.118% |
| Xylolabs Q4_K_M | 9.059 GB | 0.015454 | 94.230% | 0.010314 | 95.324% |
| Xylolabs IQ4_XS | 8.253 GB | 0.017707 | 93.613% | 0.012055 | 94.549% |
| Xylolabs IQ4_XS-imat | 8.187 GB | 0.017889 | 93.598% | 0.012414 | 94.471% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La model card remite a `BENCHMARKS.md` del repositorio para el resto de ficheros y rivales.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,2 GB para IQ4_XS-imat, 8,25 GB para IQ4_XS, 9,06 GB para Q4_K_M y 10,5 GB para Q5_K_M, solo en pesos; hay que sumar la cache KV para el contexto elegido.
- GPU recomendadas: la model card indica que cabe en GPUs de 16 GB o superiores; no se enumeran modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Consumer GPU: si, en tarjetas de 16 GB o mas con Q5_K_M, y en tarjetas de 12 GB con IQ4_XS-imat si se limita el contexto; la model card no detalla el impacto de la cache KV por token.
- Apple Silicon: soportado via Metal, hasta 16K de contexto con Q5_K_M segun la model card.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con CUDA, Metal o CPU; se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-GGUF | 14,7B (denso) | hasta 16K segun model card | GGUF cuantizado | MIT | Hugging Face, 8.713 descargas |
| microsoft/phi-4 (base) | 14,7B (denso) | no disponible en la informacion proporcionada | safetensors | MIT | Hugging Face (release original) |

La model card menciona que existen "rivals" comparados en `BENCHMARKS.md`, pero no se identifican en la informacion proporcionada. No se dispone de datos de otros modelos comparables (por ejemplo, cuantizaciones GGUF de terceros de phi-4) para construir una comparativa mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar los pesos de microsoft/phi-4, los sesgos del modelo base aplican sin cambios.
- Riesgo de alucinacion: no cuantificado en la model card; las metricas KL/top-1 miden fidelidad frente a BF16, no veracidad.
- Limitaciones de idioma: solo ingles y coreano declarados; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: MIT, con el fichero `LICENSE` incluido en el repo; permite uso comercial segun los terminos MIT, pero conviene verificar la licencia del modelo base en microsoft/phi-4.
- Caveat de cuantizacion: IQ4_XS-imat tiene un KL ligeramente peor que IQ4_XS pese a ser mas pequeno (0.017889 frente a 0.017707 en WikiText-2), por lo que la imatrix no garantiza mejora en todas las metricas.
- Caveat de version: el fichero Q4_K_M fue reemplazado el 2026-12-07; descargas anteriores pueden no coincidir con las metricas publicadas.
- Dependencia de version de llama.cpp: se exige el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones antiguas pueden no cargar correctamente los ficheros.
- Contexto: el limite de 16K procede de la model card de esta conversion; no se confirma en la informacion proporcionada cual es el contexto nativo del modelo base.
- Tool calling y modo agente: no documentados; no asumir su disponibilidad en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
