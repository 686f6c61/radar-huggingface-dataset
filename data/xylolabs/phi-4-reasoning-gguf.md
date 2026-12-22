# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) especializado en tareas de razonamiento, y esta version cuantizada permite ejecutarlo en hardware de consumo y estaciones de trabajo con GPU de 12 GB o superiores. El repositorio ocupa 131,7 GB e incluye 18 variantes de cuantizacion calibradas con imatrix, desde IQ1_S (3,58 GB) hasta Q8_0 (15,58 GB).

La relevancia de esta publicacion radica en que ofrece una matriz completa de compromisos entre tamano y fidelidad numerica respecto al modelo en BF16/F16, con metricas de divergencia KL y acuerdo top-1 medidas sobre WikiText-2 (80 chunks de calibracion, 40 chunks held-out). Esto permite a desarrolladores e investigadores elegir la cuantizacion adecuada segun su presupuesto de VRAM sin sacrificar calidad de forma impredecible.

El modelo se distribuye bajo licencia MIT, lo que facilita su integracion en productos comerciales, y mantiene compatibilidad con endpoints y con el ecosistema llama.cpp. La model card no documenta los idiomas soportados ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 (aproximadamente 14,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_S, IQ2_XS, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 131,7 GB (18 archivos de cuantizacion) |
| Modelo base | microsoft/Phi-4-reasoning |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La ficha corresponde a una publicacion de cuantizacion, no a un entrenamiento nuevo. El modelo subyacente es microsoft/Phi-4-reasoning, un transformer denso de aproximadamente 14,7 mil millones de parametros. Xylolabs aplica cuantizacion post-entrenamiento en formato GGUF con calibracion imatrix, generando 18 variantes que cubren desde precisiones muy agresivas (1 bit por peso, IQ1_S) hasta Q8_0 (8 bits por peso).

La metodologia de evaluacion documentada compara cada cuantizacion con la referencia BF16/F16 usando divergencia KL y acuerdo top-1 sobre WikiText-2, con 80 chunks de calibracion y 40 chunks held-out, ejecutando `-ngl 99 -c 512`. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Razonamiento: el modelo base pertenece a la familia Phi-4-reasoning, orientada a tareas de razonamiento multi-paso.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante llama.cpp con soporte de offload completo a GPU (`-ngl 99`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking explicito para esta publicacion.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de 12 GB: usar `Q4_K_M` (9,06 GB) permite cargar el modelo completo en VRAM con margen para el contexto, manteniendo un acuerdo top-1 del 95,03% en WikiText-2 frente a la referencia BF16/F16.
- Despliegue en Apple Silicon: las variantes Q4_K_M y Q5_K_M (10,50 GB) caben en Macs con memoria unificada de 16 GB o superior, segun indica la model card.
- Servidores con GPU de 24 GB o mas: `Q8_0` (15,58 GB) ofrece una divergencia KL de 0,0003 y un acuerdo top-1 del 99,12%, practicamente indistinguible de la referencia, adecuado para evaluaciones de calidad.
- Prototipado de aplicaciones de razonamiento en entornos sin acceso a la nube: la licencia MIT y el formato GGUF permiten integrar el modelo en pipelines locales con llama.cpp sin dependencias propietarias.
- Experimentacion academica con cuantizacion: la matriz de 18 variantes con metricas KL y top-1 publicadas permite estudiar la degradacion por precision en un modelo de 14,7 mil millones de parametros.
- Integracion en herramientas de linea de comandos: el comando `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M` descarga y ejecuta el modelo directamente desde el Hub, util para pruebas rapidas y scripts.
- Evaluacion comparativa de cuantizaciones: los archivos `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio permiten seleccionar la variante optima segun el presupuesto de memoria disponible.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16/F16) sobre WikiText-2, no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15,581 GB | 0,0003 | 99,12% | 0,0002 | 99,16% |
| Q6_K | 12,030 GB | 0,0014 | 98,18% | 0,0010 | 98,42% |
| Q5_K_M | 10,500 GB | 0,0035 | 97,16% | 0,0027 | 97,53% |
| Q4_K_M | 9,059 GB | 0,0110 | 95,03% | 0,0094 | 95,58% |
| Q4_K_S | 8,788 GB | 0,0110 | 95,16% | 0,0094 | 95,42% |
| IQ4_NL | 8,381 GB | 0,0154 | 94,10% | 0,0128 | 94,34% |
| IQ4_XS | 8,187 GB | 0,0136 | 94,40% | 0,0113 | 94,85% |
| Q3_K_M | 7,373 GB | 0,0337 | 91,42% | 0,0298 | 91,83% |
| IQ3_M | 6,911 GB | 0,0423 | 90,44% | 0,0354 | 90,86% |
| IQ3_S | 6,714 GB | 0,0444 | 90,15% | 0,0370 | 90,46% |
| Q2_K | 5,916 GB | 0,1273 | 84,08% | 0,1167 | 84,89% |
| IQ3_XXS | 5,842 GB | 0,0917 | 86,41% | 0,0807 | 87,05% |
| IQ2_M | 5,106 GB | 0,2629 | 77,58% | 0,2902 | 76,58% |
| IQ2_XS | 4,915 GB | 0,2352 | 78,35% | 0,2222 | 78,85% |
| IQ2_S | 4,727 GB | 0,2852 | 76,64% | 0,2983 | 76,51% |
| IQ2_XXS | 4,269 GB | 0,5391 | 69,16% | 0,6421 | 65,42% |
| IQ1_M | 3,831 GB | 0,9470 | 60,42% | 1,0404 | 54,95% |
| IQ1_S | 3,580 GB | 1,2028 | 55,58% | 1,3336 | 47,67% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 3,6 GB (IQ1_S) hasta 15,6 GB (Q8_0) solo para los pesos; hay que anadir el espacio para la cache KV segun la longitud de contexto.
- GPU recomendadas: la model card indica que el modelo cabe en GPU de 12 GB o mas con `Q4_K_M` (9,06 GB) y en GPU de 24 GB o mas con `Q8_0` (15,58 GB). No se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, con `Q4_K_M` o inferiores en tarjetas de 12 GB; con variantes IQ4/IQ3 en tarjetas de 8 GB (con margen reducido para contexto).
- Apple Silicon: soportado en Macs con memoria unificada suficiente segun la model card.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`), y por el formato GGUF, cualquier runtime compatible con GGUF. No se documentan opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-GGUF | 14,66 mil millones | no disponible | KL 0,0003 y top-1 99,12% con Q8_0 frente a BF16/F16 | MIT | Hugging Face, formato GGUF |
| microsoft/Phi-4-reasoning | 14,66 mil millones | no disponible | referencia BF16/F16 | no disponible en la informacion | Hugging Face |
| Otras cuantizaciones GGUF de Phi-4-reasoning | 14,66 mil millones | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar con modelos alternativos de la misma categoria (por ejemplo, otros modelos de razonamiento de tamano similar) porque no se proporcionan datos de benchmarks de tareas ni especificaciones de contexto de esos modelos.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS) degradan gravemente la fidelidad: IQ1_S alcanza solo un 55,58% de acuerdo top-1 en WikiText-2 y un 47,67% en held-out, con divergencia KL de 1,2028. No son recomendables para produccion.
- Las cuantizaciones Q2_K e IQ2_M muestran degradaciones notables (84,08% y 77,58% de top-1 respectivamente); a partir de Q4_K_M la perdida es moderada (95,03% de top-1).
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible; hay que consultar la ficha de microsoft/Phi-4-reasoning para planificar despliegues con contexto largo.
- La licencia MIT se aplica a esta publicacion de cuantizacion; conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio ocupa 131,7 GB, por lo que descargar la coleccion completa no es practico en la mayoria de entornos; se recomienda descargar solo la variante necesaria.
- No se documentan en la informacion disponible capacidades de tool calling, agentes ni vision, por lo que no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF/blob/main/accuracy-by-size.csv
