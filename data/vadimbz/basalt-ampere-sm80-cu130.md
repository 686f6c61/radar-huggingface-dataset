# vadimbz/basalt-ampere-sm80-cu130

## Resumen

Basalt-Ampere `v0.7.3` (binarios `sm_80` / CUDA 13.0) es un paquete de binarios precompilados para Linux x86_64 del motor de inferencia Basalt, publicado por el usuario vadimbz en Hugging Face. No es un modelo de lenguaje en si mismo, sino una distribucion binaria del fork `dunkman/Basalt-Ampere` (a su vez fork de `jesdga95/basalt`) con un parche de cinco ficheros que habilita soporte autonomo para GPUs NVIDIA Ampere de arquitectura `sm_80` (A100, A30) y un camino de prefill FP8 en esas GPUs.

El paquete resuelve un problema concreto: en la version upstream, el prefill FP8 aborta en `sm_80` con el error "prefill fp8 requires sm_89 or higher", lo que impedia usar modelos cuantizados en FP8 o NVFP4-F8 sobre A100. El parche anade un fallback sin ramificaciones de `E4M3 -> FP16 * 2^-8` con MMA nativo `m16n8k16` y desactiva la compilacion de `prefill_mxfp8` en arquitecturas inferiores a `sm_89`.

Es relevante porque permite ejecutar modelos de gran tamano (Gemma 4 31B, GLM-5.3-Flash, HY4-Flash) sobre A100-80GB con KV cache FP8 y contextos de hasta 262.144 tokens, con benchmarks medidos y recetas de despliegue publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de binarios de motor de inferencia; no es un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al paquete; los modelos soportados se ejecutan con hasta 262.144 tokens (KV FP8) |
| Tipos de cuantizacion | No aplica (soporta modelos NVFP4, FP8, Q4_K/Q3_K, MXFP8 en `sm_89+`) |
| Idiomas soportados | No disponible |
| Licencia | MIT (`Copyright (c) 2026 Jesús Gulfo`) |
| Formato de pesos | No aplica (binarios ELF Linux x86_64; modelos en formato `.basalt`) |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay datos de entrenamiento, RLHF ni DPO. El contenido del repositorio son binarios compilados con `CMAKE_CUDA_ARCHITECTURES=80-real`, CUDA `13.0.88` y `BASALT_MODELS=all`: `basalt`, `basalt-bench`, `basalt-device` y `basalt-vision`, empaquetados en un tarball de 45,8 MB con SHA-256 `ac9858c89836cd228218c6e031a1e485abccbd8b61aafbf5b3a3759dc4e991ea`.

El parche `basalt-ampere-pr7-sm80-fp8.patch` (SHA-256 `2e44ef856be3f57e933cb69a8793b981bc427a454ddfc9646b0927b5d5d7073c`) modifica tres areas: `cmake/target_arch.cmake` y `src/prefill/fp4_dense.cu` para permitir `sm_80` junto a `sm_86`; `src/prefill/fp8_gemm.cu` para anadir un fallback de prefill FP8 basado en conversion `E4M3 -> FP16 * 2^-8` y MMA `m16n8k16` (verificado con `max |err|/sum|w·a| = 1.53e-06` y 0 errores en `compute-sanitizer`); y `cmake/model_libs.cmake` para condicionar `prefill_mxfp8` a `BASALT_CUDA_CC GREATER_EQUAL 89`, evitando fallos de `check_kernel_stack.cmake` (pila de kernel de 1512 bytes frente a limite de 1520).

## Capacidades

- Inferencia de LLM sobre GPUs NVIDIA Ampere `sm_80` (A100, A30) con CUDA 13.0.
- Prefill FP8 funcional en `sm_80` mediante fallback FP16-MMA, corrigiendo el aborto de la version upstream.
- Servidor HTTP local (`basalt serve`) con opciones de KV cache FP8, contexto configurable y vision dinamica.
- Decodificacion especulativa con drafter embebido (`spec=7` o `spec=8` segun modelo) y DFly2.
- Soporte de vision con SigLIP2 (medido en 127,7 ms con HY4-Flash y 207,7 ms con Gemma 4 31B).
- Soporte de modelos NVFP4, FP8, Q4_K/Q3_K y contextos de hasta 262.144 tokens.
- Herramientas de evaluacion: `basalt-bench` y `basalt-device` para medir prefill, decode y colocacion de memoria.
- Gestion de memoria hibrida HBM + RAM + Engram en RAM para modelos que exceden la VRAM disponible.

## Casos de uso

- Despliegue de Gemma 4 31B NVFP4-F8 en A100-80GB: el binario arranca en 10,0 s con 20,6 GiB en HBM y 2,6 GiB en RAM, ofreciendo 1.060 tok/s de prefill y 45,5 tok/s de decode en contexto corto, lo que permite servir un asistente de 31B en una sola A100.
- Servicio de contexto largo con KV FP8: con `--max-context 262144` el motor mantiene ventanas de 262.144 tokens en FP8, adecuado para analisis de documentos extensos o repositorios completos en una A100.
- Inferencia de modelos MoE que no caben en VRAM: GLM-5.3-Flash (170,6 GiB) se ejecuta con 60,5 GiB en HBM y 104,1 GiB en RAM, activando 100-119 de 288 expertos, con 178,8 tok/s de prefill y 15,3 tok/s de decode.
- Vision multimodal en A100: `--vision dynamic` habilita el pipeline SigLIP2 con latencias de 127,7-207,7 ms, util para clasificacion de imagenes o extraccion de informacion de documentos.
- Benchmarking reproducible de motores de inferencia: `basalt-bench` permite medir prefill y decode con configuraciones comparables (greedy, `temperature=0`, cache sin calentar) para evaluar cambios de cuantizacion o de parche.
- Recetas de despliegue en Ampere: el dataset `vadimbz/ampere-llm-inference-recipes` publica configuraciones verificadas para `sm_80`/`sm_86`, util para equipos que migran cargas de H100 a A100.
- Compilacion desde fuente en entornos sin acceso a binarios precompilados: el repositorio incluye instrucciones con CMake y Ninja para reconstruir el motor con el parche aplicado.

