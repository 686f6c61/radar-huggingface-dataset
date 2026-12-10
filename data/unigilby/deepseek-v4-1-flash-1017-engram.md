# unigilby/DeepSeek-V4.1-Flash-1017-engram

## Resumen

DeepSeek-V4.1-Flash-1017-engram es un paquete de activos complementarios publicado por el usuario unigilby para el modelo DeepSeek-V4.1-Flash de DeepSeek. No contiene los pesos principales del modelo: incluye unicamente las tablas de lookup Engram preempaquetadas en formato NVMe (188,834 GiB en 6 ficheros) que el autor extrae de los shards 47 y 48 del modelo upstream sin modificarlos. El objetivo es evitar tener que regenerar dichas tablas localmente y permitir el prefetch especulativo desde disco en equipos Apple Silicon.

El paquete esta disenado para el stack TensorFold (libreria `tensorfold`, formato de pesos SiOQ) sobre Apple M3 Ultra y M5 Ultra con 512 GB de memoria unificada y Metal. Las tablas se almacenan con un layout intercalado por filas de 264 B/row, de modo que los 188,8 GiB de pesos Engram "frios" permanecen en NVMe en lugar de ocupar RAM cableada de la GPU, con una latencia p99 de stall de 0,406 ms segun el autor.

Es relevante para quienes despliegan DeepSeek-V4.1-Flash (un MoE multimodal con vision) en hardware Apple de gran capacidad: el paquete promete paridad byte a byte con el modelo upstream (divergencia KL 0,0000, acuerdo top-1 del 100%) y acelera la carga mediante cache de prefijo `.sioq-kv`. La licencia es MIT, aunque el modelo base upstream conserva sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) del modelo base DeepSeek-V4.1-Flash; este repo contiene tablas Engram NVMe, no pesos del transformer |
| Parametros totales | no disponible (no se especifican en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens en la configuracion de servido verificada (`--context 1048576`) |
| Tipos de cuantizacion | Upstream: FP8 UE8M0 + expertos MXFP4; este paquete: tablas sin perdida (0 bits de cuantizacion), formato SiOQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Tablas Engram `.bin` intercaladas por filas (264 B/row) + `engram-manifest.json` + `engram-token-map.bin`; pesos principales en safetensors en el repo upstream |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash es un transformer MoE multimodal con capacidad de vision, cuantizado en FP8 UE8M0 para los pesos densos y MXFP4 para los expertos. Incorpora un borrador especulativo integrado llamado DSpark, que permite decodificacion especulativa sin descargar un drafter separado; el paquete recomienda `TF_DSV41_DRAFT_TEMP_SCALE=0.8`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion proporcionada.

La innovacion de este repositorio es el empaquetado Engram: las tablas de lookup de las capas 1 y 14 se extraen de forma byte-exacta de los shards 47-48 del upstream y se reorganizan en filas intercaladas para lectura mmap zero-copy desde NVMe. TensorFold realiza prefetch especulativo de las capas L0/L1/L14 durante la decodificacion, manteniendo las tablas fuera de la RAM cableada. El stack SiOQ aplica matvec SIMD de 4 columnas y cache de prefijo `.sioq-kv` en disco.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y matematicas: el autor reporta 96/100 en gsm8k dentro de su suite de calidad.
- Vision e image-text-to-text: pipeline declarado `image-text-to-text`, con flag `--vision` en el servido verificado.
- Conocimiento general: 89/100 en mmlu y 20/20 en instrucciones segun la suite del autor.
- Contexto largo: 8/8 en la categoria `long_context` de `quality_suite.py`.
- Decodificacion especulativa integrada (DSpark) con paridad greedy de 0 bytes.
- Soporte de modo thinking (la suite se ejecuta con `thinking=off`; existen etiquetas think en el modelo base).
- Tool calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local de DeepSeek-V4.1-Flash en Apple M3 Ultra o M5 Ultra: el paquete evita regenerar 188,8 GiB de tablas Engram y permite servir el modelo con los flags de TensorFold verificados por el autor.
- Inferencia multimodal en estacion de trabajo: con `--vision` activo y contexto de 1M tokens, sirve para analisis de documentos largos con imagenes en un unico equipo.
- Servicio concurrente de baja latencia: con `--parallel 4` el autor mide 71,76 tok/s en greedy con 4 streams, adecuado para prototipos de atencion o asistentes internos.
- Evaluacion de calidad reproducible: la `quality_suite.py` de 228 items permite validar el despliegue contra los resultados de referencia (213/228) antes de pasar a produccion.
- Reutilizacion de cache de prefijo: la recarga `.sioq-kv` en 9,75 ms para 4K tokens (13,1x de mejora en TTFT) sirve para escenarios con prompts repetidos, como RAG o clasificacion por lotes.
- Investigacion sobre decodificacion especulativa: DSpark integrado y la paridad greedy de 0 bytes permiten estudiar el impacto de la especulacion sin drafter externo.
- Almacenamiento en frio de pesos Engram: el layout NVMe con stall p99 de 0,406 ms es util para equipos con RAM unificada limitada que necesitan mantener el modelo completo accesible.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M3 Ultra (512 GB, Metal 3.2) sirviendo el modelo upstream sin modificar junto con estas tablas:

| Metrica | Resultado | Protocolo |
|---|---:|---|
| Decode T=1.0 c=1 frio (codigo / chat) | 41,08 / 35,98 tok/s | DSpark beta=0.8 |
| Decode T=1.0 c=1 caliente (codigo / chat) | 43,32 / 38,94 tok/s | +13,8% / +17,3% |
| Decode greedy T=0 c=1 (codigo / chat) | 56,33 / 46,56 tok/s | DSpark activo |
| Decode greedy T=0 c=4 concurrente | 71,76 tok/s | +8,3% |
| Prefill en streaming 4K / 8K / 16K | 379,5 / 462,2 / 515,1 tok/s | Metal 3.2 SIMD |
| Stall NVMe Engram p99 | 0,406 ms | cache 4194304 |
| Recarga de prefijo `.sioq-kv` 4K | 9,75 ms (13,1x) | 25,55 MiB, F_NOCACHE=1 |
| Suite de calidad 228 items | 213/228 (93,4%) | T=0, thinking off |
| gsm8k / mmlu / instrucciones / contexto largo | 96/100 / 89/100 / 20/20 / 8/8 | vision + paridad 0 bytes |
| Divergencia KL / acuerdo top-1 | 0,0000 / 100,0% | extraccion byte-exacta de shards 47-48 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Objetivo declarado: Apple M3 Ultra (512 GB, Metal 3.2 SIMD, sin NAX) y Apple M5 Ultra (512 GB, Metal 4.1 NAX).
- Los pesos principales del modelo upstream no estan incluidos; el paquete Engram ocupa 188,834 GiB adicionales en disco NVMe.
- Almacenamiento: se recomienda NVMe rapido por el prefetch especulativo; el autor reporta p99 de 0,406 ms con cache de 4 MiB.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en configuraciones CUDA: el stack es especifico de Metal y Apple Silicon.
- Despliegue: binario `tensorfold-dsv41` compilado con Zig 0.17.0 desde el repo `gilby/TensorFold` (rama `sioq-v08-release`), no compatible con vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- Variables clave de servido: `TF_DSV41_ASSETS`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ENGRAM_CACHE=4194304`, `TF_DSV41_DRAFT_TEMP_SCALE=0.8`, `TF_DSV41_LOOKUP_PLAN=1`.
- Throughput y latencia: ver tabla de benchmarks (41-72 tok/s en decodificacion, 379-515 tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-engram (este repo) | no disponible (solo tablas Engram) | 1.048.576 | 213/228 en suite propia; 41-72 tok/s en M3 Ultra | MIT | Hugging Face, requiere modelo base |
| deepseek-ai/DeepSeek-V4.1-Flash (upstream) | no disponible | no disponible | referencia byte-exacta del paquete | segun upstream | Hugging Face |
| unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax | no disponible | no disponible | packs SiOQ para M5/M3 Ultra | no disponible | Hugging Face |
| unigilby/DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax | no disponible | no disponible | packs SiOQ a 2,9 bpw | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene los pesos del modelo: es imprescindible descargar DeepSeek-V4.1-Flash desde el repo oficial; usarlo solo no produce inferencia.
- Exclusivo de Apple Silicon con Metal; no hay soporte para CUDA, ROCm ni CPU generica en la informacion disponible.
- Requiere compilar TensorFold con Zig 0.17.0 y, potencialmente, el componente MetalToolchain de Xcode.
- Los resultados de rendimiento y calidad proceden de una unica configuracion de hardware (M3 Ultra) y de la suite del propio autor; no han sido replicados de forma independiente.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10: madurez y soporte comunitario no verificados.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados no declarados; el nombre del repo sugiere un enfoque en ingles (`-engram`), pero no se confirma.
- La licencia MIT cubre este paquete de tablas; el uso comercial del modelo base queda sujeto a los terminos de DeepSeek.
- El prefetch NVMe depende de la latencia del disco; en almacenamiento lento el stall p99 puede degradarse respecto al valor reportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1017-engram
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio TensorFold: https://github.com/gilby/TensorFold
- Pack SiOQ L0: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax
- Pack SiOQ 2.9bpw: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax
