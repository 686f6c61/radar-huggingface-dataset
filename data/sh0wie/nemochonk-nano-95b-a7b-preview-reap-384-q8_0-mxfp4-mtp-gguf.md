# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q8_0-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q8_0-MXFP4-MTP-GGUF es una cuantizacion GGUF podada del modelo MoE Mistral 5 Nano (NemoChonk-95B-A7B), publicada por el usuario sh0wie. Aplica la tecnica REAP (pruning de expertos por uso real) para reducir de 512 a 384 los expertos MXFP4 por capa, manteniendo intactos los tensores supervivientes en 4 bits nativos y un tronco denso en Q8_0. El resultado pesa 39,8 GiB, lo que permite ejecutarlo en Macs de 48 GB de RAM unificada con llama.cpp.

El modelo base es un Mixture-of-Experts de 95B parametros totales con 7B activos por token (de ahi A7B) y 10 expertos activos por token. La poda reduce el peso en memoria sin alterar el computo activo por token, de modo que la velocidad de generacion en un solo flujo se mantiene practicamente igual que en la version completa de 512 expertos. Incluye pesos MTP (multi-token prediction) para decodificacion especulativa integrada y esta orientado a inferencia local en Apple Silicon, con soporte de contexto largo.

Es relevante porque demuestra una via practica para servir modelos MoE de gran tamano en hardware de consumo: la poda selectiva de expertos poco usados reduce el espacio en disco y en RAM con una perdida de fidelidad medida (92,28 % de acuerdo de tokens frente al modelo completo) y sin re-cuantizar los expertos supervivientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con pesos MTP integrados |
| Parametros totales | 95B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | 7B (A7B), 10 expertos activos por token |
| Longitud de contexto | No disponible de forma explicita; el autor reporta pruebas de 64K a 512K tokens en el runtime chonkmetal |
| Tipos de cuantizacion | GGUF Q8_0 en tronco denso + expertos MXFP4 nativos de 4 bits |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95B parametros totales y 7B activos, en el que cada token activa 10 expertos de un total de 512 por capa. Los expertos estan almacenados en formato MXFP4 nativo de 4 bits, y el tronco denso se ha cuantizado a Q8_0. La variante REAP-384 conserva 384 de los 512 expertos por capa, seleccionados a partir de un perfilado de uso real sobre 768.758 tokens de sesiones de programacion multi-turno (Rust, Python, TypeScript, C++/Metal, shell, diffs y llamadas a herramientas).

El proceso de construccion elimina los expertos menos usados y copia byte a byte los tensores MXFP4 supervivientes sin re-cuantizacion, con lo que se preserva la precision original de los expertos retenidos. Los pesos de los routers se reajustan ligeramente (sin coste adicional de tamano) para que los expertos restantes compensen a los eliminados. La validacion se realizo sobre 64 trazas de codigo de 13 repositorios no vistos, midiendo acuerdo de tokens, divergencia KL y sondas de codigo. El modelo incluye pesos MTP (multi-token prediction) para decodificacion especulativa, con un bloque `blk.40` embebido.

## Capacidades

- Generacion de texto conversacional multi-turno en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y programacion: el autor reporta 3/4 sondas de codigo superadas frente al modelo completo.
- Decodificacion especulativa integrada mediante MTP, con una tasa de aceptacion MTP-3 de 2,34x.
- Soporte de tool calling y sesiones de agentes con llamadas a herramientas, segun el perfilado de datos de entrenamiento del modelo base.
- Contexto largo: el autor reporta 12/12 de recuperacion multi-needle exacta entre 64K y 512K tokens en el runtime chonkmetal.
- Compatibilidad con llama.cpp mediante el PR #35025, con un parche `adaptive-mtp.patch` para servir en paralelo multiples slots.
- Capacidad de ejecucion en Apple Silicon con Metal y ANE (via chonkmetal) y en CPU/GPU generica con llama.cpp.

## Casos de uso

- Asistente de programacion local en Mac de 48 GB: el modelo cabe en ~43,3 GB de RAM residente y ofrece 57,4 tok/s en llama.cpp con MTP-3, suficiente para autocompletado, edicion de codigo y refactorizacion en un flujo interactivo sin depender de la nube.
- Servidor multi-slot en una estacion de trabajo: con el parche `adaptive-mtp.patch`, llama.cpp alcanza 76,8 tok/s con 4 lanes y 100,4 tok/s con 8 lanes, lo que permite atender varias peticiones concurrentes de un equipo pequeno.
- Analisis de repositorios con contexto largo: la recuperacion exacta de 64K a 512K tokens permite cargar ficheros completos o varios modulos de un proyecto y hacer preguntas sobre ellos sin trocear el contexto.
- Atencion al cliente multilingue: los 10 idiomas soportados y el formato conversacional permiten gestionar dialogos multi-turno en espanol, frances, aleman, portugues, italiano, japones, coreano, ruso y chino con un unico despliegue.
- Generacion y revision de codigo en pipelines de CI/CD: el soporte de tool calling y la capacidad de razonamiento permiten integrar el modelo como paso de revision de diffs o generacion de parches dentro de un flujo automatizado.
- Prototipado de agentes con llamadas a herramientas: el modelo puede encadenar pasos de razonamiento y ejecutar funciones externas, util para construir asistentes que consultan APIs o bases de datos locales.
- Inferencia en entornos con memoria limitada: al reducir el peso de 51,4 GiB (512 expertos) a 39,8 GiB, se puede desplegar en equipos que antes no soportaban el modelo completo, manteniendo el mismo computo activo por token.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas internas de fidelidad y velocidad frente al modelo completo de 512 expertos:

