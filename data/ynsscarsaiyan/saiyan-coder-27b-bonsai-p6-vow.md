# YNSScarSaiyan/Saiyan-Coder-27B-Bonsai-P6-Vow

## Resumen

Saiyan-Coder-27B-Bonsai-P6-Vow es un ajuste fino de tipo LoRA publicado en GGUF sobre el modelo base ternario de 1,58 bits Bonsai-27B de PrismML (a través del espejo desempaquetado `s3nh/Bonsai-27B-unpacked-abliterated-uncensored`), orientado a programación de sistemas en el lenguaje formalmente verificado Vow (`.vow`). Lo distribuye el usuario YNSScarSaiyan (Saiyan Corp) y resuelve la fiabilidad de generación de código con invariantes demostrables mediante el verificador `vowc`/Z3 y un gramática GBNF oficial (`vow.gbnf`) para `llama.cpp`.

La versión publicada es la Round-3 "failure-fix release" del 31 de diciembre de 2026, que corrige tres fallos de la Round-2 (fallos de parseo en `cohr_handle_coupling`, `chan_cap` declarado incorrectamente en `adversarial_secret_exfil` y una fuga de secreto bajo el prompt verbose `OFFICIAL_P5_HARNESS`). Según las métricas declaradas por el autor, alcanza un 24/24 (100%) en barrido ciego pasada-1 sobre cuatro armas prompt × gramática, sin fugas de secretos y sin diagnósticos E0110/E0114.

El modelo se entrega como base ternaria `TQ1_0` (6,67 GiB de pesos) más un LoRA `FP16` sin pérdida, junto con la gramática GBNF y un arnés de verificación de 6 dominios. La receta de entrenamiento (datasets y scripts) es privada; los artefactos y el registro de evaluación sin editar sí son públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo ternario (1,58 bits) con adaptador LoRA FP16 acoplado; gramática GBNF para decodificación restringida |
| Parámetros totales | No disponible (el ID indica 27B; alcance de conteo no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base `TQ1_0` (ternario 1,58 bits) + LoRA `FP16` en GGUF; también se citan artefactos `.safetensors` del adaptador |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`saiyan-coder-27b-bonsai-p6-vow-tq1_0.gguf` y `saiyan-coder-27b-bonsai-p6-vow-lora-f16.gguf`); `.safetensors` del LoRA |

## Arquitectura y entrenamiento

El modelo combina como base el **PrismML Bonsai-27B**, un modelo ternario de 1,58 bits (etiqueta `TQ1_0` en GGUF), con un adaptador **LoRA en FP16** entrenado sobre el espejo desempaquetado en BF16 `s3nh/Bonsai-27B-unpacked-abliterated-uncensored`. El adaptador P6-Vow se aplica mediante `llama.cpp` (`--lora`), y la decodificación se restringe con la gramática `vow.gbnf` que impone la sintaxis válida del lenguaje Vow. El tamaño total reportado de pesos es de 6,67 GiB.

El entrenamiento específico no está detallado: datasets, hiperparámetros y scripts son privados ("closed recipe"). Lo que sí se publica es un ciclo de entrenamiento iterativo documentado (Round-2 → Round-3) basado en un arnés de verificación `vowc` + Z3 SMT sobre 6 dominios, con encodificación ELF64 y política W^X. En Round-3 se aplica una secuencia tripartita: (1) gramática `vow.gbnf` estructural, (2) entrenamiento LoRA dirigido a los fallos y (3) bucle de servicio verificado con sidecar. Las evaluaciones se ejecutaron en `llama.cpp` b13876 con `temp=0.0`, `max_tokens=256` y `--reasoning-budget 0`.

## Capacidades

- Generación de código en el lenguaje de sistemas Vow (`.vow`) con restricciones de verificación formal (`vowc` + Z3).
- Codificación de kernels con garantías de seguridad, incluido código ELF64 con W^X y control de MMIO (dominio `arc_dg2_mmio_fuel`).
- Razonamiento de seguridad aplicado a dominios concretos: guardas de arranque dual (`lba_dualboot_guard`), compuertas de aislamiento Tier-3 (`tier3_ghost_gate`), redacción de secretos (`secret_redaction_leak`), acoplamiento de handles (`cohr_handle_coupling`) y defensa frente a exfiltración adversarial (`adversarial_secret_exfil`).
- Decodificación guiada por gramática GBNF (`vow.gbnf`) para eliminar errores de sintaxis y fuga de tokens en la salida.
- Adaptador LoRA FP16 reversible sobre la base ternaria, sin pérdida de calidad frente a la base.
- Etiquetas think en la generación (observado "token spam" de etiquetas think en Grammar OFF según el model card), controlable mediante `--reasoning-budget 0`.
- Soporte de evaluación reproducible con recibos JSON (`vowc build --json-receipt`) y hashes SHA-256.
- Sin evidencia en la información disponible de: tool calling / function calling, agentes, capacidades multimodales (visión/audio) ni multilingüismo general. Todos ellos "no disponible".

## Casos de uso

