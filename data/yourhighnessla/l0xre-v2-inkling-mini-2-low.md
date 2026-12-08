# YourHighnessLA/L0xRE-v2-Inkling-Mini-2-Low

## Resumen

L0xRE-v2-Inkling-Mini-2-Low es una cuantizacion extrema en formato GGUF del modelo base CaryPalmer/Kintsugi-Inkling-2-Mini, un derivado de Inkling-2-Mini con licencia Apache-2.0. Lo desarrolla el usuario YourHighnessLA y esta disenado especificamente para ejecutarse en el runtime propietario L0xRE BeeLLama Low, un fork de llama.cpp orientado a atencion dispersa (sparse attention) y contexto ultralargo. El objetivo es claro: hacer viable un modelo con ventana de contexto declarada de 1.048.576 tokens en GPUs de consumo con 12 GB de VRAM, algo imposible con cuantizaciones convencionales.

La propuesta tecnica combina tres piezas: un cuerpo de expertos comprimido a 2 y 3 bits (20 expertos a 2 bits y 28 a 3 bits, segun la model card), una tabla de embeddings de tokens en Q4_0 que se descarga a CPU, y un mapa disperso D-LSA (Dynamic Long Sparse Attention) que selecciona dinamicamente que bloques de atencion computar. El resultado es un fichero de aproximadamente 9,9 GB que, junto con un draft especulativo Q6_K de 418 MB y un proyector de vision Q8_0, cabe en una RTX 3060 de 12 GB con unos 11,3 GB de VRAM en uso.

Es relevante ahora porque demuestra un patron de despliegue para agentes de larga duracion en hardware asequible: decodificacion especulativa con verificacion en arbol, atencion dispersa configurable y offload selectivo de tensores. El modelo declara capacidades de razonamiento, tool calling y vision, aunque el idioma soportado oficialmente es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion dispersa D-LSA; derivado de Inkling-2-Mini |
| Parametros totales | 494.488.832 (segun safetensors del modelo base); el fichero GGUF cuantizado ocupa 9.918.529.952 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens configurados (cota superior; no garantiza que quepa completo en cualquier GPU) |
| Tipos de cuantizacion | Cuerpo de expertos a 2 y 3 bits (Escha W2: 20x2b / 28x3b), embeddings de tokens en Q4_0 offloaded a CPU, draft especulativo en Q6_K, proyector de vision en Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime L0xRE BeeLLama Low) |

## Arquitectura y entrenamiento

El modelo base es un derivado de Inkling-2-Mini, descrito en la model card como una arquitectura de mezcla de expertos con cuerpo de expertos Escha W2. La cuantizacion aplicada por YourHighnessLA mantiene 20 expertos a 2 bits y 28 expertos a 3 bits, con la cabeza de salida reajustada (refit) y la tabla de embeddings de tokens en Q4_0 descargada a CPU mediante `-ot token_embd.weight=CPU`. Sobre esta base se anade un mecanismo de atencion dispersa D-LSA gobernado por un mapa binario externo (`inkling2_dlsa_v5c_d256.bin`, 16,7 MB) que define que bloques de atencion se computan segun la posicion.

El runtime incorpora decodificacion especulativa con un draft DFlash2 en Q6_K y verificacion en arbol (`L0XRE_TREE_VERIFY`, `L0XRE_TREE_STOCHASTIC`, `L0XRE_GPU_STOCH_VERIFY`). La atencion dispersa se parametriza con un sink fijo de 18.432 tokens siempre atendidos, una ventana de 512 tokens, top-k de 24.576 durante prefill y 8.192 durante generacion, y cache dispersa de 32.768 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento configurable (`--reasoning auto`, `--reasoning-effort medium`, presupuesto de 8.192 tokens).
- Razonamiento multi-paso y sesiones de agente de larga duracion, con soporte explicito para mantener definiciones de herramientas dentro del sink.
- Tool calling y function calling, segun el pipeline de agente del runtime.
- Capacidades de vision mediante el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org, cargado bajo demanda y liberado tras cada peticion de imagen.
- Contexto ultralargo efectivo mediante atencion dispersa: hasta 1.048.576 tokens configurados, con acceso completo al sink y seleccion dispersa mas alla de 8.192 tokens.
- Decodificacion especulativa integrada para acelerar la generacion.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Agentes de codigo de larga duracion: el modelo puede mantener un system prompt y definiciones de herramientas dentro del sink de 18.432 tokens y operar sobre repositorios extensos gracias a la ventana de 1M tokens, con decodificacion especulativa que acelera la generacion de parches.
- Asistentes de escritorio con vision en GPUs de 12 GB: el proyector Q8_0 se carga bajo demanda y libera su VRAM tras cada imagen, lo que permite alternar entre tareas de texto y analisis de capturas sin recargar el modelo principal.
- Analisis de documentos muy largos en ingles: informes, expedientes o bases de codigo que superan ampliamente los 100K tokens se procesan con prefill disperso (medido en 2.450 tok/s a 90K en una RTX 4070 Ti).
- Automatizacion de soporte tecnico multi-turno: la cache dispersa de 32.768 tokens y el sink fijo permiten conversaciones largas sin que el modelo derive entre contextos, siempre que se mantenga `L0XRE_SPARSE_GEN_ANCHOR=0`.
- Evaluacion de modelos en hardware de consumo: sirve como banco de pruebas para tecnicas de cuantizacion extrema y atencion dispersa, con configuracion reproducible y hashes SHA-256 verificables.
- Despliegue en estaciones headless con RTX 3060: el perfil `inkling` del launcher v0.1.7.1 arranca el modelo con 11.339 de 12.288 MiB ocupados, adecuado para servicios internos de generacion de texto.

## Benchmarks y rendimiento

| Metrica | Hardware | Resultado |
|---|---|---|
| Club N/150 pass@1 (thinking medio) | RTX 4090, modelo V3 beta | 122/150 |
| Club N/150 pass@3 (thinking medio) | RTX 4090, modelo V3 beta | 129/150 |
| Club N/150 | RTX 4090, modelo final-polished | 125/150 |
| Throughput narrativo | RTX 4070 Ti 12 GB, Windows nativo | 110 tok/s |
| Throughput de codigo | RTX 4070 Ti 12 GB, Windows nativo | 178 tok/s |
| Prefill a 90K | RTX 4070 Ti 12 GB, Windows nativo | 2.450 tok/s |
| VRAM en reposo | RTX 3060 12 GB, headless | 11.339 / 12.288 MiB |
| VRAM pico con escritorio | RTX 4070 Ti 12 GB | 11.169 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de la tabla corresponden a la suite interna Club N/150 y a mediciones de campo del autor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,3 GB en reposo con el modelo final-polished, el draft Q6_K, el mapa v5c y el proyector Q8_0 en una RTX 3060 de 12 GB.
- GPU recomendadas: RTX 3060 12 GB (referencia validada), RTX 4070 Ti 12 GB (validada en Windows con escritorio), RTX 4090 (validada para benchmarks). No se han probado GPUs de 8 GB ni inferiores.
- Cabe en GPU de consumo de 12 GB; en equipos con escritorio activo se recomienda reducir el batch a `-b 512 -ub 512`, algo que el launcher v0.1.7.1 aplica automaticamente.
- Opciones de despliegue: exclusivamente el runtime L0xRE BeeLLama Low v0.1.7.1 (fork de llama.cpp con soporte de atencion dispersa). El autor advierte que conversiones de terceros con 82 tensores fallan en v0.1.7 con el error "wrong number of tensors; expected 82, got 81".
- Throughput medido: 110 tok/s en narrativa y 178 tok/s en codigo en RTX 4070 Ti; prefill de 2.450 tok/s a 90K tokens. No hay mediciones publicadas para RTX 3060 o RTX 4090.
- La ventana de 1.048.576 tokens es una cota superior configurada; el autor no garantiza que un contexto completo quepa o mantenga la misma velocidad en todas las GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| L0xRE-v2-Inkling-Mini-2-Low | 494,5 M (base) | 1.048.576 configurados | Apache-2.0 | GGUF en HF, runtime L0xRE | Cuantizacion 2/3 bits con atencion dispersa; solo ingles |
| CaryPalmer/Kintsugi-Inkling-2-Mini (base) | 494,5 M | no disponible | Apache-2.0 | HF | Modelo original sin cuantizar; requiere runtime estandar |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | Apache-2.0 | HF | Draft especulativo del que deriva el Q6_K incluido |
| Inkling-2-Mini-GGUF (ggml-org) | no disponible | no disponible | no disponible | HF | Proyecto de vision Q8_0 reutilizado por este modelo |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La cuantizacion a 2 y 3 bits introduce perdida de calidad frente al modelo base; el autor reajusta la cabeza de salida, pero no publica comparativas de perplejidad.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por la compresion extrema de pesos.
- La atencion dispersa depende de un mapa binario externo; usar el mapa incorrecto (`inkling2_dlsa_v3_d256.bin` en lugar de `v5c`) degrada el comportamiento.
- `L0XRE_SPARSE_GEN_ANCHOR` debe permanecer en 0; el valor 1 provoca deriva entre proyectos y herramientas en sesiones de agente largas.
- El system prompt y las definiciones de herramientas deben caber en el sink de 18.432 tokens; lo que exceda solo sera accesible mediante seleccion dispersa.
- Dependencia de un runtime propietario no estandar (L0xRE BeeLLama Low) y de una version concreta (v0.1.7.1); drafts de terceros con 82 tensores fallan en v0.1.7.
- La ventana de 1M tokens es una cota superior; el rendimiento y la viabilidad real dependen de la GPU y de la configuracion.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes derivados (draft y proyector).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-v2-Inkling-Mini-2-Low
- Modelo base: https://huggingface.co/CaryPalmer/Kintsugi-Inkling-2-Mini
- Draft original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Proyector de vision: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Runtime L0xRE BeeLLama Low: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low
- Releases del runtime: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low/releases
- Informe de campo en RTX 4070 Ti: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low/issues/40
