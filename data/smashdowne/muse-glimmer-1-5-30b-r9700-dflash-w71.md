# Smashdowne/Muse-Glimmer-1.5-30B-R9700-DFlash-W71

## Resumen

Muse-Glimmer-1.5-30B-R9700-DFlash-W71 es un paquete de decodificacion especulativa (drafter DFlash-2 de 5 capas en GGUF) publicado por el usuario Smashdowne para acelerar la inferencia del modelo base Muse-Glimmer-1.5-30B de Meta en una unica GPU AMD Radeon AI PRO R9700 de 32 GB (RDNA4, `gfx1201`). No es un modelo generativo independiente: es un adaptador/drafter complementario que se empareja con los pesos objetivo `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` de Unsloth y con una lista corta de 32.768 tokens (`mg-map-32768-cpr`) orientada a codigo, prosa y razonamiento.

El problema que aborda es el cuello de botella de decodificacion autoregresiva en GPUs de consumo y estaciones de trabajo AMD, donde el rendimiento de llama.cpp con ROCm se situa alrededor de 34 tok/s para este modelo de 30B en cuantizacion Q4. El drafter permite decodificacion especulativa sin perdida de calidad (el autor declara 0,0000 de KLD frente a los pesos objetivo) con ganancias reportadas de entre 2,94x y 10,6x sobre llama.cpp ROCm 10.0 sin modificar, incluyendo un pico de 137,1 tok/s en decodificacion y 312,8 tok/s en modo greedy.

Es relevante ahora porque demuestra que es posible obtener velocidades comparables o superiores a las de una RTX 5090 en eficiencia por ancho de banda (640 GB/s en la R9700) mediante parches de motor, kernels sin derrame de registros (0 VGPR / 0 SGPR en 39 kernels verificados) y un drafter entrenado especificamente para un checkpoint concreto, todo distribuido con scripts de compilacion y descarga en un solo clic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 de 5 capas (capas `[L1, L13, L25, L37, L49]` del modelo objetivo), con cabecera dinamica de 4K y mapa de vocabulario de 32.768 tokens; modelo base transformer denso (Muse-Glimmer-1.5-30B) |
| Parametros totales | No disponible (el repo pesa 1,6 GB; el drafter `dflash-w71-g256-cq4.gguf` ocupa 1,626 GB; el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262K tokens en la configuracion verificada (pruebas RULER de 16K a 227K con 15/15 aciertos); el modelo base soporta al menos 227K-262K |
| Tipos de cuantizacion | Drafter en Q3-FFN + Q4-Attn (STE, `cq4`, `G256 H-ALS`); pesos objetivo en `UD-Q4_K_XL`; proyector multimodal `Q8_0`; LoRA opcional sin censura en GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) para el recetario, scripts, kernels y benchmarks; el drafter es derivado de Apache-2.0 de Meta; los pesos objetivo son Apache-2.0 |
| Formato de pesos | GGUF (`dflash-w71-g256-cq4.gguf`), mas manifiesto JSON y tabla de IDs de tokens |

## Arquitectura y entrenamiento

El componente entrenado aqui es un drafter DFlash-2 de 5 capas que toma representaciones intermedias de las capas 1, 13, 25, 37 y 49 del modelo objetivo Muse-Glimmer-1.5-30B y predice bloques de tokens candidatos que luego se verifican con los pesos completos en una pasada, garantizando salida identica a la decodificacion normal (KLD 0,0000). La cuantizacion del drafter es mixta: Q3 para las capas feed-forward y Q4 para la atencion, con entrenamiento mediante straight-through estimator (STE) y un esquema de agrupamiento `G256 H-ALS` para el vocabulario reducido. Se acompana de una lista corta de 32.768 tokens (`mg-map-32768-cpr`) centrada en codigo, prosa y razonamiento, emparejada con una cabecera dinamica de 4K.

El entrenamiento se realizo sobre unos 2,3 millones de tokens on-policy procedentes de cuatro corpus, con temperatura 1,0 y sin herramientas, especificamente sobre el checkpoint cuantizado `Muse-Glimmer-1.5-30B-UD-Q4_K_XL` de Unsloth. El paquete incluye ademas parches del motor llama.cpp para ROCm 10.0, compilados contra LLVM/ROCm sobre la arquitectura `gfx1201`, con verificacion de derrame de registros (`llvm-readelf`: 39 de 39 kernels con 0 derrames VGPR y 0 SGPR). No se documenta en la informacion disponible si el modelo base fue entrenado con RLHF, DPO o QAT, aunque la model card menciona que el base es un checkpoint QAT.

## Capacidades

