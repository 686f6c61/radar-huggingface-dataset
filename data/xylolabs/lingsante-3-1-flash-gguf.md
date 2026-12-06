# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de pesos abiertos desarrollado por inclusionAI, especializado en razonamiento médico complejo, comunicacion sanitaria profesional, investigacion basada en evidencia y tareas medicas de horizonte largo. Se construye sobre Ling-3.1-flash y combina una arquitectura hibrida lineal-MoE con 560.000 millones de parametros totales y 25.000 millones de parametros activos por token, junto con una ventana de contexto de un millon de tokens.

La ficha que nos ocupa, Xylolabs/LingSante-3.1-flash-GGUF, es una cuantizacion Q8_0 en formato GGUF del checkpoint original en FP8, publicada por Xylolabs para su uso con llama.cpp. El repositorio ocupa 608,3 GB repartidos en 31 partes y esta pensado para despliegues con offload de expertos a CPU y GPU de gran capacidad. La licencia es MIT, heredada del modelo original.

Su relevancia actual radica en que traslada un modelo de dominio medico de escala frontier (560B MoE, contexto de 1M tokens) a un formato ejecutable en llama.cpp, lo que facilita su evaluacion y despliegue en infraestructuras propias, aunque con requisitos de memoria muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida lineal (hybrid-linear MoE), soporte `bailingmoe3` en llama.cpp |
| Parametros totales | 572.120.680.768 (segun safetensors); 560B declarados en la model card upstream |
| Parametros activos | 25B por token |
| Longitud de contexto | 1.000.000 tokens (modelo original); 32K configurados en los ejemplos de llama.cpp |
| Tipos de cuantizacion | Q8_0 (unica disponible en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (31 partes, 608,33 GB) |

## Arquitectura y entrenamiento

LingSante-3.1-flash conserva la arquitectura de Ling-3.1-flash: un Mixture-of-Experts con componentes de atencion lineal hibrida, 560B parametros totales y 25B activos por token. El entrenamiento combina preentrenamiento medico mixto nativo, mid-training, ajuste supervisado (SFT), aprendizaje por refuerzo especifico de tarea y destilacion on-policy multi-profesor. Ademas, la model card upstream describe tres marcos de entrenamiento especificos: alineacion entre evidencia y razonamiento medico, tareas medicas de horizonte largo con entornos interactivos y verificacion estructurada, y alineacion de comportamiento profesional sanitario. No se detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de Xylolabs convierte el checkpoint original en FP8 a Q8_0 GGUF, manteniendo la estructura MoE. El despliegue requiere una version de llama.cpp con soporte `bailingmoe3` (commit `cd959bae`) y el flag `--cpu-moe` para descargar expertos a RAM del sistema.

## Capacidades

- Razonamiento medico complejo: identificacion de factores clave en decisiones clinicas, validacion de evidencia y resolucion de conflictos entre fuentes.
- Tareas medicas de horizonte largo: ejecucion de flujos de trabajo multi-etapa con coordinacion de herramientas y replanificacion ante informacion nueva.
- Comportamiento profesional sanitario: respuestas contextualizadas, profesionales y accionables segun estandares clinicos.
- Investigacion basada en evidencia: verificacion de evidencia entre escenarios.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Uso de herramientas: la model card upstream menciona entornos interactivos y uso de herramientas, aunque no se detalla el formato exacto de function calling.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Apoyo a la decision clinica: el modelo puede analizar historiales incompletos y heterogeneos y proponer juicios profesionales con verificacion de evidencia, gracias a su ventana de 1M tokens que permite incluir multiples documentos del paciente.
- Revision de literatura medica: con 1M tokens de contexto puede procesar articulos y guias completas en una sola pasada y contrastar hallazgos entre fuentes.
- Triage y atencion al paciente: gestion de conversaciones multi-turno con contexto largo, manteniendo coherencia en escenarios con informacion incompleta.
- Automatizacion de flujos administrativos sanitarios: ejecucion de tareas multi-etapa con uso de herramientas (consulta de registros, verificacion de protocolos) gracias al entrenamiento en tareas de horizonte largo.
- Generacion de informes medicos estructurados: redaccion de resumenes clinicos y documentos profesionales alineados con estandares de comunicacion sanitaria.
- Investigacion y desarrollo de modelos medicos: al ser MIT y GGUF, sirve como base para experimentacion y evaluacion en entornos con llama.cpp, aunque su tamano limita el despliegue a infraestructuras grandes.
- Formacion y simulacion clinica: generacion de casos y respuestas de referencia en entornos de entrenamiento profesional.

## Benchmarks y rendimiento

La model card upstream incluye una imagen de benchmarks (LingSante-3.1-flash Benchmark Overview) y afirma liderazgo entre modelos open source en razonamiento medico complejo y un segundo puesto global en comportamiento profesional medico, solo por detras de GPT-6 Astra. Sin embargo, no se proporcionan cifras numericas concretas en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el Q8_0 completo ocupa 608,33 GB. Con `--cpu-moe` se requiere al menos 640 GiB de RAM de sistema separada para los expertos.
- GPU recomendadas segun la model card:
  - 4 x B200 (768 GB) o 8 x H200 (1.128 GB): ejecucion completa del Q8_0 con 32K de contexto.
  - 1 x B300 (288 GB), 1 x B200 (192 GB), 1 x H200 (141 GB), 1 x H100 (80 GB), RTX PRO 6000 Blackwell (96 GB): offload con 32K de contexto.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): offload con 32K.
  - RTX 5090 (32 GB): offload con 32K.
  - RTX 4090 / RTX 3090 (24 GB): solo offload, contexto no aplicable; reducir `-ngl`.
  - Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB) y DGX Spark (128 GB unificada): offload, contexto no aplicable.
- No cabe en GPU de consumo de forma completa; solo mediante offload de expertos a RAM.
- Despliegue: llama.cpp con soporte `bailingmoe3` (commit `cd959bae`), flags `--jinja -ngl 99 --cpu-moe --fit off --spec-type none -fa on -c 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LingSante-3.1-flash (este repo) | 560B (572B safetensors) | 25B | 1M | MIT | GGUF Q8_0 |
| Ling-3.1-flash (modelo base) | 560B | 25B | 1M | no disponible | no disponible |
| GPT-6 Astra | no disponible | no disponible | no disponible | propietaria | API |

No se dispone de datos de rendimiento numericos para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dominio medico: el modelo esta especializado en tareas sanitarias; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones clinicas incorrectas; requiere supervision profesional.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: aunque el modelo original soporta 1M tokens, los ejemplos de llama.cpp configuran 32K; contextos mayores incrementan mucho el consumo de memoria KV.
- Licencia MIT: permite uso comercial, pero la responsabilidad regulatoria en ambito sanitario recae en el desplegador.
- Requisitos de hardware extremos: 608 GB de pesos y 640 GiB de RAM adicional para offload; no apto para infraestructuras pequenas.
- Dependencia de una version concreta de llama.cpp con soporte `bailingmoe3`; otras versiones pueden no cargar el modelo.
- Solo existe cuantizacion Q8_0 en este repositorio; no hay variantes menores (Q4, Q5) que reduzcan el requisito de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Model card del modelo base (commit referenciado): https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/README.md
- Licencia del modelo original: https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/LICENSE
- Ling-3.1-flash: https://huggingface.co/inclusionAI/Ling-3.1-flash
- llama.cpp (commit con soporte bailingmoe3): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
