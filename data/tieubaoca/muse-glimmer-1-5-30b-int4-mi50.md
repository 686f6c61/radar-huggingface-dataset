# tieubaoca/Muse-Glimmer-1.5-30B-INT4-mi50

## Resumen
Muse-Glimmer-1.5-30B-INT4-mi50 es un paquete de artefactos binarios preconvertidos (formato propietario `.mi50` v1) derivado de los checkpoints oficiales de Meta `Muse-Glimmer-1.5-30B-INT4` y su asistente especulativo DFlash-2. Lo publica el usuario `tieubaoca` y su proposito es permitir la ejecucion del modelo multimodal (texto + vision) en una unica tarjeta AMD Instinct MI50 de 32 GiB mediante el motor nativo en C++20/HIP para `gfx906` (Wave64) denominado `muse-glimmer-1.5-gfx906`.

El problema que resuelve es de despliegue: el motor `gfx906` no carga safetensors directamente, sino un contenedor con un diseno de memoria especifico (intercalado de nibbles, proyecciones fusionadas, pares de escala y offset en FP16) optimizado para las instrucciones `v_dot4_i32_i8` de Vega 20 y para lecturas alineadas `O_DIRECT` desde NVMe. La conversion es sin perdida y reversible bit a bit respecto a los checkpoints cuantizados QAT originales, sin recuantizar ni reentrenar.

