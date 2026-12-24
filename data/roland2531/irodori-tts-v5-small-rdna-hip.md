# Roland2531/Irodori-TTS-v5-Small-RDNA-HIP

## Resumen

Irodori-TTS-v5-Small-RDNA-HIP es un paquete de pesos y binarios precompilados para el sistema de síntesis de voz Irodori-TTS v5 Small, orientado a la ejecución nativa en GPUs AMD RDNA 3 y RDNA 4 mediante HIP/ROCm y en CPU x86-64 con soporte para AVX512, AVX2 y modo escalar. El modelo base, Aratako/Irodori-TTS-v5-Small, es un sistema text-to-speech en japonés basado en flow matching con un decodificador de códec semántico DACVAE y una variante MeanFlow de 4 pasos. Este repositorio no entrena un modelo nuevo: empaqueta los pesos en formatos binarios propios (`.rird`, `.rdac`, `.ilfm`, `.icpu`) y distribuye ejecutables Windows portables.

La relevancia de esta ficha está en su enfoque de despliegue: ofrece una ruta completa sin dependencias externas para inferencia TTS en japonés sobre hardware AMD RDNA y sobre CPU pura, con cuantización INT8 opcional del bloque DiT, decodificación de 24 kHz y 48 kHz conmutables por petición y controles de paridad numérica frente a PyTorch FP32. El tamaño del repositorio es de 8,7 GB y la licencia declarada es MIT, aunque el modelo base y los componentes DACVAE proceden de autores distintos y deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech con flow matching y MeanFlow de 4 pasos; bloque DiT con atención transformer, codificador de texto ModernBERT y códec semántico DACVAE (24 kHz Fast-Decoder y 48 kHz Semantic-DACVAE) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos GPU: F16 mixto (matrices 2D en FP16, normas, sesgos, AdaLN, MLP de condicionamiento y predictor de duracion en FP32) y DACVAE 100 % FP32. Pesos CPU: INT8 W8A8 con Group-K=80 en MLP del DiT y atencion BF16; variante completa en BF16; SpeakerEnc en FP32 |
| Idiomas soportados | Japones (`ja`) |
| Licencia | MIT (licencia declarada en el repositorio; los modelos base tienen licencias propias que deben comprobarse) |
| Formato de pesos | `.rird` (mixed-precision F16 para RDNa/HIP), `.rdac` (DACVAE FP32), `.ilfm` (DualCodec unificado para CPU), `.icpu` (DiT y ModernBERT preempaquetados para CPU); tambien ejecutables `.exe` y paquetes `.zip` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis de voz en dos etapas. La primera es un generador de tokens semanticos basado en flow matching con variante MeanFlow de 4 pasos, implementado mediante un bloque DiT con atención transformer y un codificador de texto derivado de ModernBERT; el predictor de duracion y las capas de condicionamiento residen en FP32 incluso en la distribucion GPU. La segunda etapa es un decodificador de codigo semantico DACVAE, disponible en dos modalidades: un Fast-Decoder a 24 kHz (`fast24k`) y un Semantic-DACVAE a 48 kHz (`dacvae48k`), con codificador compartido de 48 kHz en el paquete CPU unificado.

El repositorio no documenta el proceso de entrenamiento del modelo base: no se proporcionan cifras de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO ni detalles del ajuste fino realizado por el autor del empaquetado. Las innovaciones destacadas son de implementacion y despliegue: kernels SIMD con microkernels G80 W8A8 residentes en registros, SDPA FP32 sin desbordamiento de pila con seis filas, remuestreo Blackman-Harris-32, paginacion por demanda por mmap en el formato DualCodec y un binario GPU FAT de seis arquitecturas (`gfx1200/gfx1201/gfx1100..gfx1103`). Se declaran pruebas de paridad frente a PyTorch FP32 mediante `--verify-gold`, con SNR de 113,88 dB en el decodificador de 24 kHz y 117,03 dB en el DACVAE de 48 kHz.

## Capacidades

- Síntesis de voz text-to-speech en japones a 24 kHz y 48 kHz, con conmutacion dinamica por peticion entre `fast24k` y `dacvae48k`.
- Generacion con MeanFlow de 4 pasos, lo que reduce el numero de evaluaciones del modelo en comparacion con muestreo iterativo convencional.
- Control de hablante mediante un modulo `SpeakerEnc` en FP32 y condicionamiento por atributos integrado en la arquitectura DiT.
- Inferencia en GPU AMD RDNA 4 y RDNA 3 mediante HIP/ROCm, con pesos de mezcla F16/FP32 y DACVAE sin cuantizar.
- Inferencia en CPU x86-64 con cinco niveles de ISA: `AVX512_FULL`, `AVX512_VNNI`, `AVX2_VNNI`, `AVX2_FMA` y `SCALAR`, sin DLL externas.
- Modo INT8 en CPU con cuantizacion Group-K=80 del MLP del DiT y atencion en BF16, con SpeakerEnc en FP32.
- Tokenizador Unigram embebido en los archivos de pesos.
- No se documentan capacidades de reconocimiento de voz, vision, tool calling, agentes ni razonamiento multi-paso, ya que el modelo es exclusivamente TTS.

