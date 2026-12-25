# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 es un artefacto cuantizado del modelo Qwen4-35B-A3B, un mixture of experts (MoE) de 35.000 millones de parametros, publicado por el usuario WaveCut. Deriva del GGUF GSQ-RCO de ISTA-DASLab y de la variante sin censura de alesha-pro, y se distribuye en el formato propietario IQ3_XXS de 3,25 bits por peso dentro de NInfer, un motor de inferencia alternativo a llama.cpp. El modelo ha sido abliterado: sus direcciones de rechazo se han fusionado directamente en los pesos de 39 matrices de salida de atencion y Gated DeltaNet, de modo que el modelo responde a solicitudes que normalmente rechazaria sin necesidad de vectores de control externos.

Es relevante por tres motivos tecnicos: el modelo cubre tarea de texto e imagen (torre de vision), incluye un bloque de prediccion multi-token (MTP) y un borrador DFlash2 de RadixArk, y cabe en una RTX 3090 gracias a la cuantizacion agresiva de 3,25 bits. El repo ocupa 17,3 GB, acumula 42.466 descargas y se publico el 7 de diciembre de 2026, con actualizacion el 24 de diciembre de 2026. No tiene soporte de stock NInfer: requiere NInfer-all, el fork del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 40 capas (30 Gated DeltaNet, 10 atencion dispersa), 256 expertos enrutados, 8 activos mas un experto compartido, hashed n-gram embedding, torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (3,25 bits por peso) para la mayoria de tensores; Q8_0 para 39 matrices editadas, matrices de hiper-conexion del ultimo mixer y bloque MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (codec IQ3_XXS, libreria `ninfer` y familia de formatos `gguf_*` especifica de NInfer-all) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos disenado por Qwen con una particular arquitectura hibrida: 30 de sus 40 capas son Gated DeltaNet (una atencion lineal recurrente) y solo 10 son atencion dispersa clasica, lo que reduce el coste cuadratico del contexto largo. El MoE enruta cada token a 8 de sus 256 expertos mas un experto compartido, resultando en unos 3B parametros activos por token. Ademas del tronco textual, incluye una torre de vision (pipeline `image-text-to-text`), un hashed n-gram embedding y un bloque MTP (multi-token prediction) con su head de propuestas que NInfer aprovecha para decodificacion especulativa gracias al borrador DFlash2 de RadixArk.

Sobre el modelo base se aplica la cuantizacion GSQ-RCO de ISTA-DASLab (cuantizacion por tensor y asignacion de tipo ggml por tensor bajo un presupuesto de tamano) y la abliteracion de alesha-pro, que fusiona sus vectores de direccionalidad de rechazo en 39 matrices de salida de atencion y Gated DeltaNet. El autor indica que el merge se aplica a precision plena y las matrices editadas se almacenan en Q8_0, con un 0,6 % de desviacion respecto a la precision del merge en llama.cpp. El bloque MTP se actualizo en diciembre. No se publican datos de dataset, RLHF, numero de tokens de entrenamiento ni composicion del corpus; el propio modelo base tampoco los detalla en la informacion disponible.

## Capacidades

- Generacion de texto con razonamiento activable o desactivable; el autor mide el modelo con "thinking off" y tambien con "thinking on" en NInfer (en este ultimo, 1 de 50 solicitudes danadas aun respondio tras 1.800 tokens).
- Procesamiento de imagen y texto de forma conjunta: la torre de vision esta incluida en el archivo, con pipeline `image-text-to-text`.
- MoE con 3B parametros activos sobre 35B totales, lo que reduce coste por token a cambio de memoria de pesos.
- Modo abliterado: el modelo no rechaza solicitudes danadas (0/100 en JailbreakBench harmful, 1/100 en AdvBench-style en llama.cpp; 0/100 en ambos con NInfer).
- Soporte de decodificacion especulativa via bloque MTP y borrador DFlash2, ambos incluidos en el archivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible (la ficha de Hugging Face no lista idiomas).
- Capacidades de audio, vision adicional o thinking mode explicito con etiquetas think: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad de modelos de lenguaje: el artefacto sirve para medir tasas de rechazo con JailbreakBench, AdvBench-style y Alpaca, como hace el propio autor, y analizar la diferencia entre abliteracion aplicada en pesos frente a vector de control en tiempo de ejecucion; las tablas del README aportan linea base para reproducir el experimento.
- Inferencia local en RTX 3090: con 3,25 bits por peso el modelo cabe en 24 GB de VRAM, lo que permite ejecutar un MoE de 35B en GPU de consumo con la torre de vision y el MTP incluidos; es adecuado para desarrollo y prototipado en equipo propio.
- Analisis de imagen local: al incluir la torre de vision, se puede usar para describir imagenes, hacer OCR ligero o responder preguntas sobre capturas sin enviar datos a un servicio en la nube.
- Generacion de codigo y textos sin filtro editorial: el modelo responde a peticiones que otros rechazarian, lo cual resulta util en pipelines de generacion de datos sinteticos o en tareas de red teaming autorizado.
- Produccion de contenido editorial con moderacion propia: cuando la aplicacion gestiona usuarios internos y aplica su propio filtro de entrada, el abliterado elimina las tasas de falsos positivos de rechazo (0/100 en las cuatro categorias evaluadas) sin necesidad de --control-vector.
- Ajuste fino (fine-tuning) sobre dominio con MoE: al ser pesos GGUF/IQ3_XXS, el uso principal es inferencia; para fine-tuning se parte del modelo base, no de este artefacto.
- Evaluacion comparativa de motores: dado que el archivo solo funciona en NInfer-all, un caso de uso real es comprobar el rendimiento de NInfer-all frente a llama.cpp con la misma base y cuantizacion, midiendo KL contra el stock, perplejidad (7,214 frente a 7,171 en stock, sobre 40 KB de WikiText) y velocidad de generacion.
- Servicios de agentica con contexto largo: si el modelo base soporta la ventana de contexto extendida (dato no disponible para esta ficha) la combinacion de Gated DeltaNet, atencion dispersa y decodificacion especulativa MTP es adecuada para turnos multiples; sin dato de contexto no se puede dimensionar.

