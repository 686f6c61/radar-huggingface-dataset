# unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd

## Resumen

DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd es un empaquetado cuantizado sin pérdida del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario unigilby. No se trata de un modelo nuevo, sino de un contenedor de pesos en formato propietario SiOQ0001 v0.9.3 (Silicon-Optimized Quantization) disenado especificamente para Apple Silicon, en concreto para un Apple M3 Ultra con 512 GB de memoria unificada y Metal 3.2 SIMD. El repositorio ocupa 308 GB y se distribuye en 20 shards alineados a paginas de 16 KiB, sin ningun archivo .safetensors.

El modelo base es un transformer MoE multimodal (image-text-to-text) con torre de vision, 40 capas de expertos enrutados y compartidos, y un drafter MTP (multi-token prediction) de 3 capas denominado DSpark. La cuantizacion es lossless: el autor declara 0 bits perdidos respecto al FP8 UE8M0 y MXFP4 originales, con una divergencia KL de 0.00000 frente al modelo upstream. La relevancia de esta ficha radica en que documenta una via de despliegue de un modelo de gran escala en hardware de consumo profesional (Mac Studio M3 Ultra), con metricas verificadas de decodificacion, prefill y contexto largo.

La licencia es MIT, lo que permite uso comercial sin restricciones significativas, aunque el formato de pesos y el runtime (TensorFold) son especificos del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision, 40 capas de expertos enrutados y compartidos, y drafter MTP DSpark de 3 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | SiOQ0001 v0.9.3 lossless (L0); base FP8 UE8M0 + MXFP4 en expertos; variantes alternativas 2.9 bpw y DynaMoE 2.1 bpw en repos separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SiOQ0001 v0.9.3 (20 shards .sioq, 286,81 GiB, 96.081 tensores, 0 archivos .safetensors, layout_abi=2 msimd) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal, que procesa texto e imagenes (pipeline image-text-to-text). Incluye un tronco de texto completo, 40 capas de expertos enrutados y compartidos, una torre de vision y un drafter MTP de 3 capas llamado DSpark con 2.401 tensores, ademas de 8 tensores de proyeccion Engram. El contenedor anade el chat_template.jinja oficial de la revision 1214 y el directorio encoding/.

La innovacion principal de este repositorio no esta en el entrenamiento del modelo (que corresponde a DeepSeek y sobre el cual no se proporcionan datos de tokens, composicion del dataset ni si hubo RLHF o DPO), sino en el formato de pesos. SiOQ es un formato de cuantizacion zero-copy con mmap, alineado a paginas de 16 KiB, disenado para maximizar el ancho de banda de memoria y la fidelidad numerica por generacion de ISA. El empaquetado es lossless: el autor reporta 0 bits modificados respecto al FP8 UE8M0 y MXFP4 del modelo original, con divergencia KL de 0.00000 y 100% de coincidencia Top-1 frente al upstream. Se acompana de tablas Engram en NVMe (188,834 GiB) que no consumen VRAM de GPU.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagenes y texto (image-text-to-text) mediante torre de vision integrada, con soporte de hasta 16 imagenes por peticion (--vision-max-images 16).
- Razonamiento de codigo y matematicas: el autor reporta resultados en GSM8K (95/100) y MMLU (89/100) en su suite de calidad.
- Soporte de tool calling y llamadas a herramientas en paralelo (verificado: 2/2 llamadas paralelas parseadas).
- Decodificacion especulativa mediante el drafter MTP DSpark, con aceleracion de hasta 3,43x y paridad exacta de 0 bytes.
- Contexto largo de hasta 1M tokens, con recuperacion exacta en prueba NIAH de 131K (114.062 tokens).
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Servicio concurrente (--parallel 4) con paridad greedy exacta entre c=1 y c=4.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar. La decodificacion a 46,7 tok/s en modo chat (con MTP) es suficiente para respuestas interactivas.
- Generacion de codigo en produccion: soporta tool calling y llamadas paralelas, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas (ejecucion de tests, consulta de repositorios). El rendimiento de 73,8 tok/s en tareas de codigo con decodificacion especulativa lo hace viable para autocompletado.
- Analisis de documentos e imagenes: al ser image-text-to-text con torre de vision, puede extraer informacion de capturas, diagramas o documentos escaneados, combinando vision (ttft de 1,51 s) con razonamiento textual en la misma peticion.
- Recuperacion sobre corpus extensos (RAG de contexto largo): la ventana de 1M tokens y el resultado PASS en NIAH de 131K permiten inyectar grandes volumenes de documentacion y recuperar passkeys o datos exactos sin fragmentacion agresiva.
- Razonamiento matematico asistido: con GSM8K de 95/100 en la suite del autor, es adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos o de analisis financiero.
- Despliegue local en estacion de trabajo Apple: para equipos con Mac Studio M3 Ultra de 512 GB, permite ejecutar un modelo de gran escala en local sin GPU dedicada, con carga en frio de 17,8 s y 147,5 tok/s agregados en concurrencia c=4.
- Evaluacion de agentes multi-paso: el soporte de tool calling paralelo y el modo de decodificacion especulativa con paridad exacta facilitan la construccion de agentes que encadenan llamadas a herramientas sin deriva numerica.

## Benchmarks y rendimiento