## Casos de uso

- Generacion de locuciones en japones en un servidor sin GPU: el motor CPU puro permite sintetizar audio con 0 MiB de VRAM, usando la variante INT8 (`Irodori_v5_Small_MF_INT8_DIT.icpu`) o BF16 (`Irodori_v5_Small_MF_BF16.icpu`) segun la tolerancia a perdida de fidelidad.
- Integracion en estaciones de trabajo con GPU AMD RDNA 3 o RDNA 4: el binario FAT cubre las arquitecturas `gfx1200/gfx1201/gfx1100..gfx1103` y usa aproximadamente 1,80 GiB de VRAM dedicada en una RX 9070 con pesos F16 y DACVAE FP32.
- Servicio de API local: el paquete CPU incluye `start_api.ps1`, lo que permite levantar una interfaz de sintesis en Windows sin dependencias externas; la conmutacion por peticion entre 24 kHz y 48 kHz permite ofrecer distintas calidades segun el cliente.
- Generacion de contenido con requisitos de precisión de 48 kHz: el uso de `Semantic_DACVAE_JA_32d_F32.rdac` en GPU o de `dacvae48k` en CPU permite salida a 48 kHz con decodificador sin cuantizar.
- Despliegue en entornos Windows x64 sin instalacion de Python ni CUDA/ROCm completo: los bundles `irodori_cpu-v2.3-dualcodec-win64.zip` y `rdna_irodori-v1.0-win64-rocm10.2-gfx1201.zip` incluyen ejecutable, DLLs o scripts y ficheros de licencias.
- Prototipado de herramientas de accesibilidad o lectores de texto en japones: el modelo es ligero para CPU y puede ejecutarse en equipos con AVX2 o incluso en modo escalar, aunque con menor rendimiento.
- Evaluacion de cuantizacion y paridad numerica: el modo `--verify-gold` permite comparar la salida INT8 o BF16 con la referencia PyTorch FP32, util en pipelines de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento y fiabilidad publicados por el autor son mediciones internas de inferencia y paridad numerica:

| Medida | Resultado declarado |
|---|---|
| Paridad Fast-Decoder 24 kHz frente a PyTorch FP32 | 113,88 dB, `cos=1.0000000` |
| Paridad Semantic-DACVAE 48 kHz frente a PyTorch FP32 | 117,03 dB, `cos=1.0000000`, max 0,000003 |
| Paridad DiT INT8 4 pasos, `AVX512_FULL` | 21,55 dB |
| Paridad DiT INT8 4 pasos, `AVX512_VNNI` | 22,95 dB |
| Paridad DiT BF16 frente a PyTorch FP32 | 32,2 dB con 8 semillas |
| Estabilidad INT8 en 16 semillas aleatorias | 0/16 por debajo de 18 dB; media 25,67 dB; minimo 18,33 dB |
| SNR de forma de onda 24 kHz INT8 frente a BF16 | 16,58 dB (frente a 9,91 dB en v2.2) |
| Error espectral Log-STFT INT8 | 0,0213 (2,48x menor que los 0,0530 de v2.2) |

Datos de velocidad medidos en Ryzen 7 9800X3D con Windows 11 x64 y 0 MiB de VRAM (clip `9,92 s` `01_daily`):

| Configuracion | Tiempo | Factor de tiempo real |
|---|---:|---:|
| INT8 G=80 + fast24k, AVX512_FULL, 12T | 185,6 ms | 53,5x RT |
| INT8 G=80 + fast24k, AVX512_FULL, 8T | 230,3 ms | 43,1x RT |
| INT8 G=80 + fast24k, AVX512_VNNI, 8T | 321,0 ms | 30,9x RT |
| INT8 G=80 + fast24k, AVX2_VNNI, 12T / 8T | 455,8 ms / 593,3 ms | 21,8x RT / 16,7x RT |
| INT8 G=80 + fast24k, AVX2_FMA, 8T | 831,5 ms | 11,9x RT |
| INT8 G=80 + dacvae48k, AVX512_FULL, 12T | 1156,2 ms | 8,6x RT |
| BF16 + fast24k, AVX512_FULL, 12T | 227,1–235,3 ms | 42,2–43,7x RT |

