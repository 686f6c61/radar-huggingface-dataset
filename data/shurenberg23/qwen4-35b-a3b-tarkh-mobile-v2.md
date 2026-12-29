# shurenberg23/Qwen4-35B-A3B-Tarkh-Mobile-v2

## Resumen

Qwen4-35B-A3B-Tarkh-Mobile-v2 es una cuantizacion del modelo Qwen4-35B-A3B (Qwen, 35.000 millones de parametros totales y 3.000 millones activos, arquitectura MoE sparse con 256 expertos y 40 capas) empaquetada en el formato nativo TARKH001 por el autor shurenberg23. El objetivo es ejecutar un modelo de razonamiento de escala 35B en dispositivos sin GPU dedicada: telefonos ARM64 (Android e iOS), portatiles x86-64, Raspberry Pi 5 y GPUs Vulkan, mediante un motor de inferencia en C++20 llamado Tarkh.

La relevancia del repositorio esta en la compresion: los cuatro niveles de precision (M-Compact de 7,96 GiB a 1,95 bits por peso, M de 8,79 GiB, L de 11,33 GiB y XL de 14,84 GiB) caben en un solo repositorio y comparten un sidecar PLE obligatorio de 5,07 GiB que se transmite por `::pread()` con 8,1 MiB de RAM. El autor reporta que el nivel XL alcanza el 99,2 % del rendimiento BF16 en su suite propia de 4.959 items con 6,95 GiB menos que una cuantizacion IQ2_XXS de 21,79 GiB.

El modelo es de generacion de texto, con un codificador de vision ViT opcional distribuido en formato GGUF aparte, y se publica bajo licencia Apache 2.0. No tiene descargas ni likes registrados en el momento de redactar esta ficha, y el repositorio ocupa 52,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE sparse (256 expertos, 40 capas), sin poda de expertos (0 %) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 256K mencionada en las pruebas del drafter (rango evaluado 0,5K-256K); longitud nativa no disponible |
| Tipos de cuantizacion | 1,95 bpw (M-Compact), 2,15 bpw (M), 2,77 bpw (L), 3,63 bpw (XL); formato propietario TVQ dentro de TARKH001 |
| Idiomas soportados | No disponible (el autor describe el drafter como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001 nativo), sidecar `qwen4_ple.tarkh`, drafter `.pack` (DF2P), vision `mmproj` en GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 35B parametros totales y 3B activos, con 256 expertos distribuidos en 40 capas. La cuantizacion Tarkh conserva los 256 expertos intactos en todas las capas, sin poda, y aplica una compresion de tipo TVQ (cuantizacion vectorial por bloques) que da lugar a ficheros de 1,95 a 3,63 bits por peso. El formato esta preempaquetado para instrucciones ARM64 (NEON, SDOT, i8mm), x86-64 (AVX2) y Vulkan, de modo que el kernel de inferencia no necesita reordenar pesos en tiempo de carga.

