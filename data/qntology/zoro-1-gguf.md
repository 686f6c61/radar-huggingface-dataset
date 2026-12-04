# Qntology/zoro-1-gguf

## Resumen

Zoro-1 GGUF es un paquete de cuantizaciones del modelo `trillionlabs/Zoro-1`, preparado por Qntology. Se distribuye en formato GGUF (Q8_0 y variantes piramidales) junto con sidecars multimodales de audio y vision procedentes de una destilacion sintetica propia. El modelo tiene 3.497.342.976 parametros segun los tensores safetensors del repositorio, y la model card lo etiqueta como `qwen3.5`, con arquitectura hibrida que combina atencion y capas DeltaNet (SSM), y modos de difusion por bloques con decodificacion especulativa propia.

La relevancia del paquete es doble. Por un lado, ofrece una via de despliegue en hardware de consumo (se documentan pruebas en una RX 6600 con ROCm y en una RTX 3050 Laptop con CUDA), con variantes que reducen el peso de 4,48 GB (Q8_0) a 3,73 GB (bonsai ternario) y mejoran el rendimiento de 115,4 ms/token a 33,1 ms/token. Por otro, anade capacidades de audio y vision mediante cabezas ligeras (bridge de atencion cruzada, cabeza de punteros calibrada) que permiten inferencia sobre senales acusticas de 0 a 50 kHz.

El modelo esta pensado para flujos de agente con tool calling y decisiones tipadas, y el autor publica metricas de validacion de sus sidecars (precision de 1,0000 en test limpio con n=84 y 0,9911 en test de estres con n=112). La licencia es dual, heredada de los modelos upstream Apache y MIT, bajo el nombre `qntology-dual-upstream-apache-mit`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer con capas DeltaNet (SSM) y atencion; modos de difusion por bloques (`block-diffusion`, `hybrid-diffusion`) y decodificacion especulativa propia |
| Parametros totales | 3.497.342.976 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0, piramidal (`pyramid:zoro-safe`, Q6K en FFN intermedio y Q8_0 en bordes/atencion/down), ternario experimental (`pyramid:zoro-bonsai-hybrid`, 1,58 bits en FFN DeltaNet con sidecar BF16), NVFP8 y NVFP4 (GPTQ BlockHessian, solo NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | `qntology-dual-upstream-apache-mit` (dual, upstream Apache y MIT) |
| Formato de pesos | safetensors (sidecars), GGUF (modelo principal), BF16 para sidecar bonsai |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida con capas DeltaNet (modelo de espacio de estados) intercaladas con atencion, sobre una base etiquetada como `qwen3.5`. El paquete incorpora modos de difusion por bloques y decodificacion especulativa propia, con un esquema de "punteros" (`jev`) y decisiones tipadas orientadas a agentes. Los pesos se codifican en una sola pasada desde los shards BF16 de `trillionlabs/Zoro-1@766c5522cf`, manteniendo en GGUF los tensores `token_embd.weight`, las normas y los tensores SSM pequenos (694.363.648 B). Las variantes NVFP8 y NVFP4 se calibran con `imatrix` fuera de muestra y GPTQ con Cholesky `BlockHessian` (bloques de hasta 256).

El componente multimodal se construye por destilacion sintetica: un stem FISHER en CPU para sub-bandas de 0 a 50 kHz (384 dimensiones, u8+scale), un bridge de atencion cruzada de 2560 dimensiones con representaciones MRL de 768 y 256 dimensiones, y una cabeza de punteros AV calibrada con escala 0,08. El codificador de vision es un ViT de 24 capas con operaciones nativas en GPU (LayerNorm Chan-Welford, RoPE 2D fusionado, GELU con bias). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto con modos de difusion por bloques y decodificacion especulativa interna.
- Razonamiento de multiples pasos y flujos de agente con decisiones tipadas (`typed-decisions`).
- Tool calling y function calling, con etiquetas propias del formato de agente.
- Vision: codificador ViT de 24 capas integrado en el paquete.
- Audio: inferencia sobre senales acusticas y de vibracion de 0 a 50 kHz mediante sidecars FISHER y bridge AV.
- Punteros calibrados (`jev_av_head`) para localizacion y clasificacion sobre las modalidades anteriores.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion industrial de maquinaria: el stem FISHER y la cabeza de punteros permiten clasificar sub-bandas acusticas de 0 a 50 kHz y localizar anomalias de vibracion, con metricas de validacion reportadas de precision 1,0000 en test limpio y 0,9911 en estres.
- Inspeccion visual en linea de produccion: el ViT de 24 capas integrado procesa imagenes y el bridge AV combina la senal visual con la acustica para detectar defectos correlacionados.
- Agente de mantenimiento predictivo: el modelo puede encadenar tool calling con las cabezas de punteros para emitir decisiones tipadas (alerta, revision, parada) dentro de un bucle autonomo, como documenta el caso `blueprint-sandbox`.
- Despliegue en hardware de consumo: con la variante bonsai (3,73 GB) y 3.108 MB de VRAM en ROCm, cabe en GPUs de gama media como la RX 6600, lo que habilita prototipos de agentes locales.
- Asistente tecnico con contexto multimodal: combinacion de texto, vision y audio en un unico runtime (`zoro-gravity`) para consultas sobre equipos o entornos fisicos.
- Clasificacion y verificacion con calibracion: la cabeza `jev_head` con doble verificacion (46/46 top-1 y umbral >= 0,95) sirve para tareas de gate o filtrado en pipelines automatizados.
- Inferencia de bajo consumo en portatil: la variante NVFP4 ocupa 3.109,05 MiB de pesos y se verifico en una RTX 3050 Laptop con CUDA 13.3, aunque la generacion greedy se omite por presupuesto de VRAM en 4 GB.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Test limpio AV (n=84) | acc 1,0000; rev_agree 0,9881; ece 0,0011; auroc 0,9554 | Sidecars AV, ronda 1 |
| Test de estres AV (n=112) | acc 0,9911; rev_agree 0,9821; ece 0,0084; P1-CF 0,9286; BOUNDARY-P4-CF 1,0000; auroc 0,9299 | Sidecars AV, ronda 2 |
| GPU E2E ROCm | 16/16 `used_mm=true`; 2270,51 ms de media | Prueba end-to-end |
| GPU E2E Vulkan | 8/8 `used_mm=true`; 6422,11 ms de media | Prueba end-to-end |
| Q8_0 RX 6600 ROCm | Gate 3 46/46 (`max_dp` 0,00294); writer NLL 0,30779; 115,4 ms/token; especulativo 14/14 (24,0 ms/token) | `zoro-q8.gguf` |
| Bonsai RX 6600 ROCm | Gate 3 46/46 (`max_dp` 0,0050); 33,1 ms/token (3,5x vs Q8); especulativo 13/13 (33,0 ms/token); writer NLL 0,37613 (207/2798 flips); VRAM 3108 MB | `zoro-bonsai.gguf` |
| RTX 3050 NLL (421 tokens) | Q8 3,27592; pyramid 3,27638 (+0,00046); nvfp8 3,28133 (+0,00542); nvfp4 3,27352 (-0,00239) | Teacher forcing, CUDA 13.3, `sm_86` |
| RTX 3050 top-1 match vs Q8 | pyramid 416/421 (98,81%); nvfp8 410/421 (97,39%); nvfp4 399/421 (94,77%) | Teacher forcing |
| RTX 3050 JevHead Gate 3 | pyramid 6/6 (`max_dp` 0,01079, 51,62 s); nvfp8 6/6 (0,03607); nvfp4 6/6 (0,07753, 53,86 s) | Verificacion de cabeza |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ocupa 4.482.356.480 B (4,48 GB) en disco; pyramid 4.253.799.904 B; bonsai 3.730.329.312 B mas sidecar BF16 de 203.922.608 B; NVFP8 694.363.648 B + 3.569.725.448 B; NVFP4 694.363.648 B + 3.260.071.096 B.
- VRAM medida en ROCm para bonsai: 3.108 MB, sin fugas (`-0 MB`).
- GPU verificadas: RX 6600 con ROCm (Q8, pyramid, bonsai); RTX 3050 Laptop con CUDA 13.3 (`sm_86`) para teacher forcing, ViT y cabezas (la generacion greedy se omite por presupuesto de VRAM en 4 GB).
- GPUs NVIDIA recomendadas por tier: `ada`/`hopper` para NVFP8, `blackwell` para NVFP4. El camino CUDA usa kernels fusionados para M = 1..8, tile16 en F32 para 8 < M <= 16 y GEMM BF16 en Tensor Cores para prefills M > 16.
- Cabe en GPU de consumo: si, con las variantes pyramid y bonsai en GPUs de 4 GB o mas; la generacion greedy completa no se verifico en 4 GB.
- Opciones de despliegue: runtime propio `Qntology/zoro-gravity` (ROCm, Vulkan y CUDA via `candle-rocm-vulkan`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 115,4 ms/token en Q8_0 y 33,1 ms/token en bonsai sobre RX 6600; decodificacion especulativa de 24,0 ms/token (Q8) y 33,0 ms/token (bonsai).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qntology/zoro-1-gguf | 3.497.342.976 | no disponible | qntology-dual-upstream-apache-mit | GGUF + safetensors en HF | Hibrido DeltaNet, multimodal audio-vision, tiers NVFP8/NVFP4 |
| trillionlabs/Zoro-1 | no disponible | no disponible | no disponible | HF (modelo base) | Base BF16 de la que derivan las cuantizaciones |
| google/embeddinggemma-2 | no disponible | no disponible | no disponible | HF (modelo base referenciado) | Listado como base_model en la model card |
| jiangab/FISHER-small-0723 | no disponible | no disponible | no disponible | HF (modelo base referenciado) | Origen del stem FISHER para audio |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; no disponible.
- Riesgo de alucinacion no cuantificado para generacion de texto; las metricas publicadas se centran en cabezas AV y teacher forcing, no en calidad generativa abierta.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar el comportamiento en conversaciones largas ni en castellano.
- La generacion greedy no se verifico en GPUs de 4 GB (`greedy_vram_skip`); el despliegue en hardware muy ajustado requiere usar variantes comprimidas y aceptar perdida de fidelidad (NLL de bonsai 0,37613 frente a 0,30779 de Q8).
- La variante bonsai es experimental (1,58 bits en FFN DeltaNet) y presenta 207/2798 flips respecto a la referencia Q8.
- Los tiers NVFP8 y NVFP4 son opt-in y requieren GPUs NVIDIA de generacion Ada, Hopper o Blackwell; no funcionan en ROCm ni Vulkan.
- La licencia es dual heredada de los upstream Apache y MIT, pero el identificador `license: other` obliga a revisar el fichero LICENSE antes de uso comercial.
- El paquete depende del runtime propietario `zoro-gravity`; no hay soporte documentado para ecosistemas estandar como llama.cpp u Ollama.
- El repositorio tiene 39,8 GB y 0 likes con 2127 descargas: madurez y adopcion comunitaria limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/Qntology/zoro-1-gguf
- Modelo base: https://huggingface.co/trillionlabs/Zoro-1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Modelo base: https://huggingface.co/jiangab/FISHER-small-0723
- Paquete de sidecars: https://huggingface.co/Qntology/zoro-1-av-distill
- Runtime y libreria de destilacion: https://github.com/Qntology/zoro-gravity
- Caso de estudio industrial: https://github.com/Qntology/blueprint-sandbox
