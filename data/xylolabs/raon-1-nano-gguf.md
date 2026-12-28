# Xylolabs/Raon-1-nano-GGUF

## Resumen

Raon-1-nano GGUF es la version cuantizada en formato GGUF del modelo base KRAFTON/Raon-1-nano, publicada por Xylolabs. Se trata de un modelo de generacion de texto conversacional de aproximadamente 3.130 millones de parametros totales, orientado a coreano e ingles, con licencia Apache 2.0 y cuantizaciones generadas con tecnica imatrix para reducir la perdida de precision frente al modelo original en BF16.

El modelo base pertenece a la familia Raon-1 de KRAFTON y, segun la model card, su ejecucion requiere una bifurcacion especifica de llama.cpp (rama `raon-1-nano` de krafton-ai/llama.cpp), ya que las cuantizaciones se han generado sin el bloque MTP del modelo original. La build debe compilarse con CUDA, porque la version solo-CPU aborta al cargar estos ficheros.

Su relevancia practica radica en que ofrece un abanico de cuantizaciones desde 1,58 GB (Q2_K) hasta 3,39 GB (Q8_0), con datos detallados de divergencia KL y acuerdo top-1 frente a BF16. La cuantizacion Q8_0 cabe en una GPU de 8 GB con contexto de 32K, lo que lo hace util para despliegues en hardware modesto con requisitos de inferencia local o en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer; el modelo base conserva un bloque MTP eliminado en esta conversion) |
| Parametros totales | 3.130.811.440 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (imatrix) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano, ni los datos de entrenamiento, numero de tokens, composicion del dataset o fases de alineacion (RLHF/DPO). La model card de la cuantizacion indica unicamente que el modelo base incorpora un bloque MTP (multi-token prediction) que se ha eliminado en esta conversion GGUF, y que las cuantizaciones se han producido con un fichero imatrix de 5,49 MB (`Raon-1-nano.imatrix`).

Las cuantizaciones se han evaluado frente al modelo en BF16 midiendo divergencia KL y acuerdo top-1 en tres conjuntos: WikiText-2, un conjunto de chat y un conjunto held-out. Los resultados muestran una degradacion progresiva segun baja el tamano del fichero: Q8_0 mantiene un 97,98 % de acuerdo top-1 en WikiText-2 con KL 0,001190, mientras que Q2_K cae a un 73,55 % con KL 0,281645, lo que refleja una perdida sustancial de fidelidad en las cuantizaciones mas agresivas.

## Capacidades

