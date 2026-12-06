# Xylolabs/Raon-1-nano-GGUF

## Resumen

Raon-1-nano-GGUF es la distribución en formato GGUF del modelo Raon-1-nano, desarrollado originalmente por KRAFTON y cuantizado por Xylolabs. Se trata de un modelo de generación de texto de 3.130.811.440 parámetros (aproximadamente 3,1 mil millones) orientado a conversación, con soporte para coreano e inglés como idiomas declarados. Esta publicación facilita el despliegue local del modelo mediante llama.cpp, sin necesidad de infraestructura de servidor dedicada.

La relevancia de esta ficha radica en que el modelo original incorpora un bloque MTP (multi-token prediction) que ha sido eliminado en estas cuantizaciones, y los archivos requieren una bifurcación específica de llama.cpp mantenida por KRAFTON (rama `raon-1-nano`) para funcionar. No se trata, por tanto, de un GGUF estándar compatible con cualquier build de llama.cpp: hay una dependencia explícita de un fork concreto.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio incluye ocho niveles de cuantización (desde Q8_0 de 3,39 GB hasta Q2_K de 1,58 GB) junto con una matriz de importancia (`imatrix`) empleada para generar los niveles cuantizados, y una tabla de fidelidad respecto al BF16 original medida en divergencia KL y acuerdo top-1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer conversacional; el bloque MTP se elimina en esta cuantización) |
| Parámetros totales | 3.130.811.440 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `imatrix` para cuantización) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano: no se especifica si es un transformer denso, un modelo híbrido ni la composición del dataset de entrenamiento. Lo que sí se documenta es que el modelo original incluye un bloque MTP (multi-token prediction), un mecanismo de predicción de múltiples tokens por paso que suele emplearse para acelerar la decodificación o mejorar la calidad de generación. En estas cuantizaciones ese bloque se ha eliminado, por lo que el comportamiento puede diferir del modelo original en BF16.

El proceso de cuantización lo ha realizado Xylolabs, generando una matriz de importancia (`Raon-1-nano.imatrix`, 5,49 MB) que se emplea para los niveles cuantizados. La model card reporta métricas de fidelidad frente al BF16 en tres conjuntos (WikiText-2, Chat y held-out), lo que permite evaluar la degradación por nivel de cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo (pipeline `text-generation`).
- Soporte de coreano e inglés como idiomas declarados.
- Compatibilidad con el servidor `llama-server` de llama.cpp mediante `--jinja`, lo que habilita plantillas de chat.
- Ejecución local en GPU consumer y estaciones de trabajo, gracias a los tamaños reducidos de las cuantizaciones.
- Al eliminar el bloque MTP, no se aprovecha la aceleración por predicción multi-token del modelo original.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional local en coreano e inglés: el modelo puede gestionar diálogos multi-turno en un equipo de sobremesa con una RTX 4090 (24 GB) usando Q8_0 (3,4 GB) y contexto de hasta 256K tokens con KV en f16, sin depender de APIs externas.
- Despliegue en portátiles con GPU modesta: con Q4_K_M (2,08 GB) o IQ4_XS (1,88 GB) cabe en GPUs de 8 GB o incluso en configuraciones con memoria unificada, manteniendo un acuerdo top-1 superior al 89 % frente al BF16.
- Prototipado de chatbots en entornos con requisitos de soberanía del dato: al ser Apache 2.0 y ejecutarse en local, permite procesar conversaciones sin enviar datos a terceros.
- Evaluación de cuantizaciones en pipelines de investigación: la tabla de KL y top-1 por nivel permite elegir el compromiso tamaño/fidelidad adecuado para experimentos reproducibles.
- Servicio de inferencia en estaciones de trabajo con memoria unificada (DGX Spark, Mac Studio M5 Max/Ultra): la model card confirma contexto de 256K con Q8_0 en estos equipos.
- Generación de texto en inglés para tareas generales de redacción y resumen, aprovechando la ventana de contexto larga para documentos extensos.
- Base para ajuste fino o destilación sobre un modelo pequeño y permisivo en licencia, partiendo de los pesos BF16 del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente al BF16:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,001190 | 97,98 % | 0,001486 | 98,29 % | 0,001247 | 97,53 % |
| Q6_K | 2,65 GB | 0,004322 | 95,72 % | 0,005693 | 96,55 % | 0,004300 | 95,41 % |
| Q5_K_M | 2,36 GB | 0,008291 | 94,22 % | 0,011795 | 94,72 % | 0,007685 | 94,08 % |
| Q4_K_M | 2,08 GB | 0,021528 | 91,47 % | 0,030931 | 92,49 % | 0,018727 | 91,61 % |
| Q4_K_S | 2,06 GB | 0,025219 | 90,99 % | 0,034254 | 91,86 % | 0,021622 | 91,47 % |
| IQ4_XS | 1,88 GB | 0,034674 | 89,72 % | 0,046046 | 90,35 % | 0,030148 | 89,59 % |
| Q3_K_M | 1,69 GB | 0,083391 | 84,37 % | 0,112255 | 85,00 % | 0,075470 | 84,18 % |
| Q2_K | 1,58 GB | 0,281645 | 73,55 % | 0,348756 | 73,55 % | 0,259067 | 72,45 % |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 1,58 GB (Q2_K) hasta 3,39 GB (Q8_0) solo para los pesos; el contexto de 256K con KV en f16 requiere memoria adicional considerable.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y contexto 256K; RTX 5090 (32 GB); RTX 6000 Ada o 2 × 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU consumer: sí, con RTX 4090/3090 para Q8_0 y con GPUs de menor VRAM usando Q4_K_M o IQ4_XS.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256/512 GB) confirmados con Q8_0 y contexto 256K.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork `krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior, compilado con CUDA (`-DGGML_CUDA=ON`). La build solo-CPU falla con una aserción al cargar los archivos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks estándar de este modelo ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-GGUF (Xylolabs) | 3,13 B | 256K | Apache 2.0 | GGUF | Requiere fork de llama.cpp de KRAFTON; sin bloque MTP |
| Raon-1-nano (KRAFTON) | 3,13 B | no disponible | Apache 2.0 | safetensors | Modelo base original, incluye bloque MTP |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo se declaran coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- La eliminación del bloque MTP implica que estas cuantizaciones no reproducen exactamente el comportamiento del modelo original en BF16.
- Dependencia crítica de un fork específico de llama.cpp (rama `raon-1-nano`): no funciona con builds estándar de llama.cpp, Ollama, vLLM ni TGI tal como se distribuye.
- La build solo-CPU de ese fork falla con una aserción al cargar los archivos; se requiere compilación con CUDA.
- Riesgo de alucinación inherente a modelos de 3B parámetros; no se documentan evaluaciones de veracidad.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base KRAFTON y del fork de llama.cpp empleado.
- El contexto de 256K con KV en f16 exige memoria adicional significativa; en GPUs de 24 GB puede no ser alcanzable en la práctica con todas las cuantizaciones.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no deben asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (comparativa completa de cuantizaciones): https://huggingface.co/Xylolabs/Raon-1-nano-GGUF/blob/main/BENCHMARKS.md
- Gráfica de divergencia KL: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF/resolve/main/accuracy-top1-dark.png
