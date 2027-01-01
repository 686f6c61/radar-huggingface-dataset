# yieldspace/haas-ja-v1.5-kiri

## Resumen

Haas-ja-v1.5-kiri es un paquete de inferencia empaquetado por yieldspace a partir del modelo de reconocimiento automatico del habla (ASR) third-intelligence/Haas-ja-v1.5, orientado a transcripcion en streaming de japones y de conversaciones con alternancia de codigo japones/ingles (code-switching JA/EN). El bundle no es un modelo nuevo: es una cuantizacion agresiva del modelo base junto con una representacion intermedia en forma de grafo (Multi-Function Graph IR v2) pensada para ejecutarse en el runtime propio `kiri-runtime`.

El artefacto incluye `kiri_graph.json` (definicion del grafo con 1.838 operaciones, de las cuales 1.576 se fusionan en tiempo de ejecucion), los pesos cuantizados en `model.safetensors` (210,33 MB frente a 1.252,22 MB del baseline FP32), un frontend Log-Mel de 128 bins a 16 kHz y un vocabulario SentencePiece de 3.072 tokens. La propuesta tecnica es lograr ejecucion sin asignaciones de memoria dinamicas (arena estatica de 44,73 MB) tanto en navegador (WebGPU + WASM32 con SIMD128) como en entornos nativos (C/C++20, Rust, Python).

Su relevancia ahora es doble: demuestra que se puede comprimir un ASR de ~195 millones de parametros a 210 MB manteniendo un CER macro en japones del 5,434 % (frente al 5,271 % del modelo FP32 completo), y lo hace con un formato de grafo portatil que apunta a inferencia en cliente sin dependencias pesadas. El modelo base se distribuye bajo licencia Apache-2.0, lo que facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo conformer con decoder TDT (token-and-duration transducer) y prediction network; grafo Multi-Function Graph IR v2 con 24 capas |
| Parametros totales | 195.153.677 |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | Ventana de streaming `T_kv=88` frames en `self_attn.linear_pos`; chunk de entrada de 16 frames (1,28 s de audio); contexto total no disponible |
| Tipos de cuantizacion | E8 2,5-bit y E8 2,0-bit (lattice E8, `group_size=64`, escalas `uint8_row`), W4 en atencion/convolucion de capas de frontera, W8/INT8 en modulos auxiliares, FP16 en `prednet.layers.*.b_proj`; perfil `balanced_v2_hq`; 8-bit |
| Idiomas soportados | Japones (ja) e ingles (en), con alternancia de codigo JA/EN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors cuantizado + `kiri_graph.json` (Graph IR v2), `mel_preprocessor.json`, `tokenizer_vocab.json` |

## Arquitectura y entrenamiento

El modelo base third-intelligence/Haas-ja-v1.5 es un sistema ASR de ~195 M de parametros con 24 capas, atencion con embeddings posicionales sinusoidales proyectados mediante `self_attn.linear_pos`, y un decoder de tipo TDT que combina prediccion de tokens con prediccion de duracion (`prednet_step`, `joint_step`, `tdt_greedy`). El bundle divide la ejecucion en cuatro funciones de grafo: `pre_encode` (frontend Log-Mel de 128 bins), `encoder_chunk` (encoder sobre bloques de 16 frames), `prednet_step` y `joint_step`, encadenadas en el pipeline `tdt_greedy` con soporte de `streaming_cached`.

La optimizacion aplicada es puramente de cuantizacion y compilacion de grafo, no de reentrenamiento. Las capas de frontera (L0-2 y L21-23) usan W4 en atencion/convolucion y E8 2,5-bit en el FFN; las capas centrales (L3-20) usan E8 2,5-bit en atencion/convolucion y E8 2,0-bit en el FFN, en ambos casos con `group_size=64` y escalas `uint8_row`, alineadas a bloques de 128 sin anchuras impares. `self_attn.linear_pos` en las 24 capas se sustituye por una `SharedBasisLinear` de rango 128 derivada de PCA sinusoidal, con un error relativo cuadratico maximo de 5,30e-14 y una deduplicacion que reduce ese componente de 100,66 MB en FP32 a 13,11 MB. El optimizador C++23 (`kiri opt -O O3 --target webgpu_m4 --goal balanced`) reduce el grafo de 2.105 a 1.838 operaciones, promueve una FWHT compartida y reserva una arena estatica de 44,73 MB con cero asignaciones en heap durante la ejecucion. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de horas de audio, composicion del corpus ni si hubo etapas de RLHF/DPO).

