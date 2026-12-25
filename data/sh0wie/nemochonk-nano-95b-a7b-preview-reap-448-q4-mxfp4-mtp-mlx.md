# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX es una build podada y cuantizada en MLX del modelo MoE Mistral 5 Nano (NemoChonk-95B-A7B-Preview), publicada por el usuario sh0wie para ejecucion en Apple Silicon. El modelo base es un transformer de mezcla de expertos propiedad de Mistral AI con 28 capas MoE y una capa MTP (multi-token prediction) integrada; esta variante conserva 448 de los 512 expertos nativos MXFP4 por capa de forma uniforme, aplicando la tecnica REAP de poda guiada por uso real.

El problema que resuelve es el consumo de memoria en equipos Apple de 64 GB: la poda reduce el tamano de descarga a 43,2 GiB (5,8 GiB menos que la build Q4 completa y 16,6 GiB menos que BF16) manteniendo una tasa de coincidencia de tokens del 94,78 % respecto al modelo sin podar, con divergencia KL de 0,0152 y 4/4 pruebas de codigo superadas. Es relevante porque demuestra que se puede mantener el rendimiento practico de un MoE grande en hardware de consumo con memoria unificada, sin recuantizar los tensores de expertos supervivientes.

Los expertos activos por token se mantienen en 10 (aproximadamente 3,6 GB de pesos activos por token en Q4 MLX), por lo que la velocidad por secuencia unica iguala a la build completa. El repositorio ocupa 92,7 GB y acumula 609 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE + capa MTP), inferencia MLX para Apple Silicon |
| Parametros totales | no disponible con cifra verificada; el recuento de parametros del repo no esta verificado |
| Parametros activos | 10 expertos activos por token (A7B en la nomenclatura del modelo base) |
| Longitud de contexto | Hasta 512K tokens verificados en recall multi-needle (12/12 exactos entre 64K y 512K) |
| Tipos de cuantizacion | Expertos MXFP4 4-bit nativos; tronco en 4-bit affine; MTP incluido |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors (formato MLX), biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo base es un MoE Mistral con 28 capas de expertos y una capa de multi-token prediction (MTP) para decodificacion especulativa. Esta build aplica la tecnica REAP (pruning guiado por uso): se perfilo el uso de expertos sobre 768.758 tokens de sesiones reales de programacion multi-turno (Rust, Python, TypeScript, C++/Metal, shell, diffs y llamadas a herramientas), se eliminaron los expertos menos usados quedando 448 de 512 por capa, y se ajustaron ligeramente los pesos de los routers para que los expertos supervivientes compensen a los eliminados. Los tensores MXFP4 de los expertos conservados se copian byte a byte sin perdida de precision, y no se requiere recuantizar.

En cuanto al entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO), no hay datos disponibles en la informacion proporcionada. La verificacion del efecto de la poda se realizo sobre 64 repositorios no vistos, midiendo coincidencia de tokens, divergencia KL y pruebas de codigo: 94,78 % de coincidencia, KL 0,0152, 4/4 probes de codigo y aceptacion de MTP-3 de 2,10x.

## Capacidades

- Generacion de texto y razonamiento dentro de sesiones de codificacion multi-turno, con ventanas de contexto verificadas de hasta 512K tokens.
- Generacion de codigo en multiples lenguajes: Rust, Python, TypeScript, C++/Metal y shell, evaluado con pruebas especificas.
- Edicion de codigo y manejo de diffs; la model card reporta 205,9 tok/s en edicion de codigo con `chonkmetal`.
- Llamadas a herramientas y soporte de agentes multi-paso con multiples carriles de ejecucion en paralelo (4 y 8 lanes medidos).
- Decodificacion especulativa mediante la capa MTP integrada y PFlash2-Code opcional.
- Capacidad multilingue en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Recuperacion de aguja en contexto largo (multi-needle recall) exacta entre 64K y 512K tokens.
- Cache de prefijo por turnos con 99,4 % a 99,7 % de aciertos y restauracion de prefijo en disco (75 a 100 ms).

## Casos de uso

