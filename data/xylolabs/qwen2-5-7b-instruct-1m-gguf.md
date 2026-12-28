# Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF

## Resumen

Qwen2.5-7B-Instruct-1M-GGUF es una coleccion de cuantizaciones GGUF, calibradas con imatrix, del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 7,6 mil millones de parametros, ajustado para instrucciones y con una ventana de contexto extendida de hasta 1 millon de tokens, lo que lo convierte en una opcion destacable para tareas que requieren procesar documentos muy largos sin fragmentarlos.

El problema que resuelve esta publicacion es la brecha entre el modelo original en precision completa (BF16, unos 15 GB) y los entornos de inferencia locales con memoria limitada. Xylolabs ofrece 18 niveles de cuantizacion, desde IQ1_S (1,90 GB) hasta Q8_0 (8,10 GB), acompanados de metricas de divergencia KL y concordancia top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el punto de la curva de calidad y tamano que mejor encaje en cada maquina.

Es relevante ahora porque permite desplegar un modelo de 7B con contexto de 1M en GPUs de consumo (Q4_K_M, 4,68 GB, cabe en tarjetas de 8 GB) y porque las cuantizaciones de baja precision (IQ1/IQ2/IQ3) reducen el requisito a unos 2-3 GB, algo util para entornos CPU o embebidos donde el peso pesa mas que el rendimiento. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen2.5 (decodificador, sin mezcla de expertos) |
| Parametros totales | 7.615.616.512 (7,6 B) segun metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1M tokens en el modelo base (Qwen2.5-7B-Instruct-1M); el card indica que Q8_0 cabe en 12 GB con 32K de contexto |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 niveles) |
| Idiomas soportados | no disponible en los metadatos; el modelo base Qwen2.5 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibrado con imatrix) para llama.cpp |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo nuevo: cuantiza Qwen/Qwen2.5-7B-Instruct-1M (revision `e28526f7`) a GGUF. El modelo base es un transformer denso de 7,6 B de parametros perteneciente a la familia Qwen2.5 de Alibaba Qwen, con la particularidad de estar ajustado para instrucciones y para soportar contextos muy largos, hasta 1M de tokens. No se dispone en la informacion proporcionada de los detalles de entrenamiento del base (numero de tokens, composicion del dataset, uso concreto de RLHF o DPO), por lo que no es posible confirmarlos aqui.