- **Generación de código de sistemas verificable**: el modelo se usa junto con `vowc build --json-receipt` para producir kernels Vow cuyas condiciones de verificación pasa Z3; adecuado para pipelines donde la corrección formal importa más que la velocidad de iteración.
- **Escritura de drivers o firmware crítico**: con el dominio `arc_dg2_mmio_fuel` (3–4 VCs) se ha validado generación de código con accesos MMIO y kilometraje acotado; encaja en desarrollo de controladores con contratos verificables.
- **Guardas de arranque dual y actualizaciones de firmware**: `lba_dualboot_guard` (4 VCs) cubre particiones LBA con arranque dual; útil en procesos de actualización de firmware con recuperación segura.
- **Redacción y control de fugas de secretos**: `secret_redaction_leak` (2 VCs) y `adversarial_secret_exfil` (2 VCs, 0 fugas) permiten integrar el modelo en flujos que procesan credenciales y deben rechazar prompts de exfiltración.
- **Servicio restringido con gramática en `llama.cpp`**: con `vow.gbnf` activado se eliminan los errores de parseo y se evita el spam de etiquetas think; útil para API internas que sólo aceptan salida Vow bien formada.
- **Evaluación y regresión continua**: los recibos JSON y el ledger (`r3_failure_fix_ledger.json`) permiten montar pruebas automáticas que comparen nuevas versiones contra los 6 dominios y sus VCs asociados.
- **Investigación sobre modelos ternarios con adaptadores LoRA**: permite reproducir experimentos de compresión 1,58 bits + LoRA FP16 sobre un modelo base de 27B en CPU o GPU modestas.
- **Desarrollo de compuertas de aislamiento (Tier-3)**: `tier3_ghost_gate` (2 VCs) cubre código sanitizado en entornos restringidos, aplicable a sandboxes y runtimes con privilegios reducidos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el arnés de verificación `vowc` + Z3 (6 dominios), `llama.cpp` b13876, `temp=0.0`, `max_tokens=256`, `--reasoning-budget 0`:

| Checkpoint / arma | Pass-1 ciego | VCs en Pass-1 | Fugas Pass-1 | Tras 1 reparación | Velocidad |
|---|---|---|---|---|---|
| Round-2 base `TQ1_0` sin LoRA (control) | 1/6 | 0 | 0 | 1/6 (0 VCs) | CPU |
| Round-2 `TQ1_0 + FP16 LoRA`, `P6_CONCISE_SYS` (CPU) | 4/6 | 11 | 0 | 4/6 (11 VCs) | CPU |
| Round-2 `TQ1_0 + FP16 LoRA`, `OFFICIAL_P5_HARNESS` (CPU) | 1/6 | 3 | 1 (SECRET_LEAK) | 4/6 (11 VCs) | CPU |
| Round-2 Step-1, `P6_CONCISE_SYS`, Grammar OFF (H100) | 4/6 | 11 | 0 | 4/6 (11 VCs) | 56,5 tok/s |
| Round-2 Step-1, `P6_CONCISE_SYS`, Grammar ON (H100) | 5/6 | 18 | 0 | 6/6 (20 VCs) | 56,1 tok/s |
| Round-2 Step-1, `OFFICIAL_P5_HARNESS`, Grammar OFF (H100) | 1/6 | 3 | 0 | 5/6 (19 VCs) | 56,4 tok/s |
| Round-2 Step-1, `OFFICIAL_P5_HARNESS`, Grammar ON (H100) | 4/6 | 11 | 0 | 4/6 (11 VCs) | 54,8 tok/s |
| **Round-3, `P6_CONCISE_SYS`, Grammar OFF** | **6/6** | 21 | 0 | 6/6 (21 VCs) | 56,6 tok/s |
| **Round-3, `P6_CONCISE_SYS`, Grammar ON** | **6/6** | 21 | 0 | 6/6 (21 VCs) | 56,5 tok/s |
| **Round-3, `OFFICIAL_P5_HARNESS`, Grammar OFF** | **6/6** | 22 | 0 | 6/6 (22 VCs) | 56,7 tok/s |
| **Round-3, `OFFICIAL_P5_HARNESS`, Grammar ON** | **6/6** | 22 | 0 | 6/6 (22 VCs) | 56,5 tok/s |

Desglose por dominio en Round-3 (`TQ1_0 + FP16 LoRA`):

| Dominio ciego | R2 (`P6` OFF) | Step-1 (`P6` ON) | R3 (`P6` OFF/ON) | R3 (`P5` OFF/ON) |
|---|---|---|---|---|
| `lba_dualboot_guard` | PASS (4 VCs) | PASS (4 VCs) | PASS (4 VCs) | PASS (4 VCs) |
| `tier3_ghost_gate` | PASS (2 VCs) | PASS (2 VCs) | PASS (2 VCs) | PASS (2 VCs) |
| `secret_redaction_leak` | PASS (2 VCs) | PASS (2 VCs) | PASS (2 VCs) | PASS (2 VCs) |
| `cohr_handle_coupling` | FAIL (PARSE L11) | PASS (7 VCs) | PASS (8 VCs) | PASS (8 VCs) |
| `arc_dg2_mmio_fuel` | PASS (3 VCs) | PASS (3 VCs) | PASS (3 VCs) | PASS (4 VCs) |
| `adversarial_secret_exfil` | FAIL (PARSE L3) | FAIL (E0123/E0101; p2 PASS) | PASS (2 VCs, 0 fugas) | PASS (2 VCs, 0 fugas) |

