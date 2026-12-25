# smalinin/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2

## Resumen

MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 es una cuantización en formato nativo `TARKH001` (vector-trellis TVQ) del modelo MoE abierto MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario smalinin. Su objetivo es ejecutar un MoE de 15.000 millones de parámetros totales (2,5B activos) en dispositivos sin GPU dedicada: teléfonos Android e iOS, Raspberry Pi 5, portátiles x86-64 y GPUs Vulkan. El formato está preempaquetado para ARM64 (NEON, SDOT, i8mm) y x86-64 (AVX2).

El repositorio agrupa tres niveles de precisión en un único paquete de 14,6 GB: `v2-S` (3,66 GiB, 2,09 bpw), `v2` (4,04 GiB, 2,31 bpw) y `v2-L` (5,65 GiB, 3,24 bpw), manteniendo el 100 % de los 160 expertos y del enrutado top-16 sin poda. Se acompaña de un borrador especulativo EAGLE-3 de 28,8 MiB que la model card declara matemáticamente sin pérdida.

La relevancia actual reside en que demuestra que un MoE de 15B puede caber íntegramente en RAM en equipos de 6 a 16 GB y alcanzar entre 13,9 y 58,6 tok/s según dispositivo, con calidad declarada del 96,8 % respecto a BF16 en el nivel L. Requiere el motor propietario Tarkh (C++20, licencia del propio proyecto) para cargar el formato `.tarkh`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (28 capas, 160 expertos, top-16) |
| Parametros totales | 15,00B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ4, TVQ3, TVQ2.5, TVQ2, TVQ1.5, INT8 (embeddings) y BF16/FP32 (routers y RMSNorms) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TARKH001 (`.tarkh`), con borrador EAGLE-3 en `.pack` |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 15,00B parámetros totales y 2,5B activos: 28 capas con 160 expertos enrutados y selección top-16 exacta. Del total, 13,59B (90,6 %) corresponden a los expertos MoE en 27 capas, 869M (5,8 %) a atención, experto compartido y capa densa inicial L0, 267M (1,8 %) a `lm_head`, 267M a `embed_tokens` y 9,0M a routers y RMSNorms. El vocabulario es de 130.560 tokens.

Esta publicación no entrena un modelo nuevo, sino que cuantiza el base conservando el 100 % de los expertos (0 % de poda). La asignación de precisión es heterogénea por rol: atención, experto compartido, L0 y `lm_head` en TVQ4 (o TVQ3 en el nivel M) para proteger el razonamiento y la generación de logits; expertos en TVQ4/TVQ2.5/TVQ2/TVQ1.5 según nivel; embeddings en INT8 con búsqueda afín mapeada en memoria; y routers y RMSNorms sin cuantizar en BF16/FP32. La model card no detalla los datos de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

Como innovación destacable, el nivel `v2-S` usa el 100 % de su empaquetado en registros NEON `vqtbl1q_s8` de un solo registro, mientras que `v2-L` elimina por completo `vqtbl4q_s8`, lo que reduce presión de registros y favorece el rendimiento en ARM64. Se ofrece además un borrador EAGLE-3 compartido de 28,8 MiB para decodificación especulativa con verificación que el autor califica de sin pérdida.

## Capacidades

- Generación de texto y razonamiento en local, sin GPU y sin conexión a la nube.
- Inferencia en CPU-only sobre ARM64 (Android, iOS, macOS, Linux, Raspberry Pi 5) y x86-64 (AVX2), además de GPUs Vulkan.
- Tres niveles de precisión seleccionables según el presupuesto de RAM (S, M, L), con todos los expertos intactos.
- Decodificación especulativa EAGLE-3 opcional con el paquete `.pack` compartido entre niveles.
- Metadatos orientados a integración en apps móviles y escritorio (Android/iOS y compañero Rust de escritorio).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en teléfono Android: con el nivel `v2-S` (3,66 GiB) o `v2` (4,04 GiB) el modelo cabe residente en RAM en equipos de 6 a 8 GB, permitiendo un asistente de texto sin conexión en conversaciones de varios turnos.
- Aplicaciones iOS con Sandbox y límites Jetsam: el nivel S o M se gestiona en memoria automáticamente mediante `quanta_core`, útil para asistentes integrados en apps nativas sin llamadas a API externas.
- Edge computing en Raspberry Pi 5 (8 o 16 GB): rendimiento declarado de 16,53 tok/s con `v2-S` y 13,88 tok/s con `v2-L`, adecuado para automatización local, extracción de entidades y resúmenes en sensores o pasarelas de datos.
- Procesamiento de texto en portátil x86 sin GPU: el formato AVX2 permite ejecutar el modelo en un equipo de oficina con 8 a 16 GB de RAM para tareas de razonamiento o generación de documentación.
- Prototipado de agentes y automatizaciones con llamadas de herramientas: al ser un MoE de 2,5B activos, la latencia por token es baja incluso en CPU, lo que reduce coste de iteración frente a modelos densos del mismo tamaño.
- Inferencia soberana o en entornos aislados: el modelo Apache-2.0 y el motor local encajan en escenarios donde los datos no pueden salir del dispositivo (sanidad, sectores regulados, investigación de campo sin red).
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles y métricas frente a BF16 y frente a cuantizaciones como Bartowski IQ2_M, lo que sirve para medir pérdida de calidad por bits en modelos MoE.