La aportacion tecnica de Xylolabs es el proceso de cuantizacion: los 18 niveles se obtienen con calibracion imatrix, que pondera las matrices de cuantizacion a partir de estadisticas de activacion, algo que reduce el deterioro en rangos de muy baja precision (IQ1-IQ3). El card publica metricas objetivas de fidelidad: divergencia KL media y porcentaje de concordancia top-1 frente al GGUF BF16 de referencia, tanto en WikiText-2 como en prosa reservada (held-out).

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredados de Qwen2.5-7B-Instruct-1M (etiqueta `conversational`).
- Razonamiento con contextos muy extendidos: el modelo base esta disenado para manejar hasta 1M de tokens, util para resumir, localizar informacion o razonar sobre documentos largos.
- Generacion de codigo y matematicas: no hay benchmark propio en el card, pero es una capacidad heredada del base Qwen2.5-Instruct.
- Tool calling / function calling: disponible en el modelo base Qwen2.5-7B-Instruct (herencia, no verificada en la informacion del card).
- Capacidades multilingues: el card no las detalla; Qwen2.5 soporta varios idiomas, pero no hay confirmacion especifica en los metadatos de esta cuantizacion.
- Capacidad de ejecucion local en CPU, GPU y CPUs heterogeneas mediante llama.cpp, con soporte de imatrix para las cuantizaciones IQ.
- No se mencionan vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Analisis de documentacion legal o contractual de cientos de miles de tokens: el contexto de 1M permite pasar un contrato o expediente completo en una sola llamada y extraer clausulas o riesgos sin chunking, reduciendo perdida de contexto entre fragmentos.
- Resumen y Q&A sobre libros tecnicos o manuales extensos: con Q4_K_M (4,68 GB) cabe en una GPU de 8 GB o en una estacion de trabajo; util para equipos que no pueden contratar API en la nube.
- Soporte conversacional multi-turno con historial muy largo: el modelo puede mantener un hilo de conversacion con cientos de turnos y documentos adjuntos; adecuado para agentes de atencion al cliente con memoria de cliente prolongada.
- Procesamiento de repositorios de codigo completos: al aceptar contextos de 1M, un asistente puede ingerir un repositorio mediano y responder preguntas de arquitectura o generar parches; el formato GGUF permite ejecutarlo en portatiles y servidores modestos.
- Despliegue en entornos con memoria muy limitada usando IQ2_M o IQ3_S (2,78-3,50 GB): util para inferencia en CPU, Raspberry Pi 5, mini-PC o tarjetas de 6-8 GB, si la tasa de acierto top-1 del 75-87 % es aceptable.
- Generacion offline y clasificacion de grandes lotes de textos en pipelines internos: la licencia Apache 2.0 permite uso comercial sin restricciones de API, y llama.cpp ofrece integracion con scripts y colas de trabajo.
- Prototipado de agentes con function calling sobre hardware de oficina: el modelo base soporta herramientas y el GGUF permite ejecutar varios agentes locales sin costo por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El card publica unicamente metricas de fidelidad de cuantizacion: divergencia KL media y concordancia top-1 frente al GGUF BF16 de referencia, medidas en WikiText-2 y en prosa reservada (held-out), y prosa reservada.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,90 GB | 1,485093 | 48,67 % | 1,672595 | 44,55 % |
| IQ1_M | 2,04 GB | 0,913796 | 59,44 % | 1,034390 | 55,97 % |
| IQ2_XXS | 2,27 GB | 0,600610 | 67,24 % | 0,626256 | 65,92 % |
| IQ2_XS | 2,47 GB | 0,370276 | 73,75 % | 0,380735 | 73,21 % |
| IQ2_S | 2,60 GB | 0,314975 | 75,84 % | 0,313508 | 75,14 % |
| IQ2_M | 2,78 GB | 0,244898 | 78,22 % | 0,235439 | 77,95 % |
| Q2_K | 3,02 GB | 0,214133 | 78,13 % | 0,206146 | 79,47 % |
| IQ3_XXS | 3,11 GB | 0,131693 | 83,94 % | 0,124959 | 83,15 % |
| IQ3_S | 3,50 GB | 0,082490 | 86,94 % | 0,070356 | 87,44 % |
| IQ3_M | 3,57 GB | 0,082897 | 87,03 % | 0,070058 | 87,70 % |
| Q3_K_M | 3,81 GB | 0,064945 | 88,12 % | 0,059413 | 89,04 % |
| IQ4_XS | 4,22 GB | 0,027086 | 92,13 % | 0,025039 | 92,48 % |
| IQ4_NL | 4,44 GB | 0,026101 | 92,28 % | 0,024064 | 92,43 % |
| Q4_K_S | 4,46 GB | 0,025255 | 92,59 % | 0,022123 | 92,75 % |
| Q4_K_M | 4,68 GB | 0,020642 | 93,17 % | 0,017997 | 93,38 % |
| Q5_K_M | 5,44 GB | 0,007809 | 95,55 % | 0,007408 | 95,89 % |
| Q6_K | 6,25 GB | 0,003250 | 96,89 % | 0,003586 | 96,84 % |
| Q8_0 | 8,10 GB | 0,001121 | 98,21 % | 0,001272 | 98,04 % |

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 2 GB (IQ1_S) y 9 GB (Q8_0) solo para pesos. Hay que anadir la cache KV: con 32K de contexto, el card indica que Q8_0 cabe en una GPU de 12 GB, lo que implica unos 4 GB adicionales de overhead para 32K tokens.
- GPU recomendadas: Q4_K_M (4,68 GB de pesos) es una eleccion equilibrada y cabe en GPU consumer de 8 GB (RTX 3060 Ti, 3070, 4060) con contexto moderado (8-16K). Q8_0 (8,10 GB) requiere 12 GB o mas (RTX 3060 12 GB, 4070 Super 12 GB) y el card lo confirma con 32K de contexto. Para el contexto completo de 1M no hay estimaciones publicadas; con transformers y precision completa seria necesario hardware de datacenter (A100 80 GB / H100) o tecnicas avanzadas de atencion.
- Caben en GPU consumer: desde IQ1_S hasta Q5_K_M (hasta 5,44 GB) caben en GPUs de 8 GB sin problema; Q6_K (6,25 GB) y Q8_0 (8,10 GB) necesitan 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama probablemente (el formato GGUF es compatible), derivados como LM Studio o KoboldCpp. No se menciona vLLM ni TGI en el card; para ellos convendria partir del modelo original en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion de precision: la curva de calidad muestra que entre IQ2_M (2,78 GB) y Q3_K_M (3,81 GB) hay un salto grande (top-1 pasa de 78 % a 88 %), y que entre IQ4_XS y Q4_K_M las ganancias ya son marginales (92 % a 93 %). Para uso generalista, Q4_K_M o Q5_K_M son el mejor equilibrio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF | 7,6 B | hasta 1M (base) | 18 niveles GGUF, imatrix | Apache 2.0 | Foco en cuantizaciones extremas con metricas de fidelidad publicadas |
| Qwen/Qwen2.5-7B-Instruct-1M (original) | 7,6 B | hasta 1M | safetensors (BF16 y similar) | Apache 2.0 | Referencia; no es GGUF; consume ~15 GB en BF16 |
| Qwen/Qwen2.5-7B-Instruct (estandar) | 7,6 B | 128K | safetensors, GGUF de terceros | Apache 2.0 | Mismo tamano, contexto mucho menor |
| Llama-3.1-8B-Instruct | 8 B | 128K | safetensors, GGUF | Llama 3.1 Community License | Requiere licencia especifica para uso comercial; contexto menor |
| Gemma-2-9B-it | 9 B | 8K | safetensors, GGUF | Gemma Terms of Use | Menor contexto, licencia con condiciones de uso adicionales |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de IQ3 pierden mucha fidelidad: IQ1_S tiene un top-1 del 48,67 % frente al BF16, es decir, mas de la mitad de los tokens predichos difieren del modelo de referencia. No es recomendable para tareas que requieran precision.
- La metrica de fidelidad es frente al BF16 GGUF de 7B-1M, no frente a una referencia externa de benchmarks; no indica como rinde el modelo en tareas como razonamiento matematico o codigo. Para evaluar eso hay que acudir a los benchmarks del modelo base, no publicados aqui.
- Riesgo de alucinacion: heredado del modelo base Qwen2.5-7B; con contextos muy largos, los modelos pueden perder atencion sobre las secciones medias del contexto (fenomeno comun a transformadores con ventana extendida). No hay datos de rendimiento especificos para 1M tokens en esta publicacion.
- Idiomas: el card no especifica los idiomas soportados; aunque Qwen2.5 es multilingue, esta cuantizacion no los lista ni los valida.
- La ventana de 1M en llama.cpp requiere cache KV muy grande: con Q8_0 y 1M tokens el overhead es enorme y no cabe en GPUs consumer. El card solo confirma 32K contexto en 12 GB con Q8_0.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero debe verificarse el cumplimiento de la licencia del modelo base original (tambien Apache 2.0); no hay clausulas adicionales de Xylolabs documentadas en el card.
- No se ha publicado informacion de sesgos, evaluaciones de seguridad ni comportamiento en produccion de esta cuantizacion especifica.
- El repositorio ocupa 68,7 GB por incluir los 18 niveles de cuantizacion; hay que descargar solo el archivo del nivel elegido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Quickstart en llama.cpp: `llama-cli -hf Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF:Q4_K_M`
