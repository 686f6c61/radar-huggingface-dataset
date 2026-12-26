# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit

## Resumen

Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit es una cuantizacion a 2 bits del modelo NVIDIA Nemotron-Labs Dory 2.0 4B en formato MLX, orientada a Macs con Apple Silicon. Lo publica Paris Michalas (NetProjects), sin afiliacion con NVIDIA, y deriva del checkpoint BF16 oficial nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. El objetivo es ofrecer una version de 1,36 GB descargables que conserve el comportamiento del modelo original mucho mejor que una cuantizacion ingenua a 2 bits, que segun la propia model card resulta inutilizable (KL 2,42 frente a 0,350 de este build).

Dory 2.0 es un modelo de lenguaje de 4.000 millones de parametros con arquitectura "looped": un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token, de modo que un unico checkpoint permite intercambiar velocidad por precision sin cambiar de pesos. Las capas mezclan capas recurrentes Gated DeltaProduct con seis capas de atencion, y NVIDIA valida contextos de hasta 256K tokens. El modelo piensa antes de responder por defecto y soporta tool calling.

La relevancia de esta ficha radica en la tecnica de cuantizacion: LayerFit TCQ (trellis-coded quantization) codifica las matrices principales a 2 bits por peso usando la importancia de cada entrada medida sobre texto de muestra, con un decodificador propio incluido en el repositorio que desempaqueta los pesos en la GPU dentro de la multiplicacion. El resultado se acerca al de un build plano de 3 bits (KL 0,350 frente a 0,334) ocupando 0,56 GB menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloque compartido de 24 capas ejecutado en bucle (1 a 4 pasadas), combinando capas recurrentes Gated DeltaProduct y 6 capas de atencion |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de los pesos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA (contexto validado en el modelo base) |
| Tipos de cuantizacion | 2 bits TCQ en las matrices principales; 8 bits en dos proyecciones de compuerta pequenas por capa recurrente y en la maquinaria de bucle (loop conditioning, entrada y salida de bucle, actualizacion de estado y adaptadores por capa); 3 bits en embeddings y capa de salida |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en los metadatos de Hugging Face) |
| Formato de pesos | safetensors, libreria MLX con codigo personalizado (`dory2_tcq.py`) |
| Tamano del repositorio | 1,4 GB (descarga de 1,36 GB) |
| Loops configurables | 1, 2, 3 o 4 (por defecto 2, el valor recomendado por NVIDIA) |
| Libreria | mlx-lm 0.32.2 (requiere `--trust-remote-code`) |
| Hardware objetivo | Apple Silicon (Mac) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo looped: un bloque de 24 capas compartidas se recorre entre una y cuatro veces por token. Dentro del bloque conviven capas recurrentes Gated DeltaProduct, que aportan memoria de estado recurrente, con seis capas de atencion clasica. Al reutilizar los mismos pesos en cada pasada, un unico checkpoint puede operar en cuatro regimenes de coste computacional distintos; NVIDIA indica que con mas bucles el modelo razona mejor y suele necesitar menos tokens para terminar.

La cuantizacion de esta version, LayerFit TCQ, es una innovacion destacable del build: codifica las matrices principales a 2 bits por peso a lo largo de una red de trellis, ponderando cuanto importa cada entrada segun texto de muestra, y el decodificador incluido en el repositorio (`dory2_tcq.py`) desempaqueta los pesos en la GPU dentro de la propia multiplicacion. Para un modelo en bucle, las capas del bloque compartido aprenden de cada pasada, de modo que cada peso se redondea en funcion de como lo usan realmente los bucles a 2 y 4 vueltas. La receta completa esta en `layerfit-recipe.json` y en el repositorio github.com/internet-projects/layerfit. No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, mas alla de que el modelo base fue entrenado por NVIDIA.

## Capacidades