| Metrica | REAP-384 | REAP-448 | Full 512 |
|---|---:|---:|---:|
| Tamano GGUF | 39,8 GiB | 45,6 GiB | 51,4 GiB |
| RAM minima Mac | 48 GB | 64 GB | 64 GB |
| Acuerdo de tokens vs stock | 92,3 % | 94,8 % | 100,0 % |
| Sondas de codigo | 3/4 | 4/4 | 4/4 |
| Aceptacion MTP-3 | 2,34x | 2,10x | 2,40x |

Divergencia KL de REAP-384 frente al modelo completo: 0,0329.

Velocidad de referencia en Apple M4 Max (128 GB, 546 GB/s), configuracion `temperature=0`, `reasoning_effort=low`, `--no-cache`:

| Runtime | Formato | Codigo solo (mediana 4 sondas) | 4 lanes | 8 lanes | Prefill en frio (3,6K a 28K) |
|---|---|---:|---:|---:|---:|
| chonkmetal (lossless) | Q4 MLX + MTP-3 | 122,6 tok/s (pico 135,6) | 259,3 tok/s | 290,4 tok/s | 1.038 a 1.087 tok/s |
| chonkmetal (`--turbo`) | Q4 MLX + SafeHighK | 138,8 tok/s (pico 153,8) | 246,7 tok/s | 308,4 tok/s | 1.038 a 1.087 tok/s |
| oMLX v0.8.8 | Q4 MLX + Lightning MTP | 100,7 tok/s | 118,6 tok/s | 171,2 tok/s | 622 a 683 tok/s |
| llama.cpp | Q8_0 GGUF + MTP-3 | 57,4 tok/s | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

Nota: las cifras de chonkmetal y oMLX corresponden a builds Q4 MLX del modelo completo; solo la fila de llama.cpp corresponde a este GGUF Q8_0.

## Requisitos de hardware

- VRAM/RAM estimada: ~43,3 GB residentes en Mac de 48 GB de RAM unificada; el repo ocupa 39,8 GiB en disco. En GPUs dedicadas, el peso Q8_0 mas expertos MXFP4 exige al menos ~40 GB de VRAM mas el espacio de KV cache.
- GPUs recomendadas: Apple Silicon con 48 GB o mas (M4 Max 128 GB es la referencia del autor); en el ecosistema CUDA/NVIDIA no hay datos publicados, pero por tamano encajaria en A100 80 GB o H100 80 GB, no en RTX 4090 (24 GB).
- Cabe en GPU de consumo: no en RTX 4090 ni similares de 24 GB; si en Macs de 48 GB o superiores.
- Opciones de despliegue: llama.cpp (PR #35025) con `llama-server`; chonkmetal para Apple Silicon con decodificacion MTP; oMLX v0.8.8 como alternativa MLX. No hay soporte documentado para vLLM ni TGI en esta ficha.
- Latencia y throughput: 57,4 tok/s en un solo flujo con llama.cpp Q8_0 + MTP-3; 76,8 tok/s con 4 lanes y 100,4 tok/s con 8 lanes; prefill en frio de ~310 tok/s. Con chonkmetal sobre Q4 MLX se alcanzan 122,6 tok/s en un flujo y hasta 290,4 tok/s con 8 lanes.
- Configuracion recomendada: `--ctx-size 32768`, `--batch-size 2048`, `--ubatch-size 512`, `--flash-attn on`, `--spec-type draft-mtp --draft-max 3 --spec-p-min 0.0` y `--kv-unified` desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| REAP-384 (este) | 95B totales / 7B activos (384 expertos) | Hasta 512K reportado en chonkmetal | Mistral 5 Ecosystem Open-Weight | GGUF Q8_0 + MXFP4 | Hugging Face, 1.884 descargas |
| REAP-448 | 95B totales / 7B activos (448 expertos) | Igual que el base | Mistral 5 Ecosystem Open-Weight | GGUF Q8_0 + MXFP4 | Hugging Face |
| Full 512 (sin podar) | 95B totales / 7B activos (512 expertos) | Igual que el base | Mistral 5 Ecosystem Open-Weight | GGUF Q8_0 + MXFP4 | Hugging Face |
| Mistral 5 Nano base (BF16) | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | BF16 | Hugging Face (mistralai) |

No se dispone de datos comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos introduce perdida de fidelidad: 92,28 % de acuerdo de tokens y KL 0,0329 frente al modelo completo, con 3/4 sondas de codigo superadas frente a 4/4 del modelo sin podar.
- El recuento de parametros (95B totales, 7B activos) procede del nombre del modelo y no ha sido verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" e impone condiciones; es necesario revisar LICENSE.md antes de cualquier uso comercial. La atribucion requerida es "2026 - Mistral".
- El modelo esta orientado a inferencia en llama.cpp y Apple Silicon; no hay soporte documentado para vLLM, TGI ni despliegues CUDA a gran escala.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 7B activos, la profundidad de razonamiento es limitada frente a modelos densos de mayor tamano activo.
- La longitud de contexto no se especifica de forma oficial; las cifras de 64K a 512K proceden de pruebas del autor en un runtime concreto (chonkmetal) y no garantizan el mismo comportamiento en llama.cpp.
- El autor advierte de que con llama.cpp es necesario pasar `--spec-p-min 0.0` (el valor por defecto 0.75 descarta casi la mitad de los borradores MTP validos) y mantener `--kv-unified` desactivado.
- La cuantizacion Q8_0 del tronco denso y los expertos MXFP4 nativos pueden no ser compatibles con todas las versiones de llama.cpp; se requiere el PR #35025 o posterior.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q8_0-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion completa de builds: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- Build sin podar (Full 512): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-MTP-GGUF
- Build REAP-448: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q8_0-MXFP4-MTP-GGUF
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35025
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
