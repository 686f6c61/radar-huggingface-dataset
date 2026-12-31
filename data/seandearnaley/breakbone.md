# seandearnaley/breakbone

## Resumen

Breakbone (`Breakbone-v3.bbm`) es un modelo neuronal de desmezclado de batería en 8 stems y transcripción de golpes en 9 clases, desarrollado por Human Being Audio (con Sean Dearnaley como único desarrollador). Resuelve un problema específico dentro de la separación de fuentes musicales: descomponer una grabación de batería en estéreo (breaks, loops de neurofunk a 174 BPM, pistas multipista de estudio o stems de batería extraídos de mezclas completas) en componentes separados y coherentes en fase, con reconstrucción exacta por suma.

El artefacto pesa 23,83 MB en formato propietario `BBM2` (int8/fp16 mixto) y se ejecuta de forma nativa en C++20 sin Python ni PyTorch. La arquitectura combina dos etapas: un Conformer Macaron de 6 capas (10,21 M de parámetros) para transcripción y una U-Net bottleneck de band-split RoFormer (9,56 M de parámetros) para el desmezclado. Es relevante ahora porque ofrece una alternativa de código abierto con licencia propia, entrenada exclusivamente con material CC0/CC BY 4.0 y kits propios, sin audio comercial ni pesos de terceros, y con tiempos de inferencia muy bajos en CPU.

El estado del proyecto es de desarrollo (`v0.2.0`): los pesos son los oficiales de 8 stems para `breakbone-cli` y el futuro plugin DAW de Breakbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida en dos etapas: Conformer Macaron (transcripción) + U-Net bottleneck de band-split RoFormer con FIS-RoPE y Global Kit Fingerprint (desmezclado) |
| Parametros totales | 19,77 M (10,21 M etapa de transcripción + 9,56 M etapa de refinado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por ventanas; hop de 2,67 ms en transcripción y 5,33 ms en refinado; evaluación en fragmentos de 32 s con OLA) |
| Tipos de cuantizacion | `BBM2` con int8/fp16 mixto; deriva de cuantización de +0,003 dB a -0,004 dB frente a FP16 |
| Idiomas soportados | No aplica (modelo de audio); no se indican idiomas |
| Licencia | `hba-breakbone-1.1` (licencia propia, categoria "other") |
| Formato de pesos | `BBM2` (artefacto único de 23,83 MB), con soporte nativo en `breakbone-cli` C++20; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La etapa 1 (`Breakbone-Transcribe`) es un Conformer Macaron de 6 capas con 10,21 M de parámetros y un hop de 2,67 ms, que predice 9 clases de batería más `any_snare`, desplazamientos sub-frame y velocidad de golpe. La etapa 2 (`Breakbone-Refine`) es una U-Net bottleneck de band-split RoFormer en espacio limpio, con Frequency-Indexed Stereo RoPE (`FIS-RoPE`) y un Global Kit Fingerprint; opera sobre 24 subbandas de batería con hop de 5,33 ms y atención cruzada entre los 8 stems a un bottleneck reducido 2x.

El entrenamiento se realizó sobre un corpus de 313 kits acústicos estrictamente disjuntos entre sí y 100 % comercialmente limpios (CC0 1.0, CC BY 4.0 y material propiedad de HBA), con 4.923 golpes en total, incluidos 1.016 golpes multipista de 16 canales de sala nativos de DrumGizmo. No se usó audio comercial ni código o pesos de Meta DeFormer. No se menciona RLHF ni DPO (no aplica a un modelo de audio). La innovación destacable es la reconstrucción con suma nula exacta: residuo de -125,6 dB en PyTorch y de -138,3 a -138,7 dB en el runtime C++20, además de la resolución nativa a 48 kHz en estéreo con remuestreo sinc y corrección de nulo para frecuencias externas.

## Capacidades