El consumo de memoria residente en CPU se situa entre 1516,8 MiB y 1731,8 MiB segun configuracion. En GPU, el autor indica aproximadamente 1,80 GiB de VRAM dedicada en una AMD Radeon RX 9070 (`gfx1201`, Windows ROCm 10.2); no se publican cifras de velocidad GPU completas en la informacion disponible.

## Requisitos de hardware

- VRAM en GPU AMD RDNA 3/RDNA 4: aproximadamente 1,80 GiB dedicados en RX 9070 con pesos F16 (`Irodori_v5_Small_RDNA_F16.rird`, 2,30 GiB en disco) y DACVAE FP32 (`Semantic_DACVAE_JA_32d_F32.rdac`, 353,6 MiB).
- Ficheros de pesos CPU: 2,35 GiB para el modelo INT8 y 2,49 GiB para el BF16; consumo residente medido de 1,52–1,73 GiB.
- GPU recomendadas: el binario declara soporte para `gfx1200`, `gfx1201`, `gfx1100`, `gfx1101`, `gfx1102` y `gfx1103`, es decir, RDNA 4 y RDNA 3 de AMD. No se documenta soporte para A100, H100 ni GPUs NVIDIA.
- GPU de consumo: si, en tarjetas AMD RDNA 3 y RDNA 4 compatibles con los objetivos de compilacion mencionados; no se indica compatibilidad con RTX 4090 ni otras GPU NVIDIA.
- CPU sin GPU: el paquete `cpu/` funciona con 0 MiB de VRAM y requiere un procesador x86-64 con AVX2 o AVX-512 para las rutas vectorizadas; existe un nivel escalar de reserva.
- Opciones de despliegue: ejecutables Windows x64 standalone (`irodori_cpu.exe` y `rdna_irodori.exe`), bundles ZIP portables, y script `start_api.ps1` para levantar una API local. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU, entre 185,6 ms y 1156,2 ms para un clip de 9,92 s segun ISA, precision y decodificador (de 53,5x a 8,6x tiempo real). No se publican cifras de latencia GPU completas.
- GPU AMD requiere ROCm 10.2 en Windows para el bundle `rdna_irodori-v1.0-win64-rocm10.2-gfx1201.zip`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para enfrentar este paquete con otros modelos TTS japoneses (por ejemplo, modelos de la familia Irodori en formato PyTorch original o sistemas TTS alternativos). La comparativa disponible se limita a las variantes internas de este repositorio:

| Variante | Precision | Tamano | Despliegue | Rendimiento declarado |
|---|---|---:|---|---|
| `Irodori_v5_Small_RDNA_F16.rird` | F16 mixto + DACVAE FP32 | 2,30 GiB + 353,6 MiB | AMD RDNA 3/4, HIP | ~1,80 GiB VRAM en RX 9070; velocidad no disponible |
| `Irodori_v5_Small_MF_INT8_DIT.icpu` | INT8 W8A8 G=80 + BF16 atencion + SpeakerEnc FP32 | 2,35 GiB | CPU x86-64 | Hasta 53,5x RT en AVX512_FULL |
| `Irodori_v5_Small_MF_BF16.icpu` | BF16 + SpeakerEnc FP32 | 2,49 GiB | CPU x86-64 | Hasta 43,7x RT en AVX512_FULL |

## Limitaciones y advertencias

- El modelo solo soporta japones (`ja`); no hay evidencia de capacidades multilingues en la informacion disponible.
- El repositorio no documenta el dataset de entrenamiento ni evaluaciones de sesgo, por lo que los sesgos del modelo base no pueden evaluarse con los datos proporcionados.
- La cuantizacion INT8 del DiT introduce degradacion medible: paridad de 21,55–22,95 dB frente a PyTorch FP32, inferior a la variante BF16 (32,2 dB). En la version v2.3 se declara ausencia de colapso en 16 semillas, pero la fidelidad final depende del caso de uso.
- No se publican mediciones completas de velocidad en GPU; el rendimiento en RDNA 3 o RDNA 4 distinta de la RX 9070 no esta cuantificado.
- Los ejecutables distribuidos son binarios Windows x64; no se proporcionan instrucciones ni binarios para Linux o macOS.
- La licencia del repositorio es MIT, pero los modelos base (`Aratako/Irodori-TTS-v5-Small`, `Aratako/Semantic-DACVAE-Japanese-32dim` y sus variantes) tienen licencias propias que deben revisarse antes de uso comercial.
- El repositorio incluye ficheros binarios y ejecutables de gran tamano (8,7 GB totales); conviene verificar los hashes SHA-256 publicados antes de ejecutarlos.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni otras capacidades fuera de TTS.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Roland2531/Irodori-TTS-v5-Small-RDNA-HIP
- Repositorio del motor: https://github.com/ruina37520198-a11y/Irodori-RDNA-HIP
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Modelo base MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Códec DACVAE japones: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Decodificador rapido DACVAE: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder
