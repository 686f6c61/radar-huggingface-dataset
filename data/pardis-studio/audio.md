# pardis-studio/audio

## Resumen

`pardis-studio/audio` es un paquete de modelos de mejora de voz y eliminación de ruido empaquetados y cuantizados por Pardis Studio para ejecución en CPU. El repositorio no contiene un único modelo, sino un conjunto de builds derivados de tres proyectos upstream de código abierto: DeepFilterNet 3 (Rikorose), la suite DPDFNet (Ceva-IP) e Inworld Voice Isolator (inworld-ai). Todos se distribuyen en un contenedor propietario denominado `PRDS0001` (`.prds`) o `asmdfn`, con paneles SIMD pre-empaquetados, alineación de página de 64 bytes y 4 KiB, y hashes SHA-256 embebidos.

El problema que resuelve es la inferencia de modelos de audio-to-audio (denoising, speech enhancement, voice isolation) en entornos sin GPU, con requisitos de latencia muy bajos. Los tamaños van desde 1,4 MiB (DPDFNet baseline en `q4_k`) hasta 130 MiB (Inworld Voice Isolator en `bf16`), lo que permite despliegues en dispositivos de borde, navegadores o servidores sin acelerador. La relevancia actual radica en que ofrece una alternativa cuantizada y portable a las implementaciones de referencia en PyTorch, con aceleraciones declaradas de entre 30x y 115x frente a PyTorch y de 6,5x a 25x frente a ONNX Runtime.

El repositorio ocupa 1,5 GB, está publicado bajo licencia Apache-2.0 y se actualizó por última vez el 20 de diciembre de 2026. No incluye modelos de lenguaje ni parámetros en el sentido habitual de un transformer generativo: son redes de procesamiento de señal y separación de fuentes de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de procesamiento de audio (DeepFilterNet 3, DPDFNet, Inworld Voice Isolator); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (el tamaño se expresa en MiB de pesos empaquetados: 1,4 a 130 MiB según variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos audio-to-audio, no secuenciales en texto) |
| Tipos de cuantizacion | `int8`, `bf16`, `fp32`, `q4_k`, `q8pc_hybrid`, `q8_0` |
| Idiomas soportados | No disponibles (procesamiento de voz independiente del idioma) |
| Licencia | Apache-2.0 (el repositorio); cada submodelo incluye su propia LICENSE y manifest.json con la revisión upstream fijada |
| Formato de pesos | `PRDS0001` (`.prds`) y `asmdfn` |

## Arquitectura y entrenamiento

El paquete agrupa tres familias de modelos de mejora de voz. DeepFilterNet 3 es una arquitectura de filtrado profundo con estimación de máscara y filtro de Wiener, disponible en variantes lite (10,1 MiB en int8) y strong (46,2 MiB en int8), orientadas a 48 kHz. La suite DPDFNet (Ceva-IP) comprende ocho modelos de speech enhancement para frecuencias de muestreo de 8, 16 y 48 kHz, con variantes baseline, dpdfnet2, dpdfnet4 y dpdfnet8; cada una se ofrece en cuatro precisiones (`bf16`, `fp32`, `q4_k`, `q8pc_hybrid`). Inworld Voice Isolator es un modelo de aislamiento de voz a 48 kHz con modos offline y causal en tiempo real.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición de los datasets ni si hubo etapas de RLHF o DPO, algo esperable en modelos de audio y no de lenguaje. La innovación técnica destacable es el formato de contenedor `PRDS0001`: lectura mediante `mmap` de solo lectura alineada a página, paneles SIMD pre-empaquetados, arenas estáticas `PLAN0001` y verificación de integridad mediante SHA-256 embebido. Esto elimina el coste de carga y conversión en tiempo de ejecución, lo que explica las aceleraciones declaradas frente a PyTorch y ONNX Runtime.

## Capacidades

- Eliminación de ruido de fondo en audio de voz (denoising) en tiempo real y en modo offline.
- Mejora de voz (speech enhancement) con métricas objetivas de calidad (WB-PESQ, STOI, SI-SDR).
- Aislamiento de voz frente a otras fuentes sonoras (voice isolation) a 48 kHz.
- Procesamiento en CPU pura, sin necesidad de GPU, con aceleración SIMD.
- Soporte de múltiples frecuencias de muestreo: 8 kHz, 16 kHz y 48 kHz según el submodelo.
- Modos causales (tiempo real, baja latencia) y no causales (offline, mayor calidad) en Inworld Voice Isolator.
- Cuantización configurable por precisión y tamaño, con niveles `compact`, `default`, `high-quality` y `reference`.
- Integración mediante CLI `pardis-studio` y un índice legible por máquina (`catalog.json`) para gestores de modelos.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual, por tratarse de modelos de audio.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: aplicar DeepFilterNet 3 strong (46,2 MiB, int8) en modo offline para eliminar ruido de fondo y reverberación de grabaciones a 48 kHz, con calidad superior a la variante lite y sin requerir GPU.
- Videollamadas y conferencias en tiempo real: usar Inworld Voice Isolator en modo causal (85 MiB, `q8_0`) para aislar la voz del hablante con 2,89x RTFx a 8 hilos, manteniendo latencia baja en servidores sin acelerador.
- Transcripción previa a ASR: preprocesar audio con DPDFNet (por ejemplo `dpdfnet4-q8pc_hybrid`, 3,2 MiB) antes de pasarlo a un sistema de reconocimiento de voz, mejorando la relación señal-ruido y reduciendo errores de transcripción en entornos ruidosos.
- Telefonía y VoIP: emplear las variantes de 8 kHz de DPDFNet (dpdfnet2-8khz o dpdfnet8-8khz) para limpiar audio telefónico de banda estrecha en pasarelas o centralitas con CPU limitada.
- Dispositivos de borde y embebidos: desplegar `dpdfnet/baseline-q4_k.prds` (1,4 MiB) en hardware con poca memoria para denoising básico en auriculares, micrófonos inteligentes o sistemas de megafonía.
- Producción de audio y postproducción: usar las variantes `fp32` o `bf16` como referencia de calidad para comparar y validar resultados de las versiones cuantizadas en pipelines de masterización.
- Procesamiento por lotes en servidor: aprovechar el formato `mmap` y los paneles SIMD para procesar grandes volúmenes de archivos de audio con múltiples hilos (`--threads 4`), reduciendo el coste de carga por archivo.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de rendimiento en CPU y calidad de audio, no benchmarks de lenguaje.

