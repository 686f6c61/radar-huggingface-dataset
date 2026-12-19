# philipjohnbasile/Nonian-1.0-DFlash2-4bit

## Resumen

Nonian-1.0-DFlash2-4bit es un modelo borrador (*draft model*) de decodificación especulativa cuantizado a 4 bits para la familia Nonian 1.0, publicado por Wisp Science Lab bajo el identificador `philipjohnbasile/Nonian-1.0-DFlash2-4bit`. No es un modelo de texto autónomo: se empareja con un modelo objetivo Fovea-EN (`Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN` o `Nonian-1.0-Turbo-MLX`) para acelerar la inferencia aproximadamente 2,5x mediante decodificación especulativa.

Deriva de `incoai/Qwen4-35B-A3B-DFlash2` (Apache-2.0), a su vez un ajuste fino de `RadixArk/Qwen4-35B-A3B-Dflash2`. El repositorio ocupa 0,4 GB y el modelo borrador pesa 416,8 MiB en formato MLX de 4 bits con `group_size=32`, diseñado específicamente para Apple Silicon (librería `mlx`). Es relevante porque permite reducir el tiempo por respuesta correcta en tareas de código y matemáticas en hardware de Apple sin cambiar el modelo objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash2 (derivado de Qwen4-35B-A3B-DFlash2); arquitectura interna detallada no disponible |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits, `group_size=32` (36 tensores cuantizados a 4 bits, 45 tensores en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFlash2, un mecanismo que propone varios tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la generación sin cambiar sustancialmente la salida. El proceso de creación documentado por Wisp Science Lab consistió en 160 pasos de entrenamiento de adaptador local sobre trazas del modelo (autodestilación), fusión del adaptador y cuantización posterior de 36 tensores a 4 bits, manteniendo 45 tensores en BF16. La similitud coseno en el espacio de pesos entre los tensores cuantizados y los BF16 fusionados es de 0,9968 en agregado (peor tensor: 0,9960), métrica de fidelidad de cuantización que no equivale a precisión de tarea.

El modelo base es un ajuste fino de `RadixArk/Qwen4-35B-A3B-Dflash2`, por lo que hereda la arquitectura Qwen4-35B-A3B en su variante DFlash2. Los detalles de composición del dataset de entrenamiento, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto como borrador de decodificación especulativa para modelos objetivo Fovea-EN y Turbo-MLX.
- Aceleración de la decodificación: tasas de aceptación medidas entre 54,18% y 76,70% según carga de trabajo.
- Verificación exacta codiciosa (*greedy*) en modo especulativo: se reportan coincidencias byte a byte en pruebas como `40/40` en MBPP y `18/18` en el benchmark `oMLX`.
- Soporte de cascada Wide-Spec Fast-Apply Tier-2 (`--wide-spec`, `M=8..128`) con coincidencia SHA-256 bit-exacta en modo greedy (`2/2`).
- No es un modelo de chat ni de instrucciones por sí mismo: no genera respuestas finales autónomas.
- Capacidades multilingües: solo inglés declarado.
- No dispone de visión, audio ni tool calling propio.

## Casos de uso

- Aceleración de inferencia en Mac con Apple Silicon: emparejado con `Nonian-1.0-Turbo-MLX` o `Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN`, se obtienen 181,9 a 303,71 tok/s de decodificación frente a los 78,1-78,8 tok/s del modelo stock Qwen4-35B-A3B 4-bit, con un pico de memoria de 20,93 a 34,56 GiB.
- Generación de código asistida en local: en HumanEval (164 tareas) el conjunto alcanza 257,1 tok/s (3,29x frente al stock) y 161/164 respuestas correctas, adecuado para asistentes de código en estaciones de trabajo Mac.
- Resolución de problemas matemáticos: en MATH-500 (500 ítems) el conjunto logra 260,3 tok/s (3,62x frente al stock) con 468/500 correctas (93,60%) y 4,42 s por respuesta correcta.
- Reducción de respuestas truncadas en producción: con seis suites (1.720 ítems), las respuestas cortadas por límite de salida bajan de 151 a 8 frente al modelo stock, útil en pipelines con presupuesto de tokens ajustado.
- Servicio de inferencia local con `oMLX v0.8.6rc2`: el modo Step A (`k=7`, `lru_cache`) alcanza 303,71 tok/s con 76,70% de aceptación y 20,93 GiB de Metal pico, apropiado para servidores de desarrollo en Mac.
- Evaluación comparativa de decodificación especulativa: permite medir tasas de aceptación y paridad exacta frente a MTP (multi-token prediction) en cargas de código Python y Rust (`code1_lru`, `code2_rust`), con coincidencia exacta frente a la línea base MTP.

## Benchmarks y rendimiento

Los datos disponibles son del conjunto completo (pesos Turbo, este borrador y el runtime de servicio) en un Apple M5 Max de 128 GB, temperatura 0, una pasada por ítem, build de servidor `a6226f60`. El modelo stock de comparación es `mlx-community/Qwen4-35B-A3B-4bit-text` sobre MLX-LM.

| Métrica | Qwen4-35B-A3B 4-bit stock | Nonian 1.0 Turbo + DFlash2 |
|---|---:|---:|
| MBPP (257 tareas), tok/s medios | 78,8 | 228,0 (2,90x) |
| MBPP, tiempo por respuesta correcta | 18,97 s | 4,34 s (4,37x menos) |
| HumanEval (164 tareas), tok/s medios | 78,1 | 257,1 (3,29x) |
| Respuestas cortadas por límite de salida (6 suites, 1.720 ítems) | 151 | 8 |
| Memoria pico en Mac | 30,43 GiB RSS | 23,24 GiB en ejecuciones emparejadas; carga en frío ~33-34 GiB |
| MATH-500 (500 ítems) | — | 260,3 tok/s (3,62x), 468/500 (93,60%), 4,42 s por correcta (4,95x) |
| HumanEval precisión | — | 161/164 |

Mediciones adicionales con este borrador:

| Objetivo | Carga | Decode tok/s | Aceptación DFlash2 | Paridad |
|---|---|---:|---:|---|
| `Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN` | `fovea03` warm fixed decode | 199,86 | 61,1% (3.192/5.224) | `40/40` TrellisExperts, `all_text_parity: true` |
| `Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN` | `c08_01` A/A control | 258,52 / 256,83 | 74,2% / 66,0% | 0,65% desviación relativa, salidas idénticas |
| `Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN` | `c08_05` word-numbers (717 tok) | 253,59 | 75,7% (562/742) | Verificación greedy exacta |
| `Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN` | Pass 2 coding decode (T=0) | 181,9 | 71,7% | 92,42x TTFT repetido, 34,56 GiB RSS pico |
| `Nonian-1.0-Turbo-MLX` | `oMLX v0.8.6rc2` Step A (`k=7`) | 303,71 | 76,70% | 18/18 exactas, 389 aciertos argmax fusionados, 0 fallbacks |
| Runtime hotfix Mac 6-fix | `code1_lru` (Python LRU) | 207,73 (198,96 wall) | 79,34% (192/242) | Coincidencia exacta vs MTP |
| Runtime hotfix Mac 6-fix | `code2_rust` (Rust) | 194,72 (187,33 wall) | 54,18% (175/323) | Coincidencia exacta vs MTP |

## Requisitos de hardware

- VRAM/memoria: el borrador ocupa 416,8 MiB en disco; en ejecución conjunta con el objetivo se midieron 20,93 GiB de Metal pico (Turbo-MLX, oMLX) y 34,56 GiB de RSS pico (Fovea-EN, Pass 2). Carga en frío del conjunto: ~33-34 GiB. Se recomienda un Mac con 48 GB o más; solo se midió un Mac de 128 GB.
- GPU recomendadas: Apple M5 Max de 128 GB (único hardware medido). No se reportan mediciones en A100, H100 ni RTX 4090 porque el formato MLX está orientado a Apple Silicon.
- ¿Cabe en GPU consumer? No hay datos para GPU NVIDIA/AMD; el formato MLX safetensors está pensado para Apple Silicon. En Mac con 48 GB o más es viable.
- Opciones de despliegue: runtime MLX-LM, servidor `oMLX v0.8.6rc2` (Step A con `k=7` y `lru_cache`), runtime Mac 6-fix con auto-bridge DFlash2 4-bit G32, y modo `--wide-spec` (cascada Tier-2, `M=8..128`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación entre 181,9 y 303,71 tok/s según objetivo y carga; 4,34 s por respuesta correcta en MBPP y 4,42 s en MATH-500; TTFT repetido 92,42x en Pass 2.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| `philipjohnbasile/Nonian-1.0-DFlash2-4bit` | Borrador especulativo DFlash2 | 4 bits, G32, MLX | Apache-2.0 | No disponible | Aceptación 54-77%; 182-304 tok/s con objetivo | Hugging Face, 121 descargas |
| `incoai/Qwen4-35B-A3B-DFlash2` | Borrador DFlash2 base | No disponible | Apache-2.0 | No disponible | No disponible | Hugging Face (modelo base) |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Borrador DFlash2 original | No disponible | No disponible | No disponible | No disponible | Hugging Face (origen del ajuste) |
| `mlx-community/Qwen4-35B-A3B-4bit-text` | Modelo objetivo stock | 4 bits | No disponible | No disponible | 78,1-78,8 tok/s en MBPP/HumanEval | Hugging Face (usado como referencia) |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere emparejarse con un modelo objetivo Fovea-EN o Turbo-MLX; usarlo solo no produce respuestas de texto útiles.
- La salida no está garantizada como idéntica a la decodificación serie: aunque el servidor solicita verificación especulativa exacta, una prueba de prompt independiente mostró diferencias frente a respuestas serie. Se verificó que el runtime reprodujo `40/40` respuestas de MBPP byte a byte frente a la ejecución emparejada anterior.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Los benchmarks reportados son del conjunto completo (objetivo + borrador + runtime); ningún test aísla cuánto aporta el borrador por sí solo.
- Las mediciones se hicieron en un único Apple M5 Max de 128 GB; no hay datos en otras GPU ni en configuraciones con menos memoria.
- La similitud coseno de pesos (0,9968) es una medida de fidelidad de cuantización, no de precisión en tareas.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño del modelo a partir de los 0,4 GB del repo.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de modelos de terceros conviene revisar las condiciones de los modelos base (`incoai/Qwen4-35B-A3B-DFlash2` y `RadixArk/Qwen4-35B-A3B-Dflash2`).
- Riesgo de alucinación no evaluado de forma específica en la información disponible; al ser un borrador verificado por el objetivo, el riesgo depende principalmente del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Origen del ajuste: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo stock de comparación: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Laboratorio: https://wisp.science/
- Colección Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Auditoría de cuantización: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit/blob/main/quant_audit.json
- Recibo de ejecuciones emparejadas: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/gate1_paired_ledger.json
