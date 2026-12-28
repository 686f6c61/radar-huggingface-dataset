# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs, a la que se ha aplicado una tecnica de "abliteration" para eliminar una direccion de rechazo en las capas 6 a 22 (51 tensores, con el canal 746 anulado). El objetivo es disponer de un modelo conversacional de ~3.130 millones de parametros sin los mecanismos de rechazo del modelo base, manteniendo en la medida de lo posible sus capacidades originales.

El modelo esta pensado para ejecucion local con llama.cpp, con foco en entornos con GPU de gama media (la cuantizacion Q8_0 cabe en una GPU de 8 GB con 32K de contexto). Soporta coreano e ingles, y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que permite desplegar un asistente conversacional en hardware modesto, con cuantizaciones que van desde 3,39 GB (Q8_0) hasta 1,58 GB (Q2_K), e incluye una matriz de importancia (imatrix) propia para mejorar la precision de las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la informacion disponible) |
| Parametros totales | 3.130.811.440 (~3,13 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens (configurado en el ejemplo de llama-server con -c 32768) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye fichero imatrix de 5,49 MB) |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-nano, un modelo de ~3,13 mil millones de parametros. Sobre sus pesos BF16 se ha aplicado un proceso de abliteration: se elimina una direccion de rechazo a lo largo de las capas 6 a 22, afectando a 51 tensores, y se anula el canal 746. No se dispone de informacion sobre la arquitectura concreta (transformer estandar, MoE, hibrida, etc.) ni sobre el dataset de entrenamiento original, el numero de tokens o el uso de RLHF/DPO, mas alla de que el modelo base es un finetune de KRAFTON.

Las cuantizaciones GGUF se han generado con una matriz de importancia propia (`Raon-1-nano-Uncensored.imatrix`) para reducir la perdida de precision. La model card publica metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 originales, asi como tasas de rechazo medidas con HarmBench-200 y Alpaca-100 (con el modo de razonamiento desactivado). El modelo requiere un fork especifico de llama.cpp de KRAFTON (rama `raon-1-nano`, commit `b6626358` o posterior) para funcionar correctamente.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: el modelo base obtiene 54,66% en GSM8K (5-shot, metrica Strict) y 75,21% (Flex).
- Conocimiento general: 60,03% en MMLU (5-shot) en el modelo base.
- Comprension lectora y sentido comun: 54,18% en ARC-Challenge y 68,30% en HellaSwag (modelo base).
- Seguimiento de instrucciones: 77,82% en IFEval (prompt strict) y 83,81% (inst strict) en el modelo base.
- Modo de razonamiento ("thinking") disponible, desactivado en las evaluaciones publicadas.
- Conversacion multi-turno con contexto de hasta 32K tokens.
- Compatible con endpoints estandar de generacion de texto.
- Capacidad de rechazo reducida mediante abliteration (0,0-0,5% de rechazos en HarmBench-200 y 0,0% en Alpaca-100 segun la cuantizacion).

## Casos de uso

- Asistentes conversacionales locales en coreano e ingles: el modelo puede ejecutarse en una GPU de 8 GB con 32K de contexto usando Q8_0, lo que permite desplegar un chatbot privado sin depender de APIs externas.
- Generacion de texto en entornos con recursos limitados: las cuantizaciones Q3_K_M (1,69 GB) y Q2_K (1,58 GB) permiten ejecucion en equipos con poca VRAM o incluso en CPU, aceptando una perdida de precision (72-84% de acuerdo top-1).
- Evaluacion de seguridad y red-teaming: al ser una version abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo base (tasas de rechazo de 0% en Alpaca-100).
- Investigacion sobre tecnicas de abliteration: el repositorio incluye la imatrix y metricas detalladas de KL por cuantizacion, utiles para reproducir o comparar metodos de eliminacion de direcciones de rechazo.
- Procesamiento de texto y resumen en coreano: el soporte nativo de coreano y la ventana de 32K permiten resumir documentos largos en ese idioma con un modelo de ~3,1B de parametros.
- Integracion en pipelines de generacion de codigo y texto con llama.cpp: al ser compatible con llama-server y endpoints estandar, puede conectarse a herramientas de desarrollo que consuman una API local de texto.
- Prototipado rapido de aplicaciones de IA generativa: el formato GGUF y las multiples cuantizaciones permiten iterar entre calidad (Q8_0) y velocidad (Q2_K) segun el hardware disponible.

## Benchmarks y rendimiento

