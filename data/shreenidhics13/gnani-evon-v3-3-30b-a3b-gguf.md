# shreenidhics13/gnani-evon-v3.3-30B-A3B-GGUF

## Resumen

Evon v3.3 (30B-A3B) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Gnani.ai, orientado a generación de texto, razonamiento y conversación multilingüe con especial énfasis en lenguas índicas. La arquitectura combina capas Mamba con atención y mezcla de expertos (tag `nemotron_h`), lo que lo sitúa en la familia de modelos híbridos derivados del diseño Nemotron de NVIDIA. Cuenta con 31.749.972.288 parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token (la nomenclatura A3B indica 3B activos).

La relevancia de esta ficha concreta es que se trata de un paquete de cuantizaciones GGUF publicadas por el usuario shreenidhics13 a partir de los pesos originales en BF16 de gnani/gnani-evon-v3.3-30B-A3B. El pack incluye 19 recetas de cuantización estándar de llama.cpp, desde Q8_0 hasta Q2_K, además de variantes IQ y TQ, lo que permite ejecutar el modelo en equipos de consumo con 16-32 GB de RAM sin necesidad de GPU de datacenter. No se ha aplicado fine-tuning adicional, ni cambios de vocabulario, ni reescritura de la plantilla de prompt respecto al modelo base.

El modelo está pensado para despliegue local y en entornos con recursos limitados mediante llama.cpp, LM Studio u Ollama, y declara soporte para once idiomas: inglés, hindi, bengalí, telugu, tamil, marati, guyaratí, canarés, malayalam, panyabí y oriya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + atención con mezcla de expertos (MoE), familia Nemotron-H |
| Parametros totales | 31.749.972.288 (31,75 B) |
| Parametros activos | Aproximadamente 3 B por token (denominación A3B) |
| Longitud de contexto | no disponible (el tag `long-context` sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_NL, IQ4_XS, MXFP4_MOE, TQ2_0, TQ1_0, Q2_K |
| Idiomas soportados | en, hi, bn, te, ta, mr, gu, kn, ml, pa, or |
| Licencia | nvidia-nemotron-open-model-license-with-apache-2.0-modifications |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales BF16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura declarada es Nemotron-H, un diseño híbrido que intercala capas de espacio de estados (Mamba) con capas de atención y utiliza mezcla de expertos para escalar la capacidad total sin incrementar proporcionalmente el coste de inferencia. Con 31,75 B de parámetros totales y unos 3 B activos por token, el modelo se beneficia del patrón típico de los MoE: alta capacidad de representación con un coste computacional por token comparable al de un modelo denso de 3 B. La combinación con Mamba reduce el coste de atención en secuencias largas, lo que es coherente con el tag `long-context`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO, ya que la model card del pack GGUF remite explícitamente a la model card del modelo base para esos datos. Esta ficha de cuantización no introduce ningún cambio en pesos más allá de la conversión BF16 a GGUF y la aplicación de recetas estándar de llama.cpp, sin fine-tuning adicional, sin modificaciones de vocabulario y sin reescritura de la plantilla de prompt.

## Capacidades

- Generación de texto y conversación multi-turno, con tag explícito `conversational`.
- Razonamiento explícito, con tag `reasoning` en la model card (no se detalla si emplea etiquetas think).
- Soporte multilingüe para once idiomas, con foco en lenguas índicas (hindi, bengalí, telugu, tamil, marati, guyaratí, canarés, malayalam, panyabí, oriya) además del inglés.
- Capacidad de contexto largo, según el tag `long-context` (sin cifra concreta publicada).
- Inferencia local mediante llama.cpp y frontends compatibles (LM Studio, Ollama vía GGUF).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags de Hugging Face).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente en lenguas índicas: el modelo puede gestionar conversaciones multi-turno en hindi, bengalí, tamil o telugu, lo que permite desplegar un asistente local en regiones con conectividad limitada o requisitos de soberanía de datos, usando la cuantización Q4_K_M en un equipo de 32 GB de RAM.
- Traducción y localización entre inglés y lenguas índicas: con once idiomas declarados, es adecuado para pipelines de traducción automática de documentación técnica o contenido de producto hacia mercados del subcontinente indio.
- Procesamiento de documentos largos: el tag `long-context` y la arquitectura híbrida Mamba-atención permiten resumir contratos, informes o expedientes extensos en una sola pasada, reduciendo el coste de atención frente a un transformer denso equivalente.
- Asistente de razonamiento en estación de trabajo: con la cuantización Q8_0 (31,45 GiB) en una máquina de 36-40 GB de RAM y 12 o más núcleos, se puede usar para tareas de análisis, resolución de problemas paso a paso y generación de explicaciones técnicas.
- Despliegue en portátil de 24 GB: las variantes IQ4_XS o IQ4_NL (17,09 y 17,10 GiB) caben en portátiles con 24-32 GB de RAM, lo que permite un asistente de código y redacción offline sin GPU dedicada.
- Generación de contenido multilingüe para marketing: redacción de copys, correos y publicaciones adaptadas culturalmente a cada uno de los mercados lingüísticos soportados, con control total sobre los datos al ejecutarse en local.
- Investigación sobre modelos híbridos MoE-Mamba: el pack de 19 cuantizaciones facilita experimentos de evaluación comparativa del impacto de la cuantización en un modelo Nemotron-H, desde Q8_0 hasta Q2_K, sin necesidad de infraestructura de datacenter.
- Entornos con restricciones de presupuesto extremas: las variantes TQ1_0 y TQ2_0 (16,82 y 16,84 GiB) permiten ejecutar el modelo en máquinas de 8-16 GB de RAM, aceptando degradación de calidad, para prototipado o demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del pack GGUF remite explícitamente a la model card del modelo base para las evaluaciones índicas y de seguridad, y advierte de que esos números corresponden a los pesos originales en BF16 y no son automáticamente válidos para cada cuantización.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización (el modelo es MoE, por lo que puede ejecutarse en CPU con RAM del sistema; la VRAM necesaria si se descarga en GPU es aproximadamente igual al tamaño del archivo más overhead):
  - Q8_0: 31,45 GiB de archivo, 36-40 GB de RAM recomendados.
  - Q6_K: 31,38 GiB, 36-40 GB.
  - Q5_K_M: 24,40 GiB, 28-32 GB.
  - Q4_K_M (recomendada): 22,97 GiB, 26-30 GB.
  - IQ4_XS / IQ4_NL: 17,09 / 17,10 GiB, 20-24 GB.
  - Q3_K_S: 16,84 GiB, 20-24 GB.
  - TQ1_0 / TQ2_0 / Q2_K: 16,8 GiB, 8-16 GB (experimental, con degradación).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, una RTX 4090 (24 GB) puede alojar las cuantizaciones IQ4_XS, IQ4_NL, Q3_K_S y Q4_K_S; una A100 40 GB o H100 80 GB alojan Q8_0 y Q6_K con margen para contexto. No se confirma compatibilidad específica con GPU en la model card.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones de 4 bits o inferiores; en RTX 3090 (24 GB) de forma equivalente; en GPUs de 16 GB solo mediante offload parcial a RAM.
