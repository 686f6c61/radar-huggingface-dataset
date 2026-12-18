# Xylolabs/phi-4-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/phi-4-Tenstorrent-Tensix-BFP8` es un paquete de pesos cuantizados de `microsoft/phi-4` preparado específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y su objetivo es hacer que un modelo de 14.000 millones de parámetros tipo transformer denso pueda ejecutarse en hardware de inferencia de bajo consumo energético mediante formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`).

La variante BFP8 que describe esta ficha almacena atención y MLP en `bfloat8_b` y deja el resto de tensores en `bf16`, con un tamaño empaquetado de 16,544 GB y una divergencia media de KL de 0,00071 frente al modelo original, medida sobre 16.280 posiciones de texto en inglés y coreano. El repositorio también incluye una variante BFP4 más agresiva (11,563 GB, KL 0,02224). La relevancia actual está en que demuestra una ruta de cuantización de bloques específica para aceleradores Tensix con métricas de fidelidad y rendimiento publicadas, algo poco habitual fuera de los ecosistemas GPU.

El modelo base es `microsoft/phi-4`, un transformer denso de 14B parámetros con ventana de contexto de 16K tokens, orientado a razonamiento, matemáticas y generación de código. La licencia del paquete es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `microsoft/phi-4`) |
| Parametros totales | No disponible en la información proporcionada (el modelo base phi-4 tiene 14B, dato no verificado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base phi-4 declara 16K tokens) |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (atención y MLP), `bfloat4_b` (variante BFP4), resto en `bf16` |
| Idiomas soportados | Inglés (`en`); la evaluación KL incluye también texto en coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; se pueden desempaquetar a BF16 |
| Tamano del repo | 26,0 GB |
| Tamano empaquetado BFP8 | 16,544 GB |
| Tamano empaquetado BFP4 | 11,563 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: cuantiza los pesos de `microsoft/phi-4`, un transformer denso de la familia Phi-4 de Microsoft orientado a razonamiento matemático y generación de código. La cuantización emplea formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`) nativos de la arquitectura Tensix de Tenstorrent, que agrupa valores en bloques con un exponente compartido para reducir el coste de memoria y de cómputo en la NPU.

En la variante BFP8, las capas de atención y las proyecciones MLP se almacenan en `bfloat8_b`, mientras que el resto de tensores permanecen en `bf16`. La variante BFP4 va más lejos: atención y MLP gate/up en `bfloat4_b`, MLP down en `bfloat8_b` y el resto en `bf16`. La fidelidad se mide con divergencia KL sobre 16.280 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, tanto en texto plano como con plantilla de chat: 0,00071 para BFP8 y 0,02224 para BFP4. El autor reporta además coincidencia greedy-32 con `transformers` en 1 y 2 chips (`31+1/32` en BFP4, `32/32` en BFP8) y una PCC por capa igual o superior a 0,999992.

Los pesos se ejecutan mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0, con soporte de decodificación trazada en modo simple (MTP desactivado). El repositorio incluye una herramienta (`tensix-bfp-gptq`) para desempaquetar a BF16.

## Capacidades

- Generación de texto en inglés con el modelo base phi-4.
- Razonamiento matemático y de sentido común heredado del modelo base.
- Generación y comprensión de código (capacidad del modelo base phi-4).
- Ejecución en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`.
- Soporte de plantilla de chat (la evaluación KL incluye modo chat-templated).
- Decodificación trazada (`traced decode`) con MTP desactivado en las mediciones publicadas.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido específicas de este paquete.

## Casos de uso

- Inferencia de bajo consumo en Blackhole: el paquete BFP8 permite servir phi-4 en una NPU Blackhole p300c con límite de placa de 180 W, con 1.916,99 tokens/s en prefill (pp512) y 30,12 tokens/s en generación (tg128) según las mediciones del autor. Es adecuado cuando el objetivo es eficiencia energética (3,007 J/token en BFP8) más que latencia mínima.
- Despliegue en TT-QuietBox 2 con paralelismo de tensor: la variante BFP4 escala a 2 y 4 chips (3.433,64 y 4.381,77 tokens/s en pp512; 61,64 y 65,25 tokens/s en tg128), útil para servir cargas concurrentes en un nodo de escritorio con NPUs Tenstorrent.
- Evaluación de cuantización de bloques: investigadores que comparan `bfloat8_b` frente a `bfloat4_b` pueden usar este repo como referencia reproducible, con métricas de KL y coincidencia greedy documentadas.
- Prototipado de pipelines de razonamiento y matemáticas: al conservar el comportamiento del modelo base con KL de 0,00071 en BFP8, sirve para validar aplicaciones de resolución de problemas sin reentrenar.
- Generación de código asistida en entornos locales: phi-4 tiene buen desempeño en tareas de programación; ejecutarlo en NPU Tensix evita depender de GPU dedicada en estaciones de trabajo.
- Investigación en formatos Tensix: el repo incluye scripts de desempaquetado a BF16 (`tensix_bfp.packed unpack`), útil para estudiar el impacto de la cuantización por bloques en cada capa.
- Benchmarking de kernels: los datos de pp512, tg128, d4096 y J/token permiten comparar versiones de `tensix-kernels` y de TT-NN en condiciones controladas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (p300c, límite de placa 180 W, batch 1, decodificación trazada simple, MTP desactivado):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| `bfp8-packed/` | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| `bfp4-packed/` | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| `bfp4-packed/` | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |

