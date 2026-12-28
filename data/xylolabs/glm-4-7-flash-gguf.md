# Xylolabs/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es la distribucion cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El repo ofrece pesos convertidos y cuantizados (variantes IQ4_XS e IQ4_XS-imat) de un modelo de 31.221.488.576 parametros, con licencia MIT y un tamano total de repositorio de 33,7 GB. Su relevancia radica en que permite ejecutar localmente un modelo de mas de 31.000 millones de parametros en una GPU de 24 GB con contexto de 32K, algo inviable con los pesos originales en BF16.

La model card documenta metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out), lo que permite evaluar la perdida de calidad introducida por la cuantizacion antes de desplegar el modelo. El pipeline declarado es text-generation, los idiomas soportados son ingles y coreano, y la cuantizacion IQ4_XS se ajusta en una GPU de 24 GB con 32K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo es una cuantizacion GGUF del modelo base zai-org/GLM-4.7-Flash; la arquitectura del modelo base no se detalla en la informacion proporcionada) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite maximo documentado; la model card indica que IQ4_XS cabe en una GPU de 24 GB con 32K de contexto y muestra ejemplos con `-c 8192` |
| Tipos de cuantizacion | GGUF con variantes IQ4_XS (16,864 GB) e IQ4_XS-imat (16,692 GB); existen mas ficheros en BENCHMARKS.md no detallados en la informacion disponible |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base convertidos y cuantizados) |

Otros datos del repo: tamano total del repositorio 33,7 GB; sidecar `GLM-4.7-Flash.imatrix` de 144,88 MB; 9.086 descargas y 2 likes en el Hub; creado el 2026-11-14 y actualizado el 2026-12-28; etiquetas adicionales: llama-cpp, quantized, glm4, imatrix, conversational, endpoints_compatible.

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: convierte los pesos de zai-org/GLM-4.7-Flash a GGUF y los cuantiza. La model card no detalla la arquitectura interna del modelo base ni sus datos de entrenamiento, y remite al modelo original y a su informe tecnico GLM para esa informacion. El numero de parametros totales registrado en los metadatos del Hub es de 31.221.488.576, sin datos publicados aqui sobre parametros activos, por lo que no puede confirmarse si se trata de un modelo denso o de mezcla de expertos.

La innovacion tecnica documentada esta en el proceso de cuantizacion. El changelog del 2026-12-07 indica que IQ4_XS se reconstruyo con proyecciones y expertos en precision mixta, y que IQ4_XS-imat se genero con OBS/GPTQ por bloques. Se incluye un fichero `.imatrix` como sidecar para la cuantizacion con matriz de importancia. Como referencia de fidelidad frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS | 16,864 GB | 0,072493 | 90,907 % | 0,065111 | 90,912 % |
| Xylolabs IQ4_XS-imat | 16,692 GB | 0,100028 | 89,593 % | 0,071899 | 90,020 % |

En estas dos metricas IQ4_XS obtiene menor divergencia KL y mayor acuerdo top-1 que IQ4_XS-imat, a cambio de un fichero ligeramente mayor.

## Capacidades

- Generacion de texto en ingles y coreano, con uso conversacional (la etiqueta `conversational` aparece en el repo).
- Compatibilidad con el formato de plantilla de chat de llama.cpp: los ejemplos usan `--jinja`, necesario para aplicar la plantilla del modelo.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU, y servido mediante `llama-server` con los mismos flags que `llama-cli`.
- Integracion con agentes de programacion: la model card incluye un prompt listo para que un agente de codigo ejecute el modelo en llama.cpp.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no documentadas en la informacion proporcionada.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 24 GB: cargar IQ4_XS con `-ngl 99` y 32K de contexto permite usar un modelo de 31.000 millones de parametros sin servidor remoto.
- Servicio de generacion de texto autoalojado: levantar `llama-server` con la cuantizacion IQ4_XS y exponer una API compatible con endpoints para integrarla en aplicaciones internas.
- Ejecucion sin GPU: al ser GGUF para llama.cpp, el modelo puede correr en CPU, util para pruebas, entornos sin acelerador o despliegues de baja concurrencia.
- Uso en portatiles Apple Silicon: la model card cita Metal como backend disponible, por lo que puede ejecutarse en equipos con memoria unificada suficiente para un fichero de unos 16,9 GB mas el contexto.
- Asistente conversacional en ingles o coreano: el repo esta etiquetado como `conversational` y declara esos dos idiomas, lo que lo hace adecuado para chat multi-turno en esos idiomas con la plantilla aplicada via `--jinja`.
- Flujos con agentes de programacion: la model card proporciona un prompt para que un agente descargue y ejecute el modelo en llama.cpp, pensado para incorporar un LLM local a un entorno de desarrollo.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 frente a BF16 permiten decidir entre IQ4_XS (mayor fidelidad) e IQ4_XS-imat (fichero ligeramente menor) segun el margen de VRAM.
- Reproduccion de la cuantizacion: el sidecar `.imatrix` y la referencia a OBS/GPTQ por bloques permiten regenerar o auditar el proceso de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de la cuantizacion frente a BF16, recogidas en la seccion de arquitectura y entrenamiento: WikiText-2 KL de 0,072493 y acuerdo top-1 del 90,907 % para IQ4_XS; WikiText-2 KL de 0,100028 y top-1 del 89,593 % para IQ4_XS-imat; en held-out, KL de 0,065111 y top-1 del 90,912 % para IQ4_XS, y KL de 0,071899 y top-1 del 90,020 % para IQ4_XS-imat. La model card remite a BENCHMARKS.md para el resto de ficheros y comparativas, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM para IQ4_XS: el fichero pesa 16,864 GB; la model card afirma que cabe en una GPU de 24 GB con contexto de 32K. IQ4_XS-imat pesa 16,692 GB.
- GPU recomendadas: no se citan modelos concretos en la informacion disponible; el requisito documentado es una GPU de 24 GB para IQ4_XS con 32K de contexto.
- GPU de consumo: cabe en tarjetas de 24 GB de VRAM (la model card confirma el ajuste en 24 GB, sin nombrar modelos); en tarjetas de 16 GB no hay datos que confirmen que quepa con contexto util.
- Opciones de despliegue: llama.cpp (build `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`; backends CUDA, Metal y CPU. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Flags de ejemplo: `llama-cli -m GLM-4.7-Flash-IQ4_XS.gguf --jinja -c 8192 -ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Se compara la cuantizacion IQ4_XS con la variante IQ4_XS-imat del mismo repositorio, ya que no se proporcionan datos de otros modelos de la misma categoria.

| Modelo | Parametros | Tamano del fichero | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Xylolabs IQ4_XS | 31.221.488.576 (modelo base) | 16,864 GB | 0,072493 | 90,907 % | 0,065111 | 90,912 % | MIT |
| Xylolabs IQ4_XS-imat | 31.221.488.576 (modelo base) | 16,692 GB | 0,100028 | 89,593 % | 0,071899 | 90,020 % | MIT |
| zai-org/GLM-4.7-Flash (BF16, referencia) | 31.221.488.576 | no disponible | referencia | referencia | referencia | referencia | no disponible en la informacion proporcionada |

No se dispone de comparativas con otros modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: frente a BF16, IQ4_XS presenta una KL de 0,072493 en WikiText-2 y un acuerdo top-1 del 90,907 %, lo que implica discrepancias en aproximadamente el 9 % de las predicciones top-1.
- IQ4_XS-imat es menos fiel que IQ4_XS en las metricas publicadas (KL de 0,100028 frente a 0,072493 en WikiText-2), pese a ser ligeramente mas pequeno.
- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Requiere una version concreta de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) y el flag `--jinja` para aplicar la plantilla; versiones antiguas pueden fallar o producir salidas incorrectas.
- La model card no documenta sesgos, tasas de alucinacion, limites maximos de contexto ni comportamiento en tool calling o agentes; estos aspectos deben validarse antes de usar el modelo en produccion.
- Licencia MIT segun la model card y el fichero LICENSE del repo; los pesos derivan de zai-org/GLM-4.7-Flash, cuyas condiciones no se detallan en la informacion proporcionada y conviene revisar antes de un uso comercial.
- El modelo base no ha sido entrenado por Xylolabs: el repo solo cubre conversion y cuantizacion, por lo que las limitaciones del modelo original aplican integramente.
- La model card incluye un prompt para agentes que ejecutan comandos de descarga e inferencia; conviene revisarlo antes de darselo a un agente con acceso al sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.7-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantizacion (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico GLM: enlazado desde la model card de zai-org/GLM-4.7-Flash, URL no disponible en la informacion proporcionada
