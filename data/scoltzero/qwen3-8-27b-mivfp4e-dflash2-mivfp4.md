# scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4

## Resumen

Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4 es un modelo borrador (draft model) de decodificación especulativa por difusión de bloques, derivado de DFlash2 y empaquetado en formato MIVFP4 para el runtime ninfer-metal sobre Apple Silicon. Lo publica el usuario scoltzero como artefacto cuantizado del draft z-lab/Qwen3.8-27B-DFlash2, pensado para emparejarse con el modelo objetivo scoltzero/Qwen3.8-27B-MIVFP4e. No es un modelo generativo autónomo: es un acelerador que propone tokens que el modelo objetivo verifica.

El artefacto ocupa 1,268 GiB (1,362 GB) a 4,5 bits por peso, un 64,6 % menos que la referencia BF16 de 3,58 GiB, y reduce la latencia del paso de borrador de 6,03 ms a 2,92 ms (-51,6 %) manteniendo paridad bit-exacta en la verificación. Está optimizado específicamente para Apple M5 Ultra con Metal 4 y kernels NAX, e incorpora absorción offline de SpinQuant R1, suavizado AWQ acoplado y transformadas FWHT-64.

La relevancia es de nicho: demuestra cómo cuantizar agresivamente un draft de decodificación especulativa sin degradar la aceptación, algo poco habitual porque los drafts son sensibles a la cuantización. Su utilidad práctica queda restringida al ecosistema ninfer-metal y a hardware Apple Silicon de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (difusión de bloques especulativa, 5 capas, sobre transformer Qwen3.8) |
| Parametros totales | no disponible (artefacto de 1,268 GiB a 4,5 bpw) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | sliding_window de 2048 en el draft; re-anclaje RoPE para >256K/1M en el objetivo |
| Tipos de cuantizacion | mivfp4_gauss_g64_s16_v1 (4,5 bpw), NAX-Pretiled mivfp4_nax_lane_g64_v2; tensores auxiliares en direct_bf16_v1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .miv (model.miv v2) para ninfer-metal; safetensors en el modelo base |
| Block size (draft) | 8 |
| Capas del draft | 5 (target_layer_ids=[5, 19, 33, 47, 61]) |
| SQNR agregado | 21,69 dB |
| Tamano del artefacto | 1,268 GiB / 1,362 GB |

## Arquitectura y entrenamiento

El modelo es un draft de decodificación especulativa basado en difusión de bloques (DFlash2), con 5 capas, block_size=8 y sliding_window=2048. Toma representaciones de las capas 5, 19, 33, 47 y 61 del modelo objetivo Qwen3.8-27B para proponer bloques de tokens que luego se verifican. No se dispone de información sobre el dataset de entrenamiento ni sobre el número de tokens utilizados.

La innovación está en el pipeline de cuantización: absorción offline de la base de rotación SpinQuant R1 (matriz 5120x5120) directamente en dflash2.fc.weight antes de cuantizar; suavizado AWQ acoplado entre up_proj y down_proj en las 5 capas; transformadas FWHT-64 locales en las 10 proyecciones o_proj y down_proj; y cuantización de las 36 proyecciones grandes a 4 bits con kernels ZRAM fusionados. Los 45 tensores de normas, convoluciones de atención y MLP y el selector de candidatos se conservan en BF16 sin pérdida. El resultado mantiene paridad 0-ULP con la verificación del modelo objetivo.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa (no genera texto de forma autónoma).
- Aceleración de decodificación del modelo objetivo Qwen3.8-27B-MIVFP4e en Apple M5 Ultra.
- Verificación bit-exacta (0-ULP) respecto a la referencia BF16 y Q8.
- Soporte de contexto largo mediante re-anclaje RoPE para ventanas de más de 256K y 1M tokens.
- Aislamiento estricto de la evicción de páginas ActKV-Lite y KVMem del modelo objetivo.
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en Apple M5 Ultra: se carga junto al modelo objetivo para elevar el throughput de decodificación de 110,94 a 119,71 tok/s en promedio, con picos de 127,62 tok/s en tareas de código y razonamiento.
- Despliegue con memoria unificada limitada: al ocupar 1,27 GiB frente a 3,58 GiB del draft BF16, libera 2,61 GiB de UMA, lo que permite ejecutar el par objetivo+draft en configuraciones de 80 GPU / 256 GiB con mayor margen.
- Generación de código asistida de baja latencia: el paso de borrador de 2,92 ms y la tasa de aceptación de 2,00 tokens por ronda lo hacen adecuado para completado de código interactivo en estaciones de trabajo Mac.
- Razonamiento de contexto largo: con el re-anclaje RoPE y la verificación KVMem, supera pruebas multi-needle NIAH al 100 % en 95.985 tokens, útil para análisis de documentos extensos.
- Servicio batch en un solo equipo: los benchmarks con B=1/2/4 (132,56 / 205,41 / 254,85 tok/s) muestran escalado favorable para servir varias peticiones concurrentes en una estación M5 Ultra.
- Investigación en cuantización de drafts especulativos: sirve como referencia reproducible de cómo aplicar SpinQuant R1, AWQ y FWHT a un modelo de borrador sin perder aceptación.

