# PokeBench/Muse-Glimmer-1.5-30B-oQh-V3-MLX

## Resumen

Muse-Glimmer-1.5-30B-oQh-V3-MLX es una cuantizacion de 3 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario PokeBench. El backbone textual tiene 27,85B de parametros en arquitectura densa y el codificador de vision del modelo original ha sido eliminado en esta version, por lo que el artefacto es exclusivamente de generacion de texto. El modelo se distribuye como repositorio de 11,5 GB con pesos safetensors y la libreria MLX.

La relevancia de esta ficha radica en que demuestra que un modelo de casi 28B de parametros puede ejecutarse en un Mac de 16 GB de memoria unificada con perdida de precision minima: segun la model card del autor, conserva el 99,2 % de la exactitud del BF16 completo (865/970 frente a 872/970 en el conjunto combinado de MATH-320, MMLU-Pro-400 y MBPP-250) y alcanza entre 13,9 y 14,0 tokens por segundo en un M2 Pro de 16 GB. La cuantizacion combina GPTQ con rotaciones de Walsh-Hadamard sobre 256 bloques, una tecnica que permite reducir a 3 bits sin degradar de forma significativa tareas de matematicas y codigo.

No obstante, el propio autor advierte de que el modelo no cabe por defecto en un Mac M4 base de 16 GB con la aplicacion oMLX estandar, debido al limite de memoria Metal de 10,67 GB de macOS 15.6. Para ese escenario remite a una version alternativa de 9,9 GB (oQe V1) y a un lanzador propio que mapea a disco el tensor de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone textual de 27,85B parametros, 52 capas; codificador de vision eliminado) |
| Parametros totales | 27,85B en el backbone textual (recuento del modelo base, no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card cita pruebas con ventanas de 4K tokens) |
| Tipos de cuantizacion | MLX oQh v1 de 3 bits (309 modulos nativos oQh, 0 % de pesos en 2 bits), GPTQ con Hessian en BF16 y rotaciones Walsh-Hadamard de 256 bloques |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,85B de parametros con 52 capas y un backbone textual en el que se apoya esta cuantizacion. El proceso de cuantizacion, documentado por el autor, aplica GPTQ con informacion de segundo orden (Hessian en BF16) sobre rotaciones firmadas de Walsh-Hadamard de 256 bloques, generando 309 modulos oQh v1 nativos distribuidos en las 52 capas. La cuantizacion se construyo con oMLX v0.8.10.dev1 y mlx 0.33.0, y ningun modulo queda en 2 bits, lo que el autor denomina "Zero 2-Bit".