Fidelidad frente al modelo base:

| Carpeta | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 11,563 | 0,02224 |
| `bfp8-packed/` | 16,544 | 0,00071 |

La KL se calcula sobre 16.280 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, en texto plano y con plantilla de chat. El autor reporta coincidencia greedy-32 con `transformers` de `31+1/32` en BFP4 y `32/32` en BFP8, con PCC por capa igual o superior a 0,999992. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole (mediciones sobre Blackhole p300c con límite de 180 W).
- Tamaño empaquetado: 16,544 GB en BFP8 y 11,563 GB en BFP4; el repo completo ocupa 26,0 GB.
- Configuraciones medidas: 1 chip (BFP4 y BFP8), 2 chips (TP2, BFP4) y 4 chips (TP4, BFP4).
- No se documenta ejecución en GPU consumer (RTX 4090, etc.) ni en CPU; el paquete está orientado a `tensix-runner` sobre TT-NN 0.83.0.
- Despliegue: `hf download` de la carpeta correspondiente y ejecución con `tensix-runner run <carpeta> "<prompt>" --kernels /ruta/a/tensix-kernels`. Requiere `tensix-kernels` y TT-NN 0.83.0.
- Desempaquetado a BF16 con `python -m tensix_bfp.packed unpack`, útil para inspección o conversión.
- Throughput medido: entre 27,82 y 67,15 tokens/s en generación según configuración; eficiencia de 2,115 a 3,639 J/token.
- No se dispone de datos de latencia por token ni de VRAM en GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/phi-4-Tenstorrent-Tensix-BFP8` | Base phi-4 (14B, no verificado aquí) | No disponible (base: 16K) | Safetensors BFP8/BFP4 para NPU Tensix | MIT | Hugging Face, 91 descargas |
| `microsoft/phi-4` | 14B | 16K | Safetensors BF16, GPU/CPU | MIT | Hugging Face (modelo base) |
| `Xylolabs/phi-4-Tenstorrent-Tensix` (BFP4 incluido) | Base phi-4 | No disponible | Safetensors BFP4/BFP8 para NPU Tensix | MIT | Hugging Face |
| Cuantizaciones GGUF/AWQ de phi-4 | 14B | 16K | GGUF, AWQ, etc. para GPU/CPU | MIT | Comunidad |

La comparativa con cuantizaciones estándar de phi-4 (GGUF, AWQ) es cualitativa: este paquete no compite en portabilidad, sino en ejecución nativa sobre NPU Tensix con formatos de bloque propietarios del hardware. No hay datos de benchmarks estándar para comparar directamente el rendimiento de tarea con otras cuantizaciones.

## Limitaciones y advertencias

- Solo se declara soporte de inglés (`en`) en el pipeline; la evaluación KL incluye coreano, pero no hay garantía de calidad multilingüe.
- La cuantización BFP4 introduce una divergencia KL de 0,02224, unas 31 veces mayor que BFP8 (0,00071); para tareas sensibles a la precisión conviene BFP8 o el modelo base.
- El paquete está acoplado al hardware Tensix y a versiones concretas de software (`tensix-runner` commits `ce67aea`, `f80b900`, `c8ea506`; `tensix-kernels` `02d7470`; TT-NN 0.83.0); cambios de versión pueden romper la reproducibilidad.
- Las mediciones se hicieron con MTP desactivado y decodificación trazada simple; el rendimiento con otras configuraciones no está documentado.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia MIT heredada del modelo base; las modificaciones se documentan en `NOTICE`. No hay restricciones comerciales adicionales declaradas, pero conviene revisar la licencia de `microsoft/phi-4` para el uso del modelo base.
- Riesgo de alucinación y sesgos propios del modelo base phi-4; no se documentan evaluaciones de seguridad específicas para esta cuantización.
- El recuento de parámetros no está verificado en la información proporcionada; no se deben inferir tamaños de pesos o VRAM a partir de él.
- No se documentan capacidades de tool calling, agentes ni visión en este paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de ejecución: https://github.com/XylolabsInc/tensix-runner
- Repositorio de kernels: https://github.com/XylolabsInc/tensix-kernels
- Documento de benchmarks: `./BENCHMARKS.md` dentro del repositorio del modelo
