# NekoPatsu/sd-forge-neo-EXL-Loader

## Resumen

`sd-forge-neo-EXL-Loader` es una extensión independiente para Stable Diffusion WebUI Forge - Neo, desarrollada por el usuario NekoPatsu, que permite cargar y ejecutar de forma nativa modelos cuantizados con ExLlamaV3 (EXL3) empaquetados como ficheros `.safetensors` con pesos `.trellis`. No es un modelo generativo en sí, sino una pieza de infraestructura de cuantización orientada a modelos de difusión (DiT y UNet), codificadores de texto y parches de codificador visual (VL). Su implementación se apoya en kernels EXL3 "bit-exact" escritos íntegramente en Triton, sin dependencias de compilador C++ ni de CUDA, y sin modificar el núcleo de Forge-Neo.

La relevancia de esta extensión radica en que lleva la cuantización de precisión mixta tipo trellis, habitual en el ecosistema de modelos de lenguaje, al terreno de la generación de imágenes en Forge-Neo. Soporta todos los anchos de bits enteros de 1 a 8 y medios bits (1,5 / 2,5 / 3,5 bpw) en los tres codebooks de EXL3 (`mul1`, `mcg`, `3inst`), con una ruta de ejecución auto-adaptativa según la GPU: en GPUs con Tensor Cores INT8 aplica una GEMM INT8 con rotación de dominio y epílogo fusionado, y en GPUs más antiguas recurre a un kernel A16 fusionado de bloques 128×128. El autor reporta que la ruta por defecto supera en velocidad a la referencia en BF16 nativo.

La extensión cubre las 13 arquitecturas DiT/UNet de Forge-Neo (Anima, FLUX.1, FLUX.2, MOSS-Image, Krea-2, Qwen-Image, Qwen-Image 2.1, Z-Image, Lumina 2, Wan 2.1, Chroma, PiD y SDXL/SD) y varios codificadores de texto (Qwen3.5-9B, Qwen3, Qwen3-VL, Qwen2.5-VL, Gemma2-2B y T5/UMT5), además de mantener las tablas de embeddings en RAM de CPU para ahorrar VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extensión de software para Forge-Neo; kernels Triton de descompresión EXL3 (trellis) y GEMM INT8/A16; no es un modelo con arquitectura propia |
| Parametros totales | No aplica (carga modelos de terceros cuantizados en EXL3) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica como modelo; en codificadores de texto el autor reporta codificación de prompts con secuencias de 32, 64 y 128 tokens |
| Tipos de cuantizacion | EXL3 trellis de 1 a 8 bpw enteros y 1,5 / 2,5 / 3,5 bpw fraccionarios; codebooks `mul1`, `mcg` y `3inst`; también soporta mezclas con BF16, INT8 y GGUF en un mismo modelo |
| Idiomas soportados | No disponibles (la documentación está en inglés y chino simplificado) |
| Licencia | No disponible |
| Formato de pesos | `.safetensors` con pesos `.trellis` de ExLlamaV3 |

## Arquitectura y entrenamiento

La extensión no entrena modelos: implementa kernels de inferencia. El componente central es un conjunto de kernels Triton para descomprimir matrices trellis EXL3 y ejecutar la multiplicación. En GPUs con Tensor Cores INT8, la ruta por defecto aplica una rotación de dominio en el eje de activaciones (H128), desempaqueta en INT8 con la operación entera `((bsum - 509) >> 2)` en cuatro bloques coalescidos y lanza una única GEMM `mma.row.col` con epílogo fusionado `H128 * svh + bias` en registros. En GPUs sin Tensor Cores INT8, o forzando `--exla16`, se usa un kernel de super-bloque 128×128 que desempaqueta trellis y aplica dos rotaciones de Sylvester H128 en una sola pasada, con cuantización de activaciones desactivada (WxA16/WxA32).