- Desmezclado de batería en 8 stems estéreo: Kick, Main Snare, Ghost Snare, Hats, Ride/Crash, Toms, Clap/Perc y Room.
- Modo compacto de 6 stems mediante `breakbone-cli --fold-6`, que combina Ride/Crash + Toms + Clap/Perc en Ride/Perc de forma aditiva con nulo exacto.
- Transcripción MIDI de 9 clases de batería con desplazamientos sub-frame y velocidad.
- Reconstrucción de suma nula con verificación (`--verify-null`), con residuo entre -125 dB y -138 dB.
- Global Kit Fingerprint para ajuste por kit y procesamiento de pistas largas (evaluado en 32 s con OLA).
- Procesamiento nativo a 48 kHz; los audios con otras frecuencias se remuestrean y se corrigen.
- Ejecución en C++20 puro (Apple Accelerate en macOS, AVX2/FMA en x86_64), sin dependencias de Python ni PyTorch.
- No hay soporte de tool calling, agentes ni capacidades multilingües: es un modelo de audio puro.

## Casos de uso

- Remezcla y producción de breaks de batería: el modelo descompone un break estéreo en 8 stems para reequilibrar niveles, sustituir piezas o aplicar efectos por componente sin perder coherencia de fase.
- Extracción de MIDI de batería: la transcripción de 9 clases con velocidad y offsets sub-frame permite volcar un groove a un DAW o a un sampler para reprogramarlo con otro kit.
- Limpieza de stems de batería extraídos de mezclas completas: tras separar la batería con un separador de mezcla como Meta DeFormer, Breakbone refina ese stem en piezas individuales.
- Investigación en separación de fuentes: los benchmarks de SI-SDR por suite (R1-R6) y los datos de ablación permiten usar el modelo como línea base reproducible con material CC0.
- Integración en pipelines de audio en servidores sin GPU: al ejecutarse en C++20 puro con AVX2/FMA, puede procesar lotes de breaks en CPU a 3,5x-7,4x tiempo real.
- Plugin DAW y flujos de estudio: la compatibilidad prevista con el plugin VST3 de Breakbone y con `breakbone-cli` facilita el uso dentro de sesiones de producción.
- Análisis de salas y ambiencia: el stem Room (con la ruta directa de transitorios eliminada) permite aislar la ambiencia difusa de una grabación multipista para estudiar o reutilizar el espacio.

## Benchmarks y rendimiento

Evaluación zero-oracle de extremo a extremo con SI-SDR mediano en dB sobre kits no vistos (evaluación plegada a 6 stems):

| Suite | Avg SI-SDR | Kick | Main Snare | Ghost | Hats | Ride/Tom | Room | Peor nulo | Fuga en silencio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 — kits limpios no vistos (36 clips) | +5,67 | +8,52 | +11,75 | +5,96 | +7,22 | +5,89 | -5,33 | -125,2 dB | -33,5 dB |
| R2 — breaks neurofunk a 174 BPM (36 clips) | +6,75 | +10,92 | +10,81 | +7,05 | +4,31 | +4,36 | +3,03 | -124,5 dB | -38,9 dB |
| R3 — estudio de 10 kits zero-shot (30 clips) | +8,81 | +12,71 | +13,07 | +7,94 | +6,68 | +11,54 | +0,91 | -124,6 dB | -41,2 dB |
| R4 — breaks vintage de los 60/70 (24 clips) | +6,38 | +7,93 | +10,91 | +6,95 | +5,98 | +5,10 | +1,44 | -124,9 dB | -25,0 dB |

Evaluación nativa de 8 stems:

| Suite | Avg 8 stems | Kick | Main Snare | Ghost | Hats | Ride/Crash | Toms | Clap/Perc | Room | Fuga en silencio | Nulo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R6 — estudio y vintage no vistos | +5,70 | +10,50 | +9,41 | +5,45 | +2,14 | +9,26 | +5,43 | +3,32 | +0,06 | -47,9 dB | -125,6 dB |
| R5 — OLA de 32 s con KitFP | +3,70 | +10,29 | +5,03 | +1,32 | +2,48 | +2,40 | +6,38 | +3,20 | -1,49 | no disponible | -125,9 dB |

