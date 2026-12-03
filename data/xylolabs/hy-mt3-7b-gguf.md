# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la distribucion en formato GGUF del modelo de traduccion automatica Hy-MT3-7B, desarrollado originalmente por Tencent y cuantizado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo resuelve el problema de la traduccion neuronal multilingue de alta cobertura: cubre mas de 90 idiomas, incluidos pares poco representados como khmer, birmano, tibetano, cebuano o yiddish, con una licencia permisiva Apache 2.0 que facilita su integracion en productos comerciales.

El modelo base cuenta con 7.504.568.320 parametros (aproximadamente 7.500 millones), lo que lo situa en la categoria de modelos de 7B optimizados para una tarea especifica. Esta cuantizacion ofrece ocho niveles de compresion, desde Q8_0 (7,98 GB) hasta Q2_K (3,01 GB), con un fichero de matriz de importancia (imatrix) publicado para mejorar la calidad de los niveles bajos. El repositorio ocupa 39,5 GB en total y acumula 3.802 descargas.

Su relevancia actual radica en que permite ejecutar un motor de traduccion multilingue de calidad cercana a BF16 en hardware de consumo, con perdidas de calidad medibles y documentadas por nivel de cuantizacion (divergencia KL y chrF++). Es una alternativa practica a las APIs de traduccion propietarias para despliegues locales, con privacidad de datos y sin coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.504.568.320 (7,5B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | mas de 90: zh, en, es, de, fr, it, pt, ru, ja, ko, ar, hi, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Se trata de un modelo de traduccion con pipeline `translation`, derivado de `tencent/Hy-MT3-7B`, con 7.504.568.320 parametros segun los pesos en safetensors del modelo original. No consta que sea un modelo de mezcla de expertos (MoE), dado que no se indican parametros activos distintos del total. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: Xylolabs publica una matriz de importancia (`Hy-MT3-7B.imatrix`, 10,07 MB) utilizada para generar los niveles cuantizados, y ofrece metricas de divergencia KL frente a BF16 en tres conjuntos (WikiText-2, chat y texto reservado) ademas de chrF++ sobre 200 segmentos de WMT24++ por direccion. El token EOS es el 127960 (end-of-turn) y se requiere llama.cpp en el commit `5a09582` o posterior, con soporte de plantilla Jinja (`--jinja`).

## Capacidades

- Traduccion automatica multilingue en mas de 90 idiomas, incluidos pares de bajos recursos (khmer, birmano, tibetano, cebuano, yiddish, gaélico escoces, etc.).
- Traduccion bidireccional: cualquier idioma de la lista hacia cualquier otro, sin restriccion aparente de direccion.
- Generacion de texto conversacional (tag `conversational`), con soporte de plantilla de chat mediante `--jinja`.
- Ejecucion local en CPU, GPU CUDA y Apple Metal a traves de llama.cpp.
- Inferencia determinista con `--temp 0`, adecuada para traduccion reproducible.
- No consta soporte especifico de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica en produccion: el modelo puede traducir articulos, manuales y referencias de API entre decenas de idiomas manteniendo terminologia consistente, con inferencia local que evita enviar contenido propietario a APIs externas.
- Localizacion de interfaces de usuario: integrado en pipelines de CI/CD, permite generar cadenas traducidas para aplicaciones con soporte de mas de 90 idiomas, usando Q4_K_M (4,62 GB) para despliegues en servidores sin GPU dedicada.
- Atencion al cliente multilingue: con contexto de 8.192 tokens en el ejemplo de uso, puede traducir conversaciones multi-turno completas preservando el hilo y el tono, desplegado en llama-server con `-ngl 99` en GPU.
- Traduccion de contenido editorial y periodistico: el nivel Q8_0 (7,98 GB) mantiene una divergencia KL de 0,003794 frente a BF16 en WikiText-2, adecuado para textos donde la fidelidad estilistica es critica.
- Procesamiento de idiomas de bajos recursos: cobertura de lenguas como cebuano, waray, tibetano o yiddish que rara vez aparecen en modelos comerciales, util para ONG, administraciones y proyectos de preservacion linguistica.
- Subtitulado y transcripcion traducida: combinado con un modelo de reconocimiento de voz, puede traducir transcripciones en tiempo casi real usando Q4_K_S (4,40 GB) en una GPU de consumo.
- Despliegue en dispositivos con recursos limitados: la variante Q2_K (3,01 GB) permite ejecutar traduccion en equipos con poca VRAM o incluso solo CPU, a costa de una divergencia KL notablemente mayor (0,550986 en WikiText-2).

## Benchmarks y rendimiento

Metricas de calidad de la cuantizacion publicadas por Xylolabs: divergencia KL frente a BF16 en WikiText-2, chat y texto reservado (40/20/20 fragmentos de 512 tokens), y chrF++ sobre 200 segmentos de WMT24++ por direccion.

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | chrF++ |
|---|---:|---:|---:|---:|---:|
| BF16 | 15,02 GB | - | - | - | 43,75 |
| tencent Q8_0 | 8,73 GB | 0,004953 | 0,001915 | 0,005163 | 43,71 |
| Q8_0 | 7,98 GB | 0,003794 | 0,002337 | 0,006260 | 43,69 |
| Q6_K | 6,16 GB | 0,009628 | 0,002960 | 0,018109 | 43,74 |
| Q5_K_M | 5,37 GB | 0,028032 | 0,006003 | 0,033385 | 43,79 |
| tencent Q4_K_M | 5,15 GB | 0,042655 | 0,018618 | 0,060555 | 43,72 |
| Q4_K_M | 4,62 GB | 0,066134 | 0,024163 | 0,087120 | 43,83 |
| Q4_K_S | 4,40 GB | 0,074920 | 0,028172 | 0,087944 | 43,77 |
| IQ4_XS | 4,17 GB | 0,079126 | 0,029411 | 0,116065 | 43,73 |
| tencent IQ2 | 3,87 GB | 0,373698 | 0,144970 | 0,456232 | 43,38 |
| Q3_K_M | 3,79 GB | 0,184679 | 0,076294 | 0,234513 | 43,81 |
| Q2_K | 3,01 GB | 0,550986 | 0,212235 | 0,564730 | 43,42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU en WMT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,01 GB (Q2_K) y 7,98 GB (Q8_0) solo para los pesos; anadir margen para el contexto KV (depende de la longitud de contexto configurada).
- GPU recomendadas: A100 o H100 para maxima concurrencia y contexto largo; RTX 4090 o RTX 3090 para Q8_0 y Q6_K con contexto amplio; RTX 4060 Ti de 16 GB o RTX 4070 para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, desde tarjetas de 8 GB (Q4_K_M, Q4_K_S, IQ4_XS) hasta 6 GB (Q3_K_M) y 4 GB (Q2_K). La variante Q8_0 requiere al menos 8-10 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`) en CUDA, Metal o CPU; compatible con endpoints segun los tags del repositorio (`endpoints_compatible`). No se documenta soporte especifico de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de `-ngl 99` descarga todas las capas en GPU, maximizando el rendimiento en CUDA y Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-GGUF (este) | 7,5B | no disponible | GGUF | Apache 2.0 | Mas de 90 idiomas, cuantizaciones con imatrix y metricas KL publicadas |
| tencent/Hy-MT3-7B | 7,5B | no disponible | safetensors | Apache 2.0 | Modelo base en BF16 (15,02 GB); requiere mayor VRAM |
| Alternativas de traduccion de 7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- La calidad se degrada de forma medible en cuantizaciones bajas: Q2_K presenta una divergencia KL de 0,550986 en WikiText-2 frente a 0,003794 de Q8_0; para produccion se recomienda Q5_K_M o superior.
- No se documentan sesgos conocidos, pero al ser un modelo multilingue entrenado con datos web es probable que herede sesgos culturales y de genero; no hay evaluacion publicada en la informacion disponible.
- Riesgo de alucinacion en traduccion: no se han publicado evaluaciones de fidelidad semantica mas alla de chrF++ y KL; conviene validar en dominios especializados (legal, medico, tecnico).
- La longitud de contexto no esta especificada; el ejemplo de uso emplea 8.192 tokens, pero no se confirma el maximo soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los ficheros `LICENSE.txt` y `NOTICE` del repositorio.
- Requiere llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior y el flag `--jinja` para la plantilla de chat; versiones anteriores pueden producir resultados incorrectos.
- No consta soporte de tool calling, agentes, vision ni audio; su uso esta orientado a traduccion y generacion de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de chrF++: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/resolve/main/accuracy-chrf-dark.png
