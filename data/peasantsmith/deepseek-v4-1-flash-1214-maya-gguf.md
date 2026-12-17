# peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Maya-GGUF es un conjunto de cuantizaciones GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicadas por el usuario peasantsmith para el proyecto Project Maya. El modelo base es un mixture-of-experts (MoE) de DeepSeek con 748.494.643.824 parametros totales en pesos completos, orientado a generacion de texto conversacional.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de casi 750.000 millones de parametros en equipos de consumo o estaciones de trabajo con 128 GB de memoria, mediante cuantizaciones agresivas (IQ1_S e IQ2_XXS) con tecnicas de imatrix. El autor reporta que la variante Maya-XS conserva el 96,4% del rendimiento del modelo en precision completa y Maya-S el 98,5%, medido sobre 4.655 preguntas de cinco benchmarks.

El paquete incluye ademas un drafter DSpark, una torre de vision y un fichero de direccion de rechazo (refusal direction) opcional. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S (Maya-XS), IQ2_XXS (Maya-S), IQ3_XXS (Maya-M, proximamente) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multiparte, con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de DeepSeek con 748.494.643.824 parametros totales. La model card de la cuantizacion no detalla el numero de expertos activos por token, la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion con imatrix, que preserva todos los expertos del MoE en lugar de podar. El paquete separa los pesos del modelo (que deben residir en memoria, sumando VRAM y RAM) de las tablas n-gram (Engram), de 161,3 GB, que Project Maya lee desde SSD unas pocas filas por token. Ademas incluye un drafter DSpark para decodificacion especulativa y una torre de vision, ambos de 5,3 GB y compartidos entre variantes. El fichero de refusal direction permite ablacionar la direccion de rechazo en inferencia.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y matematicas: el modelo base obtiene 96,7 en GSM8K en precision completa y 100,4% relativo con Maya-S.
- Generacion de codigo: 96,7 en HumanEval en precision completa y 100,2% relativo con Maya-S.
- Capacidad multimodal: el paquete incluye una torre de vision de 5,3 GB.
- Decodificacion especulativa mediante el drafter DSpark incluido.
- Modo de razonamiento con etiquetas think (desactivado en las mediciones de benchmarks).
- Servidor compatible con las APIs de OpenAI y Anthropic a traves de Project Maya.
- Ablacion opcional de la direccion de rechazo para reducir negativas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 748.000 millones de parametros en un PC de 128 GB: Maya-XS ocupa 116,8 GB en memoria, por lo que cabe entero en una estacion de trabajo con 128 GB de RAM/VRAM y mantiene el 96,4% del rendimiento en precision completa.
- Razonamiento matematico y resolucion de problemas: con GSM8K al 96,5 en Maya-XS y 97,1 en Maya-S (frente a 96,7 en precision completa), es adecuado para pipelines de verificacion matematica y generacion de soluciones paso a paso.
- Generacion y revision de codigo: HumanEval de 97,6 en Maya-XS y 97,0 en Maya-S, con servidor compatible con OpenAI y Anthropic, permite integrarlo en asistentes de programacion y revision de pull requests.
- Despliegue en servidor local con API compatible: Project Maya expone un servidor OpenAI- y Anthropic-compatible con pagina de chat, util para sustituir llamadas a APIs externas en entornos con requisitos de privacidad.
- Analisis de imagenes: la torre de vision incluida (5,3 GB) habilita tareas multimodales sobre documentos o capturas en el mismo despliegue.
- Evaluacion de cuantizaciones y reproducibilidad: los ficheros incluyen hashes sha256 y el autor publica KL divergence (0,112 en Maya-S, 0,200 en Maya-XS) sobre 50 textos de 2.048 tokens, lo que facilita auditorias de calidad de cuantizacion.
- Ajuste de comportamiento de rechazo: el fichero de refusal direction reduce las negativas del 98% al 1-2% en prompts de prueba, util en entornos de investigacion sobre alineacion y seguridad.

