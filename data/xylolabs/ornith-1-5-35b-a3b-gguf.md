# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es una distribucion cuantizada del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 34.660.610.688 parametros totales (identificador 35B) y 3B parametros activos por token, desarrollado por el equipo de Ornith. Esta version concreta es una conversion a formato GGUF para su uso con llama.cpp, pensada para ejecucion en GPU consumer, CPU y Apple Silicon.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de ~35B con una sola cuantizacion Q4_K_M de 21,71 GB, lo que lo hace viable en tarjetas de 24 GB con offload parcial de expertos a RAM del sistema, y en tarjetas de 32 GB o mas con la ventana completa. El repositorio incluye datos de divergencia KL frente a la referencia BF16 en ingles y coreano, lo que facilita evaluar la perdida de calidad introducida por la cuantizacion.

La licencia es MIT tanto para el modelo base como para esta conversion, lo que permite uso comercial sin restricciones adicionales conocidas. El modelo esta etiquetado para generacion de texto y conversacion, con soporte declarado de ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el identificador A3B del modelo base |
| Parametros totales | 34.660.610.688 (34,66B) |
| Parametros activos | 3B (por token, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor; 32K en configuracion offload de 24 GB; 128K en RTX 5090 |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en el repositorio) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en safetensors |
| Tamano del repositorio | 21,5 GB |
| Tamano del fichero Q4_K_M | 21,71 GB |
| Commit minimo de llama.cpp | cd959bae99ff4bed22bef2604f45241c09bbb8c8 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 34,66B parametros totales con 3B activos por token. La model card de esta conversion no detalla el numero de expertos, la dimension de las capas ni la composicion exacta del dataset de entrenamiento. La informacion disponible no incluye el numero de tokens de entrenamiento, la mezcla de datos ni si se aplicaron tecnicas de RLHF o DPO. El titulo de la cita del modelo original, "From Self-Scaffolding to Self-Improvement", sugiere tecnicas de auto-mejora o auto-andamiaje en el entrenamiento, pero no se aportan detalles tecnicos al respecto.

La innovacion tecnica documentada en este repositorio es el proceso de cuantizacion. Xylolabs aplico Full-Hessian Block-OBS combinado con GPTQ intra-bloque para generar el fichero Q4_K_M, con una actualizacion el 2026-12-06 que reporta una divergencia KL media de 0,02986 (frente a 0,079160 en la version anterior). El autor proporciona comandos de ejecucion con llama.cpp, incluyendo la variante de offload de expertos a RAM del sistema mediante --n-cpu-moe 40, que permite mantener los pesos de los expertos en memoria del sistema y solo las capas densas en VRAM.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta conversational del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de esta familia, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la model card de esta conversion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a ingles y coreano segun las etiquetas del repositorio.
- Plantilla de chat incluida en el fichero GGUF, con soporte de --jinja en llama.cpp.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 24 GB: usando Q4_K_M con --n-cpu-moe 40 y contexto de 32K, se puede ejecutar el modelo en una RTX 4090 o RTX 3090 manteniendo los expertos en RAM del sistema. Adecuado para prototipado y asistentes personales sin coste de API.
- Servicio de inferencia en una sola GPU de 48 GB o superior: con el fichero de 21,71 GB cabe completo con contexto de 256K, lo que permite atender peticiones concurrentes con llama-server en un H100, RTX 6000 Ada o similar.
- Procesamiento de documentos largos en ingles o coreano: la ventana de hasta 256K tokens permite analizar contratos, informes o transcripciones extensas en una sola pasada, sin trocear el contenido.
- Asistente conversacional bilingue ingles-coreano: el modelo esta etiquetado para ambos idiomas y la cuantizacion reporta divergencia KL similar en los dos (0,080474 en ingles, 0,077846 en coreano), lo que indica un comportamiento equilibrado.
- Ejecucion en Apple Silicon: con Mac Studio M5 Max o Ultra (128-512 GB unificados) se puede servir el modelo con contexto completo usando llama.cpp con backend Metal, sin GPU dedicada.
- Fine-tuning ligero o evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv con puntuaciones de distintos publicadores, utiles para seleccionar la cuantizacion con mejor relacion tamano-calidad antes de desplegar.
- Entornos con requisitos de licencia permisiva: al ser MIT, se puede integrar en productos comerciales sin obligaciones de atribucion mas alla de conservar el aviso de licencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Q4_K_M (21,71 GB) |
|---|---|
| Divergencia KL media | 0,079160 |
| Top-1 agreement medio | 87,63% |
| Divergencia KL en ingles | 0,080474 |
| Top-1 agreement en ingles | 88,32% |
| Divergencia KL en coreano | 0,077846 |
| Top-1 agreement en coreano | 86,93% |

Nota: la actualizacion del 2026-12-06 menciona una version mejorada de Q4_K_M con divergencia KL media de 0,02986, pero la tabla principal del README mantiene los valores anteriores. No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,71 GB para el fichero Q4_K_M completo; con offload de expertos a RAM, la VRAM necesaria baja a lo que ocupen las capas densas y la cache KV, permitiendo ejecucion en 24 GB.
- GPU recomendadas segun el autor:
  - RTX 4090 / RTX 3090 (24 GB): offload con --n-cpu-moe 40, contexto 32K.
  - RTX 5090 (32 GB): modelo completo, contexto 128K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): modelo completo, contexto 256K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB): modelo completo, contexto 256K.
- Cabe en GPU consumer: si, en RTX 4090/3090 con offload, y en RTX 5090 sin offload.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior; backends CUDA, Metal y CPU. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tarea que permitan una comparativa rigurosa con modelos de la misma categoria. La informacion disponible solo permite comparar la cuantizacion de Xylolabs con otras cuantizaciones del mismo modelo base, a traves del fichero accuracy-by-size.csv y BENCHMARKS.md del repositorio, que no se incluyen en el material proporcionado.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B (Xylolabs GGUF) | 34,66B totales / 3B activos | hasta 256K | MIT | GGUF Q4_K_M |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La cuantizacion Q4_K_M introduce una divergencia KL media de 0,079160 y un top-1 agreement del 87,63% frente a BF16, lo que implica degradacion medible respecto al modelo original.
- Solo se publica una cuantizacion (Q4_K_M); no hay opciones de mayor precision (Q5, Q6, Q8) ni de menor tamano (Q3, Q2) en este repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- No se documentan sesgos conocidos, pero al no haber informacion sobre la composicion del dataset de entrenamiento no se puede descartar su presencia.
- La ejecucion con offload de expertos a RAM penaliza la latencia; el autor no publica cifras de throughput.
- El modelo base tiene 3B parametros activos, por lo que su capacidad efectiva por token es menor que la de un modelo denso de 35B, aunque el coste computacional tambien es menor.
- La licencia MIT permite uso comercial, pero conviene verificar la model card del modelo base por si existieran terminos adicionales no reflejados en esta conversion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Pagina del proyecto Ornith-1.5: https://ornith.ai/ornith_1_5.html
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF/blob/main/LICENSE