## Benchmarks y rendimiento

La model card cita una suite de 4.579 ítems; la tabla recoge los resultados declarados por el autor.

| Nivel | Tamaño | bpw | Media 4 benchmarks | % de BF16 | Otras métricas | tok/s en Pi 5 |
|---|---:|---:|---:|---:|---|---:|
| `v2-S` | 3,66 GiB | 2,09 | 62,69 % | 91,1 % | WT2 11,33 (-1,54 PPL frente a v2.0), ARC-C 48,89 % | 16,53 |
| `v2` | 4,04 GiB | 2,31 | 63,66 % | 92,5 % | GSM8K 68,0 %, TC16 12/16 (75,0 %), 92,3 % JSON válido, 100 % abstención | no disponible |
| `v2-L` | 5,65 GiB | 3,24 | 66,60 % | 96,8 % | MMLU 75,88 % (+6,67 pp), WT2 10,26 (-2,61 PPL) | 13,88 |

Comparaciones ofrecidas por el autor: `v2-L` supera en +0,70 puntos porcentuales a la cuantización Bartowski IQ2_M (65,90 %) y en +2,94 pp a la versión v2.0 del propio paquete. El borrador EAGLE-3 permite alcanzar hasta 58,6 tok/s en un Samsung S24 Ultra. No se han publicado resultados adicionales de benchmarks (HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: al ejecutarse en CPU, requiere memoria principal. Los tamaños residentes son 3,66 GiB (S), 4,04 GiB (M) y 5,65 GiB (L); con `v2-S` cabe en dispositivos de 6 a 8 GB, y los tres niveles caben en 8 a 16 GB.
- GPU: no requiere GPU dedicada. Soporta CPU ARM64 con NEON/SDOT/i8mm, CPU x86-64 con AVX2 y GPUs Vulkan (modelos concretos no disponibles).
- Consumer: sí; se mencionan Raspberry Pi 5 (8 y 16 GB), smartphones Android/iOS, y portátiles con 8 a 16 GB de RAM. No se especifican modelos de GPU de sobremesa.
- Despliegue: motor Tarkh v2.0/v2.0.1 para `v2` y `v2-L`; el nivel `v2-S` exige Tarkh v2.1 o superior. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput declarados: 16,53 tok/s en Pi 5 con S (+14,6 % frente a v2.0), 13,88 tok/s en Pi 5 con L, hasta 58,6 tok/s en S24 Ultra con decodificación especulativa EAGLE-3. No se dan cifras de latencia por token ni de throughput para x86-64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2 (nivel L) | 15B totales / 2,5B activos | no disponible | 66,60 % media 4 benchmarks (96,8 % de BF16) | Apache-2.0 | Hugging Face, formato `.tarkh` |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B | no disponible | BF16 de referencia | Apache-2.0 (según etiqueta heredada) | Hugging Face |
| Bartowski IQ2_M de MiniCPM5-15B-A2.5B | 15B / 2,5B | no disponible | 65,90 % media 4 benchmarks | Apache-2.0 | Hugging Face (cuantización GGUF) |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 | 35B / A3B | no disponible | no disponible | no disponible en la información | Hugging Face, formato `.tarkh` |
| RTorney/Inkling-2-Mini-Tarkh-Mobile-v2 | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face, formato `.tarkh` |

## Limitaciones y advertencias

- Dependencia del motor Tarkh: los pesos `.tarkh` no se cargan en ecosistemas estándar como llama.cpp o vLLM; sin el runtime Tarkh (C++20) no hay despliegue posible.
- El nivel `v2-S` exige Tarkh v2.1 o superior; con versiones anteriores no es utilizable.
- La cuantización reduce calidad: incluso el nivel L se queda en el 96,8 % del BF16 declarado, y el nivel S en el 91,1 %; las tareas sensibles a errores de precisión (aritmética exacta, JSON estricto) pueden degradarse.
- Riesgo de alucinación: como todo modelo de lenguage, puede generar contenido incorrecto con apariencia plausible; no se publica tasa de alucinación.
- Idiomas y contexto: no se especifican ni los idiomas soportados ni la longitud de contexto, por lo que la evaluación multilingüe o de ventanas largas debe hacerse empíricamente.
- Sesgos: no se documenta la composición de datos del modelo base ni evaluaciones de sesgo o seguridad.
- Licencia Apache-2.0 en el modelo, pero el formato y el motor Tarkh tienen su propia licencia; comprobar las condiciones del runtime (GitHub de RubenTorney/tarkh) antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el mismo día: se trata de una publicación muy reciente, sin validación externa ni resultados de terceros.
- La model card atribuye el paquete a `RubenTorney/tarkh` mientras que el repositorio de Hugging Face figura bajo el usuario `smalinin`; conviene verificar la procedencia y la integridad del paquete antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smalinin/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor Tarkh (repositorio del proyecto): https://github.com/RubenTorney/tarkh
- Documentación y FAQ de Tarkh: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Documento de calidad v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Variante móvil Qwen4-35B-A3B: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Variante móvil Inkling-2-Mini: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
