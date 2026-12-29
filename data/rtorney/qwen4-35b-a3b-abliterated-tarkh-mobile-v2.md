# RTorney/Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2

## Resumen

Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2 es una version "abliterated" (sin rechazos, uncensored) del modelo MoE disperso Qwen4-35B-A3B de Qwen, publicada por Ruben Torney (RTorney) el 29 de diciembre de 2026. El modelo conserva los 256 expertos enrutados en las 40 capas (0 % de poda), con Hyper-Connections HC=4 y atencion Gated DeltaNet + QSA, y se distribuye en el formato nativo propietario TARKH001 (`TVQ1.5 / TVQ2 / TVQ2.5 / TVQ3 / TVQ4`) empaquetado por hardware para ARM64 (NEON / SDOT / i8mm), x86-64 (AVX2), Android, iOS, macOS, Linux y Raspberry Pi 5 de 16 GB.

El problema que resuelve es ejecutar un MoE de ~35 mil millones de parametros en dispositivos moviles y en CPU sin GPU, combinando cuantizacion sub-4-bit con una eliminacion de la direccion de rechazo verificada mediante auditoria (`ALM-TVQ`), que ortogonaliza los 10.321 pesos que escriben en el residual en las 40 capas y `embed_tokens`, eliminando entre el 94,5 % y el 98,4 % de `||r^T W||` segun el tier, con una similitud de reempaquetado media de 0,99758 a 0,99907.