- Generacion de texto en ingles con el modelo objetivo Muse-Glimmer-1.5-30B; el drafter acelera la generacion sin alterar la distribucion de salida.
- Razonamiento, codigo y matematicas: las pruebas HumanEval (87,2%) y GSM8K (98,0%) se ejecutaron sobre el sistema completo con el drafter activo.
- Soporte de tool calling y function calling: BFCL v3 con 90,0% (160) y 86,5% (400) y 0 errores de JSON o fugas.
- Manejo de contexto largo: RULER de 16K a 227K con 15/15 aciertos (100,0%).
- Capacidades multimodales a traves del proyector `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (vision), con 262K de contexto KV usando 3,65 GB de VRAM.
- LoRA opcional sin censura (`Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf`) descargable aparte.
- Decodificacion especulativa compatible con llama.cpp sobre ROCm 10.0, con modo greedy (`T=0,0`) que alcanza 312,8 tok/s en tareas de codigo.

## Casos de uso

- Asistencia de codigo en local: el drafter acelera la generacion greedy de codigo hasta 312,8 tok/s y mantiene una tasa HumanEval de 87,2%, adecuado para autocompletado e integracion en entornos de desarrollo sin salida a la nube.
- Atencion al cliente con contexto largo: los 227K-262K tokens de contexto y el 100% en RULER permiten mantener hilos conversacionales prolongados con historial completo y documentacion adjunta.
- Evaluacion de razonamiento y matematicas en investigacion: el sistema resuelve GSM8K con 98,0% y genera a 200 tok/s, lo que hace viable iterar sobre prompts y tecnicas de cadena de pensamiento en una sola GPU.
- Agentes con tool calling: BFCL v3 de 90,0% y 0 fugas de JSON permiten construir agentes multi-paso en llama.cpp que invocan funciones de forma fiable y a 361 tok/s en modo herramientas.
- Analisis de documentos extensos: con 262K de contexto y 3,65 GB de KV en una R9700, se pueden procesar informes o bases de codigo completos sin fragmentar.
- Despliegue en estaciones de trabajo AMD: el paquete incluye scripts de compilacion ROCm 10.0 y descarga automatica, util en equipos con RDNA4 (`gfx1201`) donde no se dispone de GPUs NVIDIA.
- Servidor HTTP compatible con OpenAI: el script `start.ps1` levanta un endpoint en el puerto 8080, con `endpoints_compatible` en las etiquetas, para integrar en pipelines internos.
- Verificacion de cuantizaciones: con 0,0000 KLD, el drafter sirve para validar que una cuantizacion Q4 no degrada la salida respecto a los pesos completos.

## Benchmarks y rendimiento

Resultados declarados por el autor en una R9700 de 32 GB (Wave 83 Cert 3), comparados con llama.cpp stock:

| Metrica | llama.cpp Vulkan | llama.cpp ROCm 10.0 | Wave 83 Cert 3 (DFlash-W71) |
|---|---:|---:|---:|
| Prefill 1K / 4K en frio | 916 / 881 tok/s | 1.430 / 1.397 tok/s | 3.485 / 3.352 tok/s |
| 15 prompts dificiles en frio, normal (`T=1,0`) | 32,6 tok/s | 34,1 tok/s | 100,35 tok/s |
| Codigo / prosa / razonamiento (`T=1,0`) | 32,6 / 32,7 / 32,6 | 34,2 / 34,1 / 34,1 | 113,9 / 96,7 / 91,7-97,8 (pico 137,1) |
| Codigo greedy (`T=0,0`) | — | — | 312,8 tok/s |
| QA largo 32K / tool calling (`T=1,0`) | 32,9 (16K) | 34,1 (16K) | 120,9 (pico 141,0) / 361,0 (pico 397,0) |
| HumanEval completo (164 instancias) | — | — | 143/164 (87,2%), 219,4 tok/s |
| GSM8K completo (100 instancias) | — | — | 98/100 (98,0%), 200,2 tok/s |
| RULER 16K-227K (15 agujas) | — | — | 15/15 (100,0%) |
| BFCL v3 (tool calling) | — | — | 90,0% (160) / 86,5% (400) |
| KV de contexto 262K + vision | OOM >65K | OOM >65K | 3,65 GB de KV (10,27 GB libres) |
| Derrame de registros (39 kernels) | — | — | 0 VGPR / 0 SGPR |

Comparativa del propio autor frente a Radiance R9700 (cuantizacion con perdida `IQ4R-S-V4`): codigo a `T=1,0` 113,9 frente a 98,8-103,5 tok/s (+10% a +32%), prefill en frio de 1K-5K 3.485 tok/s frente a aproximadamente 1.870 tok/s (1,86x-2,44x) y restauracion de cache de prefijo 24,9K tok/s frente a 8,2K tok/s (3,0x). En eficiencia normalizada por ancho de banda (640 GB/s) el autor reporta 0,16-0,21 tok/s por GB/s en uso normal y 0,56-0,62 con herramientas, frente a 0,11-0,17 de una RTX 5090 (1.792 GB/s).

## Requisitos de hardware

- VRAM: el entorno verificado consume 3,65 GB de cache KV para 262K de contexto y deja 10,27 GB libres, lo que situa el uso total (pesos `UD-Q4_K_XL` de 30B, drafter de 1,626 GB y KV) en unos 21,7 GB sobre 32 GB; no se certifica en GPUs de menos de 32 GB.
- GPU recomendadas: una unica AMD Radeon AI PRO R9700 de 32 GB (`gfx1201`, RDNA4) es la configuracion probada y documentada; con llama.cpp ROCm stock se produce OOM por encima de 65K de contexto, lo que penaliza GPUs con menos VRAM.
- GPU de consumo: no hay datos de ejecucion en GPUs consumer (por ejemplo, RTX 4090 de 24 GB); no disponible.
- Opciones de despliegue: llama.cpp con parches ROCm 10.0 (scripts `build-windows-rocm10.ps1` y `start.ps1`), servidor HTTP compatible con OpenAI en el puerto 8080, y descarga automatica de pesos desde `unsloth/Muse-Glimmer-1.5-30B-GGUF` y `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF`.
- Latencia y rendimiento estimados: prefill 3.485 tok/s (1K) y 1.931-1.955 tok/s a 227K; decodificacion 113,9 tok/s en codigo, 91,7-97,8 en razonamiento, 361 tok/s en tool calling y 312,8 tok/s en modo greedy; restauracion de cache de prefijo de 20.877 tokens en 840 ms (24,9K tok/s).
- Verificacion adicional: `llvm-readelf` confirma 0 derrames de registros en los 39 kernels compilados.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-R9700-DFlash-W71 | Muse-Glimmer-1.5-30B (Unsloth GGUF) | Radiance R9700 (referencia del autor) |
|---|---|---|---|
| Tipo | Drafter especulativo + parches de motor | Pesos objetivo GGUF Q4_K_XL | Configuracion optimizada con `IQ4R-S-V4` |
| Parametros | No disponible (drafter de 1,6 GB) | 30B segun el nombre | 30B |
| Contexto | 227K-262K | No disponible en la informacion | 5K en prefill (`~1.870 tok/s`) |
| Velocidad codigo (`T=1,0`) | 113,9 tok/s (pico 137,1) | 34,1 tok/s con llama.cpp ROCm | 98,8-103,5 tok/s |
| Prefill 1K en frio | 3.485 tok/s | 1.430 tok/s | ~1.870 tok/s a 5K |
| Perdida de calidad | 0,0000 KLD | Referencia | Cuantizacion con perdida |
| Licencia | MITNC-1.0 + Apache-2.0 del base | Apache-2.0 | No disponible |
| Disponibilidad | Repo HF + GitHub con scripts | Hugging Face (Unsloth) | No disponible |

## Limitaciones y advertencias

- Solo ingles: la etiqueta de idioma es `en` y no se documenta ningun otro idioma.
- El drafter solo esta entrenado para el checkpoint concreto `Muse-Glimmer-1.5-30B-UD-Q4_K_XL` sobre R9700 con ROCm 10.0; combinaciones diferentes de cuantizacion, hardware o motor pueden degradar la tasa de aceptacion y, en el peor caso, la salida.
- El recuento de parametros no esta verificado por el autor y el repo no contiene los pesos objetivo, sino que se descargan aparte (dependencia de repositorios de terceros).
- La licencia MITNC-1.0 (MIT + NO CLAUDE) impone restricciones de uso especificas distintas de MIT; hay que revisar `LICENSE` y `NOTICE.md` antes de un uso comercial, y el drafter conserva obligaciones derivadas de Apache-2.0.
- El modelo base es sujeto a juzgados de alucinacion estandar de los modelos de 30B en Q4; la decodificacion especulativa no elimina ni amplifica el riesgo (KLD 0,0000), pero tampoco lo resuelve.
- No hay verificacion independiente de los benchmarks: todos los datos proceden del autor y de una unica GPU, por lo que la reproducibilidad en otros entornos es incierta.
- El modo con herramientas depende de la lista corta de 32.768 tokens; prompts fuera de ese vocabulario podrian perder rendimiento y no se documenta el impacto.
- La instalacion esta pensada para Windows y ROCm 10.0 con LLVM; no se documenta soporte para Linux, CUDA ni Vulkan con el drafter activo.
- Las pruebas de 262K de contexto solo son viables en 32 GB o mas; en GPUs menores se produce OOM por encima de 65K con llama.cpp stock.

## Enlaces

- Hugging Face: https://huggingface.co/Smashdowne/Muse-Glimmer-1.5-30B-R9700-DFlash-W71
- Repositorio GitHub con parches, scripts y benchmarks: https://github.com/edsmashd/muse-glimmer-1.5-30b-r9700-optimized
- Metodologia de optimizacion (`Inference Doctor w/X-Ray`): https://github.com/edsmashd/inference-doctor-xray
- Pesos objetivo GGUF (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- LoRA sin censura (terceros): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
