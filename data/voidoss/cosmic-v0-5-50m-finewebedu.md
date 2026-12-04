# VoidOSS/Cosmic-v0.5-50M-FineWebEdu

## Resumen

Cosmic v0.5-50M-FineWebEdu es un modelo de lenguaje de 53,43 millones de parámetros desarrollado por VoidOSS, entrenado desde cero sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu. Su rasgo distintivo es que no es un transformer convencional: implementa una arquitectura de secuencia en Rust puro y CUDA nativo, sin PyTorch, sin atención basada en el producto `Q × K^T` y sin caché KV. En su lugar utiliza atención con alcance (*scoped attention*) de decaimiento logarítmico multi-escala, un contexto 2D en formato de rejilla y un bus de conocimiento indexado directamente que recupera registros por identificador de token en tiempo O(1).

El modelo se presenta como una prueba de concepto de ingeniería más que como un asistente listo para producción: se entrenó en 15 minutos sobre una única GPU de consumo RTX 4060 Ti de 8 GB de VRAM, con un coste declarado de 0 dólares. El autor publica dos "recibos" reproducibles que comparan su rendimiento frente a un transformer de referencia de tamaño equivalente (FlashRoPE-TF, 53,43 M de parámetros) y un experimento de recuperación de agujas (*needle-in-a-haystack*) a 4.096 tokens.

Es relevante ahora por dos motivos: demuestra que es posible entrenar e inferir un modelo desde cero con un motor propio de muy bajo consumo de VRAM (2,24 GB frente a 4,95 GB del transformer de referencia, con un optimizador que ocupa 54,14 MB frente a 407,60 MB), y porque su diseño sin caché KV apunta a un problema abierto en despliegues de contexto largo. No obstante, es un checkpoint temprano de preentrenamiento, solo en inglés y no ajustado por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Secuencia en Rust puro + CUDA nativo, sin atención `Q × K^T`, sin caché KV; atención con alcance de decaimiento multi-escala, contexto 2D en rejilla y bus de conocimiento indexado directamente |
| Parametros totales | 53.428.480 (53,43 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a 4.096 tokens en el experimento de recuperación; longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | Pesos maestros en BF16; estado del optimizador `V-Optimizer v3` en INT8 por bloques de 64 con escala y RMS en FP16; no se documentan cuantizaciones de inferencia (GGUF, GPTQ, AWQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.ccosmic` (156,0 MB, pesos BF16 + estado del optimizador INT8 reanudable); tokenizador propio `.cbpe` |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer estándar. El procesamiento es de un token en streaming con volcado inmediato, sin construir una matriz de atención de tamaño T × T ni una caché KV creciente. La memoria se gestiona mediante `scoped_attention.rs`, que combina horizontes de decaimiento logarítmicamente espaciados (rápido, medio y lento) con compuertas de desalojo suave aprendidas. El contexto se organiza en `grid_context.rs` como una rejilla 2D de celdas en lugar de una cinta plana unidimensional. Además, `knowledge.rs` actúa como un índice directo estricto (`archive[token_id]`, de 0 a V-1) sin índice invertido ni pesos de búsqueda aprendidos: en cada token salta directamente al registro de rol correspondiente en SRAM y lo vuelca. El modelo incluye un mecanismo interno de recolección de basura (`wipe.rs`) que vacía celdas de contexto saturadas de forma autónoma.

El entrenamiento se realizó sobre 120,00 M de caracteres de `HuggingFaceFW/fineweb-edu` (sample-10BT) con una partición de validación no vista de 4,03 M de caracteres, usando un tokenizador BPE propio de 2.048 tokens de vocabulario, lotes de 16 × 512 (8.192 tokens por paso) y un schedule WSD. El checkpoint publicado corresponde a 15 minutos de entrenamiento, equivalentes a 34,60 M de tokens BPE (60,69 M de caracteres). El motor CUDA (`cosmic_gpu.cu`) usa pesos maestros BF16 con redondeo estocástico IEEE (2,0 B/parámetro), sin búfer global de gradientes (0 B/parámetro) y el optimizador `V-Optimizer v3` (1,06 B/parámetro), lo que permite escalar el mismo motor hasta 1.023.512.576 parámetros únicos en 4,86 GB de VRAM total sobre una GPU de 8 GB. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés con coherencia gramatical y continuidad temática, limitada a un checkpoint temprano de preentrenamiento.
- Recuperación literal de agujas a 4.096 tokens mediante el bus `knowledge.rs` indexado directamente, con una tasa declarada del 100 % (1.024/1.024) en el experimento del autor.
- Procesamiento en streaming token a token con volcado inmediato, sin caché KV ni matriz de atención cuadrática.
- Memoria multi-escala con horizontes rápido, medio y lento y compuertas de desalojo aprendidas.
- Gestión interna de contexto mediante el mecanismo `WIPE` de vaciado de celdas saturadas.
- Metatokens reservados (`@S1`, `@E1`, `@REQ`, `@OK`, `@WIPE`) para control estructural del flujo.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas sin atención: el código fuente completo en Rust y CUDA permite reproducir y modificar el motor para estudiar alternativas a la atención cuadrática y a la caché KV en contextos largos.
- Experimentación con recuperación indexada de bajo coste: el bus `knowledge.rs` con acceso O(1) sirve como banco de pruebas para mecanismos de memoria externa en modelos pequeños.
- Docencia y formación en entrenamiento desde cero: el proyecto entrena en 15 minutos sobre una RTX 4060 Ti de 8 GB, lo que lo hace viable como ejemplo práctico de pipeline completo (tokenizador, dataset, schedule, checkpoint reanudable).
- Pruebas de despliegue en VRAM muy limitada: con 2,24 GB de VRAM en entrenamiento y pesos BF16 de 156 MB, el modelo cabe en GPUs de gama baja y en entornos embebidos con CUDA.
- Evaluación comparativa de motores de inferencia: sirve para medir latencia y throughput de un motor propio (38.437 tok/s declarados) frente a implementaciones basadas en PyTorch y FlashAttention.
- Prototipado de modelos de lenguaje para completado de texto en inglés: adecuado para experimentos de continuación de texto sobre dominios educativos, no para asistencia conversacional.
- Verificación de causalidad estricta: el autor reporta `past_diff = 0.00e+00` en las pruebas de causalidad, útil como caso de validación de implementaciones propias.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, sobre la misma partición de validación de FineWeb-Edu y el mismo tokenizador:

| Metrica | Cosmic v0.5 (50M) | FlashRoPE-TF (50M) |
|---|---|---|
| Parametros exactos | 53.428.480 | 53.425.280 |
| VRAM de sistema en GPU | 2,24 GB (2.298,5 MB) | 4,95 GB (5.068,5 MB) |
| RAM del optimizador | 54,14 MB (1,06 B/param) | 407,60 MB (8,00 B/param) |
| `val_BPC` a pasos iguales | 1,5698 (paso 4.224) | 1,5782 (paso 4.296) |
| `val_BPC` a 15,0 min | 1,5698 | 1,5659 |
| Throughput | 38.437 tok/s (con checkpointing) | 41.855 tok/s (sin checkpointing) |

| Recuperacion de agujas a T = 4.096 | Causalidad estricta | Pasos (45 s) | Recall no visto |
|---|---|---|---|
| Recurrente 1D puro sin `knowledge.rs` | 0,00e+00 PASS | 24 | 1,37 % (14/1.024) |
| FlashRoPE-TF con FlashAttention O(T²) | 0,00e+00 PASS | 1.081 | 1,46 % (15/1.024) |
| Cosmic con `knowledge.rs` indexado | 0,00e+00 PASS | 21 | 100,00 % (1.024/1.024) |

Prueba de escalado declarada: `--preset 1b` (1.023.512.576 parámetros, L=22, D=2048, F=5376) entrena íntegramente en GPU con 4,86 GB de VRAM total, dejando más de 3,1 GB libres en una RTX 4060 Ti de 8 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 156,0 MB; el estado del optimizador INT8 solo es necesario para reanudar entrenamiento. La inferencia en BF16 debería caber holgadamente por debajo de 1 GB, aunque no se documenta una cifra oficial de inferencia.
- VRAM para entrenamiento: 2,24 GB de sistema en GPU para el preset de 50 M; 4,86 GB para el preset de 1 B.
- GPU recomendadas: RTX 4060 Ti de 8 GB (entorno validado por el autor); cualquier GPU NVIDIA con soporte CUDA debería servir, aunque no se documentan otras configuraciones.
- Cabe en GPU de consumo: sí, en la RTX 4060 Ti de 8 GB y presumiblemente en GPUs con 4 GB o más, aunque no hay validación publicada para esas configuraciones.
- Opciones de despliegue: motor propio `cosmic.exe` compilado con Cargo (`--features gpu`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38.437 tok/s (67.418 caracteres/s) en entrenamiento con checkpointing sobre RTX 4060 Ti; no se publica throughput de inferencia.
- Requisitos de plataforma: el script de compilación `build_cosmic_gpu.bat` apunta a Windows + CUDA; el resto del código es Rust sin dependencias externas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmic v0.5-50M | 53,43 M | 4.096 evaluado | Rust + CUDA sin atención ni caché KV | MIT | Hugging Face (0 descargas) |
| FlashRoPE-TF (referencia del autor) | 53,43 M | No disponible | Transformer PyTorch BF16 con FlashAttention y RoPE | No disponible | Solo como script de benchmark en el repo |
| Recurrente 1D puro (referencia del autor) | No disponible | 4.096 evaluado | Recurrencia 1D sin `knowledge.rs` | No disponible | Solo como configuración del motor |

No se dispone de comparación con modelos de la misma categoría publicados de forma independiente (por ejemplo, GPT-2 small o modelos de 50 M en el ecosistema transformers); no disponible.

## Limitaciones y advertencias

- Es un checkpoint temprano de preentrenamiento: 15 minutos de entrenamiento y 34,60 M de tokens BPE. El propio autor lo describe como coherente en gramática inglesa y continuidad temática, pero no como asistente ajustado por instrucciones.
- Solo inglés; no hay soporte multilingüe documentado.
- No dispone de tool calling, agentes ni razonamiento multi-paso; carece de ajuste por instrucciones.
- El resultado de recuperación del 100 % procede de un experimento del propio autor con 16 agujas y 1.024 consultas; no ha sido replicado de forma independiente.
- El bus `knowledge.rs` proporciona recuperación exacta O(1) de un único token, según el propio autor, lo que limita su alcance a recuperación puntual y no a razonamiento sobre documentos completos.
- Riesgo de alucinación alto por el escaso entrenamiento y por la ausencia de ajuste; no se documentan evaluaciones de sesgo.
- La licencia MIT permite uso comercial, pero el modelo no está validado para producción y su ecosistema de despliegue es prácticamente inexistente (0 descargas, 0 likes en el momento de la consulta).
- El motor requiere compilación propia con Rust y CUDA; el flujo documentado asume Windows, lo que añade fricción en entornos Linux o macOS.
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no están disponibles, lo que impide comparar su calidad con modelos de tamaño similar del ecosistema convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.5-50M-FineWebEdu
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio de código: incluido en el propio repositorio de Hugging Face (`cuda/cosmic_gpu.cu`, `src/*.rs`, `Cargo.toml`, `build.rs`, `build_cosmic_gpu.bat`)
- Scripts de benchmark reproducibles: `bench_flashrope_50m_fineweb.py` y `receipt2_needle_recall.py`, incluidos en el repositorio del modelo
- Paper, blog o demo adicionales: no disponible
