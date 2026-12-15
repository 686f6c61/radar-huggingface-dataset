# UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw

## Resumen

Glistening-Citrus-31B-exl3-5.00bpw es una cuantizacion EXL3 (formato de exllamav3) a 5.00 bits por peso del modelo base Vortex5/Glistening-Citrus-31B, un modelo de lenguaje de 31.000 millones de parametros. La cuantizacion la ha generado el usuario UnstableLlama de forma automatica mediante la herramienta ezexl3, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de desplegar un LLM de 31B en hardware con VRAM limitada: frente a los 58,25 GiB del checkpoint en bf16, esta revision ocupa 20,94 GiB, lo que permite ejecutarlo en GPUs de consumo de gama alta (24 GB) o en GPUs profesionales de 24-48 GB con margen para el contexto. Es relevante porque el ecosistema exllamav3 ofrece decodificacion de alto rendimiento en GPUs NVIDIA y esta cuantizacion concreta se situa en el punto medio de la escala de bits ofrecida por el autor (2,50, 3,50, 5,00 y 6,00 bpw).

La model card no documenta arquitectura, datos de entrenamiento, idiomas ni capacidades del modelo base; toda la informacion disponible se limita a los metadatos de la cuantizacion, los tamanos de las revisiones y los graficos de divergencia KL y perplejidad frente a bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 31B; arquitectura no documentada en la model card) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,50, 3,50, 5,00 y 6,00 bpw (esta revision: 5,00 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3); checkpoint base en bf16 |
| Tamano de esta revision | 20,94 GiB |
| Modelo base | Vortex5/Glistening-Citrus-31B |
| Cuantizado por | UnstableLlama (herramienta ezexl3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Vortex5/Glistening-Citrus-31B: la model card no indica si es un transformer denso, MoE o hibrido, ni detalla numero de capas, dimensiones de atencion o mecanismos especiales. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).

Lo unico documentado es el proceso de cuantizacion: se ha aplicado exllamav3 (exllamav3 de turboderp-org) sobre el checkpoint bf16 del modelo base, generando el repositorio de forma automatica con ezexl3. La model card incluye graficos de divergencia KL media y perplejidad frente a bits por peso (archivos qb_kld.png y qb_ppl.png) que permiten evaluar la perdida de calidad de cada nivel de cuantizacion, aunque los valores numericos concretos no se transcriben en el texto.

## Capacidades

- Generacion de texto: capacidades propias de un LLM de 31B, no detalladas en la model card.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia acelerada en GPU NVIDIA mediante el runtime exllamav3, con decodificacion optimizada para pesos EXL3.

## Casos de uso

- Despliegue de un LLM de 31B en una unica GPU de 24 GB: esta revision de 20,94 GiB deja aproximadamente 3 GB para cache KV y overhead, suficiente para contextos moderados en una RTX 4090 o RTX 3090 con el runtime exllamav3.
- Servicio de generacion de texto en local con requisitos de privacidad: al ejecutarse en hardware propio sin dependencia de API externa, es adecuado para entornos donde los datos no pueden salir de la organizacion.
- Comparacion de calidad entre niveles de cuantizacion: los graficos de KL y perplejidad incluidos permiten elegir entre 2,50, 3,50, 5,00 y 6,00 bpw segun el compromiso calidad/VRAM en un pipeline de evaluacion propio.
- Prototipado rapido de aplicaciones LLM: el formato EXL3 con exllamav3 ofrece carga rapida y throughput alto en GPU, adecuado para iterar sobre prompts y flujos de generacion.
- Fine-tuning ligero o evaluacion academica sobre modelos de 31B: la licencia Apache 2.0 permite uso comercial y modificaciones sin restricciones adicionales conocidas, siempre que se respeten las condiciones de la licencia.
- Inferencia en estaciones de trabajo con GPU profesional (A6000, L40S, A100 40 GB): los 20,94 GiB dejan espacio amplio para contextos largos y lotes mayores que en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye graficos de divergencia KL media y perplejidad frente a bits por peso (qb_kld.png y qb_ppl.png) para comparar las revisiones de cuantizacion, sin valores numericos transcritos.

## Requisitos de hardware

- VRAM para esta revision (5,00 bpw): 20,94 GiB de pesos; con cache KV y overhead, se recomienda un minimo de 24 GB de VRAM.
- Revisiones alternativas: 2,50 bpw ocupa 12,42 GiB (cabe en GPUs de 16 GB), 3,50 bpw ocupa 15,83 GiB (16-24 GB), 6,00 bpw ocupa 24,52 GiB (requiere 32 GB o mas); el checkpoint bf16 ocupa 58,25 GiB (requiere 64-80 GB).
- GPUs recomendadas: RTX 4090 / RTX 3090 (24 GB) para esta revision; A6000, L40S o A100 40 GB para mayor margen de contexto y lote; A100/H100 80 GB para el modelo en bf16.
- Compatibilidad con GPU de consumo: si, en RTX 4090, RTX 3090 y modelos de 24 GB con exllamav3.
- Opciones de despliegue: runtime exllamav3 (exllamav3 de turboderp-org); no hay indicacion de soporte GGUF, llama.cpp, vLLM, TGI ni Ollama para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-5.00bpw (este) | 31B | no disponible | EXL3, 20,94 GiB | Apache 2.0 | Cuantizacion de Vortex5/Glistening-Citrus-31B |
| Glistening-Citrus-31B-exl3-6.00bpw | 31B | no disponible | EXL3, 24,52 GiB | Apache 2.0 | Mayor calidad, requiere mas VRAM |
| Glistening-Citrus-31B-exl3-3.50bpw | 31B | no disponible | EXL3, 15,83 GiB | Apache 2.0 | Menor huella, cabe en 16 GB |
| Glistening-Citrus-31B (bf16) | 31B | no disponible | bf16, 58,25 GiB | Apache 2.0 | Checkpoint original sin cuantizar |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base; deben asumirse los riesgos habituales de un LLM no auditado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar un buen rendimiento fuera del idioma o idiomas de entrenamiento del modelo base.
- La cuantizacion a 5,00 bpw introduce perdida de calidad respecto al bf16; la magnitud debe consultarse en los graficos de KL y perplejidad del repositorio.
- El formato EXL3 requiere el runtime exllamav3 y GPU NVIDIA; no es portable a llama.cpp, Ollama ni vLLM segun la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Aunque la licencia declarada es Apache 2.0, la licencia y condiciones del modelo base Vortex5/Glistening-Citrus-31B no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Perfil del autor del modelo base: https://huggingface.co/Vortex5
- Revision 2,50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Revision 3,50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Revision 6,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
- exllamav3: https://github.com/turboderp-org/exllamav3
- ezexl3: https://github.com/UnstableLlama/ezexl3
