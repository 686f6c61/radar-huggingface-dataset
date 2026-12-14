# Xylolabs/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es una distribucion cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer de la familia GLM-4 desarrollado por Zhipu AI (zai-org), con aproximadamente 29.940 millones de parametros segun los metadatos del Hub, orientado a generacion de texto conversacional y con capacidad de contexto largo (hasta 128K tokens segun la tabla de hardware del autor).

El repositorio resuelve el problema de ejecutar un modelo de ~30B en hardware de consumo mediante cuantizacion de 4 bits con calibracion por matriz de importancia (imatrix). Ofrece dos variantes IQ4_XS: una de 16.864 GB con mejor fidelidad respecto a BF16 y otra de 16.271 GB optimizada con OBS/GPTQ. Ambas caben en GPUs de 24 GB como la RTX 4090 o la RTX 3090.

La relevancia actual radica en que permite desplegar un modelo de casi 30B en una unica GPU consumer manteniendo una divergencia KL baja (0.072493 en WikiText-2 y 0.065111 en held-out para la variante principal) y un 90.9% de acuerdo top-1 con el modelo BF16 de referencia. La licencia MIT facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia GLM-4); detalles internos no disponibles |
| Parametros totales | 29.943.393.920 (~29,94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K tokens segun tabla de hardware del autor; 32K en GPUs de 24 GB |
| Tipos de cuantizacion | IQ4_XS (16.864 GB) e IQ4_XS-imat (16.271 GB) |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash pertenece a la familia GLM-4 de Zhipu AI. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF o DPO sobre el modelo base. La model card del repositorio cuantizado remite al informe tecnico de GLM y a la model card original para esos detalles.

La aportacion tecnica de este repositorio es el proceso de cuantizacion. Xylolabs emplea calibracion con matriz de importancia (imatrix) generada a partir de datos de calibracion, junto con mejoras de precision mixta en proyecciones y expertos para mantener monotonicidad estricta entre tamano y precision. La variante IQ4_XS-imat se optimiza adicionalmente con OBS/GPTQ. El resultado son ficheros que preservan el 90.9% de acuerdo top-1 con BF16 y una KL de 0.065 en held-out, con un sobrecoste de memoria muy contenido frente al modelo completo.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades propias del modelo base GLM-4.7-Flash, no detalladas en esta model card.
- Soporte de contexto largo: hasta 128K tokens en hardware con memoria suficiente (32K en GPUs de 24 GB).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs compatibles con llama.cpp.
- Idiomas: ingles y coreano declarados en los metadatos; el resto de idiomas no esta garantizado.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking especifico para esta version cuantizada.

## Casos de uso

- Asistente conversacional local: desplegado con `llama-server` en una RTX 4090 (24 GB), el modelo gestiona conversaciones multi-turno con 32K tokens de contexto, suficiente para sesiones largas sin salir de la GPU.
- Generacion de codigo en estaciones de trabajo: al caber en GPUs consumer, permite autocompletado y generacion de funciones en entornos de desarrollo sin conexion a la nube, con la fidelidad de cuantizacion documentada (90.9% top-1 frente a BF16).
- Procesamiento de documentos largos: con 128K de contexto en hardware de 48 GB o superior (RTX 6000 Ada, H100, Mac Studio), se pueden analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Despliegue en Apple Silicon: la tabla de hardware del autor confirma soporte en Mac Studio M5 Max y M5 Ultra con Metal, lo que habilita inferencia local en equipos de escritorio de gama alta.
- Prototipado e investigacion: la licencia MIT y el formato GGUF facilitan experimentar con el modelo en pipelines de investigacion sin restricciones de uso comercial.
- Servicio de inferencia en CPU: llama.cpp permite ejecutar el modelo en CPU para entornos sin GPU, util para pruebas de integracion o despliegues de baja concurrencia.
- Traduccion y generacion de contenido en ingles y coreano: los dos idiomas declarados en los metadatos cubren casos de localizacion y redaccion en esos mercados.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS | 16.864 GB | 0.072493 | 90.907% | 0.065111 | 90.912% |
| Xylolabs IQ4_XS-imat | 16.271 GB | 0.100028 | 89.593% | 0.071899 | 90.020% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a BENCHMARKS.md del repositorio para la comparacion completa con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: 16.3-16.9 GB para el fichero GGUF, mas memoria para KV cache segun contexto. Con 32K de contexto en una GPU de 24 GB es viable; 128K requiere 48 GB o mas.
- GPUs recomendadas por el autor:
  - RTX 4090 / RTX 3090 (24 GB): IQ4_XS con 32K de contexto.
  - RTX 5090 (32 GB): IQ4_XS con 128K de contexto.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): 128K de contexto.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB): 128K de contexto.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y RTX 5090.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) con Metal.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en version `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior, con flags `--jinja -c 8192 -ngl 99`. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-GGUF (este) | ~29,94B | hasta 128K | IQ4_XS, IQ4_XS-imat | MIT | Hugging Face, llama.cpp |
| GLM-4.7-Flash (BF16 original) | ~29,94B | no disponible | BF16 | MIT | Hugging Face (zai-org) |
| Otras cuantizaciones de GLM-4.7-Flash | ~29,94B | segun cuantizacion | no disponible | no disponible | citadas en BENCHMARKS.md del repo |

No se dispone de datos de rendimiento en tareas de modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: 90.9% de acuerdo top-1 con BF16 implica que aproximadamente 1 de cada 10 tokens predichos difiere del modelo original.
- Idiomas limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta version.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- La licencia MIT se aplica al repositorio de cuantizacion; conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash antes de uso comercial.
- La model card no detalla capacidades de tool calling, agentes ni modo thinking para esta version; no deben asumirse.
- El contexto de 128K solo es alcanzable con 48 GB o mas de memoria; en GPUs de 24 GB queda limitado a 32K.
- Requiere una version concreta o superior de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones anteriores pueden no cargar el modelo correctamente.
- No se documentan latencias ni throughput, por lo que el dimensionamiento en produccion debe validarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
