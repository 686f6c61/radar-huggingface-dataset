# shurenberg23/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2

## Resumen
MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 es una cuantización en formato vector-trellis nativo (`TARKH001`) del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario `shurenberg23` como réplica del repositorio original de `RTorney`. El objetivo es ejecutar un modelo de 15.000 millones de parámetros totales y 2.500 millones activos en dispositivos sin GPU dedicada: teléfonos Android e iOS, Raspberry Pi 5, portátiles ARM64 y x86-64. La compresión combina capas de cuantización vectorial (`TVQ4`, `TVQ3`, `TVQ2.5`, `TVQ2`, `TVQ1.5`) con un empaquetado previo específico para las instrucciones `NEON / SDOT / i8mm` de ARM64 y `AVX2` de x86-64.

El repositorio agrupa tres niveles de precisión —`S` (3,66 GiB), `M` (4,04 GiB) y `L` (5,65 GiB)—, todos con el 100 % de los 160 expertos enrutados intactos y enrutamiento top-16 exacto en las 28 capas. Incluye además un borrador especulativo EAGLE-3 de 28,8 MiB que, según la model card, acelera la decodificación sin pérdida hasta 16,53 tok/s en Raspberry Pi 5 y 58,6 tok/s en un Galaxy S24 Ultra.

