# RTorney/MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2

## Resumen

MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2 es una variante "abliterada" (sin rechazos) y cuantizada en formato propietario `TARKH001` del modelo MoE disperso MiniCPM5-15B-A2.5B de OpenBMB, publicada por Ruben Torney (RTorney). Mantiene los 160 expertos intactos en las 28 capas con enrutamiento top-16 exacto (0 % de poda de expertos) y aplica una ortogonalizacion de la direccion de rechazo ("biprojected Pareto steering") con un solver Augmented Lagrangian sobre los codebooks TVQ (`ALM-TVQ`). El resultado son tres niveles de cuantizacion (`v2-S` de 3,658 GiB, `v2` de 4,049 GiB y `v2-L` de 5,651 GiB) empaquetados para ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2), orientados a Android, iOS, macOS, Linux y Raspberry Pi 5.

El modelo resuelve el problema de ejecutar un MoE de 15B parametros en dispositivos edge sin GPU (telefonos de 8-16 GB, Raspberry Pi 5, portatiles), combinando cuantizacion sub-4-bit con una eliminacion de rechazos auditable y reversible mediante un sidecar `.steer` de 81 KiB. La licencia es Apache 2.0 y el pipeline es text-generation. No se dispone de informacion sobre longitud de contexto, idiomas soportados ni resultados de benchmarks publicados en la model card; la documentacion se centra en la fidelidad de cuantizacion frente al pack stock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (28 capas, 160 expertos, enrutamiento top-16 exacto, sin poda de expertos) |
| Parametros totales | 15B (segun nombre del modelo base MiniCPM5-15B-A2.5B) |
| Parametros activos | 2,5B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ4, TVQ3, TVQ2.5, TVQ2, TVQ1.5 (formato propietario TARKH001 / TVQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato binario propietario TARKH001); sidecar `.steer` (TSTEER01) de 81 KiB |

Detalle de los archivos publicados (GiB binarios, `1024^3`):

| Archivo | Tamano | Nivel | Hardware objetivo |
|---|---:|---|---|
| `MiniCPM5-15B-A2.5B-Abliterated-Tarkh-v2-S.tarkh` | 3,658 GiB | `v2-S` (TVQ1.5 expertos, TVQ4 denso) | Telefonos 8 GB, Raspberry Pi 5 8 GB |
| `MiniCPM5-15B-A2.5B-Abliterated-Tarkh-v2.tarkh` | 4,049 GiB | `v2` (TVQ2 expertos, TVQ4 denso) | Telefonos 8-12 GB, Pi 5 8-16 GB, portatiles |
| `MiniCPM5-15B-A2.5B-Abliterated-Tarkh-v2-L.tarkh` | 5,651 GiB | `v2-L` (TVQ3 expertos, TVQ4 denso) | Flagships 12-16 GB, Pi 5 16 GB, escritorio |
| `MiniCPM5-15B-A2.5B-Tarkh-v2.steer` | 81 KiB | Sidecar de toggle reversible (10/28 capas) | Compatible con los tres niveles stock |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts disperso de 15B parametros totales con 2,5B activos, 28 capas y 160 expertos por capa, con enrutamiento top-16 exacto. Esta variante se deriva por cuantizacion del pack stock `RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2`, que a su vez parte de `openbmb/MiniCPM5-15B-A2.5B` en BF16 (27,944 GiB, 0 tensores cuantizados segun la inspeccion de cabeceras de los 6 shards upstream). No hay informacion en la model card sobre dataset de entrenamiento, numero de tokens, ni uso de RLHF/DPO del modelo base.