Para codificadores de texto y lotes pequeños (M entre 1 y 512, casos `adaln` y `cross_kv`), la extensión aplica la rotación H128 en el lado de las activaciones y evita mantener pesos FP16 persistentes en memoria. Las tablas de embeddings `embed_tokens` se mantienen en RAM de CPU y se decodifican al vuelo solo las filas correspondientes a los tokens del prompt activo. El autor también describe detección opcional de `exllamav3_ext`: si está instalado, acelera la descompresión trellis y la reconstrucción H128, pero no es una dependencia obligatoria. No se describe ningún proceso de entrenamiento, dataset ni ajuste por RLHF/DPO, porque no aplica.

## Capacidades

- Carga nativa de modelos de difusión cuantizados en EXL3 en Forge-Neo, tanto DiT como UNet, con proxy de formas `meta` de 0 bytes en `huggingface_guess` para las 13 arquitecturas soportadas.
- Soporte de codificadores de texto EXL3: Qwen3.5-9B (con parche VL de QKV separado y descarga perezosa a CPU), Qwen3 (0.6B, 4B, 8B), Qwen3-VL (4B, 8B), Qwen2.5-VL, Gemma2-2B y T5/UMT5.
- Soporte de codificador visual (VL) mediante QKV separado con descarga perezosa a CPU, con 0 MB de VRAM en reposo.
- Compatibilidad con LoRA: fuerza el modo LoRA online seguro en modelos `exl3`, evalúa LoRA estándar mediante un bypass en espacio de activaciones con `addmm_` sin asignaciones y recurre a la carga completa del peso para variantes exóticas (`DoRA`, `LoKr`, `LoHa`).
- Convivencia sin conflictos con `sd-forge-neo-BetterOnlineQuant` y `sd-forge-neo-BetterGGUF` en cualquier orden de carga, mediante paso explícito de `ForgeOperationsEXL3`.
- Autodetección de hardware por dispositivo y selección automática del backend más rápido verificado, con retroceso a WxA16/WxA32 en GPUs sin Tensor Cores INT8.
- Instalación automática de Triton mediante `preload.py` e `install.py`.
- No se documentan capacidades de razonamiento, tool calling, agentes, matemáticas ni generación de código, porque la extensión no es un modelo generativo de texto.

## Casos de uso

- Generación de imágenes en Forge-Neo con modelos DiT/UNet cuantizados en EXL3: la extensión permite cargar checkpoints comprimidos con pesos trellis y ejecutarlos sin recompilar nada, reduciendo la VRAM residente del DiT de 3,73 GiB a 1,36 GiB en el caso medido por el autor.
- Ejecución de modelos con mezcla de precisiones en un mismo fichero: los checkpoints que combinan BF16, INT8, GGUF y EXL3 (por ejemplo, Anima con Qwen3-0.6B mixto o `llm_adapter` en EXL3) se cargan sin editar el núcleo de Forge-Neo.
- Inferencia en GPUs de gama media o antigua: en Turing (RTX 2060–2080 Ti) o en GPUs sin Tensor Cores INT8, la extensión detecta el hardware y activa la ruta A16 fusionada, manteniendo el modelo funcional sin dependencias de CUDA C++.
- Codificación de prompts con codificadores de texto cuantizados: para Qwen3.5-9B a 3,09 bpw el autor reporta codificación de secuencias de 32, 64 y 128 tokens en 110 ms, 107 ms y 124 ms respectivamente, con 2,55 GiB de VRAM residente, lo que resulta adecuado para flujos interactivos de texto a imagen.
- Despliegue de codificadores visuales (VL) con memoria limitada: el QKV separado con descarga perezosa a CPU deja 0 MB de VRAM del codificador visual en reposo, útil en entornos que alternan tareas de visión y difusión en la misma GPU.
- Aplicación de LoRA sobre modelos EXL3 en producción: el bypass `addmm_` en espacio de activaciones permite aplicar LoRA estándar sin materializar pesos completos, con una pasada de validación reportada (`max_delta_err = 0.0076`), útil para servir múltiples adaptadores sobre un único checkpoint cuantizado.
- Evaluación comparativa de cuantizaciones: la ruta `--exla16` permite comparar cuantización de activaciones frente a activaciones en precisión completa sobre el mismo checkpoint, con métricas de PSNR, MAE y similitud de latente reportadas por el autor.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de las mediciones publicadas por el autor en la model card, realizadas en una RTX 4070.