Es relevante porque propone una alternativa a la inferencia en la nube para modelos MoE de tamaño medio: reduce un modelo de 15B a entre 2,09 y 3,24 bits por peso manteniendo, según el autor, entre el 91,1 % y el 96,8 % de la calidad de referencia en BF16 medida sobre una suite de 4.579 elementos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, 28 capas, 160 expertos enrutados, enrutamiento top-16 |
| Parametros totales | 15,00B (13,59B en expertos MoE, 869M en atencion + experto compartido + capa densa L0, 267M en `lm_head`, 267M en embeddings) |
| Parametros activos | 2,5B (según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Vector-trellis `TVQ4`, `TVQ3`, `TVQ2.5`, `TVQ2`, `TVQ1.5`; embeddings en INT8; routers y RMSNorms en BF16/FP32. Tiers: `S` (2,09 bpw), `M` (2,31 bpw), `L` (3,24 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `TARKH001` (`.tarkh`), formato propietario del motor Tarkh; borrador especulativo en `.pack` |
| Tamano del repositorio | 14,6 GB |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Motor de inferencia | Tarkh v2.0 / v2.0.1+ (tier `M`) y v2.1+ (tier `S`), C++20 con backend ARM64, x86-64 y Vulkan |
| Plataformas objetivo | Android, iOS (beta), macOS, Linux, Raspberry Pi 5 (8 y 16 GB), GPU con Vulkan |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 28 capas y 160 expertos enrutados por capa, con enrutamiento top-16 exacto y un experto compartido. La cuantización no elimina ningún experto (0 % de poda) y reparte la precisión por rol funcional: los expertos MoE concentran el 90,6 % de los parámetros y reciben `TVQ2`/`TVQ1.5` en el tier `S` o `TVQ4`/`TVQ2.5` en el tier `L`; la atención, el experto compartido y la capa densa inicial reciben `TVQ4` o `TVQ3`; la cabeza de salida mantiene `TVQ4` sobre un vocabulario de 130.560 tokens; y los embeddings se guardan en INT8 con mapeo de memoria. Los routers y las normalizaciones RMSNorm permanecen en BF16/FP32.

El tier `S` se diseñó para que toda la decodificación de expertos se ejecute con la instrucción de registro único `vqtbl1q_s8` de ARM64 NEON, mientras que el tier `L` elimina por completo el uso de `vqtbl4q_s8`. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF, DPO u otras fases de alineamiento. La model card tampoco detalla innovaciones de arquitectura más allá del propio formato de cuantización y la decodificación especulativa con EAGLE-3.

## Capacidades
- Generación de texto en local sobre CPU sin GPU dedicada, incluida la ejecución en teléfonos de 6 a 8 GB de RAM y Raspberry Pi 5 de 8 GB.
- Razonamiento multi-paso y respuesta abstentiva: la model card reporta un 100 % de abstención y un 92,3 % de JSON válido en una prueba de 16 elementos en el tier `M`.
- Resolución de problemas matemáticos: el tier `M` reporta un 68,0 % en GSM8K.
- Razonamiento científico y de sentido común, con 48,89 % en ARC-C en el tier `S` y 75,88 % en MMLU en el tier `L`.
- Decodificación especulativa sin pérdida mediante el borrador EAGLE-3 compartido, con verificación de árbol de 0 descartes.
- Gestión automática de memoria en dispositivos con restricciones de RAM o límites de Jetsam de iOS.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso
- Asistente de texto en el propio teléfono: los tiers `S` y `M` ocupan entre 3,66 y 4,04 GiB y caben residentes en RAM en terminales de 8 a 12 GB, por lo que se puede mantener una sesión de chat sin conexión y sin coste de API.
- Inferencia en Raspberry Pi 5: con 8 o 16 GB de RAM, el modelo se ejecuta a 16,53 tok/s en el tier `S` y 13,88 tok/s en el tier `L`, suficiente para un bot doméstico de resúmenes o clasificación de correo y noticias.
- Automatización de atención al cliente en entornos con datos sensibles: al no salir el tráfico del dispositivo, encaja en casos con requisitos de residencia de datos o en kioscos sin conectividad fiable.
- Extracción estructurada de JSON en aplicaciones móviles: el tier `M` reporta 92,3 % de JSON válido y 100 % de abstención en la prueba de 16 elementos, lo que permite usarlo como extractor de campos con fallback a revisión humana.
- Prototipado y evaluación de cuantizaciones: la comparación de tres tiers con la misma suite de 4.579 elementos permite medir la degradación de calidad frente al coste de memoria antes de fijar un despliegue.
- Aplicaciones de escritorio multiplataforma: el motor Tarkh ofrece backend para macOS, Linux y Windows x86-64 con AVX2 y Vulkan, de modo que un asistente empotrado en una app de escritorio puede usar el mismo paquete `.tarkh` que la versión móvil.
- Razón y cálculo matemático de nivel escolar en modo sin conexión: el 68,0 % de GSM8K del tier `M` lo hace viable para un tutor local con respuestas comprobables, aunque con supervisión.

## Benchmarks y rendimiento

Resultados sobre la suite de 4.579 elementos reportados por el autor (porcentaje del rendimiento en BF16 entre paréntesis):

| Metrica | Tier S (3,66 GiB) | Tier M (4,04 GiB) | Tier L (5,65 GiB) | Referencia por el autor |
|---|---|---|---|---|
| Media de 4 benchmarks | 62,69 % (91,1 % BF16) | 63,66 % (92,5 % BF16) | 66,60 % (96,8 % BF16) | Bartowski `IQ2_M`: 65,90 % |
| MMLU | no disponible | no disponible | 75,88 % (+6,67 pp) | no disponible |
| ARC-C | 48,89 % | no disponible | no disponible | no disponible |
| GSM8K | no disponible | 68,0 % | no disponible | no disponible |
| Prueba TC16 | no disponible | 12/16 (75,0 %) | no disponible | no disponible |
| Perplejidad WT2 | 11,33 (−1,54 PPL frente a v2.0) | no disponible | 10,26 (−2,61 PPL frente a v2.0) | no disponible |
| Throughput en Pi 5 | 16,53 tok/s (+14,6 % frente a v2.0) | no disponible | 13,88 tok/s | hasta 58,6 tok/s en Galaxy S24 Ultra |

La model card indica también que el tier `L` supera en 0,70 puntos porcentuales al binario `IQ2_M` de Bartowski y en 2,94 puntos a la versión `v2.0` del propio modelo.

## Requisitos de hardware
- VRAM o RAM residente: 3,66 GiB (tier `S`), 4,04 GiB (tier `M`) y 5,65 GiB (tier `L`), más 28,8 MiB del borrador EAGLE-3 si se activa la decodificación especulativa. En todos los casos cabe al 100 % en RAM, con 0 fallos de página durante la decodificación.
- GPU recomendadas: no se precisa GPU. El motor está orientado a CPU ARM64 con `NEON`, `SDOT` e `i8mm`, CPU x86-64 con `AVX2` y, opcionalmente, GPU con Vulkan.
- Dispositivos validados según el autor: teléfonos Android de 6-8 GB (tier `S`) y 8-12 GB (tiers `M` y `L`), iPhone con cuentas de desarrollador gratuitas bajo los límites de Jetsam de iOS, Raspberry Pi 5 de 8 y 16 GB, portátiles y Macs con ARM64.
- Despliegue: motor propietario Tarkh, con cliente de escritorio en Rust, app Android y beta de iOS. No hay indicios de que los ficheros `.tarkh` sean compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: entre 13,88 y 16,53 tok/s en Raspberry Pi 5 y hasta 58,6 tok/s en un Galaxy S24 Ultra, según el autor. No se publican latencias de primer token ni datos de x86-64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 (este repo) | 15B totales / 2,5B activos | no disponible | 62,69 % (S), 63,66 % (M), 66,60 % (L) en la suite de 4.579 elementos | Apache 2.0 | HF, réplica del repo principal de `RTorney` (0 descargas, 0 likes en esta copia) |
| Bartowski IQ2_M del modelo base | 15B totales / 2,5B activos | no disponible | 65,90 % según el autor | Apache 2.0 | HF; ejecutable con llama.cpp, no nativo en móvil |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | no disponible | 100 % como referencia de la suite | Apache 2.0 | HF; requiere aproximadamente 30 GB en BF16 |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 | 35B totales / 3B activos | no disponible | no comparado en la card | no disponible | HF; alternativa de mayor escala en el mismo formato |
| RTorney/Inkling-2-Mini-Tarkh-Mobile-v2 | no disponible | no disponible | no comparado en la card | no disponible | HF; alternativa de modelo "looped reasoning" de 26B |

## Limitaciones y advertencias
- Este repositorio es una copia de `RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2` subida por un tercero; conviene verificar la integridad de los ficheros antes de descargar 14,6 GB.
- Formato y motor cerrados al ecosistema Tarkh: no hay soporte publicado para llama.cpp, vLLM, Ollama ni TGI, y el tier `S` exige Tarkh v2.1 o superior por usar `vqtbl1q_s8`.
- La cuantización introduce pérdida medible: el tier `S` conserva el 91,1 % de la calidad en BF16 y el 62,69 % en la media de cuatro benchmarks, un margen de varios puntos frente a las referencias de menor precisión.
- Todos los datos de calidad y rendimiento proceden del autor y no se han replicado de forma independiente. La comparación contra `IQ2_M` es favorable en el tier `L` (66,60 % frente a 65,90 %), pero no independiente.
- No se han publicado datos de idiomas soportados; el soporte de español y otros idiomas no está verificado.
- No se han publicado datos de tool calling, agentes, seguridad frente a alucinaciones ni sesgos; el riesgo de alucinación es habitual en modelos MoE de este tamaño y debería mitigarse en producción.
- Aunque la licencia es Apache 2.0 heredada del modelo base, el código del motor Tarkh y la app móvil no cubren la licencia del modelo; conviene revisar la licencia del repositorio del motor antes de uso comercial.
- La gestión de memoria en iPhone depende de los límites de Jetsam de iOS; el autor no detalla el impacto en latencia cuando se activa la paginación gestionada por `quanta_core`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shurenberg23/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
- Repositorio original: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor Tarkh (GitHub): https://github.com/RubenTorney/tarkh
- Preguntas frecuentes: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Artículo de calidad v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Alternativa de mayor tamaño: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Alternativa de razonamiento: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
