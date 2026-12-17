# Xylolabs/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es la version cuantizada en formato GGUF del modelo GLM-4.7-Flash desarrollado por Z.ai (zai-org), publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo cuenta con aproximadamente 29.940 millones de parametros totales segun los metadatos del Hub, y esta disenado para generacion de texto conversacional y tareas de razonamiento en ingles y coreano.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de casi 30.000 millones de parametros en GPUs de consumo de 24 GB o superiores, gracias a cuantizaciones como IQ4_XS que reducen el peso a 16,9 GB. El autor proporciona metricas de fidelidad frente al modelo original en BF16 (divergencia KL y acuerdo top-1), lo que facilita evaluar el compromiso entre tamano y precision antes de desplegarlo.

La licencia MIT y la compatibilidad con llama.cpp y llama-server lo convierten en una opcion practica para despliegues locales y en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-4.7-Flash, familia GLM) |
| Parametros totales | 29.943.393.920 (~29,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K en configuracion recomendada (segun model card); el ejemplo de ejecucion usa 8192 |
| Tipos de cuantizacion | GGUF: IQ4_XS (16,864 GB) e IQ4_XS-imat (16,271 GB), entre otros listados en BENCHMARKS.md |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna, el numero de tokens de entrenamiento ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El modelo base es zai-org/GLM-4.7-Flash, de la familia GLM, y la model card remite al informe tecnico original de GLM para esos detalles.

Lo que si se documenta es el proceso de cuantizacion: Xylolabs convirtio los pesos a GGUF y aplico cuantizacion con matriz de importancia (imatrix, sidecar de 144,88 MB). La model card reporta metricas de fidelidad frente a BF16: para IQ4_XS, divergencia KL de 0,072493 en WikiText-2 con 90,907 % de acuerdo top-1, y KL de 0,065111 en held-out con 90,912 % top-1; para IQ4_XS-imat, KL de 0,100028 y 89,593 % top-1 en WikiText-2. Requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con flag `--jinja`.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Ejecucion local en llama.cpp sobre CUDA, Metal y CPU.
- Compatibilidad con llama-cli y llama-server mediante los mismos flags.
- Soporte multilingue limitado a ingles y coreano.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local: desplegar llama-server con el GGUF IQ4_XS en una GPU de 24 GB para atender conversaciones multi-turno en ingles o coreano sin depender de la nube.
- Prototipado en estaciones de trabajo Apple Silicon: usar Metal con hasta 32K de contexto para tareas de generacion de texto y resumen en local.
- Evaluacion de cuantizaciones: emplear las metricas KL y top-1 publicadas para decidir entre IQ4_XS (mayor fidelidad, 16,9 GB) e IQ4_XS-imat (menor tamano, 16,3 GB) segun la VRAM disponible.
- Procesamiento por lotes en CPU: ejecutar llama-cli sin GPU para tareas de generacion offline donde la latencia no es critica.
- Integracion en pipelines con API compatible con endpoints: exponer llama-server como servicio HTTP interno para aplicaciones que ya consumen APIs de generacion de texto.
- Investigacion sobre cuantizacion: reproducir los benchmarks de WikiText-2 y held-out comparando el GGUF frente al BF16 del modelo base.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16 publicadas en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS | 16,864 GB | 0,072493 | 90,907 % | 0,065111 | 90,912 % |
| Xylolabs IQ4_XS-imat | 16,271 GB | 0,100028 | 89,593 % | 0,071899 | 90,020 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~17 GB para IQ4_XS (16,864 GB de pesos) mas overhead de contexto; la model card indica que cabe en GPUs de 24 GB o superiores y en Apple Silicon con hasta 32K de contexto.
- GPUs recomendadas: RTX 3090, RTX 4090 (24 GB), A100, H100; cualquier GPU con 24 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3090/4090 y modelos con 24 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) en CUDA, Metal o CPU; requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior y el flag `--jinja`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base zai-org/GLM-4.7-Flash en BF16 seria la alternativa de mayor precision pero con requisitos de memoria muy superiores a los 16,9 GB del GGUF IQ4_XS.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-GGUF (IQ4_XS) | ~29,9 B | hasta 32K | MIT | GGUF | Hugging Face |
| zai-org/GLM-4.7-Flash (base) | ~29,9 B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y coreano; no se garantiza un rendimiento adecuado en castellano.
- La cuantizacion IQ4_XS introduce perdida de precision medible (KL ~0,07-0,10 frente a BF16); para tareas sensibles a la exactitud conviene evaluar el impacto o usar el modelo base.
- La cuantizacion IQ4_XS-imat tiene menor fidelidad (top-1 89,593 % en WikiText-2) que IQ4_XS pese a ocupar menos espacio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mecanismos de mitigacion especificos.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) y el flag `--jinja`; versiones anteriores pueden fallar.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no deben asumirse en produccion.
- La licencia MIT se aplica a la conversion y cuantizacion; conviene revisar los terminos del modelo base zai-org/GLM-4.7-Flash antes de uso comercial.
- El contexto maximo de 32K depende de la VRAM disponible; el ejemplo de la model card usa 8192 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