El pipeline incluye dos componentes adicionales. El primero es un sidecar PLE de 5,07 GiB obligatorio en todos los niveles, que se lee desde disco mediante `pread()` y consume 8,1 MiB de RAM con cero fallos de pagina en decodificacion. El segundo es un drafter de decodificacion especulativa `dflash2` de 5 capas (212 MiB en la version 2.5, 144 MiB en las versiones 2.0 y 2.1) que verifica de forma sin perdida (0-ULP) las predicciones del modelo objetivo; el autor reporta ganancias del 14 % al 56 % frente a v2.1.4 en Raspberry Pi 5 y del 15 % al 29 % en un Galaxy S24 Ultra, con picos de 47,2 y 61,1 tokens por segundo. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de tipo cadena de pensamiento (el autor menciona un modo thinking del modelo base, sin detalle sobre formato).
- Generacion de codigo: el autor reporta 61,59 % en HumanEval en el nivel M-Compact, 72,56 % en el nivel L y 81,71 % en el nivel XL.
- Matematicas: 72,50 % en GSM8K en el nivel M-Compact, 83,00 % en el nivel L y 85,50 % en el nivel XL.
- Vision opcional mediante el codificador ViT de 27 capas `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (586 MiB), descargable aparte.
- Decodificacion especulativa sin perdida con drafters `dflash2` (v2.0, v2.1, v2.5 y variante MS-16 multicapa).
- Ejecucion en CPU sin GPU (ARM64 con NEON/SDOT/i8mm y x86-64 con AVX2), ademas de aceleracion opcional por Vulkan en Tarkh v2.1.
- Gestion de memoria por pools de expertos calientes en dispositivos de 8-12 GB (`quanta_core`).
- Soporte de tool calling, function calling, agentes y multilinguismo: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente de codigo en portatil sin GPU**: con el nivel L (11,33 GiB, 72,56 % en HumanEval) o XL (14,84 GiB, 81,71 %) y el motor Tarkh en x86-64 AVX2, el modelo se usa como autocompletado y generacion de funciones en un portatil de 16 GB de RAM.
- **Inferencia local en Raspberry Pi 5**: el nivel M-Compact (7,96 GiB) esta diseñado para Pi 5 de 16 GB; el autor reporta 25,0 tokens por segundo con el drafter MS-16 en el rango de 0,5K de contexto, lo que permite usar el modelo en un nodo periferico o pasarela de red sin nube.
- **Aplicaciones moviles offline en Android e iOS**: la app Tarkh permite descargar un unico fichero `.tarkh`; con el nivel M-Compact en telefonos de 8-12 GB se obtiene generacion de texto y razonamiento sin conexion, util en escenarios de privacidad o entornos aislados.
- **Atencion al cliente en el dispositivo**: la ventana de contexto evaluada hasta 256K permite mantener conversaciones multiturno largas sin enviar datos a terceros, manteniendo la latencia dentro del dispositivo.
- **Analisis de documentos con vision en el borde**: combinando un nivel M o L con el encoder ViT Q8_0 de 586 MiB, se pueden describir o resumir imagenes y capturas localmente en portatil o telefono de gama alta.
- **Generacion de codigo asistida en entornos con requisitos de cumplimiento**: la licencia Apache 2.0 y la ejecucion 100 % local permiten desplegar el modelo en equipos de desarrollo con restricciones de salida de datos a la nube.
- **Laboratorio de investigacion sobre decodificacion especulativa**: el repositorio incluye cuatro drafters `dflash2` y metricas publicadas (ganancias de 14-56 %, verificacion 0-ULP), lo que permite reproducir o comparar tecnicas de speculative decoding en ARM64 y x86-64.

## Benchmarks y rendimiento

El autor publica resultados de su propia suite de 4.959 items y de benchmarks estandar para los niveles de cuantizacion. No se dispone de resultados del modelo base Qwen4-35B-A3B para comparar en la informacion proporcionada.

| Metrica | M-Compact (7,96 GiB) | M (8,79 GiB) | L (11,33 GiB) | XL (14,84 GiB) |
|---|---|---|---|---|
| Media 4-Bench | 70,31 % | 71,72 % | 72,67 % (98,0 % de BF16) | 73,60 % (99,2 % de BF16) |
| GSM8K | 72,50 % | 73,0 % | 83,00 % | 85,50 % |
| HumanEval | 61,59 % | no disponible | 72,56 % | 81,71 % |
| WT2 (suite propia) | 7,435 | no disponible | no disponible | no disponible |
| TC16 | 16/16 | 15/16 | 16/16 | 16/16 |

Rendimiento del sistema con decodificacion especulativa:

| Entorno | Resultado reportado |
|---|---|
| Galaxy S24 Ultra, drafter v2.5 | Picos de 47,2 / 61,1 tokens por segundo; 28,3 tok/s a 256K con MS-16 |
| Raspberry Pi 5, 0,5K | 25,0 tokens por segundo (MS-16); ganancia de 14 % a 56 % frente a v2.1.4 |
| RTX 3090, Auto-Vulkan (Tarkh v2.1) | 118-131 tokens por segundo |

## Requisitos de hardware

- VRAM/RAM de inferencia segun nivel: 7,96 GiB (M-Compact), 8,79 GiB (M), 11,33 GiB (L) y 14,84 GiB (XL), mas el sidecar PLE de 5,07 GiB compartido y el drafter de 212 MiB (opcional pero recomendado); el encoder de vision anade 586 MiB.
- Plataformas objetivo declaradas: ARM64 (NEON, SDOT, i8mm) con Android, iOS y macOS; x86-64 con AVX2 en Linux y Windows; Raspberry Pi 5 de 8 GB y 16 GB; GPUs Vulkan.
- GPU recomendadas: RTX 3090, 4090 y 5090 para el nivel XL con aceleracion Vulkan; no requiere GPU discreta (el modelo base de diseño es CPU-only).
- Encaje en GPU de consumo: si, en RTX 3090/4090/5090 para el nivel XL (14,84 GiB) usando Auto-Vulkan en Tarkh v2.1; la ejecucion en telefonos y portatiles depende de la RAM del dispositivo, no de una GPU.
- Opciones de despliegue: motor Tarkh v2.0.1+ (CPU) o v2.1+ (Auto-Vulkan y tier M-Compact), con app movil Android e iOS y companion de escritorio en Rust. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 118-131 tok/s en RTX 3090; hasta 47,2/61,1 tok/s de pico en Galaxy S24 Ultra; 25,0 tok/s en Raspberry Pi 5 con drafter MS-16.
- Memoria en dispositivos de 8-12 GB: el componente `quanta_core` activa un pool de expertos calientes fijado en `RssAnon` con lectura en frio via `pread()`.

## Comparativa con modelos similares

Se compara con alternativas de cuantizacion del mismo modelo base, ya que no hay modelos comparables documentados en la informacion proporcionada.

| Criterio | Tarkh Mobile v2 (M-Compact) | Tarkh Mobile v2 (XL) | Cuantizacion UD-IQ2_XXS mencionada | Qwen4-35B-A3B BF16 (base) |
|---|---|---|---|---|
| Tamano en disco | 7,96 GiB | 14,84 GiB | 21,79 GiB | No disponible |
| Bits por peso | 1,95 bpw | 3,63 bpw | No disponible | 16 bits |
| Media 4-Bench | 70,31 % | 73,60 % (99,2 % de BF16) | No disponible (el autor indica paridad con XL) | Referencia (100 %) |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible | Apache 2.0 |
| Plataformas | ARM64, x86-64, Vulkan, movil | ARM64, x86-64, Vulkan, escritorio | No disponible (formato GGUF) | Servidor GPU |
| Descargas | 0 | 0 | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo depende del motor propietario Tarkh: los ficheros `.tarkh` no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- El nivel M-Compact exige Tarkh v2.1 o superior y el nivel M es el fichero por defecto para v2.0+; usar una version anterior del motor con un tier mas nuevo puede fallar.
- El sidecar PLE (`qwen4_ple.tarkh`, 5,07 GiB) es obligatorio junto a cualquier tier: el presupuesto de RAM o disco real es mayor que el tamano del fichero `.tarkh` descargado.
- El encoder de vision es opcional y no esta empaquetado en este repositorio; hay que descargarlo por separado en el repo GGUF enlazado por el autor.
- Los benchmarks publicados los genera el propio autor en su suite WT2 y en evaluaciones propias; no se ha verificado de forma independiente. Las metricas de BF16 y de la cuantizacion IQ2_XXS de comparacion provienen unicamente de la model card.
- El modelo es una cuantizacion agresiva (hasta 1,95 bits por peso), por lo que cabe esperar degradacion en tareas fuera de los benchmarks publicados; la verificacion 0-ULP del drafter garantiza que la decodificacion especulativa no introduce errores adicionales, no que la cuantizacion sea sin perdida.
- Riesgo de alucinacion, sesgos conocidos y cobertura linguistica: no disponible en la informacion proporcionada.
- No hay descargas ni likes registrados, ni resultados de terceros, por lo que la fiabilidad en produccion esta por validar.
- La licencia Apache 2.0 permite uso comercial, pero el binario del motor Tarkh es un proyecto separado (RubenTorney/tarkh) cuyos terminos no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shurenberg23/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Encoder de vision GGUF: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-Q8_0.gguf
- Motores Tarkh (GitHub): https://github.com/RubenTorney/tarkh
- Guia de benchmarks en telefono: https://rubentorney.com/blog/en/ia-locale-smartphone-tarkh-limites-materiel.html
- Documentacion y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificacion del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Paper de calidad v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