- Opciones de despliegue: llama.cpp (librería declarada), LM Studio, Ollama vía GGUF, y cualquier frontend compatible con llama.cpp. No se mencionan vLLM ni TGI para este pack.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3 B activos, se espera un throughput por token notablemente superior al de un denso de 31 B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas publicadas en la información proporcionada. A continuación se compara únicamente en parámetros, contexto y licencia con alternativas de la misma categoría (MoE de ~30 B totales), indicando "no disponible" donde no hay datos verificables.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evon v3.3 30B-A3B (este) | 31,75 B / ~3 B | no disponible (tag long-context) | NVIDIA Nemotron Open Model License con modificaciones Apache 2.0 | GGUF en HF; base BF16 en gnani/gnani-evon-v3.3-30B-A3B |
| Alternativas MoE ~30 B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables de rendimiento; por tanto, la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; se recomienda consultar la model card del modelo base para las notas de seguridad.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan tasas de alucinación medidas.
- Las cuantizaciones agresivas (TQ1_0, TQ2_0, Q2_K) degradan la calidad de las respuestas de forma significativa, según advierte el propio autor del pack; no deben usarse en producción sin evaluación previa.
- Los benchmarks del modelo base en BF16 no son automáticamente válidos para las versiones cuantizadas; hay que revalidar en la cuantización elegida.
- Limitaciones de idioma: aunque se declaran once idiomas, no se especifica el nivel de competencia por idioma ni si el castellano está soportado (no aparece en la lista de `language`).
- Restricciones de licencia: la NVIDIA Nemotron Open Model License con modificaciones Apache 2.0 puede imponer condiciones adicionales al uso comercial; es necesario revisar el archivo LICENSE-NVIDIA del repositorio antes de desplegar en producción.
- Contexto: no se publica la longitud máxima de contexto, lo que impide dimensionar correctamente la memoria para casos de uso con documentos largos.
- El repositorio tiene 416,6 GB de tamaño total por acumulación de 19 cuantizaciones; conviene descargar solo el archivo necesario.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en pipelines que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shreenidhics13/gnani-evon-v3.3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/gnani/gnani-evon-v3.3-30B-A3B
- Licencia: https://huggingface.co/shreenidhics13/gnani-evon-v3.3-30B-A3B-GGUF/blob/main/LICENSE-NVIDIA
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gnani.ai: https://gnani.ai