## Benchmarks y rendimiento

Comparativa de drafts sobre Apple M5 Ultra (80 GPU / 256 GiB, affine4_g128, 3 prompts de 256 tokens greedy):

| Speculator | Tamano en disco | Decode medio (tok/s) | Pico decode | Aceptacion / ronda | UMA pico | Paridad 0-ULP |
|---|---:|---:|---:|---:|---:|---|
| AR (sin draft) | — | 59,54 | 59,59 | — | 15,88 GiB | — |
| MTP nativo | 0 B | 107,78 | 113,22 | 1,75 (48,9 %) | 16,27 GiB | 100 % |
| DFlash2 BF16 | 3,585 GiB | 110,94 | 121,03 | 2,12 (30,9 %) | 20,47 GiB | 100 % |
| DFlash2-Q8 | 2,074 GiB | 116,38 | 125,17 | 2,08 (30,3 %) | 18,77 GiB | 100 % |
| DFlash2-MIVFP4 | 1,268 GiB | 119,71 | 127,62 | 2,00 (29,1 %) | 17,86 GiB | 100 % |

Suite A/B controlada (position_coupled_v1, T=0, D=7):

| Variante | Tamano | Dim B/C (tok/s) | Latencia draft | avg_acc | Dim D B=1/2/4 (tok/s) | Dim E 64K | UMA |
|---|---:|---:|---:|---:|---|---:|---:|
| DFlash2 BF16 | 3,58 GiB | 134,63 | 6,03 ms | 2,5581 | 121,34 / 195,15 / 239,48 | 33,32 | 20,03 GiB |
| DFlash2-Q8 | 2,07 GiB | 142,88 | 4,41 ms | 2,5581 | 126,90 / 199,17 / 241,14 | 33,90 | 18,33 GiB |
| DFlash2-MIVFP4 | 1,27 GiB | 151,72 | 2,92 ms | 2,6085 | 132,56 / 205,41 / 254,85 | 35,50 | 17,42 GiB |

En contexto largo (95.985 tokens, YaRN 4,0x, KVMem B=8K/R=2K) supera 3/3 pruebas multi-needle NIAH (10/50/90 %).

## Requisitos de hardware

- Hardware objetivo: Apple M5 Ultra con Metal 4 y kernels NAX; el artefacto está pretilado para esa arquitectura.
- VRAM/UMA: el draft requiere 1,268 GiB; el par completo con el objetivo consume 17,42-17,86 GiB de UMA en los escenarios medidos.
- GPU recomendadas: exclusivamente Apple M5 Ultra según la información disponible; no hay soporte documentado para A100, H100 ni RTX 4090.
- Consumer GPU: no aplica; el formato .miv y el runtime ninfer-metal son específicos de Apple Silicon.
- Opciones de despliegue: runtime ninfer-metal (GitHub del autor); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: paso de borrador de 2,92 ms; throughput de 119,71 tok/s en decode medio y hasta 254,85 tok/s con B=4.

## Comparativa con modelos similares

| Modelo | Tamano | bpw | Decode medio | Aceptacion | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| DFlash2-MIVFP4 (este) | 1,268 GiB | 4,5 | 119,71 tok/s | 2,00 | Apache 2.0 | HF + ninfer-metal |
| DFlash2-Q8 | 2,074 GiB | 8,5 | 116,38 tok/s | 2,08 | Apache 2.0 | HF |
| DFlash2 BF16 | 3,585 GiB | 16 | 110,94 tok/s | 2,12 | Apache 2.0 | HF |
| MTP nativo (embebido) | 0 B | — | 107,78 tok/s | 1,75 | Apache 2.0 | integrado en objetivo |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona emparejado con scoltzero/Qwen3.8-27B-MIVFP4e y depende de la base SpinQuant R1 de ese checkpoint.
- Exclusivo de Apple Silicon M5 Ultra y del runtime ninfer-metal; no es portable a CUDA ni a otros backends.
- La cuantización a 4,5 bpw reduce ligeramente la tasa de aceptación (2,00 frente a 2,12 en BF16), aunque la verificación sigue siendo bit-exacta.
- SQNR agregado de 21,69 dB, relativamente bajo; la calidad se preserva por la verificación del objetivo, no por el draft en sí.
- Idiomas soportados no documentados; hereda los del modelo objetivo.
- Riesgo de alucinación no evaluable de forma independiente, al no generar contenido final.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica queda limitada por el hardware requerido.
- No hay información sobre sesgos; el modelo no produce texto visible al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4
- Modelo objetivo: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e
- Draft BF16 de referencia: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2
- Draft Q8: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-Q8
- Draft original: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Repositorio del runtime: https://github.com/scoltzero/ninfer-metal
- Encoder de cuantización: https://github.com/scoltzero/ninfer-metal/tree/main/encoder
- Packer de artefactos: https://github.com/scoltzero/ninfer-metal/tree/main/packer