Su relevancia actual radica en la combinacion de tres factores poco habituales: un modelo base MoE de 35B con contexto presumiblemente largo (los datos concretos no se indican en la model card), un proceso de abliteracion auditable y reversible (sidecar `.steer` de 144 KiB que permite activar y desactivar el modo uncensored en tiempo de ejecucion) y un despliegue verdaderamente edge: cuatro tiers entre 7,959 GiB (`v2-M`) y 14,837 GiB (`v2-XL`), todos compatibles con moviles de 16 GB de RAM y con descarga de solo unos pocos gigabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (Qwen4-35B-A3B): 40 capas, 256 expertos enrutados intactos, HC=4 Hyper-Connections, atencion Gated DeltaNet + QSA, Per-Layer Embeddings externos (`qwen4_ple.tarkh`) |
| Parametros totales | ~35B (segun nombre del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos por token, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ1.5, TVQ2, TVQ2.5, TVQ3, TVQ4 (formato TARKH001, sub-4-bit, codebooks PV-Tuned v2.1); el sidecar `Qwen4-35B-A3B-Tarkh-v2.steer` (TSTEER01) es un vector de direccion de rechazo de 144 KiB aplicable a 18/40 capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` binario (TARKH001), preempaquetado para ARM64 (NEON / SDOT / i8mm) y x86-64 (AVX2) |

Tamanos por tier (GiB binarios, `1024^3`):

| Tier | Tamano | Precision | Hardware objetivo |
|---|---:|---|---|
| v2-M | 7,959 GiB | TVQ1.5 / TVQ2 | moviles de 12 GB, Raspberry Pi 5 16 GB |
| v2 | 8,791 GiB | TVQ2 / TVQ2.5 | flagships 12-16 GB, Pi 5, portatiles |
| v2-L | 11,326 GiB | TVQ2.5 / TVQ3 | flagships 16 GB, portatiles, Mac/Linux |
| v2-XL | 14,837 GiB | TVQ3 / TVQ4 | portatiles y sobremesa 24-32 GB, Mac Studio |

El repositorio completo ocupa 46,1 GB. El archivo compartido `qwen4_ple.tarkh` pesa 5,07 GiB y es comun a todos los tiers.

## Arquitectura y entrenamiento

La arquitectura hereda integramente la del base `Qwen/Qwen4-35B-A3B`: MoE disperso de 40 capas con 256 expertos enrutados, Hyper-Connections de orden 4 y atencion híbrida Gated DeltaNet junto con QSA (Query-State Attention). Los Per-Layer Embeddings se almacenan de forma externa en `qwen4_ple.tarkh`, lo que permite que el mismo archivo PLE sirva a los cuatro tiers. Segun la forense de cabeceras safetensors realizada por el autor sobre los 33 shards de `Qwen/Qwen4-35B-A3B`, los pesos originales son BF16 puros (105,842 GiB, cero tensores ya cuantizados).

Sobre el metodo de abliteracion, la model card describe un flujo en tres fases. Primero, se extrae una direccion de rechazo por capa con 24 prompts inofensivos y 24 daninos y se ortogonaliza frente a la media de los inofensivos (`r_bp = normalize(d - (d . s_hat) * s_hat)`); tras un barrido Pareto de 32 ensayos con una guarda de retraso de 28 tokens se selecciona la especificacion `biproj_L24_to_end x0.85` (18/40 capas, L22 a L39, SNR pico de 9,50, con probabilidad de rechazo en calibracion reducida de 77,6 % a 0,5 %). Segundo, un solver de Augmented Lagrangian en GPU (ALM-TVQ) ortogonaliza los 10.321 pesos residuales manteniendo intactos los codebooks PV-Tuned v2.1 y las escalas por fila, con una similitud de reempaquetado media de 0,99758 a 0,99907 y copia bit a bit de 11.854 a 11.856 tensores no residuales. Tercero, todos los archivos se validan con `--verify-tarkh` mediante SHA-256.

Existe ademas una ruta reversible: el sidecar `Qwen4-35B-A3B-Tarkh-v2.steer` (144 KiB) permite activar o desactivar el modo uncensored en tiempo de ejecucion sobre cualquier tier stock de `RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2`, mediante `--steer ... --steer-strength 1.0`.

## Capacidades

- Generacion de texto sin rechazos, con el modo uncensored activable o desactivable en caliente mediante el sidecar `.steer`.
- Despliegue edge en CPU sin GPU: los tags del repositorio incluyen `cpu-only`, `no-gpu`, `arm64`, `android`, `ios` y `raspberry-pi`.
- Cuantizacion sub-4-bit con 5 niveles TVQ y codebooks optimizados, con empaquetado especifico para ARM64 (NEON, SDOT, i8mm) y x86-64 (AVX2).
- Razonamiento multi-paso y generacion de codigo: capacidad heredada del base Qwen4-35B-A3B, aunque la model card no aporta detalles especificos ni se han publicado benchmarks.
- Tool calling / function calling: no disponible en la informacion suministrada.
- Soporte de vision: la model card menciona un `mmproj` opcional procedente del repositorio stock, lo que sugiere capacidad multimodal en la familia, aunque no se detalla su alcance.
- Idiomas: no disponible.

## Casos de uso

- Asistentes de IA en movil Android o iOS sin GPU: los tiers `v2-M` y `v2` (7,96 y 8,79 GiB) caben en telefonos de 12 a 16 GB de RAM gracias al empaquetado ARM64 con SDOT e i8mm, permitiendo inferencia local sin conectividad.
- Raspberry Pi 5 de 16 GB como servidor de desarrollo o demo: el tier `v2-M` de 7,959 GiB deja margen suficiente para el PLE compartido de 5,07 GiB y el runtime, lo que habilita prototipos de agentes en hardware de menos de 100 EUR.
- Portatiles x86-64 sin GPU dedicada: `v2` y `v2-L` (8,79 y 11,33 GiB) aprovechan las extensiones AVX2 para tareas de generacion y resumen offline en edicion de texto o apoyo a la programacion.
- Investigacion sobre alineacion y seguridad: la combinacion de pesos abliterated con sidecar `.steer` reversible permite comparar el comportamiento con rechazo activo y desactivado sobre los mismos pesos, sirviendo de estudio controlado de direcciones de rechazo.
- Evaluacion de metodologias de cuantizacion sub-4-bit: el modelo incluye auditoria teacher-forced completa (KL directa e inversa, JSD, acuerdo Top-1 y Top-5, PPL, flips de alta confianza) sobre 386 posiciones x 248.320 tokens de vocabulario, lo que lo convierte en referencia para medir deriva de cuantizacion.
- Asistente local para entornos con restricciones de privacidad: el despliegue en CPU sin GPU con archivos de 8 a 15 GiB permite ejecutar conversaciones privadas sin salir del dispositivo.
- Uso en pipelines de generacion de codigo orientados a entornos aislados (offline): el modelo puede operar en Mac Studio o portatiles de 24-32 GB con el tier `v2-XL` para tareas de autocompletado o refactorizacion local sin dependencia de API.

## Benchmarks y rendimiento

El autor publica una auditoria de deriva de cuantizacion teacher-forced de 1 paso frente al pack stock del mismo tamano (Tarkh v2.1), funcional como referencia cuantitativa de la calidad del proceso de abliteracion, pero que no mide calidad de generacion en bucle cerrado:

| Tier | Variante | Proyeccion eliminada | Cos medio de reempaquetado | KL directa (media / P95 / P99) | Acuerdo Top-1 / Top-5 | Delta PPL |
|---|---|---:|---:|---:|---:|---:|
| v2-M (7,959 GiB) | Live `.steer=ON` | en tiempo de ejecucion | identico al stock | 0,00421 / 0,01681 / 0,05322 | 96,89 % / 100,00 % | -0,40 % (4,551 vs 4,569) |
| v2-M (7,959 GiB) | Baked ALM-TVQ | 94,52 % | 0,99758 | 0,02166 / 0,08819 / 0,22892 | 92,75 % / 100,00 % | -0,08 % (4,565 vs 4,569) |
| v2 (8,791 GiB) | Live `.steer=ON` | en tiempo de ejecucion | identico al stock | 0,00545 / 0,0266 (resto truncado en la info disponible) | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona una verificacion en Raspberry Pi 5 y rollouts N=140 x 3 en bucle cerrado en la seccion 4, pero el contenido de esa seccion no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM o RAM estimada: aproximadamente el tamano del tier, con margen para el runtime. v2-M 7,96 GiB; v2 8,79 GiB; v2-L 11,33 GiB; v2-XL 14,84 GiB, todos compartiendo el `qwen4_ple.tarkh` de 5,07 GiB (no se especifica si se suma o si se comparte en memoria, si bien el diseno sugiere carga compartida entre tiers).
- Hardware recomendado por tier: moviles de 12 GB (v2-M), flagships de 12-16 GB (v2), portatiles y sobremesa de 24-32 GB o Mac Studio (v2-XL). Raspberry Pi 5 de 16 GB como plataforma de referencia.
- GPU: el modelo esta disenado para CPU con ISA extendida ARM64 y AVX2; no se aportan recomendaciones de GPU (A100, H100, RTX 4090). Cabe en GPUs de consumo unicamente si se asume carga completa en VRAM, hecho que la model card no documenta.
- Formatos de despliegue: runtime Tarkh (`github.com/RubenTorney/tarkh`, CLI y aplicacion), formato exclusivo TARKH001 con `--verify-tarkh` para verificacion SHA-256. No hay soporte documentado de llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion suministrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2 (este) | ~35B MoE | no disponible | Apache 2.0 | `.tarkh` (TARKH001), ARM64/x86-64 CPU | Hugging Face, 0 descargas y 0 likes en la fecha de publicacion |
| Qwen/Qwen4-35B-A3B (base oficial) | ~35B MoE | no disponible | no disponible en la info (se asume Apache 2.0 de la familia) | BF16 safetensors (105,842 GiB) | Hugging Face |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 (stock, sin abliterar) | ~35B MoE | no disponible | Apache 2.0 segun este repo | `.tarkh` en 4 tiers, PLE compartido | Hugging Face |
| Otros abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han aportado datos suficientes para comparar con alternativas de otros autores; la unica referencia cuantitativa es la deriva frente al pack stock del mismo tamano detallada en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos: el proceso de abliteracion elimina la direccion de rechazo segun calibracion de 48 prompts, lo que puede amplificar sesgos subyacentes o reducir salvaguardas mas alla de los casos calibrados; no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: no cuantificado en la informacion suministrada.
- Deriva de cuantizacion: los pesos quemados (ALM-TVQ) muestran una KL directa media de 0,02166 en `v2-M`, aproximadamente 5 veces superior a la del sidecar en tiempo de ejecucion (0,00421) en ese tier; el autor recomienda combinarlo con las metricas en bucle cerrado de la seccion 4 que no se han facilitado.
- Contexto e idiomas: no disponibles en la informacion suministrada; la ausencia de estos datos supone un riesgo para planificacion en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio modelo base Qwen4-35B-A3B puede tener condiciones adicionales no verificadas aqui.
- Dependencia de formato propietario: los pesos solo se distribuyen en `.tarkh` (TARKH001), lo que obliga a usar el runtime Tarkh; no esta soportado en llama.cpp, vLLM, Ollama ni TGI, ni hay conversion documentada a GGUF o safetensors.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la publicacion, lo que supone riesgo de mantenimiento y ausencia de validacion comunitaria.
- Tamanos grandes para moviles: incluso `v2-M` (7,959 GiB) excluye gran parte del parque movil; los tiers `v2-L` (11,33 GiB) y `v2-XL` (14,84 GiB) solo son viables en dispositivos de gama alta.
- Metodologia: el autor senala explicitamente que las metricas teacher-forced de 1 paso no demuestran calidad de generacion en bucle cerrado, por lo que no deben utilizarse como unica fuente de decision.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/RTorney/Qwen4-35B-A3B-Abliterated-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio stock Tarkh Mobile v2 (fuente de `qwen4_ple.tarkh` y `mmproj`, y de los tiers con sidecar `.steer`): https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Runtime Tarkh: https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
