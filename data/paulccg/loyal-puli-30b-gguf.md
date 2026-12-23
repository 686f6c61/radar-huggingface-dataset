# paulccg/Loyal-Puli-30B-GGUF

## Resumen

Loyal-Puli-30B-GGUF es una conversión independiente a formato GGUF del modelo Loyal-Puli-30B, desarrollado por Loyal (loyal.ai) y basado a su vez en Muse Glimmer 1.5 30B de Meta. La conversión la firma el usuario paulccg bajo el proyecto "Which GGUF?" y está pensada para ejecutar el modelo en CPU con llama.cpp sin modificaciones del binario.

El modelo original emplea pesos ternarios empaquetados (cinco valores ternarios por byte en buena parte de la red) y transformaciones de entrada aprendidas, lo que impide su carga directa en kernels estándar de llama.cpp. Esta conversión deshace esas transformaciones, redondea a BF16 las filas restauradas y las recuantiza en Q4_K_M mixto: de los 731 tensores, 156 usan Q4_K, 262 usan Q8_0 y 313 quedan en F32.

El resultado es un archivo único de 19,25 GB (19.246.215.936 bytes) con 27.854.794.240 parámetros totales y 52 capas de texto. Es relevante porque permite ejecutar un modelo de casi 28.000 millones de parámetros en máquinas de 24 GiB de RAM sin GPU, aunque con el coste de una latencia muy alta en CPU y una licencia restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (modelo de texto; el modelo base emplea pesos ternarios empaquetados) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens probados; planes de memoria publicados de 2K a 128K |
| Tipos de cuantizacion | Q4_K_M mixto (156 tensores Q4_K, 262 Q8_0, 313 F32) |
| Idiomas soportados | no disponible |
| Licencia | no-anthropic-license-v1.0 (pesos base de Muse Glimmer 1.5 30B bajo Apache 2.0) |
| Formato de pesos | GGUF (archivo único de 19.246.215.936 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de texto de 52 capas derivado de Muse Glimmer 1.5 30B de Meta. La característica técnica más distintiva es el almacenamiento ternario: cinco pesos ternarios se empaquetan en un solo byte en gran parte de la red, junto con transformaciones de entrada aprendidas por proyección. Esa representación no es compatible con los kernels convencionales de llama.cpp, por lo que la conversión revierte las transformaciones, redondea las filas reconstruidas a BF16 y recuantiza.

Los errores de reconstrucción medidos por el autor de la conversión, en error cuadrático medio relativo frente a los valores BF16 reconstruidos, son del 7,20 % para Q4_K y del 0,55 % para Q8_0. El autor advierte explícitamente de que estos porcentajes describen pesos, no exactitud de respuestas. Una implementación separada verificó la reconstrucción de filas y los bloques GGML almacenados en 18 matrices, además de la coincidencia del tokenizador en seis ejemplos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo base soporta un modo de razonamiento configurable mediante etiquetas think y un parámetro `reasoning_strength` en la plantilla de chat (en las pruebas se usó el valor `low`).

## Capacidades

- Generación de texto conversacional de un solo turno mediante la plantilla de chat embebida en el GGUF.
- Modo de razonamiento configurable con etiquetas think y control de intensidad (`reasoning_strength`).
- Aritmética elemental: en las pruebas del autor, una suma simple devolvió la respuesta esperada con razonamiento bajo.
- Respuestas cortas controladas: con el asistente forzado a modo respuesta, ocho prompts produjeron respuestas visibles y alcanzaron el token de fin en 16 tokens o menos.
- Solo texto: el autor indica explícitamente que el modelo no procesa imágenes ni audio.
- Soporte de tool calling y function calling: no disponible (no probado por el autor).
- Soporte de agentes y razonamiento multi-paso: no disponible (no probado por el autor).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en CPU sin GPU: el archivo está diseñado para llama.cpp con `-ngl 0` y cuatro hilos; con 18,16 GiB de memoria de proceso en pico y contexto de 2K, encaja en estaciones de trabajo de 24 GiB de RAM. Es adecuado cuando no hay acelerador disponible y la latencia no es crítica.
- Procesamiento por lotes de tareas cortas: respuestas de menos de 16 tokens con modo respuesta forzado permiten clasificación, extracción de campos o respuestas de una línea en pipelines offline donde el coste por petición importa más que el tiempo de respuesta.
- Entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en local con llama.cpp y `--offline`, el modelo no requiere salida a red, lo que encaja en despliegues con datos que no pueden salir de la máquina.
- Evaluación y auditoría de modelos ternarios: la conversión incluye informes de tensores, hashes y errores de reconstrucción, útil para investigar el impacto de deshacer el empaquetado ternario antes de decidir un despliegue.
- Prototipado de asistentes conversacionales de un solo turno: la plantilla de chat embebida y el control de `reasoning_strength` permiten ajustar el equilibrio entre longitud de razonamiento y coste computacional en pruebas de concepto.
- Integración en herramientas de línea de comandos: el binario `llama-cli` con el archivo GGUF permite añadir generación de texto a scripts de shell sin servidor ni API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son mediciones del autor de la conversión:

| Metrica | Valor |
|---|---|
| Memoria de proceso en pico (llama.cpp, 8 prompts cortos, contexto 2K, CPU) | 18,16 GiB |
| Memoria en pico con layout AVX2 mapeado en memoria | 7,73 GiB |
| Memoria en pico con checkpoint original de Loyal | 7,90 GiB |
| Tiempo de una suma simple en llama-cli (incluido arranque, CPU de prueba) | ~100 segundos |
| Aciertos en 8 prompts (modo respuesta, 16 tokens máx.) | 8 con respuesta visible; 7 objetivos acertados en las tres variantes; fallo en copiar código |
| Error cuadrático medio relativo de pesos Q4_K | 7,20 % |
| Error cuadrático medio relativo de pesos Q8_0 | 0,55 % |

El propio autor advierte de que ocho prompts no permiten establecer calidad general ni equivalencia entre formatos, y que no se probó inferencia en GPU, conversaciones largas ni uso de herramientas.

## Requisitos de hardware

- VRAM: no aplica en el escenario probado; la inferencia se validó en CPU con `-ngl 0`. No hay mediciones de VRAM para descarga en GPU.
- RAM: 18,16 GiB de proceso en pico con llama.cpp y contexto de 2K; el autor recomienda una máquina de 24 GiB como punto de partida, dejando margen para el sistema operativo y el runtime.
- Alternativas para 16 GiB de RAM: layout AVX2 mapeado en memoria de 8,51 GB (7,73 GiB en pico) o el checkpoint original de Loyal de 7,00 GB con el runner de CPU (7,90 GiB en pico), ambos en Linux con AVX2 y FMA.
- GPU recomendadas: no disponible (no se probó inferencia en GPU).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp b13638 (probado en Linux x86-64 con cuatro hilos de CPU); el formato GGUF es compatible con el ecosistema llama.cpp, pero no se documentan pruebas con Ollama, vLLM ni TGI.
- Latencia y throughput: aproximadamente 100 segundos para una suma simple en llama-cli incluyendo arranque, en la CPU de prueba del autor; no se publican tokens por segundo.
- Disco: al menos 20 GiB libres recomendados para la descarga y verificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Loyal-Puli-30B-GGUF (esta ficha) | 27.854.794.240 | 2K probado; planes hasta 128K | GGUF Q4_K_M mixto, 19,25 GB | no-anthropic-license-v1.0 | Conversión independiente para llama.cpp en CPU |
| Loyal-Puli-30B (original) | no disponible en la información | no disponible | checkpoint de 7,00 GB | no-anthropic-license-v1.0 sobre base Apache 2.0 | Pesos ternarios empaquetados; requiere runner propio; 7,90 GiB en pico |
| Loyal-Puli-30B-AVX2 | no disponible en la información | no disponible | layout mapeado en memoria de 8,51 GB | no-anthropic-license-v1.0 | Misma conversión optimizada para AVX2; 7,73 GiB en pico |
| Muse Glimmer 1.5 30B (Meta) | no disponible en la información | no disponible | no disponible | Apache 2.0 | Modelo base subyacente |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La recuantización altera el comportamiento: el autor indica explícitamente que deshacer las transformaciones de entrada y recuantizar "puede cambiar el comportamiento del modelo". El error relativo de pesos en Q4_K es del 7,20 %.
- La evaluación es muy limitada: ocho prompts cortos en CPU, sin pruebas de GPU, conversaciones largas ni uso de herramientas. No hay evidencia de calidad general.
- En las pruebas, las tres variantes fallaron la petición de copiar un fragmento de código.
- Solo texto: no hay capacidades de visión ni audio.
- Idiomas soportados no documentados; no hay garantía de rendimiento fuera del idioma de entrenamiento.
- Licencia restrictiva: los pesos derivados usan No Anthropic License v1.0, con restricciones de integración con productos de Anthropic y de uso en nombre de Anthropic; las secciones 10 y 11 exigen atribución incluso en uso privado. La política de uso indica que el modelo está destinado a adultos.
- Obligación de atribución: debe conservarse el aviso, las licencias y la línea de crédito a Loyal Puli 30B by Loyal (https://loyal.ai) en cada ejecución; no implica respaldo de Loyal ni de Meta.
- Latencia muy alta en CPU: aproximadamente 100 segundos para una suma simple, inviable para interacción en tiempo real sin aceleración.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Layout AVX2: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2
- Licencia: https://huggingface.co/paulccg/Loyal-Puli-30B-GGUF/blob/main/LICENSE-NAL.txt
- Calculadora de memoria y comandos: https://paul-cch.github.io/which-gguf/loyal-puli-30b/
- Código de conversión: https://github.com/paul-cch/which-gguf/tree/main/tools/puli
- Runner de CPU: https://github.com/paul-cch/which-gguf/tree/main/puli-cpu
- Protocolo de pruebas: https://github.com/paul-cch/which-gguf/blob/main/tools/puli/probes.md
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Sitio de Loyal: https://loyal.ai
