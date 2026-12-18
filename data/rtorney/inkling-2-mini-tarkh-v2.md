# RTorney/Inkling-2-Mini-Tarkh-v2

## Resumen

Inkling-2-Mini-Tarkh-v2 es una cuantización en formato nativo TARKH001 del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario RTorney y orientada a inferencia local en dispositivos sin GPU dedicada: smartphones ARM64 (Android e iOS), Raspberry Pi 5, portátiles y equipos x86-64. El modelo base es un MoE de razonamiento con arquitectura de transformer en bucle (looped transformer): 24 capas físicas que se ejecutan como 48 capas lógicas mediante un bucle triple del bloque central, con 128 expertos enrutados intactos y enrutamiento exacto K=8.

El paquete incluye tres niveles de precisión dentro del mismo repositorio (S, M y L, de 5,79 GiB a 9,36 GiB) más un borrador especulativo sin pérdidas DFLASH-2 de 210 MiB, y requiere el motor de inferencia C++20 Tarkh (RubenTorney/tarkh) en lugar de runtimes convencionales como vLLM o llama.cpp. Su relevancia radica en que demuestra cuantización de un MoE de 26,07B parámetros hasta 1,91-3,08 bits por peso manteniendo el 100 % de los expertos, con calidad declarada del 92,8 % (tier M) y del 98,75 % (tier L) respecto al BF16, ejecutándose íntegramente en RAM de un Raspberry Pi 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con MoE: 24 capas fisicas, 48 capas logicas (bucle 3x del bloque central), 128 expertos enrutados, enrutamiento K=8 |
| Parametros totales | 26,07B (24,46B en expertos MoE, 93,8 %; 644M en atencion y proyecciones compartidas, 2,5 %; 463M en lm_head, 1,8 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ4, TVQ2.5, TVQ2 y TVQ1.5 (formato vector-trellis TARKH001); tier S: 1,91 bpw; tier M: 2,18 bpw; tier L: 3,08 bpw |
| Idiomas soportados | no disponible (el borrador especulativo menciona una lista corta multilingue de 16K, sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | .tarkh (TARKH001), preempaquetado para ARM64 (NEON/SDOT/i8mm) y x86-64 (AVX2); borrador especulativo en .pack (DFLASH-2) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer en bucle: 24 capas físicas que se recorren como 48 capas lógicas mediante un bucle triple aplicado al bloque central. Es un modelo MoE con 128 expertos enrutados y enrutamiento exacto K=8; la cuantización Tarkh v2 preserva el 100 % de los expertos (0 % podados) y mantiene en BF16/FP32 los controladores de bucle, compuertas de mensaje, routers y RMSNorm. La asignación de precisión es por rol: atención y lm_head en TVQ4 en los tiers S y L, expertos en TVQ2/TVQ1.5 (S), TVQ2 (M) o TVQ4/TVQ2.5 (L).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Como innovaciones técnicas destacables de esta versión cuantizada figuran el formato vector-trellis TARKH001, el borrador especulativo DFLASH-2 (bloque paralelo de difusión de 5 capas alineado con el objetivo) con verificación matemáticamente sin pérdidas, y el Quanta Hot-Expert RAM Pool, que fija en memoria los expertos calientes y evita el intercambio en dispositivos con poca RAM.

## Capacidades

- Generación de texto y razonamiento en bucle (looped reasoning), con 48 capas lógicas efectivas.
- Generación de código: HumanEval 57,93 % en el tier M.
- Razonamiento matemático: GSM8K 76,50 % en el tier M.
- Decodificación especulativa sin pérdidas mediante el borrador DFLASH-2 compartido entre tiers.
- Ejecución en CPU sin GPU: ARM64 (Android, iOS, macOS, Raspberry Pi 5) y x86-64 (AVX2).
- Capacidades multilingües: no disponibles en detalle; el borrador incluye una lista corta multilingüe de 16K.
- Soporte de tool calling, agentes y visión: no disponible.

## Casos de uso

- Asistente local en smartphone: el tier S (5,79 GiB) cabe en dispositivos de 8-12 GB de RAM y permite generación de texto sin conexión ni GPU dedicada, con el motor Tarkh para Android e iOS.
- Inferencia en Raspberry Pi 5: los tiers S y M cargan íntegramente en RAM en modelos de 16 GB (0 swap), con 6,02-6,58 tok/s (tier S) y 5,84 tok/s (tier L), adecuado para automatizaciones domésticas y prototipos de borde.
- Razonamiento matemático y resolución de problemas en local: con GSM8K del 76,50 % en el tier M, sirve para tutores o asistentes de estudio sin enviar datos a la nube.
- Generación y revisión de código en portátiles: HumanEval del 57,93 % en el tier M permite autocompletado y explicación de fragmentos en equipos x86-64 con AVX2 sin GPU.
- Despliegue en entornos aislados o sin conectividad: al no requerir nube ni GPU, encaja en escenarios con requisitos de privacidad donde los datos no pueden salir del dispositivo.
- Evaluación de cuantización extrema en MoE: los tres tiers con 0 % de poda y métricas por tier permiten estudiar el compromiso calidad/memoria en modelos de 26B para investigación en edge AI.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre una suite de 4.579 ítems (no se detalla la composición de la suite ni los benchmarks individuales más allá de los indicados):

| Metrica | Tier S (5,79 GiB) | Tier M (6,63 GiB) | Tier L (9,36 GiB) | Referencia BF16 (21,30 GiB) |
|---|---|---|---|---|
| Media 4-Bench | 69,72 % | 69,54 % (92,8 % de BF16) | 74,02 % (98,75 % de BF16) | 100 % (base) |
| MMLU | no disponible | no disponible | 79,74 % | no disponible |
| GSM8K | no disponible | 76,50 % | no disponible | no disponible |
| HumanEval | no disponible | 57,93 % | no disponible | no disponible |
| TC16 | no disponible | 14/16 (87,5 %) | no disponible | no disponible |
| WT2 | 8,105 | no disponible | 7,405 | no disponible |
| Velocidad en Pi 5 | 6,02-6,58 tok/s | no disponible | 5,84 tok/s | no disponible |

Comparaciones declaradas: el tier L supera a UD-IQ2_XXS (73,03 %) en +0,99 pp y al tier v2.0 (69,54 %) en +4,48 pp; el tier S supera al archivo v2.0 de 6,63 GiB (69,54 %) siendo 0,84 GiB más pequeño.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU con RAM del sistema. Tamaños en disco/RAM: tier S 5,79 GiB, tier M 6,63 GiB, tier L 9,36 GiB, más 210 MiB para el borrador DFLASH-2.
- RAM recomendada: 8-12 GB para tier S; 12 GB para tier M; 16 GB para tier L. En Raspberry Pi 5 de 16 GB los tres tiers cargan 100 % en RAM sin swap.
- En dispositivos de 8-12 GB, el Quanta Hot-Expert RAM Pool gestiona los expertos calientes con lectura directa (pread) de los fríos, sin pérdida de calidad declarada.
- GPU: no requerida; no se documenta soporte de GPU.
- Plataformas: ARM64 (NEON, SDOT, i8mm) para Android, iOS, macOS y Raspberry Pi 5; x86-64 con AVX2 para Linux y Windows.
- Despliegue: exclusivamente mediante el motor Tarkh (C++20), versión v2.0/v2.0.1+ para tier M y v2.1+ para los tiers S y L; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 6,02-6,58 tok/s (tier S) y 5,84 tok/s (tier L) en Raspberry Pi 5; los benchmarks en Galaxy S24 Ultra y el prefill multihilo para S/L se anuncian para Tarkh v2.1.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Inkling-2-Mini Tarkh v2-L | 26,07B (MoE, 128E) | no disponible | 74,02 % 4-Bench (98,75 % de BF16) | Apache 2.0 | .tarkh / Tarkh |
| Inkling-2-Mini Tarkh v2-M | 26,07B (MoE, 128E) | no disponible | 69,54 % 4-Bench (92,8 % de BF16) | Apache 2.0 | .tarkh / Tarkh |
| Inkling-2-Mini BF16 (base) | 26,07B (MoE, 128E) | no disponible | referencia (100 %) | no disponible | safetensors / runtime estándar |
| UD-IQ2_XXS (referencia citada) | 26,07B (MoE, 128E) | no disponible | 73,03 % 4-Bench | no disponible | GGUF / llama.cpp |
| Qwen4-35B-A3B Tarkh Mobile v2 | 35B (MoE, A3B) | no disponible | no disponible | no disponible | .tarkh / Tarkh |
| MiniCPM5-15B-A2.5B Tarkh Mobile v2 | 15B (MoE, A2.5B) | no disponible | no disponible | no disponible | .tarkh / Tarkh |

## Limitaciones y advertencias

- Dependencia total del motor Tarkh: el formato .tarkh no es compatible con vLLM, llama.cpp, Ollama ni transformers; sin el runtime C++20 de RubenTorney el modelo es inutilizable.
- Compatibilidad por versiones del motor: el tier M requiere Tarkh v2.0/v2.0.1+, mientras que los tiers S y L requieren v2.1+; los benchmarks en Galaxy S24 Ultra y el prefill multihilo de S/L están pendientes de Tarkh v2.1.2.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo.
- Riesgo de alucinación: no disponible; los modelos de 26B cuantizados a 1,91-3,08 bpw pueden degradar la coherencia en tareas abiertas, aunque el autor declara 0 % de pérdida de calidad con el Hot-Expert RAM Pool.
- Idiomas: no se detalla la cobertura lingüística del modelo base; el soporte multilingüe real no está verificado.
- Longitud de contexto: no disponible; limita el diseño de aplicaciones con contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) no tiene licencia indicada en la información disponible; conviene verificar la del original antes de producción.
- Popularidad mínima: 2 descargas y 0 likes en el momento de la consulta; el proyecto es muy reciente (creado en diciembre de 2026) y carece de validación independiente.
- Las métricas de calidad proceden del autor y de una suite propia de 4.579 ítems no detallada; no hay resultados de benchmarks estándar publicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Tarkh (GitHub): https://github.com/RubenTorney/tarkh
- Documentación y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Paper de calidad v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Modelo relacionado (Qwen4-35B-A3B Tarkh Mobile v2): https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo relacionado (MiniCPM5-15B-A2.5B Tarkh Mobile v2): https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