## Capacidades

- Reconocimiento automatico del habla en japones con decodificacion en streaming por chunks de 16 frames (1,28 s).
- Reconocimiento bilingue con alternancia de codigo japones/ingles dentro de una misma locucion.
- Transcripcion continua con estado cacheado entre chunks (`streaming_cached`), sin recargar el contexto completo.
- Decodificacion TDT con prediccion conjunta de token y duracion (`tdt_greedy`), lo que evita pasos de CTC adicionales.
- Ejecucion sin asignaciones dinamicas en heap (arena estatica), apta para entornos con restricciones de memoria.
- Compatibilidad con WebGPU y WASM32+SIMD128, y con objetivos nativos C/C++20, Rust y Python.
- No se documentan capacidades de traduccion, resumen, diarizacion de hablantes, puntuacion, tool calling ni agentes.

## Casos de uso

- Subtitulado en tiempo real de contenido audiovisual japones: el modelo procesa chunks de 1,28 s con un RTFx de 36-38x sobre GPU, lo que permite generar subtitulos con latencia inferior al segundo y sincronizarlos con el flujo de video.
- Transcripcion en el navegador sin backend: al ejecutarse sobre WebGPU y WASM32 con 44,73 MB de arena estatica y cero asignaciones en heap, se puede integrar en una aplicacion web de actas o notas de voz sin enviar audio a servidores.
- Atencion al cliente en japones con terminologia en ingles: el soporte de code-switching JA/EN (CER del 6,773 % en el split especifico) lo hace adecuado para centros de soporte tecnico donde los clientes mezclan prestamos y nombres de producto en ingles.
- Asistentes de voz en dispositivos Apple Silicon: con 437,56 ms medianos por chunk en CPU de macOS (~2,9x mas rapido que tiempo real), cabe en aplicaciones de escritorio nativas sin GPU dedicada.
- Extraccion de transcripciones para datasets de investigacion en japones: los CER por split (3,666 % en FLEURS-ja) permiten usar el modelo como anotador automatico de corpus de habla con revision humana posterior.
- Integracion en pipelines de accesibilidad para reuniones: el estado cacheado entre chunks permite transcripcion continua de sesiones largas sin reiniciar el encoder, con un consumo de memoria acotado por la arena estatica.
- Prototipado rapido en Python: `BundleSession.load("kiri_graph.json")` via `pip install kiri-runtime` permite evaluar el modelo en scripts de investigacion sin compilar el runtime nativo.

## Benchmarks y rendimiento

| Variante | `model.safetensors` | Operaciones de grafo | Arena estatica | CER macro JA | CER CS | CER ASCII en CS |
|---|---:|---:|---:|---:|---:|---:|
| Baseline FP32 (offline) | 1.252,22 MB | no disponible | no disponible | 5,271 % | 7,154 % | 25,00 % |
| Bundle HF anterior | 245,97 MB | 2.763 | 47,1 MB | 6,666 % | 7,230 % | 24,27 % |
| `balanced_v2_hq` (este bundle) | 210,33 MB | 1.838 | 44,73 MB | 5,434 % | 6,773 % | 24,265 % |

CER por split con `BundleSession` en RTX 5090 CUDA (streaming):

| Split | Utterances | CER | RTFx | ms/chunk |
|---|---:|---:|---:|---:|
| `fleurs_ja` | 80 | 3,666 % | 38,76x | 28,89 |
| `jsut_eval` | 80 | 5,626 % | 36,01x | 30,24 |
| `speech_bsd` | 80 | 7,009 % | 36,20x | 29,80 |
| `cs_split` (JA/EN) | 60 | 6,773 % (ASCII 24,265 %) | no disponible | 30,97 |

Latencia de `encoder_chunk` (16 frames, 1,28 s de audio):

| Entorno | Mediana | Notas |
|---|---:|---|
| RTX 5090 CUDA | 30,71 ms | 0 asignaciones en heap, 24 operaciones en fallback CPU, `enc_proj_max_diff = 0,00145` |
| RTX 5090 CPU | 109,46 ms | 0 asignaciones en heap, mismos tokens y replay bit-exacto |
| Apple Silicon macOS CPU | 437,56 ms | ~2,9x mas rapido que tiempo real, arena de 44,73 MB |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de ASR (no hay MMLU, HumanEval ni GSM8K porque el modelo no es un LLM de proposito general).

