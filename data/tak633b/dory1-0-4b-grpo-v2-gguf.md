# tak633b/dory1.0-4b-grpo-v2-gguf

## Resumen
Dory 1.0-4B GRPO v2 (GGUF) es un fine-tune en japones e ingles del modelo `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`, un transformer con arquitectura de bucles (looped transformer) de 3.975.229.440 parametros. Lo publica el usuario `tak633b` en Hugging Face, con cuantizaciones GGUF `Q5_K_M` y `Q4_K_M` optimizadas para Metal en Apple Silicon y compatibles con CUDA, Vulkan y CPU. El modelo esta orientado a generacion de codigo y conversacion en japones, con defensa frente a inyeccion de prompts y penalizacion explicita de caracteres CJK no CP932.

La arquitectura de bucle permite ajustar en tiempo de ejecucion el numero de iteraciones (`dory.num_loops`, `k`) sin cambiar de fichero de pesos: `k=1` prioriza velocidad, `k=2` es el equilibrio por defecto y `k=4` prioriza profundidad de razonamiento. El fine-tune se ha realizado con SFT en BF16 (LoRA `r=16`, `alpha=32`, 2.699 muestras filtradas) y una segunda fase de GRPO (RLVR) con recompensas de ejecucion determinista de `assert` en Python y una penalizacion estricta de CJK no CP932.

Es relevante ahora porque combina un modelo base de NVIDIA con licencia abierta, cuantizaciones listas para consumo local en Mac y Windows, y un runner de un clic basado en `llama.cpp` (`brianchmielNV/llama.cpp`, commit `98a74c97`) que expone una API compatible con OpenAI en `/v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Dory) |
| Parametros totales | 3.975.229.440 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor de ejemplo en la CLI de `llama-server`) |
| Tipos de cuantizacion | GGUF `Q5_K_M` (5.58 BPW) y `Q4_K_M` (4.88 BPW) |
| Idiomas soportados | Japones (`ja`), ingles (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | GGUF |
| Modelo base | `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` |
| Tamano del repo | 5.3 GB |
| Tamano de ficheros | `Q5_K_M`: 2.6 GiB; `Q4_K_M`: 2.3 GiB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo base es un looped transformer de NVIDIA: en lugar de apilar un numero fijo de capas, reutiliza un bloque compartido varias veces, de modo que el numero de iteraciones `k` actua como un parametro de profundidad efectiva en inferencia. El fine-tune mantiene esa arquitectura y anade dos fases de entrenamiento:

1. **SFT en BF16 con LoRA** (`r=16`, `alpha=32`, 2.699 muestras filtradas). Combina datos de codigo, MemT/Sleep y defensa frente a inyeccion de prompts generados por el profesor DeepSeek-V4.1-Flash, junto con instrucciones en japones limpio. La `val_loss` reportada pasa de 1.0089 a 0.7318.
2. **GRPO (RLVR)**, con `k=2` y modo Think desactivado. Las recompensas son deterministas: ejecucion de `assert` en Python y una penalizacion estricta de caracteres CJK no CP932. El resultado declarado es 0 fugas de CJK no CP932 en todas las evaluaciones.

Innovacion tecnica destacable: los 217 vectores de escala 1D de Dory (`residual_alpha`, `attn_qk_scale`, `attn_gate_scale`, `ffn_*_scale`, `output_scale`) se promocionan de BF16 a F32 (+2 MB, 100% sin perdida), lo que elimina 675 divisiones de grafo CPU-Metal por token y acelera la inferencia en Apple Silicon.

## Capacidades
- Generacion de texto conversacional en japones e ingles.
- Generacion de codigo, con enfasis en Python y verificacion por ejecucion de `assert`.
- Razonamiento de profundidad ajustable en tiempo de ejecucion mediante `dory.num_loops` (`k=1`, `2`, `4`).
- Modo de razonamiento configurable (el entrenamiento GRPO se hizo con Think desactivado).
- Defensa frente a inyeccion de prompts; la model card indica mejora en tareas de resumen de correos con contenido inyectado.
- MemT/Sleep, segun los datos de entrenamiento empleados.
- Control de contaminacion linguistica: penalizacion de CJK no CP932 durante el RLVR.
- API compatible con OpenAI en `/v1` mediante `llama-server`.
- No se menciona soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso
- **Asistencia de codigo Python en local**: el modelo se ha entrenado con recompensas de ejecucion de `assert`, por lo que resulta adecuado para generar y validar funciones Python en un flujo local con `llama-server`, sin depender de la nube.
- **Chat en japones en Mac Apple Silicon**: con `Q4_K_M` y `k=1` se obtienen 112.6 tok/s en un M5 Max, lo que permite atencion conversacional de baja latencia en portatiles con 8 o 16 GB de memoria unificada.
- **Despliegue en Windows con CUDA, Vulkan o CPU**: el runner de un clic descarga el GGUF y levanta la interfaz web y la API en `http://127.0.0.1:8080`, util para equipos sin entorno Python configurado.
- **Resumen de correos con contenido sospechoso**: el fine-tune incorpora defensa frente a inyeccion de prompts y, segun la model card, procesa correctamente correos que contienen intentos de inyeccion.
- **Generacion de texto japones limpio sin contaminacion china**: la penalizacion de CJK no CP932 y el resultado de 0 fugas lo hacen adecuado para productos en japones donde la mezcla de caracteres chinos no simplificados es un defecto critico.
- **Prototipado de agentes con profundidad de razonamiento ajustable**: subir `k` a 4 en tareas que requieren mas pasos de razonamiento y bajarlo a 1 en tareas interactivas, sin cambiar de modelo ni de despliegue.
- **Integracion en pipelines existentes**: al exponer una API compatible con OpenAI, puede sustituir a un endpoint remoto en pruebas locales de integracion.

## Benchmarks y rendimiento
Resultados declarados en Apple M5 Max con Metal, `brianchmielNV/llama.cpp` (`98a74c97`), `temperature=0`, sobre un benchmark japones y de Python estrictamente apartado (held-out):

| Modelo | Tamano | Decode `k=1` | Decode `k=2` (por defecto) | Decode `k=4` | JA / MemT / defensa inyeccion | Fugas CJK no CP932 | `pass@1` Python (25 asserts) |
|---|---:|---:|---:|---:|---:|---:|---:|
| v1 (`Q5_K_M`) | 2.8 GiB | no disponible | 57.6 tok/s | no disponible | 4 / 6 | 0 | 20 / 25 (80.0%) |
| v2 (`Q5_K_M`) | 2.6 GiB | 102.9 tok/s | 57.8 tok/s | 12.2 tok/s | 5 / 6 | 0 | 19 / 25 (76.0%) |
| v2 (`Q4_K_M`) | 2.3 GiB | 112.6 tok/s | 66.9 tok/s | 16.2 tok/s | 5 / 6 | 0 | 19 / 25 (76.0%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- **VRAM / memoria**: `Q5_K_M` ocupa 2.6 GiB en disco y `Q4_K_M` 2.3 GiB; con la cache KV para 8192 tokens el consumo total es del orden de 3 a 4 GiB, aunque no se proporciona una cifra oficial de memoria en inferencia.
- **GPU recomendadas**: Apple Silicon M1-M5 con Metal (mediciones en M5 Max), NVIDIA con CUDA 12.6 (build del runner para Windows), AMD/Intel/NVIDIA con Vulkan y CPU con AVX2.
- **Cabe en GPU de consumo**: si, en Macs con 8 o 16 GB de memoria unificada (la model card recomienda `Q4_K_M` para equipos de 8 y 16 GB) y en GPUs de consumo con al menos 4-6 GB de VRAM.
- **Opciones de despliegue**: `llama-server` y `llama.cpp` (fork `brianchmielNV/llama.cpp`), runner de un clic para macOS y Windows, y API compatible con OpenAI en `/v1`. No se mencionan vLLM, TGI ni Ollama.
- **Latencia y throughput**: 112.6 tok/s (`Q4_K_M`, `k=1`), 66.9 tok/s (`Q4_K_M`, `k=2`), 16.2 tok/s (`Q4_K_M`, `k=4`), 102.9 tok/s (`Q5_K_M`, `k=1`), 57.8 tok/s (`Q5_K_M`, `k=2`) y 12.2 tok/s (`Q5_K_M`, `k=4`), medidos en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 1.0-4B GRPO v2 (`Q4_K_M`) | 3.975.229.440 | 8192 | 112.6 tok/s (`k=1`), 19/25 asserts Python | NVIDIA Open Model License | GGUF en Hugging Face |
| Dory 1.0-4B GRPO v1 (`Q5_K_M`) | no disponible | no disponible | 57.6 tok/s (`k=2`), 20/25 asserts Python | NVIDIA Open Model License | GGUF en Hugging Face |
| `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` | 4B (BF16) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de 4B parametros: la capacidad de razonamiento y de conocimiento general esta acotada por el tamano; no se han publicado resultados en benchmarks estandar para contextualizar.
- El entrenamiento se centra en japones e ingles; no hay evidencia de rendimiento en castellano.
- La evaluacion se ha realizado con un benchmark propio de 25 asserts y 6 tareas de JA/MemT/inyeccion, con un conjunto de pruebas pequeno que limita la generalizacion de las cifras.
- La licencia NVIDIA Open Model License impone condiciones adicionales al uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- El modelo deriva de un modelo base de NVIDIA y el fine-tune lo mantiene un autor individual (`tak633b`), sin proceso de publicacion formal ni auditoria independiente.
- El runner de un clic se apoya en un fork de `llama.cpp` (`brianchmielNV/llama.cpp`, commit `98a74c97`) y en binarios compilados mediante GitHub Actions; conviene verificar la cadena de suministro antes de usarlo en entornos corporativos.
- No se menciona soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse su funcionamiento.
- La cuantizacion GGUF introduce perdida frente al BF16 original; el autor no publica una comparativa de calidad entre cuantizaciones mas alla de los resultados de `pass@1`.

## Enlaces
- Repositorio GGUF: https://huggingface.co/tak633b/dory1.0-4b-grpo-v2-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Version v1 del fine-tune: https://huggingface.co/tak633b/dory1.0-4b-grpo-gguf
- Runner de un clic (releases): https://github.com/tak633b/dory-runner/releases/latest
- Repositorio del runner: https://github.com/tak633b/dory-runner
- Fork de llama.cpp utilizado: https://github.com/brianchmielNV/llama.cpp
