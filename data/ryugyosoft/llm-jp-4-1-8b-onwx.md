# ryugyosoft/llm-jp-4.1-8b-onwx

## Resumen

llm-jp-4.1-8b-onwx es una conversión del modelo llm-jp-4.1-8b-thinking, desarrollado por el Centro de Investigación y Desarrollo de Modelos de Lenguaje a Gran Escala del Instituto Nacional de Informática de Japón (NII, llm-jp), empaquetado por ryugyosoft para su ejecución íntegra en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. El modelo original es un transformer de tipo Llama con 8.000 millones de parámetros, 32 capas, 32 cabezas de consulta y 8 de clave/valor con anchura de cabeza 128, especializado en japonés e inglés y entrenado con un modo de razonamiento explícito que separa el canal de análisis del canal de respuesta final.

La relevancia de esta ficha no está en el modelo base, sino en el artefacto de despliegue: los pesos se han cuantizado a int4 con escalas y mínimos cada 128 elementos, se han rotado con matrices de Hadamard y signos aleatorios antes de la cuantización, y se han calibrado con GPTQ, de modo que toda la inferencia (multiplicaciones matriciales, atención y cabeza LM) ocurre en los 32 motores de IA de la NPU. El repositorio incluye además programas NPU precompilados y un modelo borrador EAGLE-3 para decodificación especulativa, lo que evita compilaciones en el equipo del usuario.

