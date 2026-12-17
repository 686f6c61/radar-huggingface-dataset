# RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2

## Resumen

Qwen4-35B-A3B-Tarkh-Mobile-v2 es una cuantización en formato nativo Tarkh (`TARKH001`) del modelo MoE disperso Qwen4-35B-A3B de Qwen, publicada por el usuario RTorney (RubenTorney) y orientada a inferencia local en dispositivos sin GPU dedicada: teléfonos ARM64 (Android/iOS), portátiles x86-64, Raspberry Pi 5 y GPUs Vulkan. El modelo conserva los 256 expertos de las 40 capas (0 % de poda de expertos) y se distribuye en cuatro niveles de precisión (`M-Compact`, `M`, `L` y `XL`) dentro de un único repositorio de 52,3 GB, junto con un sidecar PLE obligatorio de 5,07 GiB y borradores de decodificación especulativa sin pérdida (`dflash2`).

La propuesta es relevante porque traslada un modelo de 35B parámetros totales a presupuestos de RAM de 8 a 16 GB mediante cuantización agresiva (1,95 a 3,63 bits por peso) combinada con un motor de inferencia propio en C++20, decodificación especulativa verificada a 0 ULP y aceleración opcional por Vulkan. El modelo base es de tipo text-generation con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (40 capas, 256 expertos por capa, 0 % de expertos podados) |
| Parámetros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3B (según sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 256K (mencionado en los benchmarks del borrador especulativo; no se especifica el máximo oficial del modelo base) |
| Tipos de cuantización | Tarkh nativo en cuatro niveles: `M-Compact` 1,95 bpw (7,96 GiB), `M` 2,15 bpw (8,79 GiB), `L` 2,77 bpw (11,33 GiB), `XL` 3,63 bpw (14,84 GiB); sidecar PLE de 5,07 GiB; encoder de visión opcional en GGUF Q8_0 (586 MiB) |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas; el borrador especulativo se describe como multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato nativo `TARKH001`), `.pack` para borradores especulativos, GGUF para el encoder de visión |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, del que se mantienen intactos todos los expertos (sin poda). La cuantización emplea el esquema TVQ propio de Tarkh con niveles que van de 1,95 a 3,63 bits por peso, y separa un sidecar PLE (5,07 GiB) que se transmite mediante `::pread()` con solo 8,1 MiB de RAM residente y cero page faults durante la decodificación. Los pesos están preempaquetados para ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2) y GPUs Vulkan.

