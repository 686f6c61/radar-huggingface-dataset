# xenecode/llm-inference-8gb-gpu

## Resumen

Inkling 2 Mini 2-bit GGUF es una cuantizacion agresiva del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario xenecode y orientada especificamente a ejecutar un modelo de arquitectura mixture-of-experts (MoE) en GPUs de consumo con solo 8 GB de VRAM. El modelo original cuenta con 26.070.390.272 parametros totales, y esta version lo comprime a ficheros GGUF de entre 7,82 y 7,94 GiB mediante cuantizacion UD-IQ2_XXS de Unsloth, con tensores de atencion en 4 o 6 bits y tensores de bucle en F16.

La relevancia de esta ficha radica en que demuestra una tecnica de despliegue hibrido GPU/CPU: los expertos de determinadas capas se mantienen en RAM del sistema mientras que las capas que se ejecutan varias veces por token residen en la GPU, logrando 51,6 tokens/s de generacion en una RTX 4060 de 8 GB con contexto de 48K. Es un caso practico de ingenieria de inferencia mas que un modelo nuevo, y resulta util para desarrolladores que quieran aprovechar hardware modesto con modelos MoE de gran tamano.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el repo acumula 1760 descargas desde su publicacion en noviembre de 2026. No se dispone de informacion sobre los idiomas soportados ni sobre el pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, derivada de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 48K configurado en la receta de referencia (49152 tokens) |
| Tipos de cuantizacion | UD-IQ2_XXS con atencion en Q4_K o Q6_K, tensores de bucle en F16, KV cache q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE), segun las etiquetas del repo y la propia model card. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento con la tecnica UD-IQ2_XXS de Unsloth y ajusta de forma selectiva la precision de los tensores. En concreto, los tensores de atencion se cuantizan a Q4_K (variante recomendada) o Q6_K, mientras que los tensores de bucle se mantienen en F16 para preservar calidad en las capas que se reutilizan varias veces por token. La KV cache se cuantiza a q4_0.

La innovacion tecnica principal no esta en el entrenamiento sino en la receta de despliegue hibrido. Mediante la opcion `-ot` de llama.cpp se fuerzan los expertos de las capas 0-5 y 18-23 a CPU, mientras que los de las capas 6-17 (que se ejecutan tres veces por token) permanecen en GPU. Se anade una cache de expertos de 1536 MiB con un 95% de cuota en CPU (`--moe-cache-cpu-share 0.95`) y se usa `--load-mode none` para evitar la inflacion de RAM por mmap en Windows, manteniendo los expertos de CPU en memoria fijada CUDA_Host. La perplexity de la variante q4att es 8,0457 frente a 7,9617 de la q6att (+1,05%, dentro de +/-0,33 de error estandar en 16 chunks con contexto 512), y la variante q6att iguala practicamente la perplexity del fichero original (7,8825 frente a 7,8846).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repo.
- Razonamiento y generacion de codigo heredados del modelo base, aunque no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp mediante el fork de Unsloth (build b12722 o superior).

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU de 8 GB: el modelo cabe en una RTX 4060 con 7,42-7,55 GB de VRAM y sin derrame a memoria compartida, lo que permite desplegar un asistente privado sin depender de la nube.
- Generacion de texto en tiempo real: con 51,6 tokens/s en benchmark corto y 38,6 tokens/s a 40K de contexto, es viable para interfaces de chat interactivas donde la latencia percibida importa.
- Procesamiento de documentos largos: los 48K tokens de contexto configurados permiten resumir o extraer informacion de contratos, informes o hilos de correo extensos en una sola pasada.
- Prototipado de pipelines RAG: la ventana de contexto amplia y el soporte de llama-server facilitan montar recuperacion aumentada con contexto inyectado sin fragmentar en exceso.
- Inferencia en entornos con restricciones de hardware: equipos con Ryzen 5 5600X y 16 GB de RAM pueden ejecutar el modelo gracias al reparto de expertos entre CPU y GPU, util para desarrollo en portatiles o mini-PC.
- Evaluacion comparativa de cuantizaciones: las dos variantes (q4att y q6att) permiten medir el compromiso entre calidad (perplexity) y velocidad en un mismo hardware.
- Despliegue en produccion ligera con llama.cpp: el servidor compatible con endpoints permite integrar el modelo en servicios HTTP internos con licencia Apache 2.0.

