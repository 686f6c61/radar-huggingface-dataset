# Xylolabs/Raon-1-nano-GGUF

## Resumen

Raon-1-nano-GGUF es la distribucion cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. El modelo original, desarrollado por KRAFTON, es un modelo de lenguaje de 3.130.811.440 parametros (unos 3,13 mil millones) orientado a generacion de texto conversacional en coreano e ingles, con un bloque MTP (multi-token prediction) que se elimina en esta conversion.

La relevancia de esta ficha radica en que Xylolabs ofrece un conjunto completo de cuantizaciones (de Q8_0 a Q2_K) con curvas de degradacion medidas frente a BF16 en tres conjuntos de evaluacion (WikiText-2, chat y held-out), lo que permite elegir el compromiso precision/tamano con datos objetivos. Las cuantizaciones van de 3,39 GB (Q8_0) a 1,58 GB (Q2_K), de modo que el modelo cabe en GPUs de 8 GB o superiores y en Macs con Apple Silicon con hasta 256K de contexto segun la model card.

Es importante senalar que estos ficheros no funcionan con el llama.cpp oficial: requieren el fork de KRAFTON (krafton-ai/llama.cpp), rama `raon-1-nano`, compilado con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base emplea un bloque MTP eliminado en esta conversion; familia y detalles no especificados en la informacion) |
| Parametros totales | 3.130.811.440 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun la model card (ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base KRAFTON/Raon-1-nano) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna ni del proceso de entrenamiento del modelo base en la informacion proporcionada: no se especifican tipo de transformer, datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Lo unico documentado es que KRAFTON/Raon-1-nano incluye un bloque MTP que Xylolabs elimina al generar los GGUF, y que el modelo se describe como conversacional en las etiquetas del Hub.

La contribucion tecnica de esta publicacion es el proceso de cuantizacion: se usa un fichero imatrix (`Raon-1-nano.imatrix`, 5,49 MB) y se publican metricas de divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, chat y held-out), lo que permite auditar la perdida de fidelidad de cada nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional en coreano e ingles (etiqueta `conversational`).
- Conversaciones multi-turno con contexto largo: la model card indica soporte de hasta 256K de contexto.
- Ejecucion local en llama.cpp mediante `llama-server` con plantilla Jinja (`--jinja`).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento extendido, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en coreano: el modelo puede Ejecutarse en una GPU de 8 GB con Q8_0 (3,39 GB) y gestionar dialogos multi-turno con contexto de decenas de miles de tokens.
- Despliegue en portatiles con Apple Silicon: con Q4_K_M (2,08 GB) se obtiene un equilibrio razonable entre memoria y calidad (top-1 del 92,49% en chat frente a BF16) para prototipos y demos.
- Servicio de chat en servidor con llama.cpp: `llama-server -m Raon-1-nano-Q8_0.gguf --jinja -ngl 99 -c 32768` ofrece una API compatible con endpoints para integrar en aplicaciones.
- Procesamiento de documentos largos en ingles y coreano: con ventanas de hasta 256K tokens (segun la model card) se pueden resumir o consultar documentos extensos siempre que la VRAM lo permita.
- Evaluacion de cuantizaciones en investigacion: las curvas KL/top-1 publicadas permiten estudiar el impacto de cada nivel de cuantizacion con una referencia BF16 concreta.
- Entornos con restricciones de memoria (edge/embebido con GPU): Q3_K_M (1,69 GB) o Q2_K (1,58 GB) permiten ejecutar el modelo donde no caben versiones mayores, asumiendo una caida de calidad documentada (top-1 del 84,37% y 73,55% respectivamente en WikiText-2).
- Base para fine-tuning o destilacion sobre pesos cuantizados: al ser licencia Apache 2.0, el uso comercial y la modificacion estan permitidos.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion frente a BF16 publicadas en la model card (KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,39 GB | 0,001190 | 97,98% | 0,001486 | 98,29% | 0,001247 | 97,53% |
| Xylolabs Q6_K | 2,65 GB | 0,004322 | 95,72% | 0,005693 | 96,55% | 0,004300 | 95,41% |
| Xylolabs Q5_K_M | 2,36 GB | 0,008291 | 94,22% | 0,011795 | 94,72% | 0,007685 | 94,08% |
| Xylolabs Q4_K_M | 2,08 GB | 0,021528 | 91,47% | 0,030931 | 92,49% | 0,018727 | 91,61% |
| Xylolabs Q4_K_S | 2,06 GB | 0,025219 | 90,99% | 0,034254 | 91,86% | 0,021622 | 91,47% |
| Xylolabs IQ4_XS | 1,88 GB | 0,034674 | 89,72% | 0,046046 | 90,35% | 0,030148 | 89,59% |
| Xylolabs Q3_K_M | 1,69 GB | 0,083391 | 84,37% | 0,112255 | 85,00% | 0,075470 | 84,18% |
| Xylolabs Q2_K | 1,58 GB | 0,281645 | 73,55% | 0,348756 | 73,55% | 0,259067 | 72,45% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden unicamente la fidelidad de la cuantizacion respecto a BF16, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada: de 1,58 GB (Q2_K) a 3,39 GB (Q8_0) solo para los pesos; hay que anadir la cache KV para el contexto elegido.
- La model card indica compatibilidad con GPUs de 8 GB o superiores y con Apple Silicon, con hasta 256K de contexto usando Q8_0 (3,4 GB).
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con 8 GB o mas (por ejemplo, gama RTX xx60 en adelante) es suficiente en teoria, pero la ejecucion requiere compilacion CUDA del fork de KRAFTON.
- La compilacion solo-CPU del fork de KRAFTON falla con una asercion al cargar estos ficheros, por lo que no se recomienda el despliegue en CPU.
- Opciones de despliegue: llama.cpp en el fork `krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior, via `llama-server` con `--jinja -ngl 99`. vLLM, Ollama y TGI no estan documentados como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. El unico punto de referencia documentado es el propio modelo base KRAFTON/Raon-1-nano en BF16, frente al que se miden las divergencias de cuantizacion.

## Limitaciones y advertencias

- Estos GGUF no funcionan con el llama.cpp oficial: dependen de una rama concreta del fork de KRAFTON y de una compilacion con CUDA; la compilacion solo-CPU falla al cargar los ficheros.
- El bloque MTP del modelo base se ha eliminado en la conversion, por lo que no se dispone de las capacidades que dicho bloque pudiera ofrecer.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad ni de benchmarks de tareas; las unicas cifras disponibles miden fidelidad a BF16.
- Las cuantizaciones bajas degradan la calidad de forma notable: Q2_K cae al 73,55% de top-1 en WikiText-2 y Q3_K_M al 84,37%; debe evitarse su uso en produccion si la calidad es critica.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero deben conservarse los avisos de licencia y atribucion correspondientes.
- La ficha del Hub muestra 0 likes y no incluye informacion sobre el proceso de entrenamiento ni sobre limites concretos de contexto verificados experimentalmente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-gguf/
- llama.cpp oficial: https://github.com/ggml-org/llama.cpp
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Fichero de benchmarks ampliado: `BENCHMARKS.md` en el repositorio de Hugging Face
- Repositorio de Xylolabs con recursos: https://github.com/XylolabsInc/tensix-bfp-gptq