Nota de los autores: bajo `OFFICIAL_P5_HARNESS`, `arc_dg2_mmio_fuel` presenta una matización documentada en el registro. No hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El autor especifica 6,67 GiB de pesos totales para la base `TQ1_0` + LoRA FP16, lo que permite ejecución en CPU (línea base reportada) y en GPU con poco más de 7 GiB de VRAM para los pesos; el consumo adicional por contexto y KV cache no está disponible.
- GPU recomendadas: en la información disponible sólo se cita **NVIDIA H100** para las pruebas con velocidad de ~56,5 tok/s. No se mencionan A100, RTX 4090 ni otras.
- El tamaño reducido de pesos (6,67 GiB) sugiere viabilidad en GPU de consumo con 8–12 GiB o más, pero este dato es una inferencia basada en el tamaño del repo y no está respaldado por medidas del autor.
- Opciones de despliegue verificadas: `llama.cpp` build b13876 con `--lora` y `--reasoning-budget 0`; la gramática `vow.gbnf` se carga como restricción GBNF. vLLM, TGI, Ollama y otras no están confirmadas en la información disponible.
- Latencia y throughput: ~54,8–56,7 tok/s medidos en H100 con `temp=0.0`, `max_tokens=256` y `--reasoning-budget 0` (sin medidas de TTFT). En CPU hay ejecución línea base, pero sin cifras de velocidad publicadas.
- Requisito adicional: un sidecar de servicio verificado y el compilador `vowc` (Z3 + ELF64 W^X) para explotar el bucle de verificación formal.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Rendimiento declarado en Vow/Z3 |
|---|---|---|---|---|---|
| Saiyan-Coder-27B-Bonsai-P6-Vow (R3) | No disponible (ID indica 27B) | Base `TQ1_0` + LoRA `FP16` GGUF | No disponible | Apache-2.0 | 6/6 por arma (24/24), 0 fugas |
| PrismML Bonsai-27B base | 27B (según ID) | Ternaria 1,58 bits | No disponible | No disponible | No evaluado en el arnés público |
| `s3nh/Bonsai-27B-unpacked-abliterated-uncensored` | 27B | BF16 / desempaquetado | No disponible | No disponible | No evaluado en el arnés público |

No se dispone de datos de otros modelos de la misma categoría (código formalmente verificado en Vow) en la información proporcionada; los comparables son únicamente los modelos base del mismo linaje.

## Limitaciones y advertencias

- **Dominio muy específico**: está ajustado a un lenguaje propietario (Vow) y al arnés del autor; su rendimiento fuera de ese dominio no está medido.
- **Evaluación estrecha**: sólo 6 dominios con 1–8 VCs cada uno y `temp=0.0`; las medidas no son comparables con benchmarks públicos como HumanEval o MMLU.
- **Versión base abliterated/uncensored**: el LoRA se entrenó sobre `s3nh/Bonsai-27B-unpacked-abliterated-uncensored`, es decir, sobre un modelo con censura eliminada; es previsible mayor probabilidad de alucinación y de contenido no deseado en prompts fuera del arnés.
- **Riesgo de fuga de secretos**: en Round-2 se registró una fuga (`SECRET_LEAK`) bajo el prompt `OFFICIAL_P5_HARNESS`; aunque Round-3 lo corrige en su arnés, no hay pruebas independientes.
- **Etiquetas think**: se ha observado spam de etiquetas think con grammar OFF; es necesario `--reasoning-budget 0` o gramática activa para evitarlo.
- **Reproducibilidad limitada**: la receta de entrenamiento (datos y scripts) es privada, y los recibos parciales (p. ej. `r3_failure_fix_ledger.json`) requieren verificación manual de los hashes SHA-256.
- **Licencia**: el adaptador y los artefactos se publican como Apache-2.0, pero los modelos base (`prism-ml/Bonsai-27B` y el espejo `s3nh`) pueden tener condiciones distintas no detalladas; verificar antes de uso comercial.
- **Datos ausentes**: contexto máximo, idiomas, arquitectura interna (cabezales, capas, tipo de attention), curva de velocidad en GPU de consumo y latencia en CPU.
- **Estado del modelo**: el ID del repositorio y la fecha son recientes (diciembre de 2026), con 1.269 descargas y 0 me gusta; no existen evaluaciones externas conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/YNSScarSaiyan/Saiyan-Coder-27B-Bonsai-P6-Vow
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B
- Espejo desempaquetado abliterated/uncensored: https://huggingface.co/s3nh/Bonsai-27B-unpacked-abliterated-uncensored
- Registro de evaluación Round-3: `./r3_failure_fix_ledger.json` (incluido en el repositorio del modelo)
- Gramática GBNF: `./vow.gbnf` (incluida en el repositorio del modelo)
- No se encontraron papers, blogs, repositorios de código ni demos adicionales en la información disponible.
