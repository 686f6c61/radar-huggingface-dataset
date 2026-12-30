# sepsy070716/Qwen3.6-35B-A3B-AMQ-Mini-1.0

## Resumen

Qwen3.6-35B-A3B-AMQ-Mini-1.0 es una baseline de investigación de cuantización post-entrenamiento (PTQ) publicada por el usuario sepsy070716 sobre el modelo MoE Qwen/Qwen3.6-35B-A3B (35B parámetros totales, 3B activos). El objetivo es explorar compresión real por debajo de 1 bit por peso (bpw) en un modelo MoE completo, reduciendo el peso en disco hasta 1,949 GB (0,4499 bpw efectivos) en Apple Silicon mediante la librería MLX.

El método combina SVD con blanqueado de Hessiano (H-SVD) para las proyecciones `gate_proj` y `up_proj`, cuantización vectorial por bloques rotados (RHT-VQ) para `down_proj`, y un esquema mixto de tres niveles (Zipf) que asigna distintos presupuestos de bits según la frecuencia de activación de calibración por capa. La columna vertebral densa (7,1 % del LLM) se mantiene en 4 bits, de modo que el bpw global permanece estrictamente por debajo de 1,00.

La relevancia actual es metodológica, no de producción: los cuatro checkpoints son PTQ sin ajuste fino y, aunque conservan señal en la distribución del siguiente token en inglés y código (KL de 1,99 a 2,21 en prosa), la generación greedy o muestreada colapsa en bucles de etiquetas think y tokens de chat. El autor advierte explícitamente de que no deben desplegarse en chat ni en producción sin QAT o destilación de recuperación posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: Qwen3.6-35B-A3B) |
| Parámetros totales | 35B (modelo base) |
| Parámetros activos | 3B (según nombre A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | PTQ sub-1-bit: 0,50 / 0,25 / 0,125 / mixed (bpw MoE); backbone denso en 4-bit g64 affine; H-SVD + RHT-VQ |
| Idiomas soportados | No disponible (evaluación menciona inglés, código y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX, Apple Silicon) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos. La conversión AMQ-Mini aplica cuantización post-entrenamiento sin ajuste fino en cuatro variantes: tres uniformes (0,50, 0,25 y 0,125 bpw en las capas MoE) y una mixta de tres niveles con asignación Zipf por frecuencia de activación de calibración (16 capas críticas con r=(128,96,32) y 24 capas intermedias con r=(64,128,64)).

Para `gate_proj` y `up_proj` (matrices 512×2048) se emplea H-SVD con rango r ∈ {44, 22, 11} empaquetado en 4-bit g64 affine, calculado una sola vez en r=44 y rebanado de forma anidada para los cuatro checkpoints; supera el suelo teórico de distorsión de Shannon i.i.d. gaussiano D(R)=2^(-2R) por un factor de 2,3× a 2,9× (L20 a 0,50: 0,215 frente a 0,500). Para `down_proj` (2048×512) se usa cuantización vectorial por bloques rotados (RHT-VQ) con block_d ∈ {8, 16, 32}, K=16 centroides y scale_group=512, que supera a H-SVD en esa proyección cercana a isotrópica. El backbone denso (7,1 % del LLM) queda en 4-bit g64 affine para mantener el bpw global por debajo de 1,00.

## Capacidades

- Generación de texto autorregresiva y modelado de lenguaje (pipeline `text-generation`), con señal distribuida parcial en inglés, código y coreano.
- Razonamiento de siguiente token medido mediante KL frente a BF16 y top-1 (31,54 %–35,82 %) sobre un corpus de 4.096 tokens y cuatro dominios.
- Cuantización extrema de modelos MoE: representación sub-1-bit de un modelo de 35B en 1,949–3,426 GB en disco.
- Ejecución en Apple Silicon mediante la librería MLX con runtime propio (`amq_mini.loader.load_qwen36_mini`).
- Selección de configuración por checkpoint (carpetas `0.50/`, `mixed/`, `0.25/`, `0.125/`).
- No disponible: tool calling, function calling, uso como agente, modo thinking operativo, visión o audio.

## Casos de uso

- Investigación de cuantización sub-1-bit: reproducir la evaluación KL frente a BF16 sobre el corpus de 4.096 tokens y comparar los esquemas H-SVD, RHT-VQ y Zipf mixed entre los cuatro checkpoints.
- Selección de metodología de compresión para modelos MoE: usar los datos de distorsión por proyección (H-SVD supera el suelo de Shannon 2,3×–2,9×; RHT-VQ gana en `down_proj`) como referencia para diseñar esquemas de cuantización en modelos propios.
- Estudio de la curva tamaño/calidad en Apple Silicon: el checkpoint `mixed/` (2,688 GB, KL 3,8903) iguala al uniforme `0,50/` (3,426 GB, KL 3,8541) ahorrando un 21,5 % de disco y un 36,7 % de bits en MoE, útil para calibrar compromisos en hardware de memoria limitada.
- Base para QAT o destilación de recuperación: los autores señalan que es el paso necesario para obtener generación coherente en sub-1-bit; estos checkpoints sirven como punto de partida congelado.
- Evaluación de la degradación por dominio: comparar las KL por dominio (prosa 1,987, matemáticas 4,913, código 2,678, coreano 5,838 en `0,50/`) para decidir en qué tareas un presupuesto de bits mixto es aceptable.
- Prototipado de runtime MLX en memoria unificada: probar la inferencia en Mac mediante el loader incluido en el repositorio, con cifras de M=1 de 9,87 a 37,32 tok/s y picos de RAM de 6,95 a 21,20 GiB según variante.

## Benchmarks y rendimiento

| Checkpoint | Tamaño en disco | bpw MoE | bpw global | RAM activa / pico | M=1 | BF16 KL (top-1, PPL) | KL por dominio (p / m / c / k) | Stage 1 KO (24) | GSM8K (30) |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| `0.50/` | 3,426 GB | 0,4994 | 0,7907 | 3,19 / 17,71 GiB | 16,4 tok/s | 3,8541 (35,82 %, 82,78) | 1,987 / 4,913 / 2,678 / 5,838 | 0/24 (bucle 24) | 0/30 |
| `mixed/` | 2,688 GB | 0,3160 | 0,6203 | 2,52 / 21,20 GiB | 9,87 tok/s | 3,8903 (34,96 %, 86,38) | 2,048 / 4,953 / 2,782 / 5,778 | 1/24 (bucle 23) | 0/30 |
| `0.25/` | 2,441 GB | 0,2549 | 0,5635 | 2,29 / 10,04 GiB | 29,81 tok/s | 4,5743 (32,71 %, 179,68) | 2,124 / 5,107 / 2,888 / 8,178 | 4/24 (bucle 20) | 1/30 |
| `0.125/` | 1,949 GB | 0,1327 | 0,4499 | 1,83 / 6,95 GiB | 37,32 tok/s | 4,8104 (31,54 %, 241,49) | 2,210 / 5,013 / 2,983 / 9,035 | 5/24 (bucle 18) | 1/30 |

Hallazgo principal del autor: el esquema mixto Zipf (2,688 GB, 0,316 bpw MoE) iguala al uniforme de 0,50 en KL frente a BF16 e incluso lo supera en coreano (5,778 frente a 5,838), con un ahorro de 0,74 GB (-21,5 %) y un 36,7 % menos de bits en MoE; además reduce la perplejidad a menos de la mitad respecto a 0,25 (179,68 → 86,38) con solo +0,25 GB. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM: pensado para Apple Silicon con MLX; pico de memoria unificada de 6,95 GiB (`0,125/`), 10,04 GiB (`0,25/`), 17,71 GiB (`0,50/`) y 21,20 GiB (`mixed/`), con memoria activa de 1,83 a 3,19 GiB.
- GPU recomendadas: no disponible; el modelo solo se distribuye y mide en formato MLX para Apple Silicon. Las cifras de GPU NVIDIA (A100, H100, RTX 4090) no están disponibles.
- Combinación con GPU de consumo: el rango de pico (6,95–21,20 GiB) cabría en Apple Silicon de 16–32 GB de memoria unificada; para consumer NVIDIA no hay datos ni formato GGUF publicado.
- Opciones de despliegue: runtime propio `amq_mini.loader.load_qwen36_mini` dentro de la carpeta `runtime/` del repo; no hay datos de vLLM, llama.cpp, Ollama ni TGI, ni variantes GGUF.
- Latencia y throughput: en M=1, 9,87 tok/s (`mixed/`), 16,4 tok/s (`0,50/`), 29,81 tok/s (`0,25/`) y 37,32 tok/s (`0,125/`); mayor velocidad cuanto menor bpw.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | bpw / tamaño | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AMQ-Mini-1.0 | 35B totales (3B activos) | No disponible | 0,4499–0,7907 bpw; 1,949–3,426 GB | KL 3,85–4,81; GSM8K 0–1/30; salida incoherente | Apache-2.0 | MLX, Apple Silicon, 0 descargas y 0 likes |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales (3B activos) | No disponible | No disponible | Referencia BF16 del cálculo KL | Apache-2.0 | Hugging Face, no disponible datos |
| Otras cuantizaciones sub-1-bit del mismo modelo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Los autores aportan como referencia interna la comparación entre los cuatro checkpoints propios (uniforme 0,50 frente a mixto Zipf y uniformes 0,25 y 0,125) descrita en la sección de benchmarks. No hay datos publicados de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- No apto para chat ni producción en v1.0: la generación greedy o muestreada colapsa en repeticiones de etiquetas think y del token `<|im_start|>` (Stage 1 KO de 0–5/24 con bucles de 18–24; GSM8K 0–1/30), según el propio autor.
- Requiere QAT o destilación de recuperación posterior para obtener generación coherente en sub-1-bit.
- Sesgos conocidos: no disponibles; el modelo hereda el de Qwen3.6-35B-A3B y el autor no documenta análisis de sesgo.
- Riesgo de alucinación elevado: la perplejidad frente a BF16 va de 82,78 (`0,50/`) a 241,49 (`0,125/`), con top-1 por debajo del 36 %.
- Idiomas: no documentados en el repo; la evaluación observa degradación fuerte en coreano (KL 5,778 a 9,035) frente a prosa en inglés (1,987–2,210), por lo que el multilingüe no es fiable.
- Contexto: longitud máxima no disponible; la evaluación usó un corpus de 4.096 tokens, lo que no acredita ventanas largas.
- Licencia: Apache-2.0, sin restricciones comerciales documentadas adicionales, pero la distribución es de investigación y no debe interpretarse como uso permitido en producción con la calidad de v1.0.
- Requiere MLX y hardware Apple Silicon: no hay formato GGUF ni pesos estándar para inferencia en CUDA.
- Extremadamente experimental: 0 descargas y 0 likes en Hugging Face; el repositorio pesa 10,5 GB y es un release de investigación sin soporte declarado.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ-Mini-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- No se han encontrado papers, blogs, repositorios externos ni demos adicionales en la información disponible.