| Modelo / variante | Cuantizacion | Tamano | Metrica de rendimiento | Calidad |
|---|---|---|---|---|
| DeepFilterNet 3 lite | int8 | 11 MiB | 216x-225x RTFx (15,1 MiB private dirty) | No disponible |
| DeepFilterNet 3 strong | int8 | 47 MiB | 162x-169x RTFx | No disponible |
| DPDFNet dpdfnet4 | q8pc_hybrid | 3,2 MiB | 38,5x (1x1) / 229,5x (8x1) RTFx | WB-PESQ 2,59, STOI 0,929 |
| Inworld Voice Isolator v1 | q8_0 | 94 MiB | No disponible | SI-SDR 17,54 dB, WB-PESQ 2,75 |
| Inworld Voice Isolator realtime | q8_0 | 85 MiB | 2,89x RTFx @ 8x1 | SI-SDR 16,11 dB |

Aceleraciones declaradas: 30x-115x frente a PyTorch y 6,5x-25x frente a ONNX Runtime para DPDFNet dpdfnet4 `q8pc_hybrid`.

## Requisitos de hardware

- VRAM: no aplica; todos los modelos están diseñados para inferencia en CPU.
- Memoria RAM: desde aproximadamente 15 MiB de memoria privada sucia para DeepFilterNet 3 lite hasta unos 130 MiB de pesos para Inworld Voice Isolator en `bf16`; el repositorio completo ocupa 1,5 GB en disco.
- GPU recomendadas: no requeridas. Cualquier CPU x86-64 con soporte SIMD (AVX2 o superior, presumiblemente) es suficiente; no se especifican requisitos mínimos de ISA en la información disponible.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos de borde, dado el rango de tamaños (1,4 MiB a 130 MiB).
- Opciones de despliegue: CLI `pardis-studio` (por ejemplo `pardis-studio denoise enhance input.wav clean.wav --model-path dpdfnet/dpdfnet4-q8pc_hybrid.prds --threads 4`), con gestión de modelos mediante `catalog.json`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: RTFx de 38,5x a 229,5x según modelo e hilos; Inworld Voice Isolator realtime alcanza 2,89x RTFx a 8 hilos, lo que indica procesamiento más rápido que tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Origen | Tamano tipico | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepFilterNet 3 (upstream) | Rikorose | ~10-47 MiB | Denoising 48 kHz | MIT / Apache-2.0 | GitHub, Rust/Python |
| DPDFNet (upstream) | Ceva-IP | ~1-14 MiB | Speech enhancement 8/16/48 kHz | Apache-2.0 | Hugging Face |
| Inworld Voice Isolator (upstream) | inworld-ai | ~85-130 MiB | Voice isolation 48 kHz | Apache-2.0 | GitHub |
| `pardis-studio/audio` (este repo) | Pardis Studio | 1,4-130 MiB | Empaquetado y cuantizado de los tres anteriores para CPU | Apache-2.0 | Hugging Face |

La diferencia principal frente a los upstream es el formato `PRDS0001` con `mmap`, SIMD pre-empaquetado y cuantizaciones adicionales (`q4_k`, `q8pc_hybrid`, `q8_0`), orientadas a rendimiento en CPU. No se dispone de comparativas con otros paquetes de audio cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser modelos de audio, pueden degradarse en acentos, idiomas o condiciones acústicas poco representadas en sus datos de entrenamiento.
- Riesgo de artefactos: la cuantización agresiva (`q4_k`, `int8`) puede introducir artefactos audibles; la model card sugiere usar `fp32` o `bf16` como referencia de calidad.
- Limitaciones de contexto o idioma: no aplican en el sentido de ventana de contexto, pero el rendimiento puede variar según la frecuencia de muestreo; hay que seleccionar la variante adecuada (8, 16 o 48 kHz).
- Restricciones de licencia: el repositorio es Apache-2.0, pero cada submodelo incluye su propia licencia y `manifest.json` con la revisión upstream fijada; es necesario verificar la licencia de cada componente (DeepFilterNet 3 es MIT/Apache-2.0) antes de uso comercial.
- Formato propietario: los pesos en `PRDS0001` y `asmdfn` requieren la herramienta `pardis-studio` o el runtime correspondiente; no son directamente cargables por frameworks estándar como PyTorch, ONNX Runtime o Hugging Face Transformers.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `pardis-studio` es específica del autor; conviene evaluar soporte y mantenimiento antes de adoptarlo en producción.
- Dependencia de CPU: no se declaran aceleraciones por GPU; en escenarios de muy alta concurrencia puede ser necesario escalar horizontalmente en CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pardis-studio/audio
- Motor y código fuente: https://github.com/pardis-studio
- Upstream DeepFilterNet 3: https://github.com/Rikorose/DeepFilterNet
- Upstream DPDFNet: https://huggingface.co/Ceva-IP/DPDFNet
- Upstream Inworld Voice Isolator: https://github.com/inworld-ai/voice-isolator
- Índice de modelos: `catalog.json` dentro del repositorio de Hugging Face