La innovación principal está en el ecosistema de inferencia: el motor Tarkh (C++20) incorpora un pool de expertos calientes fijado en RAM (`RssAnon`) con bypass de expertos fríos vía `::pread()`, y decodificación especulativa sin pérdida mediante borradores `dflash2` de 5 capas con verificación a 0 ULP. Se ofrecen dos borradores v2.5 (`212 MiB` cada uno): el estándar y una variante multi-escala `B=16` con picos de ráfaga más altos. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en el modelo base Qwen4-35B-A3B, con razonamiento y conocimiento general heredados del modelo original.
- Generación de código: los benchmarks reportados incluyen HumanEval con resultados de 61,59 % (M-Compact), 72,56 % (L) y 81,71 % (XL).
- Razonamiento matemático: GSM8K reportado en 72,50 % (M-Compact), 73,0 % (M), 83,00 % (L) y 85,50 % (XL).
- Capacidad multimodal opcional mediante un encoder ViT de 27 capas en GGUF Q8_0 (586 MiB), descargable por separado.
- Decodificación especulativa sin pérdida con borradores `dflash2` v2.5, compatible con todos los niveles M/L/XL.
- Inferencia solo CPU en ARM64 y x86-64, y aceleración GPU opcional vía Vulkan en Tarkh v2.1.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en smartphone de gama alta: con el nivel `M-Compact` (7,96 GiB) el modelo cabe en dispositivos de 8-12 GB de RAM y permite conversaciones multi-turno sin conexión, con el borrador especulativo v2.5 mejorando el throughput entre un 14 % y un 56 % en Raspberry Pi 5.
- Autocompletado y generación de código en portátiles sin GPU: el nivel `L` (11,33 GiB) alcanza 72,56 % en HumanEval y se ejecuta en CPU x86-64 con AVX2, adecuado para asistentes de código integrados en el editor.
- Procesamiento de documentos largos en dispositivos edge: el contexto de hasta 256K permite resumir o consultar documentos extensos en un Raspberry Pi 5 de 16 GB usando el nivel `L` o `M`.
- Automatización de atención al cliente en entornos con requisitos de privacidad: la inferencia 100 % local evita enviar datos a la nube y el sidecar PLE mantiene el consumo de RAM bajo durante la decodificación.
- Análisis de imágenes en dispositivos móviles: con el encoder de visión opcional (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`) se pueden describir o clasificar imágenes sin salir del dispositivo.
- Servicio de inferencia en estación de trabajo con GPU: el nivel `XL` (14,84 GiB) con Auto-Vulkan alcanza 118-131 tok/s en una RTX 3090, apto para prototipado rápido de aplicaciones de IA generativa.
- Despliegue en Raspberry Pi 5 como nodo de inferencia doméstico: los niveles `M` y `L` caben en 16 GB y el borrador `v2.5` logra 25,0 tok/s en Pi 5 con contexto de 0,5K.

## Benchmarks y rendimiento

| Benchmark | M-Compact (7,96 GiB) | M (8,79 GiB) | L (11,33 GiB) | XL (14,84 GiB) |
|---|---|---|---|---|
| 4-Bench Avg | 70,31 % | 71,72 % (96,7 % de BF16) | 72,67 % (98,0 % de BF16) | 73,60 % (99,2 % de BF16) |
| GSM8K | 72,50 % | 73,0 % | 83,00 % | 85,50 % |
| HumanEval | 61,59 % | No disponible | 72,56 % | 81,71 % |
| TC16 | 16/16 | 15/16 | 16/16 | 16/16 |
| WT2 | 7,435 | No disponible | No disponible | No disponible |

Rendimiento de decodificación especulativa reportado: el borrador `v2.5` logra picos de 47,2/61,1 tok/s en S24 Ultra y 25,0 tok/s en Pi 5 con el borrador `MS-16`. Con Auto-Vulkan en RTX 3090 se reportan 118-131 tok/s. La suite de evaluación consta de 4.959 ítems.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 7,96 GiB (M-Compact) más 5,07 GiB del sidecar PLE; 8,79 GiB (M); 11,33 GiB (L); 14,84 GiB (XL). El sidecar PLE se transmite con solo 8,1 MiB de RAM residente.
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 para el nivel XL con Auto-Vulkan; el resto de niveles funciona en CPU.
- Cabe en GPU de consumo: sí, el nivel XL en RTX 3090/4090/5090 (118-131 tok/s en RTX 3090); los niveles M y L en portátiles y teléfonos de 12-16 GB.
- Opciones de despliegue: motor Tarkh v2.0.1+ (CPU) y v2.1+ (Auto-Vulkan), app móvil Tarkh para Android e iOS (beta), compañero de escritorio en Rust, Raspberry Pi 5 (8 GB y 16 GB). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 118-131 tok/s en RTX 3090 (nivel XL, Auto-Vulkan); 25,0 tok/s en Pi 5 con contexto de 0,5K; 28,3 tok/s en S24 Ultra con contexto de 256K; picos de 47,2/61,1 tok/s en S24 Ultra con el borrador v2.5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-Mobile-v2 | 35B totales, ~3B activos (MoE) | Hasta 256K (según benchmarks del borrador) | Apache 2.0 | `.tarkh` nativo, 4 niveles, repo de 52,3 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos (MoE) | No disponible | Apache 2.0 (heredada) | Pesos originales en Hugging Face |
| Cuantización UD-IQ2_XXS (mencionada en la model card) | 35B totales | No disponible | Apache 2.0 | 21,79 GiB; el nivel XL de Tarkh ocupa 14,84 GiB con calidad equivalente (99,2 % de BF16) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del Qwen4-35B-A3B base.
- Riesgo de alucinación: no cuantificado en la model card; los benchmarks de razonamiento (GSM8K 72,5-85,5 %) indican que el nivel M-Compact pierde calidad frente al XL.
- Limitaciones de contexto o idioma: la lista de idiomas no está disponible; el contexto máximo no se especifica de forma oficial, solo se mencionan pruebas hasta 256K en el borrador especulativo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato `.tarkh` requiere el motor Tarkh, cuyo soporte de terceros no está documentado.
- Caveats para producción: el nivel M-Compact exige Tarkh v2.1+ (no funciona en v2.0.1); el sidecar PLE es obligatorio junto a cualquier nivel; el encoder de visión está en un repositorio separado (`RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF`); el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria; el modelo base Qwen4-35B-A3B no se ha verificado de forma independiente en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Tarkh: https://github.com/RubenTorney/tarkh
- Guía de benchmarks en smartphone: https://rubentorney.com/blog/en/ia-locale-smartphone-tarkh-limites-materiel.html
- Documentación y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Paper de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Encoder de visión GGUF: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-Q8_0.gguf
