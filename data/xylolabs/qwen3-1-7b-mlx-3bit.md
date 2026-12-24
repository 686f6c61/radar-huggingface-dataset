# Xylolabs/Qwen3-1.7B-MLX-3bit

## Resumen

Qwen3-1.7B-MLX-3bit es una version cuantizada a 3 bits del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs para su uso con el framework MLX de Apple (mlx-lm). Se trata de un transformer causal denso de 1.700 millones de parametros (1.400 millones sin contar embeddings) con 28 capas y una ventana de contexto de 32.768 tokens, pensado para ejecutarse en hardware Apple Silicon con un consumo de memoria muy reducido: el repositorio ocupa 0,8 GB.

La cuantizacion emplea una mezcla de precisiones (mapa de precision): embeddings en 4 bits afines con group_size=128, proyecciones de atencion en 3 bits con group_size=64, proyecciones MLP en 3 bits con group_size=128 y pesos RMSNorm en BF16. El resultado es un modelo por debajo de 4,5 bits por peso, orientado a entornos con memoria limitada, que conserva la mayor parte de las capacidades del modelo base (Qwen3 soporta modo thinking y no-thinking, tool calling y mas de 100 idiomas) a costa de una degradacion medible en la fidelidad de la distribucion de salida.

Su relevancia actual es practica: permite ejecutar un modelo de la familia Qwen3 en portatiles y equipos con Apple Silicon sin GPU dedicada, integrandolo en flujos locales de generacion de texto mediante `mlx_lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1,7 mil millones (1,4 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits (mezcla: 3-bit affine group_size=64/128, embeddings 4-bit affine group_size=128, RMSNorm en BF16) |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

Detalles adicionales del modelo base: 28 capas, 16 cabezas de atencion para Q y 8 para KV (GQA). Tamano del repositorio: 0,8 GB.

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-1.7B, un transformer causal denso con atencion de consulta agrupada (GQA, 16 cabezas Q y 8 cabezas KV) y 28 capas. Qwen3 se entreno en dos fases, preentrenamiento y postentrenamiento, segun indica la documentacion del modelo base; no se dispone en la informacion proporcionada del numero de tokens de entrenamiento ni de la composicion del dataset.

La innovacion principal de la familia Qwen3 es la capacidad de alternar entre modo thinking (razonamiento explicito para logica, matematicas y codigo) y modo no-thinking (dialogo general eficiente) dentro de un mismo modelo. La model card del modelo base menciona mejoras en alineacion con preferencias humanas, capacidades de agente y soporte multilingue. Esta variante concreta anade una innovacion de despliegue: la cuantizacion mixta de Xylolabs, que asigna distinta precision a cada grupo de capas (embeddings en 4 bits, atencion y MLP en 3 bits, normalizaciones en BF16) para minimizar la perdida de calidad con un peso de 0,749 GB. La model card indica que los pesos se convirtieron y cuantizaron a partir de Qwen/Qwen3-1.7B (revision 70d244cc86cc).

## Capacidades

- Generacion de texto conversacional y continuacion de texto en modo chat.
- Razonamiento en modo thinking y respuestas directas en modo no-thinking, conmutables en el mismo modelo.
- Generacion de codigo y resolucion de problemas matematicos (capacidades heredadas del modelo base).
- Soporte de tool calling y function calling, segun la model card de Qwen3.
- Capacidades de agente y razonamiento multi-paso, en ambos modos.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Ejecucion local en Apple Silicon mediante la libreria mlx-lm.

## Casos de uso

- **Asistente local en portatil con Apple Silicon**: con 0,749 GB de pesos, el modelo cabe holgadamente en la memoria unificada de un Mac con 8 GB o mas y se ejecuta con `mlx_lm.generate`, lo que permite un asistente de texto sin conexion y sin GPU dedicada.
- **Prototipado rapido de agentes con tool calling**: el soporte de function calling de Qwen3 permite construir agentes que invocan APIs externas; la cuantizacion a 3 bits reduce el coste de iteracion en fase de desarrollo, aunque conviene validar la fiabilidad de las llamadas antes de pasar a produccion.
- **Generacion de codigo asistida en el editor**: el modelo puede completar y explicar fragmentos de codigo en local; su ventana de 32.768 tokens permite incluir varios ficheros como contexto en tareas de refactorizacion pequenas.
- **Traduccion y atencion multilingue**: con soporte declarado de mas de 100 idiomas, es util para traduccion de textos cortos y respuestas multilingues en aplicaciones locales donde no se quiere enviar datos a la nube.
- **Procesamiento de documentos largos en local**: la ventana de 32.768 tokens admite resumen y extraccion de informacion de articulos, informes o hilos de conversacion completos sin truncar.
- **Clasificacion y etiquetado de texto por lotes**: para tareas de moderacion, categorizacion o extraccion de entidades en volumen, el bajo consumo de memoria permite procesar lotes en un equipo de sobremesa Apple sin infraestructura adicional.
- **Evaluacion comparativa de cuantizaciones**: el propio autor publica metricas de divergencia KL frente a BF16, lo que convierte este modelo en un caso de estudio para medir el impacto de la cuantizacion agresiva en tareas de chat.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad frente a la referencia PyTorch BF16 (evaluacion en fp16) sobre WikiText-2 (80x512), chat en texto plano (39x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm. La referencia BF16 obtiene 6/7 en el answer check.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52% | 0,350496 | 76,42% | 0,388331 | 72,34% | 6/7 |
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16% | 0,002889 | 97,57% | 0,003697 | 97,17% | no disponible |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69% | 0,005041 | 96,99% | 0,006148 | 96,39% | 6/7 |
| Xylolabs MLX 4-bit | 0,990 | 0,095176 | 85,87% | 0,085936 | 87,73% | 0,095957 | 85,58% | 6/7 |

Lectura de los datos: la version 3-bit reduce el tamano a menos de la mitad respecto a la 8-bit, pero la divergencia KL crece en dos ordenes de magnitud y la coincidencia top-1 cae al entorno del 72-76%, frente al 97% de la 8-bit. El answer check se mantiene en 6/7, igual que en 4 y 6 bits, lo que sugiere que la cuantizacion agresiva degrada la distribucion de probabilidades mas que la correccion de respuestas cortas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria**: los pesos ocupan 0,749 GB (tamano del repositorio 0,8 GB). Con cache KV para 32.768 tokens el consumo total crece, pero sigue siendo muy bajo para un modelo de 1,7B.
- **GPU recomendadas**: al estar en formato MLX, esta pensado para Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es directamente ejecutable en GPU NVIDIA o AMD con este formato.
- **Consumer GPU**: cabe en cualquier Mac con memoria unificada de 8 GB o superior; en el ecosistema Apple es un modelo de gama de entrada.
- **Despliegue**: `mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-3bit --prompt "Hello"` segun la model card; tambien sirve `mlx_lm.server` para exponer una API compatible. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-1.7B-MLX-3bit | 1,7B | 32.768 | 0,749 GB | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs Qwen3-1.7B-MLX-4bit | 1,7B | 32.768 | 0,990 GB | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs Qwen3-1.7B-MLX-8bit | 1,7B | 32.768 | 1,828 GB | Apache 2.0 | MLX (Hugging Face) |
| Qwen/Qwen3-1.7B (BF16) | 1,7B | 32.768 | no disponible | Apache 2.0 | Transformers, MLX, GGUF (comunidad) |

Frente a las cuantizaciones 4 y 8 bits del mismo autor, la 3-bit es la opcion de menor huella de memoria pero con mayor divergencia KL (0,38 frente a 0,095 y 0,0036 en WikiText-2). Frente al modelo base en BF16, la 3-bit sacrifica fidelidad a cambio de reducir el espacio de almacenamiento a una fraccion. No se dispone de datos comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la distribucion de salida: coincidencia top-1 del 72-76% frente a la referencia BF16 y KL de hasta 0,39 en WikiText-2. No es adecuada para tareas que exijan alta precision en la probabilidad de los tokens.
- Riesgo de alucinacion y de repeticiones infinitas: la model card de Qwen3 recomienda ajustar los parametros de muestreo y fijar `presence_penalty` a 1,5 si aparecen repeticiones.
- El formato MLX limita el despliegue a hardware Apple Silicon; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- Requiere `transformers>=4.51.0` para el modelo base; versiones anteriores provocan `KeyError: 'qwen3'`.
- El repositorio tiene 392 descargas y 0 likes en el momento de la consulta, con una comunidad muy reducida: conviene validar el comportamiento antes de usarlo en produccion.
- El recuento de parametros del Hub esta sin verificar; los datos de tamano y arquitectura provienen de la model card del modelo base y del autor.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-1.7B.
- Los idiomas exactos soportados por esta cuantizacion no estan verificados de forma independiente; la cifra de mas de 100 idiomas procede de la documentacion de Qwen3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Cuantizacion 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Cuantizacion 6-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-3bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