Modelo DiT `anima-turbo-v1.2b-WQ-EXL-Compact.safetensors` (1,453 GiB frente a 3,90 GiB en BF16), resolución 1024², 8 pasos:

| Modo | Velocidad en caliente | VRAM residente del DiT | PSNR medio (6 semillas) | PSNR mínimo | MAE | Similitud de latente |
|---|---|---|---|---|---|---|
| Referencia BF16 (3,90 GiB) | 1,93 s/imagen | 3,73 GiB | — | — | — | — |
| Por defecto (W8A8 INT8 TC + H128) | 1,60 s/imagen (1,20× BF16) | 1,36 GiB | 23,08 dB | 18,17 dB | 7,68 | 0,9699 |
| `--exla16` (A16 fusionado 128×128) | 2,20 s/imagen (0,87× BF16) | 1,36 GiB | 22,75–23,20 dB | 18,27 dB | 7,13 | 0,9722 |

Otros datos de rendimiento reportados para el DiT:

- Desempaquetado INT8 en cuatro bloques: 452 GB/s.
- Rotación `pre-H128` en una pasada: 499 GB/s.
- GEMM INT8 `mma.row.col`: hasta 190 TOPS en RTX 4070, que el autor cifra en un 16 % más rápido que `exllamav3_ext.igemm_had_dequant` nativo en C++ CUDA.
- Tiempo de carga en frío: 0,60 s, con 0 tensiones ausentes y 0 inesperadas en 452 capas DiT y 62 capas `llm_adapter`.
- LoRA en vivo: PASS (`max_delta_err = 0.0076`).

Codificador de texto y VL `Qwen3.5-9B-Uncensored-TE.WQEXL.safetensors` + TE-VL, a 3,09 bpw:

| Metrica | Resultado |
|---|---|
| Tiempo de carga (TE + VL) | 0,09 s (0 ausentes / 0 inesperadas) |
| VRAM residente / pico del codificador de texto | 2,55 GiB / 2,67 GiB (`embed_tokens` y `visual` en CPU) |
| Codificación de prompt (sec. 32 / 64 / 128) | 110 ms / 107 ms / 124 ms (GatedDeltaNet rápido; 8,0× más rápido que `int-compact`) |
| Fidelidad frente a BF16 (16 no vistas) | cos medio = 0,99002; cos mínimo = 0,98318; MAE = 0,20256 |