- Programacion asistida en entorno local Apple Silicon: el modelo cabe en Mac de 64 GB con ~46 GB de RAM incluyendo KV cache, lo que permite generar codigo sin enviar datos a la nube; su flujo decodifica a 151,5-181,7 tok/s con `chonkmetal` + DF2.
- Edicion de repositorios grandes: con 512K tokens de contexto verificados se pueden cargar archivos y diffs extensos en una sola ventana y aplicar cambios consistentes en sesiones multi-turno.
- Agentes de codigo con llamadas a herramientas: el soporte de tool calling y los carriles paralelos (4 lanes a 259,3 tok/s o 8 lanes a 290,4 tok/s) permiten ejecutar tareas multi-paso con multiples herramientas simultaneas.
- Asistente de revision de codigo en CI: la restauracion de prefijo en disco (75-100 ms) y los aciertos de cache del 99,4-99,7 % hacen viable reutilizar contexto entre turnos en pipelines de integracion.
- Generacion de parches multi-archivo: la precision de edicion de codigo (205,9 tok/s) y la coincidencia del 94,78 % con el modelo completo lo hacen adecuado para tareas de refactorizacion automatizada.
- Recuperacion de informacion en documentos extensos: el recall exacto 12/12 entre 64K y 512K tokens permite hacer preguntas sobre bases documentales sin fragmentar en exceso.
- Documentacion y generacion de texto multilingue en 10 idiomas para equipos europeos y asiaticos, sin salir del entorno local.
- Prototipado de investigacion en MoE: sirve como modelo de estudio sobre el impacto de la poda por uso en modelos de mezcla de expertos, dado que publica la comparativa entre 512, 448 y 384 expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo proporciona sus propias metricas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Coincidencia de tokens con el modelo completo (REAP-448) | 94,78 % |
| Divergencia KL frente al modelo sin podar | 0,0152 |
| Pruebas de codigo superadas | 4/4 |
| Aceptacion MTP-3 | 2,10x |
| Recall multi-needle (64K a 512K tokens) | 12/12 exactos |
| Tiempo de restauracion de prefijo en disco | 75 a 100 ms |
| Fork de prefijo GPU zero-copy | 0,32 ms |
| Aciertos de cache de prefijo multi-turno | 99,4 % a 99,7 % |

Velocidades medidas en Apple M4 Max (128 GB, 546 GB/s) con `k=10` expertos activos por token (temperatura 0, reasoning_effort=low, prefill en frio con `--no-cache`):

| Runtime | Formato | Programacion solo | Edicion de codigo | 4 lanes | 8 lanes | Prefill en frio (5K a 31K) |
|---|---|---|---|---|---|---|
| chonkmetal + DF2 | Q4 MLX + DF2 | 151,5 a 181,7 tok/s (87,6 a 16,7K) | 205,9 tok/s | 173,5 tok/s | 290,4 tok/s | 1.075 a 1.201 tok/s |
| chonkmetal (exacto sin perdida) | Q4 MLX + MTP-3 | 122,6 tok/s (pico 135,6) | 205,9 tok/s | 259,3 tok/s | 290,4 tok/s | 1.075 a 1.201 tok/s |
| chonkmetal `--turbo` | Q4 MLX + SafeHighK | 138,8 tok/s (pico 153,8) | 210,9 tok/s | 246,7 tok/s | 308,4 tok/s | 1.075 a 1.201 tok/s |
| oMLX v0.8.8 | Q4 MLX + Lightning MTP | 100,7 tok/s | 129,7 tok/s | 118,6 tok/s | 171,2 tok/s | 622 a 683 tok/s |
| llama.cpp | Q8_0 GGUF + MTP-3 | 57,4 tok/s | no disponible | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

## Requisitos de hardware

