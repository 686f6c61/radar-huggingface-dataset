# Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen2.5-7B-Instruct-1M, calibradas con imatrix para su uso con llama.cpp. El modelo base es un transformer denso de 7.615.616.512 parametros desarrollado por Alibaba Qwen, afinado para instrucciones y con una ventana de contexto extendida a 1 millon de tokens en su variante 1M.

Este repositorio resuelve el problema de ejecutar un modelo de 7B con contexto muy largo en hardware de consumo: ofrece 18 niveles de cuantizacion desde IQ1_S (1,90 GB) hasta Q8_0 (8,10 GB), permitiendo elegir el compromiso entre memoria y fidelidad respecto al original en BF16. Es relevante porque el modelo base no se distribuye oficialmente en GGUF y porque las cuantizaciones emplean calibracion imatrix con metricas publicadas de divergencia KL y acuerdo top-1 frente al BF16 de referencia.

El repo acumula 22.400 descargas y 68,7 GB de tamano total, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado a GGUF |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.048.576 tokens en el modelo base (1M); 32K documentados en el repositorio a 8,1 GB |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible en los metadatos del repositorio GGUF (el modelo base Qwen2.5 soporta multiples idiomas, dato no confirmado en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de 7,6 B parametros de Alibaba Qwen, afinado para seguir instrucciones y ampliado en contexto hasta 1 millon de tokens mediante mecanismos de extension de contexto (RoPE escalado y atencion de ventana deslizante en parte de las capas, segun la documentacion publica del modelo base). El repositorio no documenta detalles adicionales de entrenamiento, composicion del dataset, numero de tokens ni procesos de RLHF/DPO den especificos.

El proceso de este repositorio consiste en cuantizacion post-entrenamiento de los pesos originales (commit `e28526f7`) a GGUF con calibracion imatrix, que ajusta los factores de cuantizacion por capa minimizando el error en las activaciones. El autor publica metricas de divergencia KL media y acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2 y texto de prosa retenido; por ejemplo, Q4_K_M (4,68 GB) obtiene 0,020642 de KL y 93,17 % de top-1 en WikiText-2, y Q8_0 (8,10 GB) alcanza 0,001121 y 98,21 %.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones multirrol.
- Razonamiento y resolucion de tareas en contexto muy largo (hasta 1M tokens en el modelo base).
- Herramientas de integracion con llama.cpp: CLI, servidor y librerias.
- Compatible con endpoints de tipo OpenAI mediante el servidor de llama.cpp.
- Soporte de plantillas de chat (`--jinja` / plantillas integradas de Qwen) para conversaciones multirrol.
- Quantizaciones de baja precision (IQ1/IQ2) permiten desplegar en entornos con menos de 3 GB de memoria.
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion proporcionada; el modelo base Qwen2.5-Instruct soporta function calling, pero el repositorio GGUF no lo detalla.

## Casos de uso

- Analisis de documentos o contratos de gran extension: el contexto de 1M tokens permite cargar libros completos o expedientes enteros sin fragmentar y consultar entre ellos, con cuantizaciones Q4/Q5 equilibrando memoria y precision.
- Resumenes de repositorios o codebases completos: procesar miles de lineas de codigo en una sola pasada aprovechando la ventana larga del modelo 1M.
- Despliegue local en un portatil con GPU de 12 GB o Apple Silicon: usar Q8_0 (8,1 GB) para mayor fidelidad o Q4_K_M (4,68 GB) para dejar margen a 32K de contexto, segun el repositorio.
- Servidor de chat privado en un servidor pequeno: montar `llama-server` con una cuantizacion Q4_K_M para ofrecer un asistente conversacional interno sin salida de datos a terceros.
- Evaluacion de fidelidad en pipelines de investigacion: disponer de 18 niveles de cuantizacion con metricas KL para medir la degradacion a distintas precisiones sin reentrenar.
- Prototipado de agentes conversacionales multirrol en local: utilizar la plantilla de chat de Qwen con llama.cpp como backend de bajo coste antes de migrar a un despliegue mayor.
- Inferencia en CPUs o dispositivos embebidos: cuantizaciones IQ1_S/IQ2 permiten ejecutar el modelo en menos de 3 GB de memoria, util para pruebas o entornos limitados.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base. Si publica metricas de calidad de cuantizacion frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,90 GB | 1,485093 | 48,67 % | 1,672595 | 44,55 % |
| IQ1_M | 2,04 GB | 0,913796 | 59,44 % | 1,034390 | 55,97 % |
| IQ2_M | 2,78 GB | 0,244898 | 78,22 % | 0,235439 | 77,95 % |
| Q2_K | 3,02 GB | 0,214133 | 78,13 % | 0,206146 | 79,47 % |
| IQ3_M | 3,57 GB | 0,082897 | 87,03 % | 0,070058 | 87,70 % |
| Q4_K_M | 4,68 GB | 0,020642 | 93,17 % | 0,017997 | 93,38 % |
| Q5_K_M | 5,44 GB | 0,007809 | 95,55 % | 0,007408 | 95,89 % |
| Q6_K | 6,25 GB | 0,003250 | 96,89 % | 0,003586 | 96,84 % |
| Q8_0 | 8,10 GB | 0,001121 | 98,21 % | 0,001272 | 98,04 % |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: desde 1,90 GB (IQ1_S) hasta 8,10 GB (Q8_0) solo para pesos; a mayor contexto, mayor consumo de cache KV.
- El repositorio indica que el modelo cabe en GPUs de 12 GB o mas y en Apple Silicon Macs hasta 32K de contexto usando Q8_0 (8,1 GB).
- GPUs consumer: cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; las cuantizaciones IQ4/Q5 encajan incluso en GPUs de 8 GB con contextos moderados.
- Hardware profesional: A100, H100 y similares pueden ejecutar Q8_0 con contextos largos ampliando la cache KV.
- Opciones de despliegue: llama.cpp (CLI con `llama-cli -hf Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF:Q4_K_M`), `llama-server` (compatible con API OpenAI), y otros runtimes GGUF como Ollama o similares no detallados en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: aunque el modelo base soporte 1M de contexto, el repositorio solo documenta 32K en 12 GB / Apple Silicon; ventanas mayores requieren hardware con mas memoria para la cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF | 7,6 B | hasta 1M en el base; 32K documentados a 8,1 GB | GGUF, 18 cuantizaciones | Apache 2.0 | Calibracion imatrix con metricas KL publicadas |
| Qwen/Qwen2.5-7B-Instruct-1M (original) | 7,6 B | 1M | BF16 / safetensors | Apache 2.0 | Referencia de fidelidad; requiere mas memoria (approx. 15 GB en BF16) |
| Qwen/Qwen2.5-7B-Instruct (sin 1M) | 7,6 B | 128K | BF16 / GGUF oficiales | Apache 2.0 | Ventana menor, pero con cuantizaciones GGUF propias del autor |
| Otros GGUF comunitarios de Qwen2.5-7B-1M | 7,6 B | 1M | GGUF | Apache 2.0 | No se dispone de comparativa detallada en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo (benchmarks por tarea) entre estas alternativas en la informacion suministrada.

## Limitaciones y advertencias

- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad: IQ1_S alcanza solo 48,67 % de acuerdo top-1 y 1,485 de KL, y no se recomienda para tareas de razonamiento complejo.
- El modelo puede alucinar y arrastrar sesgos propios de los datos de entrenamiento de Qwen2.5; no se documentan evaluaciones de seguridad en el repositorio.
- Aunque el modelo base admite 1M de contexto, el repositorio solo confirma 32K en 12 GB / Apple Silicon; ventanas mayores necesitan mas memoria y pueden degradar la calidad de atencion.
- El idioma principal de Qwen2.5 es chino e ingles; el soporte de castellano no se detalla en el repositorio (dato no disponible).
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe respetar tambien la licencia del modelo base Qwen/Qwen2.5-7B-Instruct-1M.
- El repositorio no proporciona informacion sobre el proceso de cuantizacion exacto (parametros de imatrix, dataset de calibracion); las metricas KL son la unica referencia de calidad.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para verificar rendimiento agnostico a la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia de ejecucion del model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de referencia de Xylolabs (enlace mencionado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