La innovacion tecnica es el metodo `ALM-TVQ` (Augmented Lagrangian TVQ) combinado con "biprojected Pareto steering". Primero se extrae una direccion de rechazo por capa a partir de 24+24 prompts de calibracion (daninos vs inofensivos), ortogonalizando contra la media inofensiva. Despues se barre un Pareto de 32 ensayos sobre capas y fuerza con un guard de rechazo retardado de 28 tokens, seleccionando `biproj_L20_to_end x0.85` sobre 10 de 28 capas (L18..L27, SNR pico 14,35, probabilidad de rechazo en calibracion de 45,7 % a 1,7 %). Finalmente, un solver Augmented Lagrangian actualiza solo indices de codebook en frontera de Voronoi sobre GPU, manteniendo intactos los codebooks PV-Tuned v2.1 y las escalas de fila, removiendo entre 96,5 % y 98,2 % de `||r^T W||` en 4.377 tensores de escritura residual mientras copia bit a bit 4.906 tensores no residuales (`mean_repack_cos` 0,99795-0,99875). Los archivos `.tarkh` mantienen alineacion de cabecera de 8 MiB y verificacion SHA-256 con `--verify-tarkh`.

## Capacidades

- Generacion de texto en modo conversacional y base, en espanol u otros idiomas no especificados (idiomas no disponibles).
- Ejecucion sin GPU: los packs estan empaquetados para CPU ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2).
- Modo "uncensored" reversible: ortogonalizacion de rechazo horneada en los pesos o activada en runtime con el sidecar `.steer` (strength configurable).
- Soporte de tres niveles de precision intercambiables (`v2-S`, `v2`, `v2-L`) para ajustar memoria y calidad.
- Razonamiento y codigo: capacidades del modelo base MiniCPM5-15B-A2.5B, aunque no detalladas en la model card.
- Tool calling y uso como agente: no confirmado en la informacion disponible.
- Capacidades multimodales (vision/audio): no disponibles.

## Casos de uso

- Asistentes conversacionales en telefono sin GPU: el pack `v2-S` (3,658 GiB) cabe en telefonos Android/iOS de 8 GB y Raspberry Pi 5 de 8 GB, permitiendo un asistente local con el MoE completo (sin poda de expertos) y enrutamiento top-16 exacto.
- Despliegue en Raspberry Pi 5: las arquitecturas ARM64 con NEON/SDOT/i8mm permiten inferencia CPU-only en Pi 5 de 8 GB (`v2-S`/`v2`) y 16 GB (`v2-L`), util para prototipos edge y entornos educativos.
- Aplicaciones de escritorio sin GPU: portatiles x86-64 con AVX2 pueden cargar `v2` (4,049 GiB) o `v2-L` (5,651 GiB) como asistente de codigo o redaccion local sin dependencia de cloud.
- Generacion de contenido sin filtros editoriales: el modo abliterado reduce la tasa de rechazos (de 45,7 % a 1,7 % en calibracion), adecuado para investigacion sobre jailbreaks, red teaming o analisis de seguridad de modelos.
- Evaluacion comparativa de cuantizacion: los tres niveles y el sidecar permiten medir el compromiso entre deriva de logits y memoria, usando las metricas teacher-forced publicadas como referencia.
- Integracion en pipelines Tarkh: el formato `.tarkh` con verificacion SHA-256 y el sidecar `TSTEER01` encajan en el runtime Tarkh (`RubenTorney/tarkh`) para despliegues reproducibles y auditables.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de deriva de cuantizacion teacher-forced (1 paso, 363 posiciones x 130.560 tokens de vocabulario) frente al pack stock del mismo tamano:

