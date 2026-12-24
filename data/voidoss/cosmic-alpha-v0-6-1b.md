# VoidOSS/Cosmic-Alpha-v0.6-1B

## Resumen

Cosmic Alpha v0.6 1B es un modelo de lenguaje de 980,63 M de parametros totales con arquitectura Sparse MoE (8 expertos, Top-2) desarrollado por VoidOSS (autor: Talmeez Ahmad) y entrenado completamente desde cero en una unica GPU consumer RTX 4060 Ti de 8 GB. Su rasgo diferencial es que no utiliza PyTorch ni atencion clasica basada en `Q × K^T`: implementa una arquitectura de streaming con "zero-KV-cache" y un motor de inferencia y entrenamiento escrito integramente en Rust con kernels CUDA nativos.

El modelo esta pensado como una prueba de concepto de entrenamiento de bajo coste (0 USD en cloud, 4,78 GB de VRAM total durante el entrenamiento) y de compresion de pesos sin perdida a 4 bits (formato `.ccosmic-cb`, 935,20 MB frente a 1.870,41 MB en BF16). Su corpus de entrenamiento es pequeno y curado (39,36 MB), centrado en razonamiento tipo GSM8K, codigo, conversacion y tareas de Three.js.

Es relevante ahora porque demuestra un flujo completo de entrenamiento e inferencia fuera del ecosistema PyTorch, con una ventana de entrenamiento de solo 90 minutos y ~24,5 M de tokens, y porque su estrategia de compresion y su diseno de bajo consumo de VRAM abren una via alternativa para experimentar con MoE dispersos en hardware modesto. Se trata, no obstante, de un checkpoint alpha temprano con capacidades aun limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmic v0.6: Sparse MoE (8 expertos SwiGLU, Top-2) sin atencion `Q × K^T` ni KV-cache; L=16, D=1280, F_exp=1792, KN_D=128 |
| Parametros totales | 980.631.040 (980,63 M) |
| Parametros activos | 320,03 M por token (Top-2 de 8 expertos por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compresion lossless 4-bit Block-64 ("Cosmic Compression"); checkpoint de entrenamiento en BF16 y estado del optimizador en INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ccosmic-cb` (4-bit, 935,20 MB) y `.ccosmic` (BF16 + estado del optimizador, 2,86 GB) |

## Arquitectura y entrenamiento

La arquitectura Cosmic v0.6 sustituye la atencion clasica por un mecanismo de streaming sin `Q × K^T` y sin KV-cache, con 16 capas, dimension de modelo 1280 y dimension de experto 1792. Cada capa contiene 8 expertos SwiGLU de los que se activan los 2 mejores por token, lo que reduce los parametros activos a 320,03 M frente a los 980,63 M totales. El sistema incluye comprobaciones de causalidad estricta con `past_diff = 0.00e+00`, es decir, cero fuga de tokens futuros a nivel de bit. El autor afirma que el modelo se ejecuta con un tokenizador BPE propio en Rust de 6.144 tokens (`cosmic_bpe_6144.cbpe`, 1,96 caracteres por token).

El entrenamiento se realizo desde cero durante 90 minutos acumulando 1.494 pasos y unos 24,5 M de tokens BPE, sobre un corpus curado de 39,36 MB sin FineWeb-Edu: razonamiento GSM8K con etiquetas think, SmolTalk, Alpaca-cleaned y TinyStories como replay, CodeAlpaca-20k y 9.000 tareas de Three.js (graficos 3D, shaders y depuracion). Se uso un optimizador propio denominado Cosmic Optimizer v4 con acumulacion de gradientes de cero VRAM. El BPC de validacion paso de 6,6187 a 0,8956 a los 60 minutos y a 0,8410 tras los 90 minutos; la recarga real del checkpoint comprimido a 4 bits arroja 0,8451 BPC (delta +0,0041). No se indica el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con causalidad estricta.
- Razonamiento encadenado mediante etiquetas think, entrenado sobre GSM8K.
- Generacion de codigo: JavaScript ejecutable y tareas de codigo basadas en CodeAlpaca-20k.
- Generacion de estructuras Three.js, shaders y depuracion de escenas PBR.
- Conversacion por turnos con corpus SmolTalk y Alpaca-cleaned.
- Sintesis narrativa breve con TinyStories.
- Inferencia en streaming sin KV-cache, lo que mantiene un uso de VRAM constante independiente de la longitud del historial.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de utilidades JavaScript en linea de comandos: el modelo produce funciones pequenas en JS ejecutable, util en scripts internos y prototipado rapido sin depender de servicios en la nube.
- Depuracion de escenas 3D en Three.js: entrenado con 9.000 tareas de depuracion y shaders, sirve como asistente para detectar errores en materiales PBR y estructura de escenas.
- Asistente conversacional en ingles para entornos de baja VRAM: al ejecutarse en Rust/CUDA sin KV-cache, su huella es acotada, idoneo para demos locales o dispositivos con GPU de 8 GB.
- Docencia e investigacion sobre arquitecturas alternativas: permite estudiar de forma reproducible un MoE disperso sin atencion clasica ni PyTorch, con codigo completo disponible.
- Investigacion sobre compresion de pesos: el par BF16/4-bit con deltas de BPC medidos (0,8410 vs 0,8451) sirve de referencia experimental para tecnicas de compresion lossless.
- Prototipado de razonamiento paso a paso en tareas aritmeticas de dificultad baja: el entrenamiento con GSM8K y etiquetas think habilita cadenas de razonamiento, aunque con fiabilidad limitada segun el propio autor.
- Generacion de historias o dialogos breves en ingles: la mezcla TinyStories/SmolTalk cubre narrativa sencilla para prototipos de interfaces conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos publicados son internos del entrenamiento y la compresion:

| Metrica | Valor |
|---|---|
| BPC de validacion (90 min, final) | 0,8410 |
| BPC tras recarga desde 4-bit | 0,8451 (delta +0,0041) |
| Tamaño checkpoint BF16 | 1.870,41 MB |
| Tamaño checkpoint 4-bit | 935,20 MB (2,00x menor) |
| RMSE de compresion | 0,00135 |
| Throughput | 4.525 tok/s (8.889 chars/s) |
| VRAM total en entrenamiento | 4,78 GB (4.898,5 MB) en RTX 4060 Ti 8 GB |
| Equivocacion causal | `past_diff = 0.00e+00` |

## Requisitos de hardware

- VRAM estimada para inferencia: con el checkpoint 4-bit (935,20 MB) y sin KV-cache, la huella debe situarse ligeramente por encima del tamaño del fichero; el entrenamiento completo uso 4,78 GB. Inferencia en BF16 rondaria los 2 GB de pesos mas overhead no especificado.
- GPU recomendadas: entrenado en RTX 4060 Ti 8 GB; con el checkpoint 4-bit es desplegable en GPUs consumer de 8 GB o incluso inferiores.
- Cabe en GPU consumer: si, incluida la RTX 4060 Ti usada para entrenar y GPUs con 4-8 GB para inferencia.
- Opciones de despliegue: el proyecto no ofrece integracion con vLLM, llama.cpp, Ollama ni TGI; la unica via documentada es el binario Rust con `cargo build --release --features gpu`, CUDA y el script `build_cosmic_gpu.bat` para Windows.
- Latencia y throughput: 4.525 tok/s reportados por el autor, sin indicar si es entrenamiento o inferencia ni la GPU exacta de la medicion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmic Alpha v0.6 1B | 980,63 M / 320,03 M | No disponible | Apache-2.0 | Checkpoint 4-bit y BF16 + codigo Rust/CUDA |
| Modelo comparable de ~1B clasico (dense) | No disponible en esta informacion | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de benchmarks ni fichas de modelos de la misma categoria que permitan una comparacion cuantitativa rigurosa; la comparativa queda pendiente de datos de referencia.

## Limitaciones y advertencias

- Checkpoint alpha temprano: 90 minutos de entrenamiento y ~24,5 M de tokens; la aritmetica multi-paso no vista y la logica compleja en Python siguen en mejora segun el autor.
- Alto riesgo de alucinacion: corpus de entrenamiento muy pequeño (39,36 MB) y sin FineWeb-Edu, lo que limita la cobertura de conocimiento general.
- Solo ingles: cualquier uso en castellano u otros idiomas no esta soportado.
- Longitud de contexto no especificada; al no existir KV-cache, la gestion de contexto depende del diseno particular de Cosmic y sus limites no estan documentados.
- Formato de pesos propietario (`.ccosmic`, `.ccosmic-cb`) sin soporte en frameworks estandar, lo que obliga a usar el binario Rust + CUDA del proyecto.
- Despliegue documentado unicamente para Windows con CUDA; no hay integracion con servidores de inferencia habituales.
- Sin metricas de sesgo publicadas; la licencia Apache-2.0 permite uso comercial sin restricciones adicionales declaradas.

## Enlaces

- [Hugging Face: VoidOSS/Cosmic-Alpha-v0.6-1B](https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B)
- [Repositorio GitHub: TerminalDev-1/Cosmic](https://github.com/TerminalDev-1/Cosmic)