## Requisitos de hardware

- VRAM estimada: unos 0,21 GB para los pesos en safetensors cuantizado, mas 44,73 MB de arena estatica reservada por el runtime; el baseline FP32 necesitaria ~1,25 GB solo en pesos.
- GPU recomendadas: RTX 5090 (medido), cualquier GPU con soporte CUDA para el backend nativo, y GPU con WebGPU para el objetivo navegador (`--target webgpu_m4`).
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM; tambien en CPU (Apple Silicon a ~2,9x tiempo real, x86 no medido).
- Opciones de despliegue: `kiri-runtime` (C/C++20, Rust, Python), `BundleSession.load` en Python con `pip install kiri-runtime`, y backend navegador WebGPU + WASM32+SIMD128. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,89-30,97 ms por chunk en RTX 5090 CUDA (RTFx 36-38x), 109,46 ms en CPU de la misma maquina y 437,56 ms en CPU de Apple Silicon.
- Restricciones de despliegue: todas las funciones del grafo usan operadores soportados con rango tensorial <= 4; en CUDA se registran 24 operaciones en fallback a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | CER JA | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Haas-ja-v1.5-kiri (este bundle) | 195 M (cuantizado a 210 MB) | chunk de 16 frames, `T_kv=88` | 5,434 % macro / 3,666 % FLEURS-ja | Apache-2.0 | Hugging Face + kiri-runtime |
| third-intelligence/Haas-ja-v1.5 (FP32) | 195 M (1.252 MB) | no disponible | 5,271 % macro | Apache-2.0 (heredada) | Hugging Face |
| Bundle HF anterior de yieldspace | 195 M (245,97 MB) | no disponible | 6,666 % macro | Apache-2.0 | Hugging Face |
| Whisper large-v3 (referencia comun) | ~1.550 M | 30 s de ventana | no disponible en esta informacion | MIT | Hugging Face |

La comparativa con otros ASR japoneses de terceros no disponible en la informacion proporcionada. Frente al modelo base, este bundle sacrifica 0,163 puntos de CER macro a cambio de reducir los pesos un 83,2 % y eliminar asignaciones dinamicas; frente al bundle anterior mejora el CER macro en 1,232 puntos y reduce el numero de operaciones de 2.763 a 1.838.

## Limitaciones y advertencias

- El CER en palabras ASCII dentro de code-switching es alto (24,265 %), por lo que terminos en ingles transcritos dentro de una frase japonesa requieren revision humana.
- El modelo no es un LLM: no tiene capacidades de razonamiento, generacion libre, tool calling ni agentes.
- Solo cubre japones e ingles; cualquier otro idioma producira transcripciones incorrectas.
- La cuantizacion E8 2,0-bit en el FFN de las capas centrales y W4 en las capas de frontera introduce una perdida medida de 0,163 puntos de CER macro respecto al FP32; no se documenta el impacto en dominios acusticos fuera de los splits evaluados (FLEURS, JSUT, SpeechBSD y code-switching).
- En CUDA se ejecutan 24 operaciones en fallback a CPU, lo que puede anadir variabilidad de latencia en cargas concurrentes.
- No se han publicado datos sobre sesgos acusticos, dialectos japoneses, hablantes con acento no nativo ni calidad de grabacion en entornos ruidosos.
- La licencia Apache-2.0 permite uso comercial, pero el bundle hereda las condiciones del modelo base `third-intelligence/Haas-ja-v1.5`; conviene verificar los terminos de ese repositorio antes de distribuirlo en produccion.
- El runtime `kiri-runtime` es un componente externo al repo del modelo; la estabilidad del formato Graph IR v2 no se garantiza a largo plazo.
- El paquete no incluye un servidor HTTP ni endpoints listos para produccion: habria que construirlos sobre la API de `BundleSession`.
- No se proporcionan garantias de replay bit-exacto fuera de los entornos medidos (RTX 5090 CUDA/CPU y Apple Silicon macOS), aunque el autor afirma replay bit-exacto en esos casos.

## Enlaces

- [Modelo en Hugging Face: yieldspace/haas-ja-v1.5-kiri](https://huggingface.co/yieldspace/haas-ja-v1.5-kiri)
- [Modelo base: third-intelligence/Haas-ja-v1.5](https://huggingface.co/third-intelligence/Haas-ja-v1.5)
- [Runtime kiri-runtime (GitHub)](https://github.com/yieldspace/kiri-runtime)