- Generacion de texto y dialogo conversacional (pipeline `text-generation`, tag `conversational`).
- Idiomas: coreano e ingles.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en coreano e ingles sobre hardware modesto: la cuantizacion Q4_K_M (2,08 GB) permite desplegar el modelo en una GPU de consumo manteniendo un 91,47 % de acuerdo top-1, adecuado para chatbots de baja latencia en local.
- Inferencia local en el borde con GPU de 8 GB: el fichero Q8_0 (3,39 GB) cabe en una GPU de 8 GB con contexto de 32K, lo que permite servir conversaciones largas sin infraestructura de servidor dedicada.
- Despliegue con llama.cpp y llama-server: la model card ofrece un procedimiento de compilacion con CUDA de la bifurcacion `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358...`), lo que permite integrar el modelo en entornos que ya utilicen llama.cpp.
- Seleccion de cuantizacion segun presupuesto de VRAM: la tabla de divergencia KL y top-1 permite elegir entre Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M y Q2_K segun la VRAM disponible y el umbral de calidad aceptable.
- Prototipado de aplicaciones RAG o pipelines de resumen en coreano: el modelo conversacional puede usarse en fase de desarrollo con una cuantizacion media (Q5_K_M, 2,36 GB) antes de migrar a la version BF16 en produccion.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y las graficas incluidas en el repositorio permiten reproducir y comparar la calidad de cada cuantizacion en tareas de chat y texto, util para estudios de compresion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona unicamente metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,39 GB | 0,001190 | 97,98 % | 0,001486 | 98,29 % | 0,001247 | 97,53 % |
| Xylolabs Q6_K | 2,65 GB | 0,004322 | 95,72 % | 0,005693 | 96,55 % | 0,004300 | 95,41 % |
| Xylolabs Q5_K_M | 2,36 GB | 0,008291 | 94,22 % | 0,011795 | 94,72 % | 0,007685 | 94,08 % |
| Xylolabs Q4_K_M | 2,08 GB | 0,021528 | 91,47 % | 0,030931 | 92,49 % | 0,018727 | 91,61 % |
| Xylolabs Q4_K_S | 2,06 GB | 0,025219 | 90,99 % | 0,034254 | 91,86 % | 0,021622 | 91,47 % |
| Xylolabs IQ4_XS | 1,88 GB | 0,034674 | 89,72 % | 0,046046 | 90,35 % | 0,030148 | 89,59 % |
| Xylolabs Q3_K_M | 1,69 GB | 0,083391 | 84,37 % | 0,112255 | 85,00 % | 0,075470 | 84,18 % |
| Xylolabs Q2_K | 1,58 GB | 0,281645 | 73,55 % | 0,348756 | 73,55 % | 0,259067 | 72,45 % |

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 (3,39 GB) cabe en una GPU de 8 GB con contexto de 32K, segun la model card. Para cuantizaciones menores (Q4_K_M, 2,08 GB; IQ4_XS, 1,88 GB), la VRAM requerida sera proporcionalmente inferior, aunque los valores exactos no se detallan.
- GPU recomendadas: no disponible. La model card solo confirma compatibilidad con GPU de 8 GB para Q8_0 y la necesidad de compilar llama.cpp con CUDA.
- Cabe en GPU de consumo: si, al menos Q8_0 en 8 GB; cuantizaciones mas pequenas (Q4_K_M, IQ4_XS, Q3_K_M) deberian caber en GPUs de 4 a 6 GB, aunque este dato no se confirma en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (bifurcacion krafton-ai/llama.cpp, rama `raon-1-nano`, commit `b6626358` o posterior), con `llama-server -m <fichero> --jinja -ngl 99 -c 32768`. La build solo-CPU aborta al cargar estos ficheros; se requiere CUDA.
- Latencia y throughput: no disponible.
- Nota de compatibilidad: los ficheros requieren la rama `raon-1-nano` de krafton-ai/llama.cpp; no se garantiza su funcionamiento en la version upstream estandar de llama.cpp.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Los unicos puntos de comparacion disponibles son las cuantizaciones del propio modelo entre si y el modelo base KRAFTON/Raon-1-nano en BF16.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Raon-1-nano GGUF (Q8_0) | 3.130.811.440 | 32.768 | Apache 2.0 | GGUF |
| KRAFTON/Raon-1-nano (base) | 3.130.811.440 | no disponible | Apache 2.0 | BF16 (safetensors, no especificado) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere una bifurcacion especifica de llama.cpp (krafton-ai/llama.cpp, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior); no funciona de forma fiable con la version estandar.
- La build solo-CPU de llama.cpp aborta al cargar estos ficheros, por lo que se necesita una build con CUDA.
- El bloque MTP del modelo original ha sido eliminado; no se dispone de soporte de decodificacion especulativa multi-token en esta version.
- Las cuantizaciones agresivas (Q3_K_M y Q2_K) muestran una degradacion notable: Q2_K baja al 73,55 % de acuerdo top-1 en WikiText-2 con KL 0,281645, lo que puede causar errores graves en tareas de razonamiento o generacion de codigo.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base KRAFTON/Raon-1-nano debe verificarse por si tuviera condiciones adicionales no reflejadas en esta cuantizacion.
- La model card no proporciona datos sobre tool calling, capacidades de agente ni modo thinking, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-gguf/
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- llama.cpp (bifurcacion de KRAFTON, rama `raon-1-nano`): https://github.com/krafton-ai/llama.cpp
- Repositorio de Xylolabs con assets: https://github.com/XylolabsInc/tensix-bfp-gptq