## Benchmarks y rendimiento

| Modelo | Memoria | MMLU | MMLU-Pro | ARC-Challenge | GSM8K | HumanEval | Media | Conservado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Precision completa (API DeepSeek) | — | 89,1 | 72,0 | 96,6 | 96,7 | 96,7 | 90,2 | 100% |
| Maya-S (IQ2_XXS) | 149,3 GB | 86,4 | 68,0 | 96,0 | 97,1 | 97,0 | 88,9 | 98,5% (97,8-99,3) |
| Maya-XS (IQ1_S) | 116,8 GB | 84,1 | 61,1 | 95,4 | 96,5 | 97,6 | 86,9 | 96,4% (95,5-97,2) |
| Maya-M (IQ3_XXS) | proximamente | — | — | — | — | — | — | — |

Medicion sobre 4.655 preguntas (MMLU 1.000, MMLU-Pro 1.000, ARC-Challenge 1.172, GSM8K 1.319, HumanEval 164), mismas preguntas, prompts y puntuacion para las tres variantes, con modo think desactivado y decodificacion greedy. La precision completa corresponde a la API de DeepSeek (media de tres ejecuciones); Maya-XS y Maya-S se ejecutaron en Project Maya.

Divergencia KL frente al original (menor es mejor), medida sobre 50 textos de 2.048 tokens no usados al crear los ficheros: Maya-S 0,112; Maya-XS 0,200; Maya-M proximamente.

## Requisitos de hardware

- Memoria en uso (VRAM + RAM): 116,8 GB para Maya-XS y 149,3 GB para Maya-S, mas 5,3 GB para el drafter DSpark y la torre de vision.
- Almacenamiento: 283,3 GB de descarga total para Maya-XS y 315,8 GB para Maya-S; las tablas n-gram (Engram) de 161,3 GB permanecen en SSD y se leen parcialmente por token.
- Cabe en un PC de 128 GB de memoria con Maya-XS; Maya-S requiere unos 160 GB de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de memoria, no cabe en GPUs de consumo (RTX 4090 de 24 GB) ni en una unica A100/H100 de 80 GB sin descarga a RAM.
- Opciones de despliegue: Project Maya (servidor compatible con OpenAI y Anthropic, con pagina de chat; scripts maya.sh en Linux y START-MAYA.bat en Windows). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparacion interna es entre las propias cuantizaciones y el modelo en precision completa (ver tabla de benchmarks).

## Limitaciones y advertencias

- La cuantizacion IQ1_S de Maya-XS degrada especialmente MMLU-Pro (61,1 frente a 72,0 en precision completa, 84,9% conservado), por lo que tareas de razonamiento complejo pueden sufrir mas que las de codigo o matematicas.
- Las cifras de Maya-S y Maya-XS por encima de la precision completa en GSM8K y HumanEval estan dentro del margen de medicion; el propio autor indica que deben leerse como empate, no como mejora.
- El modelo base y las cuantizaciones son de diciembre de 2026 segun los metadatos; la informacion sobre datos de entrenamiento, sesgos y alucinacion no esta disponible en la ficha.
- El uso de la refusal direction para reducir rechazos del 98% al 1-2% tiene implicaciones de seguridad: desactiva salvaguardas de comportamiento y debe evaluarse antes de produccion.
- La licencia MIT se declara en la cuantizacion; no se ha verificado la licencia del modelo base en la informacion proporcionada.
- La ejecucion depende de Project Maya y de leer las tablas n-gram desde SSD, lo que introduce dependencia de disco y puede afectar la latencia.
- Los idiomas soportados no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Project Maya (repositorio): https://github.com/mw00/project-maya
- Grafico de retencion por tamano: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF/resolve/main/images/ds1214-kept-vs-size.png
- Grafico de puntuacion por test: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF/resolve/main/images/ds1214-per-test.png