## Benchmarks y rendimiento

Medidos el 2026-12-14 en `NVIDIA A100-SXM4-80GB` (`sm_80`, CUDA 13.0, 167 GiB de RAM de host, `file=0`, greedy `temperature=0`, cache sin calentar `c=0`):

| Modelo y pack | Flags | Carga y colocacion | Prefill (`pp`) | Decode (`tg`) | Notas |
|---|---|---|---|---|---|
| HY4-Flash (`florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt@bfc8aa11`, 139,7 GiB) | `--kv fp8 --max-context 262144 --ple-io ram --vision dynamic --conversation-cache-disk-mib 0` | 369,3 s (73,6 GiB HBM + 4,6 GiB RAM + 59,0 GiB Engram en RAM) | 1.416 tok/s (10,6K tok) | 80,0-83,3 tok/s (pico 96,5 tok/s) | 99,5% HBM hit, 0,0% PCIe; DFly2 `spec=8` (`acc=48-59%`); SigLIP2 127,7 ms |
| Gemma 4 31B (`jesdga/Gemma-4-Basalt@cb6c5e5d` NVFP4-F8, 21,2 GiB) | `--kv fp8 --max-context 262144 --vision dynamic` | 10,0 s (20,6 GiB HBM + 2,6 GiB RAM) | 1.060 tok/s (12,3K tok) | 45,5 tok/s (corto) / 35,2 tok/s (12,3K) | Prefill FP8 sin ramificaciones; `spec=7` (`acc=28-63%`); vision 207,7 ms |
| GLM-5.3-Flash (`genevera/GLM-5.3-Flash-Uncensored-Basalt@2200f78d` NVFP4.basalt, 170,6 GiB) | `--max-context 131072` (`--spec` y `--kv` omitidos) | 439,8 s (60,5 GiB HBM + 104,1 GiB RAM, 100-119/288 expertos) | 178,8 tok/s (8,25K tok, +19,6% vs v0.7.2) | 15,3 tok/s (16,3 respuesta, +21% vs v0.7.2) | `hit=89,1%`, `pcie=3,6%`; 6 chunks de prefill de 1.388 tok (3.910 MiB libres frente a ring de 7,59 GiB) |

## Requisitos de hardware

- GPU objetivo: NVIDIA A100 (SXM4 40/80GB) y A30, arquitectura `sm_80`. El parche tambien mantiene compatibilidad con `sm_86` (RTX 3090, A40).
- Driver CUDA >= 13.0 requerido.
- VRAM estimada segun modelo: 20,6 GiB para Gemma 4 31B NVFP4-F8; 73,6 GiB para HY4-Flash en Q4_K/Q3_K; 60,5 GiB para GLM-5.3-Flash NVFP4 con descarga a RAM.
- RAM de host: 167 GiB en las pruebas; GLM-5.3-Flash necesita 104,1 GiB en RAM y HY4-Flash 59,0 GiB de Engram en RAM.
- No cabe en GPU consumer de gama media; en RTX 3090 (`sm_86`) solo caben modelos pequenos cuantizados.
- Despliegue: binarios precompilados (`basalt serve`, `basalt-bench`, `basalt-device`, `basalt-vision`) o compilacion con CMake + Ninja (`-DCMAKE_CUDA_ARCHITECTURES=80-real -DBASALT_MODELS=all`).
- Latencia y throughput: ver tabla de benchmarks (prefill 178-1.416 tok/s; decode 15,3-83,3 tok/s segun modelo y contexto).

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino un paquete de binarios de un motor de inferencia; no hay modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse como LLM ni usarse para tareas de generacion por si mismo.
- Solo funciona en Linux x86_64 con CUDA >= 13.0 y GPUs `sm_80`/`sm_86`; no hay binarios para Windows ni macOS.
- El fallback de prefill FP8 en `sm_80` es una conversion a FP16, por lo que puede diferir numericamente del prefill FP8 nativo de `sm_89+`.
- `prefill_mxfp8` queda deshabilitado en arquitecturas inferiores a `sm_89` (stub solo en host).
- Los binarios dependen de la rama PR #7 de `dunkman/Basalt-Ampere` (commit `f9a277b2`); cambios upstream pueden romper la compatibilidad.
- Los modelos que se sirven (Gemma 4, GLM-5.3-Flash, HY4-Flash) tienen sus propias licencias y restricciones, independientes de la licencia MIT del motor. GLM-5.3-Flash aparece etiquetado como "Uncensored", lo que implica riesgos de contenido no filtrado en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Los benchmarks se midieron en una unica configuracion (A100-SXM4-80GB, greedy, cache sin calentar); el rendimiento en otros entornos puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/vadimbz/basalt-ampere-sm80-cu130
- Dataset de recetas: https://huggingface.co/datasets/vadimbz/ampere-llm-inference-recipes
- Fork upstream: https://github.com/dunkman/Basalt-Ampere
- Repositorio original: https://github.com/jesdga95/basalt
- PR upstream #6: https://github.com/dunkman/Basalt-Ampere/pull/6
- PR upstream #7: https://github.com/dunkman/Basalt-Ampere/pull/7#issuecomment-7705794280