Transcripción sobre GMD (humano, Conformer de 9 clases): F1 de 0,9418 a 20 ms (Main Snare 0,996; Tom 0,954; R3 = 0,8888; R6 = 0,7884; R4 = 0,7677). Rendimiento en CPU (Apple M4 Studio, C++20 puro): un break de 4,0 s en 1,16 s (3,5x tiempo real) y una pista completa de 55 s en 7,46 s (7,4x tiempo real, `-j 8` con el Global Kit Fingerprint de la pasada 1).

## Requisitos de hardware

- VRAM: el artefacto ocupa 23,83 MB (int8/fp16 mixto); la inferencia se ejecuta en CPU sin GPU y se desconoce el consumo máximo en memoria RAM.
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU (Apple Accelerate en macOS, AVX2/FMA en x86_64).
- Compatibilidad con GPU de consumo: no se requiere GPU; cabe en cualquier equipo con CPU de 64 bits compatible con AVX2/FMA o con Apple Silicon.
- Despliegue: `breakbone-cli` (C++20, descarga y verifica SHA-256 del artefacto en la primera ejecución); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: break de 4,0 s en 1,16 s (3,5x tiempo real) y pista de 55 s en 7,46 s (7,4x tiempo real con `-j 8`) en Apple M4 Studio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breakbone-v3.bbm | 19,77 M | Ventanas con hop de 2,67/5,33 ms; evaluación a 32 s | SI-SDR medio +5,67 a +8,81 dB (6 stems), +5,70 dB (8 stems); F1 0,9418 en GMD | hba-breakbone-1.1 | HF + `breakbone-cli` |
| Meta DeFormer | No disponible | No disponible | No disponible | No disponible | HF (referenciado como separador de mezcla completa) |
| Otras herramientas de separación de batería | No disponible | No disponible | No disponible | No disponible | no disponible |

La comparación detallada con modelos equivalentes de separación de batería no está disponible en la información proporcionada; Meta DeFormer se cita en la model card como complemento (separa batería de la mezcla completa), no como alternativa directa.

## Limitaciones y advertencias

- Diseñado solo para grabaciones de batería (pistas aisladas, breaks, bounces de bus de batería o stems extraídos de canciones completas). No separa voces, bajo ni instrumentos melódicos de una mezcla completa.
- El stem Room presenta el rendimiento más bajo (-5,33 dB en R1, +0,91 dB en R3, +0,06 dB en R6 y -1,49 dB en R5), por lo que su calidad es limitada y debe tratarse con cautela.
- Fugas en silencio de hasta -25,0 dB en R4 (breaks vintage) y -33,5 dB en R1: en pasajes sin golpes puede aparecer contenido residual audible.
- En R5 (32 s con OLA) el SI-SDR medio baja a +3,70 dB y Ghost cae a +1,32 dB; las pistas largas degradan la separación respecto a fragmentos cortos.
- La transcripción baja de F1 0,9418 en GMD a 0,7884 en R6 y 0,7677 en R4: el rendimiento en material vintage y en kits no vistos es menor.
- Riesgo de alucinación de golpes en kits fuera de la distribución de entrenamiento; el Global Kit Fingerprint mitiga parte de este efecto.
- Licencia propia `hba-breakbone-1.1`: deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de usar en producción.
- Estado en desarrollo (`v0.2.0`): la API de `breakbone-cli` y el formato `BBM2` pueden cambiar; el plugin VST3 está anunciado pero no disponible.
- El formato `BBM2` no es estándar; no hay soporte en ecosistemas como llama.cpp, Ollama o vLLM.
- La información disponible no incluye datos sobre sesgos, idiomas ni evaluaciones de robustez fuera del dominio de batería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seandearnaley/breakbone
- Repositorio `breakbone-cli`: https://github.com/human-being-audio/breakbone-cli
- Web de Human Being Audio: https://humanbeingaudio.com
- Manuscrito de investigación y demos interactivos: https://humanbeingaudio.com/research/breakbone
- Meta DeFormer (separador de mezcla completa referenciado): https://huggingface.co/facebook/DeFormer
