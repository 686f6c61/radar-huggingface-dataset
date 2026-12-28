# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF es la version cuantizada en formato GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, preparada por Paris Michalas (NetProjects) para su uso con llama.cpp y aplicaciones construidas sobre esta libreria. Se trata de una coleccion de archivos GGUF que reproducen el modelo original de NVIDIA con distintas profundidades de cuantizacion, desde Q8_0 hasta LayerFit-Q2_0, permitiendo ejecutar un modelo de 30B parametros en equipos de consumo.

El modelo base es un mixto de expertos (MoE) de aproximadamente 31,6 mil millones de parametros, con unos 3 mil millones activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento. Su arquitectura combina capas Mamba-2 y capas de atencion en una estructura hibrida de 52 capas, con una longitud de contexto de hasta 1 millon de tokens.

La relevancia de esta ficha reside en que los archivos GGUF permiten desplegar dicho modelo en Macs y GPUs de consumo mediante llama.cpp, con un coste de memoria de aproximadamente 11 GB en su cuantizacion mas agresiva. El autor ha realizado un trabajo de calibracion con matriz de importancia (imatrix) y redondeo LayerFit para preservar la calidad del modelo original en cada nivel de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 52 capas (23 Mamba-2, 23 MoE, 6 de atencion); tipo nemotron_h_moe |
| Parametros totales | 31.577.940.288 (aprox. 31,6 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token |
| Longitud de contexto | Hasta 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, LayerFit-Q4_K_XL, LayerFit-IQ4_NL, LayerFit-Q2_0_L, LayerFit-Q2_0_M, LayerFit-Q2_0; Q4_K_M (archivo antiguo disponible) |
| Idiomas soportados | No disponibles (la model card menciona "several languages" en la calibracion) |
| Licencia | openmdw-1.1 (licencia "other") |
| Formato de pesos | GGUF |

Detalle de archivos disponibles y metricas de calidad respecto al modelo BF16 en llama.cpp:

| Archivo | Tamano | KL (respuestas propias) | KL (documentos) | Mismo token top (respuestas) | Mismo token top (documentos) | Matematicas (de 50) |
|---|---|---|---|---|---|---|
| Q8_0 | 33,6 GB | 0,0063 | 0,0132 | 97,9% | 95,2% | 48 |
| Q5_K_M | 26,0 GB | 0,0132 | 0,0312 | 96,9% | 92,5% | 49 |
| LayerFit-Q4_K_XL (recomendado) | 22,8 GB | 0,0140 | 0,0321 | 96,7% | 92,2% | 47 |
| LayerFit-IQ4_NL | 18,0 GB | 0,0250 | 0,0695 | 95,2% | 89,2% | 48 |
| LayerFit-Q2_0_L | 16,0 GB | 0,0380 | 0,1047 | 94,4% | 86,9% | 48 |
| LayerFit-Q2_0_M | 13,8 GB | 0,0611 | 0,1517 | 93,0% | 83,8% | 48 |
| LayerFit-Q2_0 | 9,7 GB | 0,1036 | 0,2394 | 90,7% | 80,3% | 43 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 52 capas compuesta por 23 capas Mamba-2 (modelos de espacio de estados), 23 capas de mezcla de expertos con 128 expertos y 6 activos por token, y 6 capas de atencion. Solo 6 de las 52 capas mantienen cache de atencion, lo que reduce drasticamente el coste de memoria en contextos largos: aproximadamente 0,4 GB para 64K tokens y 1,6 GB para 256K tokens. Esta combinacion de Mamba-2 y atencion es la que permite alcanzar un limite de contexto de 1 millon de tokens sin un crecimiento desproporcionado de la memoria.

En cuanto al entrenamiento del modelo base, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Los archivos GGUF se generaron a partir de los pesos en BF16 mediante una matriz de importancia (imatrix) calculada sobre las propias respuestas del modelo a prompts de programacion, agentes, depuracion y matematicas. El redondeo LayerFit incorpora ademas texto general, codigo y varios idiomas, incluyendo el conjunto de calibracion de oMLX (Apache-2.0). El diseno de tensores de Q4_K_XL sigue el layout UD-Q4_K_XL de Unsloth para Nemotron 3.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Razonamiento de multiples pasos, segun los tags "reasoning" y "agentic-coding".
- Programacion agentica y generacion de codigo.
- Uso de herramientas y function calling: la model card indica explicitamente "Tool calls work".
- Modo de razonamiento con etiquetas think: los tests de matematicas se realizaron con "thinking on".
- Manejo de contextos extensos: la arquitectura hibrida mantiene un coste de cache reducido, con solo 6 capas de atencion.
- Capacidad multilingue parcial, segun la mencion a "several languages" en la calibracion.
- No consta soporte de vision ni de audio.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse via llama.cpp en un Mac o una GPU de consumo (a partir de 12 GB con LayerFit-Q2_0) para tareas de generacion y depuracion de codigo con tool calling.
- Agentes autonomos de codigo: la combinacion de arquitectura MoE (3B activos por token), contexto de 1M tokens y soporte de tool calls permite pipelines multi-paso que leen, editan y ejecutan codigo sin reentrenamiento.
- Atencion al cliente automatizada: con 1M tokens de contexto y un coste de cache de solo 0,4 GB para 64K tokens, puede gestionar conversaciones multi-turno e historiales largos en hardware modesto.
- Procesamiento de documentacion tecnica: la arquitectura Mamba-2/atencion y el bajo coste de cache facilitan tareas de resumen, busqueda semantica y extraccion sobre documentos extensos en 48 GB o mas (archivo Q8_0).
- Analisis y resolucion de problemas matematicos: los archivos cuantizados mantienen entre 43 y 49 respuestas correctas de 50 en un test de GSM8K, lo que los hace utiles para tareas de razonamiento numerico con thinking activado.
- Investigacion en modelos hibridos Mamba/MoE: los distintos niveles de cuantizacion y sus metricas KL permiten estudiar la degradacion de calidad de este tipo de arquitectura en entornos de bajos recursos.
- Despliegue en entornos sin GPU: al ser archivos GGUF, pueden ejecutarse en CPU con llama.cpp, con omlx y con aplicaciones compatibles de macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base. El autor proporciona unicamente metricas de fidelidad de cuantizacion comparando cada archivo GGUF con el modelo BF16 en llama.cpp (KL y porcentaje de mismo token top), ademas de un test reducido de matematicas de 50 preguntas fijas de GSM8K con thinking activado, decodificacion greedy, hasta 4.000 tokens por respuesta, en llama.cpp b12974 entre el 26 y el 28 de diciembre de 2026.

| Metrica | Q8_0 | Q5_K_M | LayerFit-Q4_K_XL | LayerFit-Q2_0 |
|---|---|---|---|---|
| KL respuestas propias | 0,0063 | 0,0132 | 0,0140 | 0,1036 |
| KL documentos | 0,0132 | 0,0312 | 0,0321 | 0,2394 |
| Mismo token top, respuestas | 97,9% | 96,9% | 96,7% | 90,7% |
| Mismo token top, documentos | 95,2% | 92,5% | 92,2% | 80,3% |
| GSM8K (de 50) | 48 | 49 | 47 | 43 |

El autor advierte de que la muestra de 50 preguntas es pequena y que una diferencia de una o dos respuestas no es significativa.

## Requisitos de hardware

- VRAM estimada (incluyendo el archivo, contexto de 64K y aproximadamente 1 GB de espacio de trabajo, segun estimaciones del autor):
  - LayerFit-Q2_0: aproximadamente 11 GB (9,7 GB de archivo).
  - LayerFit-Q2_0_M: aproximadamente 15 GB (13,8 GB de archivo).
  - LayerFit-IQ4_NL: aproximadamente 19,5 GB (18,0 GB de archivo).
  - LayerFit-Q4_K_XL recomentado: aproximadamente 24 GB (22,8 GB de archivo).
  - Q8_0: aproximadamente 35 GB (33,6 GB de archivo).
  - Q5_K_M: 26,0 GB de archivo.
- GPU recomendadas segun la propia model card: tarjeta de 12 GB para Q2_0; 16 GB para Q2_0_M; 24 o 32 GB para LayerFit-Q4_K_XL; 48 GB o mas para Q8_0. No se mencionan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, desde tarjetas de 12 GB con LayerFit-Q2_0 y de 16 GB con LayerFit-Q2_0_M.
- Mac: 16 GB para Q2_0, 24 GB para Q2_0_M, 32 GB para IQ4_NL, 36 GB para Q4_K_XL y 48 GB o mas para Q8_0. El autor senala que macOS limita por defecto la memoria de GPU a una parte, por lo que el Mac necesita mas memoria que la cifra mostrada.
- Despliegue: llama.cpp (y aplicaciones basadas en el), omlx y cualquier runtime compatible con GGUF; telemetria endpoints_compatible y tag llama.cpp.
- Contexto largo: el coste adicional es bajo; aproximadamente 0,4 GB para 64K tokens y 1,6 GB para 256K. Si falta memoria, reducir `-c`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF (esta ficha) | 31,6B totales, ~3B activos | 1M | openmdw-1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,6B totales, ~3B activos | 1M | No disponible en la informacion proporcionada | Hugging Face (pesos BF16) |
| Nemotron 3 Nano (mencionado por el layout UD-Q4_K_XL de Unsloth) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion; la mayor perdida se observa en LayerFit-Q2_0 (KL de 0,1036 en respuestas propias y 80,3% de mismo token top en documentos). Para uso profesional se recomienda Q4_K_XL o superior.
- El test de matematicas se basa en 50 preguntas de GSM8K; el autor advierte de que las diferencias de una o dos respuestas no son significativas, por lo que no debe usarse como evaluacion completa.
- El modelo base fue creado por NVIDIA; estos archivos GGUF los prepara Paris Michalas (NetProjects), que no esta afiliado a NVIDIA.
- La licencia es openmdw-1.1 (categoria "other"), por lo que conviene revisar los terminos en el enlace oficial antes de un uso comercial.
- No hay informacion sobre sesgos del modelo, idiomas exactamente soportados ni riesgo de alucinacion mas alla de los datos de calibracion.
- Los tamanos de memoria son estimaciones del autor, no mediciones reales.
- Algunos archivos antiguos (como Q4_K_M) siguen disponibles pero el autor recomienda reemplazarlos por LayerFit-Q4_K_XL.
- El tamano total del repositorio (450,2 GB) incluye todas las cuantizaciones y ramas; la descarga de un archivo individual varia segun la eleccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- oMLX: https://github.com/jundot/omlx
- Rama de archivos antiguos: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/tree/older-files
- Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
- Peticion en el leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/discussions/5
- NetProjects: https://netprojects.com