No se han publicado resultados de benchmarks estándar de terceros (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: en el caso medido por el autor con el DiT Anima cuantizado e INT8 TC, la VRAM residente del DiT es de 1,36 GiB frente a 3,73 GiB de la referencia BF16. Para el codificador de texto Qwen3.5-9B a 3,09 bpw con VL, la VRAM residente es de 2,55 GiB y el pico de 2,67 GiB.
- GPUs recomendadas: el autor ha verificado la matriz de soporte para NVIDIA Blackwell, Hopper, Ada y Ampere (RTX 50/40/30, H100, A100) con la ruta Triton completa (desempaquetado, A16 fusionado 128×128 y Tensor Cores INT8 rotados). Para Turing (RTX 2060–2080 Ti, SM 7.5) la ruta INT8 TC no está marcada como disponible y se usa la ruta A16 auto-detectada.
- GPU de consumo: sí cabe; los benchmarks completos se ejecutaron en una RTX 4070, y en un caso el modelo cuantizado ocupa 1,36 GiB de VRAM frente a 3,73 GiB en BF16.
- Despliegue: la extensión se instala en Stable Diffusion WebUI Forge - Neo; requiere Triton, que `preload.py` e `install.py` pueden instalar automáticamente. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: para el DiT Anima, 1,60 s/imagen en la ruta por defecto y 2,20 s/imagen con `--exla16` frente a 1,93 s/imagen en BF16 (RTX 4070, 1024², 8 pasos). Para el codificador de texto, 110–124 ms por prompt según longitud de secuencia.
- Dependencias opcionales: si `exllamav3_ext` está presente en el entorno, la extensión lo detecta y acelera la descompresión trellis (0,027 ms) y la reconstrucción `reconstruct_had_slice` A16 (0,106 ms), sin ser obligatorio.

## Comparativa con modelos similares

| Aspecto | sd-forge-neo-EXL-Loader | sd-forge-neo-BetterOnlineQuant | sd-forge-neo-BetterGGUF | exllamav3 nativo |
|---|---|---|---|---|
| Función | Cargar modelos EXL3 (trellis) en Forge-Neo | Cuantización online para Forge-Neo | Cargar modelos GGUF en Forge-Neo | Referencia EXL3 en C++/CUDA |
| Formatos de peso | `.safetensors` con `.trellis` EXL3 | No disponible en la información | GGUF | EXL3 |
| Dependencia de compilador C++/CUDA | No (Pure-Triton) | No disponible en la información | No disponible en la información | Sí |
| Convivencia | Sí, con BetterOnlineQuant y BetterGGUF en cualquier orden | Sí, según el autor | Sí, según el autor | No aplica |
| Soporte de LoRA en modelos EXL3 | Sí (bypass en activaciones y retroceso completo para DoRA/LoKr/LoHa) | No disponible en la información | No disponible en la información | No disponible en la información |
| Rendimiento reportado | Hasta 190 TOPS en RTX 4070; 1,20× BF16 en el caso DiT medido | No disponible | No disponible | `igemm_had_dequant` nativo, citado como un 16 % más lento que la ruta Triton del autor |
| Licencia | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos de rendimiento y fidelidad provienen únicamente del autor y de una sola GPU (RTX 4070); no hay evaluaciones independientes publicadas.
- Las métricas de calidad de imagen reportadas (PSNR, MAE, similitud de latente) corresponden a un checkpoint concreto (`anima-turbo-v1.2b-WQ-EXL-Compact`) y no deben generalizarse a otros modelos o cuantizaciones.
- La ruta por defecto cuantiza activaciones a INT8, lo que introduce una pérdida de fidelidad mensurable (23,08 dB de PSNR medio frente a la referencia BF16); para aplicaciones sensibles a la fidelidad numérica existe la ruta `--exla16`, a costa de velocidad (2,20 s/imagen frente a 1,60 s/imagen).
- La licencia del repositorio no está disponible; no puede confirmarse el uso comercial de la extensión ni de los modelos cuantizados que se carguen con ella, que dependen de su propia licencia.
- No es un modelo de lenguaje ni de propósito general: no aplican evaluaciones de sesgo, alucinación o capacidades de razonamiento. Los sesgos y limitaciones de calidad de imagen dependen del modelo de difusión subyacente.
- El número de descargas registrado en la fecha de la ficha es 0 y el repositorio es muy reciente (creado el 2026-12-29), por lo que la madurez y el soporte a largo plazo no están contrastados.
- El soporte completo con Tensor Cores INT8 se limita a GPUs NVIDIA Blackwell, Hopper, Ada y Ampere; en Turing u otras GPUs la ruta A16 es la disponible, con menor rendimiento en el caso medido.
- El autor declara soporte para 13 arquitecturas DiT/UNet y varios codificadores de texto concretos; arquitecturas fuera de esa lista no están cubiertas por el proxy de formas `meta`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Extensión relacionada `sd-forge-neo-BetterOnlineQuant`: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterOnlineQuant
- Extensión relacionada `sd-forge-neo-BetterGGUF`: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
- Documentación en chino simplificado: `README_zh.md` dentro del mismo repositorio