Metricas verificadas en Apple M3 Ultra 512 GB con tensorfold-dsv41 (TF_DSV41_M3_OPT=1, --parallel 4 --context 1048576 --vision, DSpark MTP, tablas Engram):

| Metrica | Resultado | Notas |
|---|---:|---|
| Carga en frio del modelo | 17,8 s | mmap zero-copy de 287,1 GiB |
| Decodificacion plain (--no-drafts) c=1 | 26,2 tok/s | quicksort greedy de 192 tokens |
| Decodificacion DSpark MTP c=1 (codigo / matematicas / chat / quicksort) | 73,8 / 59,4 / 46,7 / 89,8 tok/s | aceleracion 3,43x con paridad exacta de 0 bytes |
| Agregado concurrente c=4 | 147,5 tok/s | paridad greedy exacta c=1 == c=4 |
| Prefill (pp282 / pp2163 / pp8661) | 287,1 / 642,2 / 881,4 tok/s | medicion streaming TTFT |
| NIAH a 131K (114.062 tokens) | PASS | 766,4 tok/s, 148,8 s, recall exacto de passkey de 8 digitos |
| Vision + tool calling paralelo | PASS | vision ttft=1,51 s; 2/2 llamadas paralelas |
| Divergencia KL vs upstream | 0,00000 | 100,0% Top-1, repack lossless |

Suite de calidad oficial TensorFold (228 items, digest=cb6d38c977a7):

| Pack | Overall (228) | GSM8K | MMLU | Instrucciones | Contexto largo | Acuerdo vs L0 |
|---|---:|---:|---:|---:|---:|---:|
| L0-nax / L0-msimd (512 GB lossless) | 212/228 (93,0%) | 95/100 | 89/100 | 20/20 | 8/8 | Referencia |
| Static 2.9bpw-nax (256 GB) | 209/228 (91,7%) | 95/100 | 86/100 | 20/20 | 8/8 | 223/228 (97,8%) |
| DynaMoE-2.1bpw-nax + 48 GiB hot (256 GB) | 209/228 (91,7%) | 94/100 | 87/100 | 20/20 | 8/8 | 225/228 (98,7%) |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, etc.) fuera de la suite propia del autor en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 287,1 GiB para el contenedor L0 completo, mas 188,834 GiB de tablas Engram en NVMe (0 bytes de VRAM adicional). El objetivo declarado es Apple M3 Ultra con 512 GB de memoria unificada.
- GPU recomendadas: Apple M3 Ultra (512 GB, Metal 3.2 SIMD, sin NAX). Existen variantes para Apple M5 Ultra 512 GB (L0-nax) y M5 Ultra 256 GB (DynaMoE 2.1 bpw y Static 2.9 bpw).
- Cabe en GPU de consumo: no en GPUs consumer convencionales (RTX 4090, etc.) por el tamano de 287 GiB; requiere hardware Apple Silicon de gama alta con memoria unificada masiva.
- Opciones de despliegue: runtime tensorfold-dsv41 del proyecto TensorFold (rama sioq), servido via `tensorfold-dsv41 serve` con flags --parallel, --context, --vision, --prompt-cache-gib. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frio 17,8 s; decodificacion 26,2 tok/s plain y hasta 89,8 tok/s con MTP segun tarea; prefill de 287,1 a 881,4 tok/s; agregado c=4 de 147,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd (este) | no disponible | 1M | 212/228 suite propia; 93,0% | MIT | HF, formato SiOQ, runtime TensorFold |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia upstream (KL 0,00000) | MIT (segun repo derivado) | HF, pesos originales FP8/MXFP4 |
| DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax | no disponible | 1M | 209/228 (91,7%) | MIT | HF, variante 256 GB |
| DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax | no disponible | 1M | 209/228 (91,7%) | MIT | HF, variante 256 GB |

Las alternativas comparables son variantes del mismo modelo base empaquetadas por el mismo autor para distintos perfiles de memoria. No se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El formato SiOQ0001 y el runtime tensorfold-dsv41 son propietarios del ecosistema TensorFold; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El despliegue esta atado a Apple Silicon (M3 Ultra / M5 Ultra) con Metal 3.2 SIMD; no es ejecutable en GPUs NVIDIA o AMD segun la informacion disponible.
- Requiere 287 GiB de memoria unificada mas 188,834 GiB de tablas Engram en NVMe, lo que excluye practicamente cualquier equipo que no sea un Mac Studio de gama alta.
- Los benchmarks presentados son de la suite propia del autor (228 items) y de mediciones internas de TensorFold; no hay resultados de benchmarks academicos estandar publicados en la informacion disponible.
- No se especifican idiomas soportados ni sesgos conocidos del modelo base.
- El modelo base es de terceros (DeepSeek); la licencia MIT del repositorio derivado debe verificarse frente a los terminos del modelo original antes de uso comercial.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; aplican las caveats habituales de modelos generativos de gran escala.
- El numero de descargas (98) y likes (0) indica un uso muy limitado y poca validacion comunitaria del empaquetado.
- La fecha de creacion del repositorio (2026-12-14) y la naturaleza experimental del formato (TF_EXPERIMENTAL=deepseek) sugieren un estado temprano de madurez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tablas Engram companion: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram
- Variante M5 Ultra 512 GB (L0-nax): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax
- Variante M5 Ultra 256 GB (DynaMoE 2.1 bpw): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax
- Variante M5 Ultra 256 GB (Static 2.9 bpw): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