El autor no proporciona datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card unicamente describe el proceso de cuantizacion y las optimizaciones de inferencia anadidas: el mapeo a disco del tensor `embed_tokens` (0 MB en GPU/RAM) y un drafter `ContextCopyOnlyDrafter` de 0 RAM para decodificacion especulativa, ademas de una cache KV paginada en SSD que reduce el coste de los turnos posteriores en conversaciones largas.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento matematico de nivel avanzado: 308/320 en MATH-320 y 115/120 en MATH nivel 4-5 segun las pruebas del autor.
- Generacion y edicion de codigo: 244/250 en MBPP-250.
- Conocimiento general y dominio tecnico: 313/400 en MMLU-Pro-400.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` (la model card cita `reasoning_effort=low` para los benchmarks).
- Edicion de codigo sobre contexto existente, con velocidades superiores a la generacion desde cero (18,8-19,6 tokens por segundo frente a 13,3-13,7).
- Conversaciones multiturno con ventana larga (probado con 4K tokens) y cache KV paginada en SSD.
- No dispone de capacidades de vision: el codificador de vision del modelo base fue eliminado en esta version.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo edita codigo existente a 18,8-19,6 tokens por segundo con 244/250 en MBPP-250, lo que permite integrarlo en flujos de trabajo individuales sin conexion a servicios en la nube. Es adecuado porque la cuantizacion conserva el 99,2 % de la precision BF16 en tareas de codigo.
- Resolucion de problemas matematicos en local: con 308/320 en MATH-320 y 115/120 en MATH nivel 4-5, sirve para asistencia en ejercicios de nivel universitario en equipos de 16 GB, donde un modelo de 56 GB en BF16 no cabria.
- Chat multiturno sobre documentos largos: la cache KV paginada en SSD permite procesar 4.000 tokens en un turno inicial de 52,15 s y responder los turnos siguientes en 1,17 s y 1,58 s, lo que lo hace adecuado para conversaciones de seguimiento sobre textos extensos.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica un conjunto de 970 preguntas con semillas identicas por pregunta, util para investigar el efecto de GPTQ con rotaciones Hadamard a 3 bits frente a GGUF oQ y otras metodologias.
- Entorno de investigacion sin GPU dedicada: al ejecutarse con la libreria MLX sobre memoria unificada, permite trabajar con un modelo de casi 28B de parametros en portatiles Apple sin tarjeta grafica ni administrador (`sin sudo`).
- Aprendizaje y experimentacion en cuantizacion de modelos: el repositorio incluye un lanzador y un drafter de codigo abierto que sirven como referencia tecnica para reproducir la puesta en marcha en 16 GB.

## Benchmarks y rendimiento

Conjuntos de 970 preguntas (MATH-320, MMLU-Pro-400 y MBPP-250), con muestreo recomendado por Meta (`temperature=1.0, top_p=0.95, top_k=64, reasoning_effort=low`) y semillas identicas por pregunta:

| Modelo | Formato | MATH-320 | MMLU-400 | MBPP-250 | Total / 970 | vs BF16 | Velocidad en M2 Pro de 16 GB |
|---|---|---:|---:|---:|---:|---:|---|
| Full BF16 (Muse-Glimmer-1.5-30B) | BF16 (56 GB) | 308/320 | 319/400 | 245/250 | 872 (89,9 %) | 100,0 % | No aplicable (56 GB) |
| Muse-Glimmer-1.5-30B-oQh-V3-MLX (este repo) | MLX oQh v1 (0 % 2b) | 308/320 | 313/400 | 244/250 | 865 (89,2 %) | 99,2 % | 13,9-14,0 tok/s (18,8-19,6 en edicion), 0 OOM |
| oracomputing Ora-3.1bpw | GGUF (10,74 GB) | 305/320 | 315/400 | 245/250 | 865 (89,2 %) | 99,2 % | 8,6 tok/s en solitario (DFlash-2: OOM de Metal) |
| oracomputing Ora-2.5bpw | GGUF (8,88 GB) | 303/320 | 310/400 | 240/250 | 853 (87,9 %) | 97,8 % | 8,5 solo / 11,0-11,6 con DFlash de 1,9 GB |
| magnitudedev IQ3_XXS | GGUF (10,51 GiB) | 290/320 | 307/400 | 246/250 | 843 (86,9 %) | 96,7 % | 9,6 tok/s |
| ISTA-DASLab GSQ-RCO IQ2_XS | GGUF (10,99 GB) | 292/320 | 310/400 | 236/250 | 838 (86,4 %) | 96,1 % | 8,0 tok/s (en M4) |
| PokeBench Muse-Glimmer-1.5-30B-oQe-9.2G-MLX (V1) | MLX oQe (117 modulos 2b) | 257/320 | 294/400 | 228/250 | 779 (80,3 %) | 89,3 % | ~14,8 tok/s en solitario |

Telemetria del autor en un M2 Pro de 16 GB con oMLX 0.8.10.dev1 y mlx 0.33.0:

| Metrica | Valor |
|---|---|
| Memoria en disco | 10,67 GiB (10,01 GiB en GPU sin `embed_tokens` mapeado) |
| Memoria cargada | 10,32 GB |
| Pico de `phys_footprint` | 11,4 GB |
| OOM | Falso |
| Decodificacion voraz, agregada | 13,9 tok/s con drafter frente a 12,7 tok/s en solitario (+9,4 %) |
| Decodificacion con `t=1.0`, agregada | 14,0 tok/s frente a 12,4 tok/s (+12,9 %) |
| Edicion de codigo con drafter | 18,78 tok/s (voraz) y 15,67-19,56 tok/s (`t=1.0`) |
| Chat multiturno de 4K tokens | 52,15 s en frio (3.996 tok) a 1,17 s en el segundo turno y 1,58 s en el tercero |

Las mediciones se tomaron con tres renderizadores de iOS Simulator activos en la GPU; el autor indica que en un Mac en reposo la velocidad en solitario es de ~14,8 tok/s y las ediciones alcanzan ~21-25 tok/s.

## Requisitos de hardware

- Almacenamiento: 11,5 GB para el repositorio completo; el autor indica 10,67 GiB en disco con `embed_tokens` mapeado a disco.
- Memoria: el autor reporta 10,32 GB cargados y un pico de 11,4 GB de `phys_footprint` en un Mac M2 Pro de 16 GB con limite Metal por defecto de 11,84 GiB.
- Mac de 24 GB o superior: la aplicacion oMLX estandar carga el modelo sin parches.
- Mac de 16 GB (M2 Pro): requiere el lanzador `VibeCodyH/glimmer15-16gb-mac` (`./serve.sh`), que mapea a disco `embed_tokens`, y unos 12 GB de margen Metal; en macOS 15.6 puede ser necesario subir `iogpu.wired_limit_mb`.
- Mac M4 base de 16 GB con oMLX estandar: no cabe. El limite Metal de 10,67 GB de macOS 15.6 se supera con 10,9 GB cargados y 11,2 GB de estimacion de guarda. El autor recomienda para ese caso la version `PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX` de 9,9 GB con la guarda de memoria de oMLX desactivada, verificada por terceros a 10,4 tok/s, 30/30 prompts y 6/6 needles.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato MLX esta orientado a silicio de Apple y no hay datos de despliegue en CUDA.
- Opciones de despliegue: oMLX v0.8.10.dev1 con mlx 0.33.0, y el lanzador `VibeCodyH/glimmer15-16gb-mac`. No hay informacion sobre llama.cpp, Ollama, vLLM o TGI para este formato.
- Latencia y rendimiento: 13,9-14,0 tok/s en decodificacion y 18,8-19,6 tok/s en ediciones de codigo en un M2 Pro de 16 GB; el prompt de 4.000 tokens tarda 52,15 s en frio y los turnos siguientes 1,17-1,58 s.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Formato | Exactitud en el conjunto de 970 | Velocidad en Mac de 16 GB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQh-V3-MLX | Backbone de 27,85B, 11,5 GB | MLX oQh v1 | 865/970 (89,2 %) | 13,9-14,0 tok/s | apache-2.0 | Hugging Face, 141 descargas y 2 likes |
| Muse-Glimmer-1.5-30B (BF16) | Backbone de 27,85B, 56 GB | BF16 | 872/970 (89,9 %) | No ejecutable en 16 GB | apache-2.0 (segun el derivado) | Hugging Face |
| oracomputing Ora-3.1bpw | 10,74 GB | GGUF | 865/970 (89,2 %) | 8,6 tok/s | No disponible | Listado en el leaderboard Local LLM de Ora Computing (puesto 7) |
| oracomputing Ora-2.5bpw | 8,88 GB | GGUF | 853/970 (87,9 %) | 8,5 tok/s en solitario | No disponible | Listado en el leaderboard Local LLM de Ora Computing (puesto 15) |
| PokeBench Muse-Glimmer-1.5-30B-oQe-9.2G-MLX (V1) | 9,9 GB | MLX oQe | 779/970 (80,3 %) | ~14,8 tok/s en solitario | apache-2.0 | Hugging Face |

El autor destaca que V3 iguala al Ora 3.1bpw en exactitud exacta mientras es un 62 % mas rapido en el conjunto global y 2,2 veces mas rapido en ediciones de codigo, y que supera al Ora 2.5bpw en 12 puntos de exactitud y un 20-27 % en velocidad sin un drafter de 1,9 GB en memoria.

## Limitaciones y advertencias

- No cabe en un Mac M4 base de 16 GB con la aplicacion oMLX estandar bajo macOS 15.6: el pico de memoria supera el limite Metal de 10,67 GB. Requiere el lanzador con mapeo a disco y, en su caso, ajustar `iogpu.wired_limit_mb`, o bien emplear la version de 9,9 GB.
- El modelo ha perdido el codificador de vision del modelo base, por lo que no procesa imagenes.
- No hay datos publicados sobre sesgos, idiomas soportados ni comportamiento fuera del ingles.
- Riesgo de alucinacion: no se han documentado evaluaciones de veracidad ni de calibracion; las demos se restringen a matematicas, conocimiento profesional y codigo, donde los benchmarks tienen respuesta verificable.
- La cuantizacion penaliza mas el conocimiento general (MMLU-400 pasa de 319/400 a 313/400) que las matematicas (empate exacto en 308/320).
- Las mediciones de velocidad del autor se hicieron con tres renderizadores de iOS Simulator activos en la GPU; no son cifras de un equipo en reposo.
- Los benchmarks son autoinformados por el autor salvo la verificacion independiente de la version V1 en un M4 base citada en la model card.
- El recuento de parametros (27,85B) procede de la model card y no ha sido verificado; no debe derivarse de el el tamaño real de los pesos en disco.
- Licencia apache-2.0: no presenta restricciones conocidas de uso comercial, pero conviene verificar las condiciones del modelo base antes de redistribuir.
- El repositorio es dependiente de versiones muy concretas (oMLX v0.8.10.dev1 y mlx 0.33.0) y de un lanzador externo; la compatibilidad con versiones futuras de MLX no esta garantizada.
- Uso muy bajo en la comunidad: 141 descargas y 2 likes en el momento de la consulta, por lo que hay poca validacion independiente.

## Enlaces

- [PokeBench/Muse-Glimmer-1.5-30B-oQh-V3-MLX en Hugging Face](https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-oQh-V3-MLX)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Lanzador VibeCodyH/glimmer15-16gb-mac](https://github.com/VibeCodyH/glimmer15-16gb-mac)
- [Release oMLX v0.8.10.dev1](https://github.com/jundot/omlx/releases/tag/v0.8.10.dev1)
- [Version alternativa PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX](https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX)
- [Perfil de @ModelTestLab en X (verificacion independiente en M4 base)](https://x.com/ModelTestLab)