- VRAM/RAM unificada: ~46 GB con KV cache para funcionar comodamente en un Mac de 64 GB; el tamano de descarga es 43,2 GiB.
- GPU compatibles: Apple Silicon exclusivamente (formato MLX); la referencia de la model card es un Apple M4 Max de 128 GB con 546 GB/s de ancho de banda. No es ejecutable en GPU NVIDIA ni AMD sin conversion a otro formato.
- Cabe en consumer GPU: si, en Macs de 64 GB; en Macs de 48 GB solo caben las builds REAP-384 y REAP-384-Flex (37,4-37,8 GiB), no esta build de 448 expertos.
- Despliegues soportados: `oMLX` (v0.8.8 o superior), `mlx-lm` y `chonkmetal`/`hmlx` (repositorio de eyaltoledano, que requiere Metal 3.2 + ANE para el modo exacto).
- Opciones de despliegue alternativas: la model card menciona llama.cpp sobre GGUF Q8_0 + MTP-3 como comparacion (57,4 tok/s en programacion solo), pero esta build concreta es MLX.
- Latencia y throughput: en un M4 Max, 122,6-181,7 tok/s en programacion solo segun runtime y modo; 205,9 tok/s en edicion de codigo; 290,4 tok/s en 8 lanes; prefill de 1.075 a 1.201 tok/s entre 5K y 31K tokens.
- Contexto largo: 523.321 tokens con 63,0 GB de RAM total fue lo maximo verificado en un M4 Max de 128 GB.
- Compilacion/descarga: requiere `hf download` (92,7 GB de repo) o `hmlx use` para gestor de modelos.

## Comparativa con modelos similares

| Build | Tamano | RAM minima Mac | Coincidencia vs stock | Codigo | Runtimes |
|---|---|---|---|---|---|
| Full 512 (sin podar) | 49,0 GiB | 64 GB | 100,0 % | 4/4 | oMLX, mlx-lm, chonkmetal |
| REAP-448 (esto modelo) | 43,2 GiB | 64 GB | 94,8 % | 4/4 | oMLX, mlx-lm, chonkmetal |
| REAP-384 | 37,4 GiB | 48 GB | 92,3 % | 3/4 | oMLX, mlx-lm, chonkmetal |
| REAP-384-Flex | 37,8 GiB | 48 GB | 94,8 % | 4/4 | chonkmetal |

Frente a la build sin podar, REAP-448 ahorra 5,8 GiB y 16,6 GiB respectivamente respecto a BF16, con una perdida de fidelidad del 5,22 % en coincidencia de tokens y sin perder ninguna de las 4 pruebas de codigo. Frente a REAP-384, gana 2,5 puntos de coincidencia y la cuarta prueba de codigo a cambio de 5,8 GiB extra. Frente a REAP-384-Flex, ofrece el mismo 94,8 % de coincidencia a cambio de 5,4 GiB mas de RAM, pero con mas runtimes compatibles (oMLX y mlx-lm, no solo chonkmetal). Frente a llama.cpp con GGUF Q8_0, es sensiblemente mas rapido (100,7-181,7 frente a 57,4 tok/s en programacion solo) pero esta restringido a Apple Silicon.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base es de Mistral AI y no se documentan sesgos especificos.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de alucinacion; la coincidencia del 94,78 % con el modelo completo implica que hereda los modos de fallo del modelo base.
- Perdida de fidelidad por poda: no es una build sin perdida a nivel de expertos; el 5,22 % de discrepancia de tokens frente al modelo completo puede acumularse en tareas sensibles no cubiertas por las 64 repos de verificacion.
- Restriccion de hardware: solo Apple Silicon, formato MLX; no se puede desplegar en GPU NVIDIA/AMD ni en CPU x86 con este formato.
- Memoria: no cabe en Macs de menos de 64 GB; el modo `--turbo` de chonkmetal sacrifica exactitud en la aproximacion del draft a cambio de velocidad, y el default es exacto sin perdida.
- Licencia: mistral-5-ecosystem-open-weight-license, categoria "other"; no se detallan en la informacion proporcionada las condiciones para uso comercial, por lo que hay que consultar LICENSE.md en el repositorio.
- Sin fecha de sesgo de conocimiento: el archivo se creo y actualizo en diciembre de 2026 y no se indica cutoff de datos de entrenamiento del modelo base.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build completa sin podar: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Build REAP-384: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Build REAP-384-Flex: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Draft model DFash2-Code: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
- Licencia: LICENSE.md en el repositorio de Hugging Face
- No se encontraron papers, blogs ni demos adicionales en la informacion proporcionada.