## Benchmarks y rendimiento

Datos de velocidad publicados por el autor en RTX 4060 8 GB, Ryzen 5 5600X, 16 GB RAM, Windows 11, contexto 48K, variante q4att-loopf16:

| Metrica | Valor |
|---|---|
| Generacion (temp 0, contexto corto) | 51,6 tokens/s |
| Generacion (temp 0,6, repeat penalty 1,05, ~4K contexto) | 44-45 tokens/s |
| Generacion (temp 0,6, ~40K contexto) | 38,6 tokens/s |
| Lectura de prompt | 734 tokens/s |
| Memoria GPU usada | 7,42-7,55 GB |
| RAM libre del sistema | ~6,9 GB (con `--load-mode none`) |
| Perplexity q4att (contexto 512, q4_0 KV) | 8,0457 |
| Perplexity q6att (contexto 512, q4_0 KV) | 7,8825 |
| Perplexity fichero original | 7,8846 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,42-7,55 GB en la configuracion de referencia con contexto 48K y cache de expertos de 1536 MiB.
- GPU recomendadas: RTX 4060 8 GB (validada por el autor); cualquier GPU con 8 GB o mas de VRAM deberia poder ejecutar la receta, aunque no se han publicado pruebas en otras.
- Cabe en GPU de consumo: si, en RTX 4060 8 GB y previsiblemente en RTX 3060 Ti, RTX 3070, RTX 4060 Ti y similares con 8 GB o mas.
- RAM del sistema: ~6,9 GB libres necesarios en el equipo de referencia (16 GB totales).
- Opciones de despliegue: llama.cpp (fork de Unsloth, build b12722 o superior) mediante `llama-server`; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 51,6 tokens/s en generacion corta, 38,6 tokens/s a 40K de contexto, 734 tokens/s de lectura de prompt.
- Parametros de ejecucion clave: `--fit off`, `-ot` para fijar expertos en CPU, `--ctx-size 49152`, `-ctk q4_0 -ctv q4_0`, `-fa on`, `-ub 1024`, `--moe-cache-mib 1536`, `--moe-cache-cpu-share 0.95`, `--load-mode none`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM objetivo | Licencia |
|---|---|---|---|---|---|
| Inkling 2 Mini UD-IQ2_XXS q4att (este) | 26,07B totales | 48K | IQ2_XXS + Q4_K att + F16 loop | 8 GB | Apache 2.0 |
| Inkling 2 Mini UD-IQ2_XXS q6att (este repo) | 26,07B totales | 48K | IQ2_XXS + Q6_K att + F16 loop | 8 GB | Apache 2.0 |
| Inkling 2 Mini original (UD-IQ2_XXS de Unsloth) | 26,07B totales | no disponible | UD-IQ2_XXS | >8 GB en la practica | Apache 2.0 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits (IQ2_XXS) implica una perdida de calidad medible: la perplexity sube de 7,8846 (original) a 8,0457 en la variante q4att, un +1,05% que puede traducirse en degradacion en tareas sensibles a matices.
- La receta de despliegue esta validada unicamente en RTX 4060 8 GB con Windows 11 y Ryzen 5 5600X; el comportamiento en otras GPU, sistemas operativos o versiones de llama.cpp puede variar.
- Requiere el fork de llama.cpp de Unsloth (build b12722 o superior); no funciona con builds estandar sin las opciones `--moe-cache-mib`, `--moe-cache-cpu-share` y `--load-mode`.
- El rendimiento depende criticamente del reparto de expertos entre CPU y GPU; un ajuste incorrecto de `-ot` provoca derrame a memoria compartida y caidas severas de velocidad.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- No se especifican los idiomas soportados; el uso en castellano no esta verificado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini por si anaden restricciones adicionales.
- El contexto de 48K con KV cache q4_0 puede degradar la fidelidad en recuperacion de informacion en posiciones lejanas; no hay evaluaciones publicadas al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xenecode/llm-inference-8gb-gpu
- Repositorio GitHub con la metodologia: https://github.com/xenecodd/llm-inference-8gb-gpu
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp de Unsloth: no disponible en la informacion proporcionada (referenciado como build b12722 o superior)