Es relevante porque documenta un caso real de repurposing de hardware de datacenter de generacion anterior (AMD MI50, fuera de soporte oficial de ROCm moderno) para servir un modelo de 30B en 4 bits con asistente especulativo y torre de vision, algo poco frecuente en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LM + torre de vision) con asistente especulativo DFlash-2; detalles de capas no disponibles |
| Parametros totales | 30B nominales segun el nombre del modelo base (distribucion exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT Q4 de 4 bits (`fractional_q4`) con escalas y offsets FP16; esquema etiquetado como `w4a8` en los tags; tensores de normalizacion y sesgo en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor binario propietario `.mi50` v1 (`MI50CNT\0`), compatible solo con `muse-glimmer-1.5-gfx906`; safetensors originales excluidos del repo |

## Arquitectura y entrenamiento
El modelo subyacente combina un modelo de lenguaje cuantizado mediante quantized-aware training (QAT) con un codificador de vision y un asistente especulativo DFlash-2 para decodificacion especulativa. El paquete reorganiza las matrices Q4 del objetivo (418 matrices Q4 y 209 normas BF16) en un unico fichero `glimmer-target.mi50`, fusionando `q_proj`, `k_proj`, `v_proj` y `g_proj` en un par `self_attn.qkvg` por capa e intercalando por filas `mlp.gate_proj` y `mlp.up_proj` en `mlp.gate_up` para kernels SwiGLU fusionados.

La innovacion principal es de formato y disposicion de memoria, no de entrenamiento: los codigos de 4 bits se reempaquetan de la disposicion par/impar de Meta a cuatro nibbles bajos seguidos de cuatro altos por cada dword de 32 bits, y las escalas y offsets FP16 se apilan como pares `(scale, offset)` de forma `[rows, K/256, 2]`. El asistente DFlash-2 (36 matrices Q4 y 45 tensores BF16) se repaqueta igual, mientras que la torre de vision se separa en `glimmer-vision.mi50` (~1.66 GB) con los codigos Q4 verbatim, sin intercalado. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento y generacion de lenguaje por parte del LM cuantizado en 4 bits.
- Decodificacion especulativa mediante el asistente DFlash-2 para acelerar la generacion.
- Ejecucion de inferencia multimodal en una unica AMD MI50 32 GiB con el motor `gfx906`.
- Carga opcional de la torre de vision: el modo solo texto puede omitir los ~1.66 GB del codificador visual.
- Deteccion de integridad a nivel de contenedor: SHA-256 por tensor, `dir_sha256` y `header_sha256` embebidos.
- Soporte de tool calling, agentes, capacidades multilingues y modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia multimodal en hardware legado: servir el modelo en una MI50 32 GiB aprovechando el motor `gfx906`, evitando equipos con GPUs de generacion actual para tareas de descripcion de imagenes o preguntas visuales.
- Servicio solo texto con arranque rapido: omitir `glimmer-vision.mi50` para desplegar unicamente el LM en escenarios de generacion de texto, reduciendo el espacio cargado y el tiempo de arranque.
- Generacion acelerada con decodificacion especulativa: cargar `glimmer-assistant.mi50` junto al objetivo para reducir la latencia por token en cargas interactivas.
- Archivo y verificacion de integridad de pesos: usar el contenedor como almacenamiento auto-verificable, con SHA-256 por tensor y por directorio, en pipelines de distribucion de modelos a nodos con MI50.
- Lectura eficiente desde NVMe: emplear el alineamiento de 4096 bytes del inicio de datos y de 256 bytes por tensor para lecturas `O_DIRECT` en servidores con almacenamiento frio y RAM limitada.
- Investigacion en reempaquetado de cuantizacion: servir como referencia reproducible del proceso de traduccion entre safetensors QAT de Meta y disposiciones `gfx906` (intercalado de nibbles, `gate_up` emparejado).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- GPU objetivo: una AMD Instinct MI50 32 GiB (arquitectura Vega 20, `gfx906`, Wave64).
- VRAM estimada: los artefactos suman ~17.80 GB en disco, lo que deja margen dentro de los 32 GiB de la MI50 para KV cache, activaciones y contexto.
- Tamano de artefactos: `glimmer-target.mi50` ocupa 13.38 GiB; la torre de vision ~1.66 GB y se puede omitir en modo texto.
- GPU recomendadas por el autor: exclusivamente MI50; no hay soporte documentado para otras GPU.
- GPU de consumo: no aplica; no se indica compatibilidad con GPU de consumo ni con CUDA.
- Opciones de despliegue: exclusivamente el motor `muse-glimmer-1.5-gfx906` (C++20/HIP). No compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad / formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-mi50 (este) | 30B nominales | No disponible | Q4 QAT (w4a8) | Apache-2.0 | `.mi50` v1, solo motor `gfx906` |
| Muse-Glimmer-1.5-30B-INT4 (Meta, base) | 30B nominales | No disponible | Q4 QAT (`fractional_q4`) | Apache-2.0 | Safetensors, ecosystem estandar |
| Muse-Glimmer-1.5-30B-INT4-assistant | Asistente especulativo | No disponible | Q4 QAT | Apache-2.0 | Safetensors, requiere el objetivo |

No hay en la informacion proporcionada datos sobre otros modelos de la misma categoria con los que comparar parametros de rendimiento, contexto o resultados de benchmarks.

## Limitaciones y advertencias
- Incompatibilidad total con el ecosistema estandar: los ficheros no se pueden cargar directamente con `transformers`, `vLLM` ni `llama.cpp`; solo funcionan con `muse-glimmer-1.5-gfx906`.
- Reempaquetado especifico para `gfx906` Wave64: los intercalados de nibbles y las proyecciones fusionadas estan ligados a esa arquitectura y no son portables.
- El repositorio excluye los safetensors originales, `adapters/` y `gemv-v1/`; no contiene los pesos en formato universal.
- Autor no verificado (`tieubaoca`, 0 descargas y 0 likes en el momento de la ficha): el paquete es de terceros sobre checkpoints de Meta y conviene validar las SHA-256 publicadas en `SHA256SUMS.txt`.
- Idioma de la documentacion y del modelo no especificados; no se puede garantizar rendimiento multilingue.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluacion de calidad del modelo base en los materiales disponibles.
- La licencia Apache-2.0 del contenedor hereda la del modelo base; revisar las condiciones de uso antes de despliegues comerciales.

## Enlaces
- Hugging Face: https://huggingface.co/tieubaoca/Muse-Glimmer-1.5-30B-INT4-mi50
- Repositorio del motor: https://github.com/remiehneppo/muse-glimmer-1.5-gfx906
- Modelo base (target + vision + tokenizer): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Asistente especulativo DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