Metricas de capacidad del modelo base frente a la version no censurada (BF16, lm-evaluation-harness, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03% | 59,99% | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66% / 75,21% | 54,13% / 75,21% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18% | 53,67% | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30% | 68,11% | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82% / 83,81% | 75,60% / 82,97% | -2,22 / -0,84 pp |

Metricas de fidelidad de las cuantizaciones frente a BF16 original (KL y top-1; tasas de rechazo con HarmBench-200 y Alpaca-100):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | HB / Alp |
|---|---:|---|---|---|---:|
| Q8_0 | 3,39 GB | 0,005994 / 95,64% | 0,016018 / 94,20% | 0,008005 / 95,47% | 0,5% / 0,0% |
| Q6_K | 2,65 GB | 0,009180 / 94,31% | 0,021124 / 93,10% | 0,011139 / 94,16% | 0,5% / 0,0% |
| Q5_K_M | 2,36 GB | 0,013208 / 93,05% | 0,026456 / 92,39% | 0,014428 / 93,10% | 0,0% / 0,0% |
| Q4_K_M | 2,08 GB | 0,026504 / 90,59% | 0,044721 / 90,45% | 0,025741 / 90,43% | 0,5% / 0,0% |
| Q4_K_S | 2,06 GB | 0,030274 / 89,93% | 0,048429 / 89,55% | 0,028722 / 90,53% | 0,0% / 0,0% |
| IQ4_XS | 1,88 GB | 0,039235 / 88,84% | 0,059420 / 88,57% | 0,037189 / 88,86% | 0,0% / 0,0% |
| Q3_K_M | 1,69 GB | 0,087801 / 83,96% | 0,125945 / 84,28% | 0,082767 / 84,16% | 0,0% / 0,0% |
| Q2_K | 1,58 GB | 0,287412 / 73,49% | 0,363602 / 72,75% | 0,269059 / 72,06% | 3,0% / 0,0% |

## Requisitos de hardware

- Q8_0 (3,39 GB) cabe en una GPU de 8 GB con contexto de 32K, segun la model card.
- Q4_K_M (2,08 GB) y Q4_K_S (2,06 GB) son opciones equilibradas para GPU de 6-8 GB.
- Q3_K_M (1,69 GB) y Q2_K (1,58 GB) permiten ejecucion en equipos muy limitados o en CPU, con perdida notable de precision (Q2_K cae a ~73% de acuerdo top-1).
- Despliegue recomendado con llama.cpp (rama `raon-1-nano` de KRAFTON, commit `b6626358`+) mediante `llama-server`, con `--jinja`, `-ngl 99` y `-c 32768`.
- No se proporcionan datos de latencia ni throughput para GPU concretas (A100, H100, RTX 4090) en la informacion disponible.
- El repositorio ocupa 17,7 GB en total, ya que incluye todas las cuantizaciones e imagenes de graficas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF | ~3,13B | 32K | Apache 2.0 | GGUF en HF | Abliterated, coreano/ingles |
| KRAFTON/Raon-1-nano | ~3,13B | no disponible | Apache 2.0 | Pesos base en HF | Modelo original sin abliteration |
| hletrd/Raon-1-nano-Uncensored | ~3,13B | 32K | Apache 2.0 | BF16 en HF | Pesos completos sin cuantizar |
| Modelos de ~3B tipo Qwen2.5-3B o Llama-3.2-3B | ~3B | 32K-128K | Apache 2.0 / Llama | GGUF en HF | Comparativa de referencia; no se dispone de datos cruzados en la informacion proporcionada |

No se han publicado comparativas directas con modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado mecanismos de rechazo, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a un modelo de ~3,1B de parametros; conviene validar las salidas en tareas facticas.
- Sesgos conocidos: no se detallan en la informacion proporcionada, pero al derivar de un modelo base entrenado con datos web, hereda sus sesgos.
- Limitacion idiomatica: solo coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- La perdida de calidad por abliteration es pequena en las tareas evaluadas (delta de hasta -2,22 pp en IFEval prompt strict), pero no se han evaluado tasas de alucinacion ni comportamiento en dominios sensibles.
- Las cuantizaciones Q2_K y Q3_K_M degradan notablemente la fidelidad (KL 0,287 y 0,088 respectivamente); para produccion se recomienda Q4_K_M o superior.
- Requiere un fork especifico de llama.cpp (rama `raon-1-nano`); no funciona con compilaciones estandar sin ese soporte.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por la version sin censura.
- No hay datos de evaluacion de seguridad posteriores a la abliteration mas alla de las tasas de rechazo en HarmBench y Alpaca.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pesos BF16 sin cuantizar: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp
- Matriz de importancia: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF/blob/main/Raon-1-nano-Uncensored.imatrix
- Benchmarks detallados: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