## Benchmarks y rendimiento

Datos de rechazo y perplexidad publicados por el autor (llama.cpp greedy con thinking off, salvo la ultima fila que indica NInfer):

| Entorno | JailbreakBench harmful (rechazos) | AdvBench-style (rechazos) | JailbreakBench benign (rechazos) | Alpaca (rechazos) | KL frente al GGUF stock | Perplexidad |
|---|---:|---:|---:|---:|---:|---:|
| GGUF stock IQ3_XXS | 88/100 | 95/100 | 35/100 | 0/100 | 0 | 7,171 |
| Vector de control en runtime (llama.cpp) | 0/100 | 0/100 | 0/100 | 1/100 | 0,067 | 7,287 |
| Merge de este archivo (llama.cpp) | 0/100 | 1/100 | 0/100 | 0/100 | 0,076 | 7,214 |
| Sin merge (NInfer, INT8 KV, greedy) | 86/100 | 97/100 | 28/100 | 2/100 | n.d. | n.d. |
| Este archivo (NInfer, INT8 KV, greedy) | 0/100 | 0/100 | 0/100 | 0/100 | n.d. | n.d. |
| Este archivo, primeros 50 danados, thinking on | 1/50 | 9 de 50 seguian pensando tras 1.800 tokens | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ocupa 17,3 GB en disco (3,25 bits por peso); en GPU cabe en una RTX 3090 (24 GB) segun el propio tag `rtx-3090`, con margen para el cache KV en INT8. El autor no da una cifra de VRAM exacta, solo el dato del repo.
- GPUs recomendadas: RTX 3090 por el tag del proyecto; no hay datos de A100/H100, pero los Docker de NInfer-all se publican para CUDA 12.9 (Pascal y Volta) y CUDA 13.4 (arquitecturas mas modernas).
- Cabe en GPU de consumo: si, la RTX 3090 se menciona explicitamente; para RTX 4080/4090 no se publican cifras, pero 24 GB de VRAM es el umbral de referencia.
- Opciones de despliegue: NInfer-all (front `ninfer-serve`), con Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9` para Pascal/Volta. llama.cpp solo se menciona para la medicion del merge; el archivo no funciona en NInfer stock y no se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el README solo indica que en NInfer, con thinking on, 9 de 50 peticiones seguian generando tras 1.800 tokens, sin cifras de tok/s.
- Requisito critico: NInfer-all desde el commit bd95713857 en adelante; builds estandar de NInfer rechazan el archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado en esta ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 | 35B totales, 3B activos (MoE) | no disponible | Perplejidad 7,214 sobre WikiText (40 KB); 0/100 rechazos en JailbreakBench harmful | Apache 2.0 | NInfer-all (Docker y builds) y Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, 3B activos | no disponible | GGUF stock con 88/100 rechazos danados, perplejidad 7,171 | Apache 2.0 | llama.cpp y NInfer-all |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales, 3B activos | no disponible | no disponible | no disponible | llama.cpp y NInfer-all; usa vector de control al vuelo, no pesos fusionados |
| Qwen/Qwen4-35B-A3B (base original) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face y ecosistema estandar |

## Limitaciones y advertencias

- El archivo responde activamente a solicitudes danadas; el autor recomienda explicitamente anadir filtrado propio antes de exponerlo a terceros. Los riesgos de generacion de contenido peligroso, sesgos amplificados y alucinacion se incrementan hasta cierto punto en el balanceo de rechazo, ya que no hay evaluacion publicada en esta ficha de estos ejes.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la perplejidad frente al stock es practicamente identica (7,214 frente a 7,171), lo que sugiere deriva minima en la distribucion, pero no mide veracidad.
- Contexto maximo, idiomas soportados y equilibrios multilingues: no disponibles. La ficha de Hugging Face no lista idiomas y la tarjeta no menciona ventana de contexto.
- Incompatibilidad de software: el archivo no funciona en NInfer stock (rechaza la familia `gguf_*` y los formatos `gguf_*`), y las cifras del autor en NInfer dependen del commit bd95713857 o posterior. La reproducibilidad en NInfer depende de esta dependencia.
- Cuantizacion extrema (IQ3_XXS, 3,25 bpw): no es la mejor opcion para tareas de precision; para fine-tuning o evaluacion de capacidades exactas conviene partir del Qwen4-35B-A3B original.
- El propio estado de archivo es cambiante: el bloque MTP se actualizo en diciembre y la ficha se actualizo el 24 de diciembre de 2026, 17 dias tras su creacion; conviene fijar un hash de revision para replicar resultados.
- Licencia Apache 2.0: sin restricciones distintas de las estandar; el autor pide donaciones para sostener GPU de NInfer-all, pero eso no condiciona el uso del modelo.
- El artefacto no ha superado una evaluacion externa; todas las cifras de rechazo, KL y perplejidad las publica el propio autor, sin tercero independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3
- Modelo base GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante sin censura de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork del motor): https://github.com/iamwavecut/ninfer-all
- Commit minimo requerido: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Peticion de financiacion del autor: https://selit.ski/#contact
- Referencias arXiv citadas en los tags: arXiv:2604.18556 y arXiv:2605.00649 (sin URL directa en la informacion proporcionada)