El resultado es un modelo de 8B con contexto máximo de 65.536 tokens que ocupa unos 6,2 GB de descarga y 4,8 GB de memoria en ejecución, con velocidades de 12 tok/s en generación y 15-27 tok/s con decodificación especulativa en un Ryzen AI Max+ 395. Es una opción interesante para desarrolladores que quieran ejecutar un LLM japonés de calidad en portátiles Copilot+ sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 32 capas, 32 cabezas de consulta, 8 cabezas KV, anchura de cabeza 128 |
| Parametros totales | 8.000 millones (aproximado, modelo base 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (límite del modelo base) |
| Tipos de cuantizacion | int4 con escalas y mínimos bf16 cada 128 elementos; GPTQ; rotación Hadamard + signos aleatorios; caché KV en int8 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Blobs propietarios `.wgt` (int4 empaquetado para NPU), `embed.bf16`, `xdna.json`, `engine.json`, `tokenizer.json`; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base llm-jp-4.1-8b-thinking es un transformer denso de tipo Llama con 32 capas y atención multi-cabeza con 32 cabezas de consulta y 8 de clave/valor. Está entrenado con un modo de razonamiento que produce un canal de análisis (analysis) seguido de un canal de respuesta final (final), gestionados de forma separada por la aplicación onwx. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se ha incluido en esta ficha.

La innovación técnica de esta conversión es el pipeline de cuantización para NPU: antes de cuantizar, las matrices lineales se rotan con una matriz de Hadamard y signos aleatorios (W·D·H/32), lo que dispersa los valores atípicos y reduce el error tanto en los pesos int4 como en las activaciones int8 del procesamiento de prompt. Sobre esa base se aplica GPTQ, que redistribuye el error de redondeo hacia columnas posteriores, bajando la divergencia KL respecto a la distribución bf16 original de 0,26 (redondeo simple) a 0,012. La caché de atención se rota por cabeza con Hadamard y se almacena en int8, con un impacto en la distribución de salida de KL 0,0003. El procesamiento de prompt agrupa bloques de 1.024 o 2.048 tokens y usa aritmética de bloque de coma flotante (bfp16) en las unidades matriciales, expandiendo los pesos int4 en la propia NPU justo antes de cada capa.

## Capacidades

- Generación de texto conversacional en japonés e inglés con modo de razonamiento explícito (canales analysis y final).
- Razonamiento multi-paso y resolución de problemas matemáticos con cadena de pensamiento.
- Generación de código, con velocidades de decodificación especulativa especialmente altas en este dominio (hasta 23,4 tok/s en Ryzen AI Max+ 395).
- Resumen de documentos largos gracias a la ventana de 65.536 tokens.
- Decodificación especulativa EAGLE-3 integrada, activada por defecto, que acelera la generación entre un 20 % y un 120 % según el tipo de tarea.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8100/v1`, lo que permite integrarlo con clientes y SDKs existentes.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistencia conversacional en japonés en portátiles Copilot+: el modelo se ejecuta íntegramente en la NPU XDNA2, liberando la GPU y la CPU para otras tareas, con un consumo energético bajo y sin depender de la nube. Adecuado para aplicaciones de productividad que requieran privacidad de datos.
- Generación de código en entornos de desarrollo locales: con 23,4 tok/s en tareas de código gracias a EAGLE-3, es viable como autocompletado o asistente de programación integrado en el IDE mediante la API compatible con OpenAI.
- Resumen de documentación técnica extensa: la ventana de 65.536 tokens permite procesar informes, manuales o artículos largos en una sola pasada; el coste de memoria para 64k tokens es de unos 9 GB adicionales.
- Razonamiento matemático y resolución de problemas paso a paso: el modo thinking separa el análisis de la respuesta final, lo que facilita la auditoría del razonamiento en aplicaciones educativas o de verificación.
- Procesamiento por lotes de texto japonés en estaciones de trabajo con Ryzen AI 300 o Ryzen AI Max: la carga de prompt de 4.000 tokens en unos 13 segundos permite procesar lotes moderados sin GPU dedicada.
- Desarrollo y pruebas de aplicaciones LLM sin infraestructura cloud: al exponer una API compatible con OpenAI, se puede usar como backend de pruebas para aplicaciones que luego se desplegarán con otros modelos, manteniendo el mismo contrato de interfaz.
- Traducción y adaptación de contenidos entre japonés e inglés: el modelo está entrenado específicamente en ambos idiomas y mantiene calidad en las dos direcciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son medidas de velocidad de inferencia en hardware concreto:

| Metrica | Ryzen AI Max+ 395 (Windows) |
|---|---|
| Carga de prompt, 1.000 tokens | ~6,3 s |
| Carga de prompt, 4.000 tokens | ~13 s |
| Generación sin EAGLE-3 | ~12 tok/s |
| Generación con EAGLE-3 (texto japonés) | 19,1 tok/s |
| Generación con EAGLE-3 (texto inglés) | 19,7 tok/s |
| Generación con EAGLE-3 (código) | 23,4 tok/s |
| Generación con EAGLE-3 (cálculo razonado) | 27,0 tok/s |
| Generación con EAGLE-3 (resumen de 2.600 tokens) | 14,5 tok/s |
| Generación con muestreo (temp. 0,7, top_p 0,95) | 16-22 tok/s |
| Memoria en ejecución | ~4,8 GB + ~65 MB por cada 1k tokens de contexto |
| Descarga | 6,2 GB |

Las medidas corresponden a onwx 0.4.0 con el modo de energía de la NPU en performance; en modo estándar el rendimiento cae aproximadamente un 20 %.

## Requisitos de hardware

- NPU XDNA2 obligatoria: AMD Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) o Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395).
- Sistema operativo: Windows 11 con driver NPU de AMD versión 32.0.203 o superior; Ubuntu es experimental y requiere el driver amdxdna y XRT.
- Memoria RAM: 16 GB mínimo; en la práctica, unos 4,8 GB para el modelo más el contexto (unos 9 GB adicionales para 64k tokens) y unos 0,4 GB extra si se activa EAGLE-3.
- No requiere GPU dedicada: toda la inferencia ocurre en la NPU, con el modelo borrador EAGLE-3 ejecutándose en CPU con AVX-512 VNNI.
- Despliegue: exclusivamente mediante la aplicación onwx (versión 0.2.2 o superior; EAGLE-3 requiere 1.9.0 o superior). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato propietario para NPU.
- Latencia y throughput: los indicados en la tabla de benchmarks; el rendimiento depende del modo de energía de la NPU y de si las funciones de IA de Copilot+ están ocupando la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|
| llm-jp-4.1-8b-onwx | 8B | 65.536 | Apache-2.0 | NPU XDNA2 (Ryzen AI) | Blobs NPU propietarios |
| llm-jp-4.1-8b-thinking | 8B | 65.536 | Apache-2.0 | GPU/CPU convencional | Safetensors (presumiblemente) |
| llm-jp-4.1-8b-thinking-eagle3 | Borrador EAGLE-3 | no disponible | Apache-2.0 | CPU (auxiliar) | no disponible |

La comparación con alternativas de otros fabricantes (Qwen, Llama, Gemma) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato de pesos y el backend de ejecución: esta versión solo funciona en NPU AMD XDNA2, mientras que el modelo original puede ejecutarse en GPU o CPU con los runners habituales.

## Limitaciones y advertencias

- Dependencia total de hardware AMD Ryzen AI con NPU XDNA2: no funciona en GPU NVIDIA, AMD Radeon, Apple Silicon ni CPU convencional.
- Los pesos están en un formato propietario (`.wgt`) y no son convertibles a safetensors ni GGUF con las herramientas estándar; el modelo no se puede usar fuera de onwx.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- No se han publicado evaluaciones de calidad (benchmarks académicos) para esta conversión; solo hay medidas de velocidad. El impacto de la cuantización int4 en la calidad está documentado como KL 0,012 frente a bf16, pero no se traduce en métricas de tarea.
- Riesgo de alucinación inherente a los modelos de 8B, agravado por la cuantización agresiva a int4.
- El modo de razonamiento produce cadenas de análisis que consumen tokens y aumentan la latencia; en aplicaciones sensibles al tiempo puede ser necesario truncar o desactivar el canal de análisis.
- En Ubuntu el soporte es experimental y requiere drivers y XRT adicionales; no se garantiza estabilidad.
- El rendimiento cae aproximadamente un 20 % en el modo de energía estándar de la NPU, y puede degradarse si las funciones de IA de Copilot+ están activas.
- Uso comercial permitido por la licencia Apache-2.0, pero conviene verificar las condiciones del modelo base llm-jp-4.1-8b-thinking y del borrador EAGLE-3, ambos también Apache-2.0 según la model card.
- La decodificación especulativa EAGLE-3 consume núcleos de CPU y su eficacia disminuye en tareas de baja predictibilidad, como el resumen de documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-onwx
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Modelo borrador EAGLE-3: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