- Generacion de texto conversacional con etiquetas think activadas por defecto: el modelo razona antes de responder y la etiqueta puede desactivarse por chat template.
- Razonamiento matematico: NVIDIA reporta 94,6 en AIME25 con cuatro bucles.
- Ingenieria de software: NVIDIA reporta 65,5 en SWE-bench Verified con cuatro bucles.
- Soporte de tool calling y function calling; la model card afirma explicitamente que las llamadas a herramientas funcionan en este build.
- Razonamiento en varios pasos con numero de bucles ajustable entre 1 y 4 en tiempo de carga y, en codigo propio, entre peticiones con `model.set_loops()`.
- Contexto largo de hasta 256K tokens validados por NVIDIA, adecuado para documentos extensos.
- Ejecucion local en Apple Silicon mediante MLX, con servidor compatible con la API de OpenAI.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Asistente de razonamiento local en Mac: con `DORY2_LOOPS=4` y el modo think activado, el modelo resuelve problemas matematicos o de logica paso a paso sin salir del portatil, ocupando 2,0 GB de pico de memoria.
- Agente de programacion con tool calling: el modelo emite llamadas a funciones correctas (verificado por NetProjects) y puede integrarse en flujos de edicion de codigo o ejecucion de comandos via `mlx_lm.server`, compatible con la API de OpenAI.
- Servidor OpenAI-compatible en red local: `mlx_lm.server` con `--port 8080` expone el modelo a clientes que hablan la API de OpenAI, util para prototipar aplicaciones de chat en un Mac de desarrollo con 2 GB de VRAM unificada.
- Ajuste de coste por peticion: las peticiones triviales pueden servirse con 1 bucle (mayor velocidad) y las complejas con 3 o 4, cambiando `n_recurrent_loops` en la configuracion o con `model.set_loops()` entre peticiones, sin cargar otro modelo.
- Analisis de documentos largos: el contexto de hasta 256K tokens del modelo base permite resumir o consultar repositorios y contratos extensos, aunque con la precision degradada del build a 2 bits (75,2-75,7 % de acuerdo con el siguiente token respecto al BF16).
- Demostraciones y prototipos offline: con 1,36 GB de descarga, cabe en cualquier Mac con Apple Silicon y permite validar ideas de agentes o pipelines de tool calling sin GPU dedicada ni servicio en la nube.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto al checkpoint BF16 medidas sobre 8.192 posiciones de token de documentos y codigo no usados para construir ningun build, en un MacBook Pro M5 Max (128 GB):

| Build | Tamano | Mismo siguiente token, 2 loops | Mismo siguiente token, 4 loops | KL, 2 loops | KL, 4 loops | Velocidad a 2 loops | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3 % | 98,1 % | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendado) | 3,41 GB | 96,3 % | 96,2 % | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1 % | 90,5 % | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2 % | 84,9 % | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7 % | 81,2 % | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| **2-bit LayerFit TCQ (este build)** | **1,36 GB** | **75,2 %** | **75,7 %** | **0,350** | **0,344** | **107 tok/s** | **2,0 GB** |
| Plain 3-bit, mismo tamano | 1,92 GB | 74,4 % | 76,0 % | 0,334 | 0,324 | no disponible | no disponible |
| Plain 2-bit | 1,43 GB | 37,4 % | 38,6 % | 2,417 | 2,351 | no disponible | no disponible |