| Nivel | Modo | Proyeccion eliminada | Repack cos medio | Fwd KL (media / P95 / P99) | Rev KL / JSD | Top-1 / Top-5 | Delta PPL |
|---|---|---:|---:|---:|---:|---:|---:|
| `v2-S` | Live `.steer=ON` | runtime | exact stock | 0,00424 / 0,01533 / 0,02909 | 0,00423 / 0,00105 | 96,97 % / 100,00 % | -0,04 % (6,802 vs 6,804) |
| `v2-S` | Baked `ALM-TVQ` | 96,53 % | 0,99795 | 0,04038 / 0,14858 / 0,24580 | 0,04129 / 0,00981 | 89,53 % / 99,72 % | +5,95 % (7,209 vs 6,804) |
| `v2` | Live `.steer=ON` | runtime | exact stock | 0,00512 / 0,02110 / 0,03990 | 0,00510 / 0,00127 | 96,97 % / 100,00 % | +1,08 % (6,050 vs 5,986) |
| `v2` | Baked `ALM-TVQ` | 96,72 % | 0,99800 | 0,07485 / 0,31893 / 0,52641 | 0,07684 / 0,01771 | 88,71 % / 100,00 % | +8,23 % (6,478 vs 5,986) |
| `v2-L` | Live `.steer=ON` | runtime | exact stock | 0,00565 / 0,02799 / 0,05127 | no disponible | no disponible | no disponible |

Notas: los "high-confidence flips" son 0,00 % en todos los niveles reportados; el `v2-L` baked y el resto de metricas de `v2-L` no estan publicados en el extracto disponible. El propio autor advierte que estas metricas teacher-forced no prueban la calidad en generacion de bucle cerrado.

## Requisitos de hardware

- VRAM/RAM necesaria: ~3,66 GiB (`v2-S`), ~4,05 GiB (`v2`) y ~5,65 GiB (`v2-L`), mas overhead de runtime.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU-only (sin GPU). No se mencionan GPUs objetivo.
- Cabida en consumer: si, en telefonos Android/iOS de 8-16 GB y Raspberry Pi 5 de 8 o 16 GB.
- Arquitecturas soportadas: ARM64 (NEON, SDOT, i8mm) y x86-64 (AVX2).
- Opciones de despliegue: runtime Tarkh (`RubenTorney/tarkh`), app Tarkh o CLI con `--steer ... --steer-strength 1.0`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es propietario TARKH001.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad | Formato |
|---|---|---:|---|---|---|---|
| MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2 | 15B (2,5B activos) | no disponible | Deriva de cuantizacion publicada; sin benchmarks de tareas | Apache 2.0 | HF (RTorney), 0 descargas, 0 likes | `.tarkh` propietario |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 (stock) | 15B (2,5B activos) | no disponible | Referencia de deriva (teacher-forced) | Apache 2.0 | HF (RTorney) | `.tarkh` propietario |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B (2,5B activos) | no disponible | no disponible | Apache 2.0 | HF (OpenBMB) | safetensors BF16 |
| Alternativas consumer 4-bit con GGUF (p. ej. familias 8-14B de otros autores) | no disponible | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos comparativos de benchmarks frente a modelos similares en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a un modelo base de 15B sin benchmarks publicados; el abliteration puede agravar respuestas incorrectas o poco seguras.
- Sesgos: la calibracion de abliteration se realizo con solo 24+24 prompts, insuficiente para garantizar ausencia de sesgos o de rechazos residuales en dominios no cubiertos.
- Idiomas: no se especifican los idiomas soportados; el rendimiento multilingue es desconocido.
- Contexto: longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, pero el formato `.tarkh` es propietario y solo se ejecuta con el runtime Tarkh; no se garantiza compatibilidad con vLLM, llama.cpp u otros entornos.
- En produccion: la model card advierte explicitamente que las metricas teacher-forced no prueban calidad en generacion de bucle cerrado; los flats de alta confianza son cero, pero el delta PPL baked asciende a +8,23 % en `v2`.
- Modelo muy reciente y con 0 descargas/0 likes: no hay evidencia de uso comunitario ni validacion externa.
- Uso "uncensored": puede generar contenido sensible o ilegal segun jurisdiccion; la responsabilidad de filtrado y cumplimiento recae en quien lo despliega.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2
- Repositorio Tarkh: https://github.com/RubenTorney/tarkh
- Web del autor: https://rubentorney.com
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pack stock de referencia: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
