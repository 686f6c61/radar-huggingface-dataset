# RTorney/MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2

## Resumen

MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2 es una variante "abliterated" (sin rechazos) del modelo MiniCPM5-15B-A2.5B de openbmb, publicada por RTorney (Ruben Torney). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos, disenado para ejecutarse en dispositivos con recursos limitados.

El modelo se distribuye en formato propietario `TARKH001` con cuantizacion sub-4 bits (TVQ1.5 / TVQ2 / TVQ3 / TVQ4) y pesos preempaquetados para ARM64 (NEON / SDOT / i8mm) y x86-64 (AVX2). Su proposito es ofrecer inferencia en CPU sin GPU en telefonos Android e iOS, Raspberry Pi 5 (8 y 16 GB) y portatiles, ademas de escritorio.

La relevancia principal es doble: por un lado, lleva un MoE de 15B a menos de 4 GB de peso cuantizado; por otro, aplica una tecnica de abliteracion llamada "Biprojected Pareto Steering + Augmented Lagrangian TVQ" que elimina la direccion de rechazo de las capas residuales manteniendo los codebooks y escalas originales. Se ofrece tambien un sidecar `.steer` de 81 KiB para alternar el modo sin censura en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sparse MoE; 28 capas, 160 expertos, routing top-16, 0% expert pruning |
| Parametros totales | 15B (segun nombre y model card) |
| Parametros activos | ~2.5B (segun nombre A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ1.5, TVQ2, TVQ2.5, TVQ3, TVQ4 (sub-4 bits; dense en TVQ4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato nativo TARKH001); sidecar `.steer` (TSTEER01) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM5-15B-A2.5B` en BF16 (27,944 GiB en 6 shards, sin tensores cuantizados). La arquitectura es un Transformer MoE disperso con 28 capas y 160 expertos por capa, con routing top-16 exacto y sin poda de expertos. El autor lo describe con "0% expert pruning" y "exact top-16 routing".

Sobre esa base, Rtorney aplica dos procesos. Primero, extraccion de la direccion de rechazo mediante proyeccion biproyectada (24 + 24 prompts de calibracion, ortogonalizacion frente a la media de respuestas inofensivas) y un barrido Pareto de 32 pruebas sobre capas y fuerzas. La especificacion seleccionada fue `biproj_L20_to_end x0.85`, sobre 10 de 28 capas (L18..L27), con SNR maximo de capa de 14,35 y reduccion de la probabilidad de rechazo en calibracion del 45,7% al 1,7%.

Segundo, hornear esa modificacion en los pesos cuantizados mediante un solver de Lagrangiano aumentado (`ALM-TVQ`). El problema es que una recuantizacion ingenua `W - r (r^T W)` vuelve a caer en las mismas celdas de Voronoi y elimina menos del 1% de la proyeccion de rechazo; el solver actualiza solo los indices de codebook en la frontera de Voronoi, manteniendo intactos los codebooks PV-Tuned v2.1 y las escalas de fila. El autor reporta una eliminacion del 96,5-98,2% de `||r^T W||` en 4.377 tensores de escritura residual, con 4.906 tensores no residuales copiados bit a bit y coseno medio de repack de 0,99795-0,99875.

## Capacidades

- Generacion de texto en modo causal (pipeline `text-generation`).
- Razonamiento de multiples pasos y respuesta sin rechazo (abliteracion con la direccion de rechazo eliminada).
- Ejecucion en CPU sin GPU en ARM64 (Android, iOS, macOS, Linux, Raspberry Pi 5) y x86-64 (AVX2).
- Tres niveles de precision de peso (`v2-S`, `v2`, `v2-L`) seleccionables segun memoria disponible.
- Modo sin censura reversible mediante el sidecar `.steer` (`--steer-strength 1.0`), sin recompilar pesos.
- Capacidad multilingue: no disponible (los idiomas no se declaran en la informacion proporcionada).
- Soporte de tool calling, function calling y agentes: no disponible.

## Casos de uso

- Inferencia en telefono sin GPU: los tiers `v2-S` (3,658 GiB) y `v2` (4,049 GiB) estan empaquetados para ARM64 con NEON/SDOT/i8mm y caben en telefonos Android e iOS de 8 GB, lo que permite generar texto en local sin conexion.
- Asistente personal en Raspberry Pi 5: el tier `v2` (4,049 GiB) y el `v2-L` (5,651 GiB) estan dirigidos explicitamente a Raspberry Pi 5 de 8 y 16 GB, con formato Tarkh v2.1.
- Prototipado de agentes conversacionales con respuestas sin filtrado: la abliteracion elimina la direccion de rechazo, lo que resulta util en investigacion sobre seguridad, evaluacion de red-teaming y pruebas de robustez.
- Aplicaciones de escritorio con CPU x86-64: el empaquetado AVX2 permite ejecutar ignorando GPU en portatiles y sobremesas.
- Despliegue con modo dual censura/sin censura: el sidecar `.steer` de 81 KiB permite alternar el comportamiento en produccion sin descargar ni recompilar los pesos completos, util para comparativas A/B o entornos regulados.
- Entornos aislados o air-gapped: al ser un unico archivo `.tarkh` con alineacion de cabecera de 8 MiB (`8.388.608` B) y verificacion SHA-256, el despliegue en dispositivos sin red es directo.
- Investigacion de cuantizacion sub-4 bits: el modelo sirve como caso de estudio auditable de cuantizacion en frontera de Voronoi (ALM-TVQ) frente a cuantizacion naive.

## Benchmarks y rendimiento

Los unicos numeros publicados en la model card son las metricas de deriva de logits teacher-forced frente al pack stock del mismo tamano, sobre 363 posiciones x 130.560 tokens de vocabulario. No se publican MMLU, HumanEval, GSM8K ni similares.

| Tier | Variante | Proj. eliminada | Coseno repack | Fwd KL (media/P95/P99) | Rev KL / JSD | Top-1 / Top-5 | PPL delta |
|---|---|---:|---:|---:|---:|---:|---:|
| `v2-S` (3,658 GiB) | `.steer=ON` | en runtime | igual que stock | 0,00424 / 0,01533 / 0,02909 | 0,00423 / 0,00105 | 96,97% / 100,00% | -0,04% |
| `v2-S` (3,658 GiB) | Baked ALM-TVQ | 96,53% | 0,99795 | 0,04038 / 0,14858 / 0,24580 | 0,04129 / 0,00981 | 89,53% / 99,72% | +5,95% |
| `v2` (4,049 GiB) | `.steer=ON` | en runtime | igual que stock | 0,00512 / 0,02110 / 0,03990 | 0,00510 / 0,00127 | 96,97% / 100,00% | +1,08% |
| `v2` (4,049 GiB) | Baked ALM-TVQ | 96,72% | 0,99800 | 0,07485 / 0,31893 / (truncado) | no disponible | no disponible | no disponible |

El autor advierte de que las metricas teacher-forced de 1 paso no demuestran calidad en generacion en bucle cerrado.

## Requisitos de hardware

- VRAM/almacenamiento por tier: `v2-S` 3,658 GiB, `v2` 4,049 GiB, `v2-L` 5,651 GiB; sidecar `.steer` 81 KiB.
- Hardware objetivo declarado: telefonos de 8 GB (`v2-S`, `v2`), telefonos de 8-12 GB (`v2`), flagship de 12-16 GB (`v2-L`), Raspberry Pi 5 de 8 y 16 GB, portatiles y sobremesas.
- No requiere GPU: el formato esta empaquetado para CPU (ARM64 NEON/SDOT/i8mm y x86-64 AVX2).
- Opciones de despliegue: motor Tarkh (`RubenTorney/tarkh`, v2.1+ para `v2-S`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, y los pesos en formato `.tarkh` no son directamente compatibles con esos runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RTorney/MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2 | 15B totales / ~2,5B activos (MoE) | no disponible | Apache 2.0 | `.tarkh` (TVQ) | Abliterado, empaquetado para CPU ARM64/x86-64 |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / ~2,5B activos (MoE) | no disponible | no disponible | safetensors BF16 | Modelo base oficial, no abliterado |
| RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 | 15B totales / ~2,5B activos (MoE) | no disponible | Apache 2.0 | `.tarkh` (TVQ) | Pack stock cuantizado, censura intacta; compatible con el sidecar `.steer` |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo de forma deliberada; el modelo puede generar contenido inapropiado o peligroso sin filtros, lo que exige controles de seguridad externos en cualquier despliegue real.
- Las horneadas ALM-TVQ muestran deriva de distribucion medible frente al pack stock: PPL +5,95% en `v2-S` y Top-1 del 89,53%. La variante con sidecar `.steer` conserva Top-1 del 96,97% y 0 flips en tokens de alta confianza, por lo que es la opcion recomendada si la fidelidad importa.
- Los datos de auditoria son teacher-forced de un paso; no hay evaluaciones de generacion en bucle cerrado publicadas, y el Tier-1 no demostraria calidad real de generacion.
- El formato `.tarkh` es propietario del proyecto Tarkh y no es compatible con ecosistemas estandar (transformers, llama.cpp, vLLM), lo que ata el despliegue al runtime del autor.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide planificar aplicaciones multilingues o de contexto largo sin validacion previa.
- Licencia Apache 2.0 en este repositorio; la licencia del modelo base no se detalla en la informacion proporcionada y conviene verificarla antes de uso comercial.
- El tier `v2-L` (TVQ3 en expertos) promete mayor precision pero no incluye metricas completas en la model card; la audiencia declarada son equipos de 12-16 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Abliterated-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pack stock Tarkh v2: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
- Repositorio del runtime Tarkh: https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