La velocidad corresponde a una peticion escribiendo 128 tokens. La model card indica que todos los builds de NetProjects respondieron una pregunta de matematicas e hicieron una llamada a herramienta correcta. NVIDIA reporta para el modelo base 94,6 en AIME25 y 65,5 en SWE-bench Verified con cuatro bucles. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 2,0 GB de pico para este build a 2 bucles, segun la medicion de NetProjects; 2,2 GB para el build de 2,5 bits y hasta 5,1 GB para el de 8 bits.
- GPU objetivo: Apple Silicon. Todas las mediciones y la libreria (MLX) apuntan exclusivamente a Macs; no hay soporte para CUDA, ROCm ni CPU convencional.
- GPU de referencia usada en las pruebas: MacBook Pro con chip M5 Max y 128 GB de memoria unificada, fecha de 23 de diciembre de 2026.
- En consumer GPU: si, en cualquier Mac con Apple Silicon, dado que 1,36 GB de pesos caben incluso en configuraciones base de memoria unificada. No es compatible con GPU NVIDIA o AMD consumer sin herramientas adicionales no documentadas.
- Opciones de despliegue: `mlx_lm.generate` desde linea de comandos y `mlx_lm.server` como servidor compatible con la API de OpenAI, ambos con `--trust-remote-code` y requiriendo mlx-lm 0.32.2. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 107 tokens/s a 2 bucles en un M5 Max para una peticion de 128 tokens; no se publican cifras para 1, 3 o 4 bucles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad al BF16 (mismo siguiente token, 2 loops) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory2.0-4B MLX 2-bit LayerFit TCQ (este) | 1,36 GB | 256K | 75,2 % (KL 0,350) | openmdw-1.1 | Hugging Face, MLX |
| Nemotron-Labs Dory2.0-4B MLX 6-bit | 3,41 GB | 256K | 96,3 % (KL 0,006) | openmdw-1.1 | Hugging Face, MLX; recomendado por el autor |
| Nemotron-Labs Dory2.0-4B MLX 4-bit LayerFit | 2,40 GB | 256K | 90,1 % (KL 0,051) | openmdw-1.1 | Hugging Face, MLX |
| Plain 2-bit del mismo modelo | 1,43 GB | 256K | 37,4 % (KL 2,417) | openmdw-1.1 | Hugging Face, MLX; practicamente inutilizable |

Entre los builds del mismo modelo, este 2-bit TCQ ocupa el punto mas extremo de compresion: iguala en fidelidad a un build plano de 3 bits con 0,56 GB menos, pero queda muy por detras del 6-bit en acuerdo con el BF16 (75,2 % frente a 96,3 %). No se dispone de datos comparativos con modelos de otras familias, por lo que esa comparacion no esta disponible.

## Limitaciones y advertencias

- Perdida de fidelidad notable: solo el 75,2-75,7 % de las posiciones producen el mismo siguiente token que el BF16, con KL de 0,350-0,344. Para tareas sensibles a la precision es preferible el build 6-bit o el 4-bit LayerFit.
- Requiere codigo personalizado: `--trust-remote-code` ejecuta `dory2_tcq.py`, que contiene la implementacion MLX de la arquitectura y el decodificador de trellis; sin ese archivo los pesos no se pueden desempaquetar.
- Dependencia de libreria fijada: la model card indica mlx-lm 0.32.2; el codigo personalizado puede romperse con versiones futuras.
- Exclusivo de Apple Silicon: no hay pesos GGUF ni safetensors estandar en este repositorio que permitan usarlo en CUDA o CPU; para GGUF hay que consultar el repositorio enlazado desde la card del 6-bit.
- Numero de bucles y cache: al cambiar `set_loops()` entre peticiones hay que iniciar una cache de prompt nueva; ignorarlo produce resultados incorrectos.
- Sesgos y alucinaciones: no hay informacion disponible sobre sesgos ni tasas de alucinacion de este build; al ser una cuantizacion a 2 bits el riesgo de degradacion es mayor que en el BF16.
- Idioma: no se documentan los idiomas soportados; no hay garantia de calidad en castellano.
- Licencia: openmdw-1.1, con condiciones que deben revisarse antes de uso comercial; el termino LayerFit es una marca registrada de NetProjects.
- Recuento de parametros sin verificar: el tamano de pesos no debe usarse para inferir el numero de parametros.
- Autor no afiliado a NVIDIA: los problemas derivados de la cuantizacion no tienen soporte oficial de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit recomendado (con enlaces al BF16 y a los GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
