# SLM-Records/BananaMind__BananaMind-2-Pro

## Resumen

BananaMind-2-Pro es un modelo de lenguaje base de tipo decoder-only desarrollado desde cero por BananaMind (publicado bajo el perfil SLM-Records). Cuenta con 138.971.520 parámetros y fue entrenado sobre 99.999.449.088 tokens, completando un currículo planificado de 100.000 millones de tokens a lo largo de 184.954 pasos de optimizador.

El modelo emplea una arquitectura Transformer con atención de consulta agrupada (GQA), normalización QK, RoPE, SwiGLU, RMSNorm y embeddings de entrada/salida compartidos. Dispone de una ventana de contexto de 3.072 tokens y un tokenizador BPE a nivel de byte con conciencia de dígitos de 32.768 tokens.

Es relevante porque se libera como checkpoint base final, no ajustado por instrucciones, orientado a experimentación en modelos pequeños de lenguaje (SLM) y a la reproducción de curvas de escalado con presupuestos de cómputo relativamente modestos (83.382,91 PFLOPs estimados).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BananaMind2Pro) con GQA, QK norm, RoPE, SwiGLU y RMSNorm |
| Parámetros totales | 138.971.520 (aproximadamente 139M) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 3.072 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; tamaño de repo 0,6 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | bananamind-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Capas | 24 |
| Dimensión oculta | 640 |
| Dimensión intermedia | 1.920 |
| Cabeceras de atención | 8 (4 cabeceras KV, dimensión de cabecera 80) |
| Vocabulario | 32.768 tokens (BPE byte-level con conciencia de dígitos) |
| RoPE theta | 100.000 |
| Epsilon RMSNorm | 1e-6 |
| Clase HF | `BananaMind2ProForCausalLM` (model type `bananamind2_pro`) |
| Requiere código remoto | Sí (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

BananaMind-2-Pro es un Transformer causal decoder-only con 24 bloques pre-normalizados. Cada bloque contiene atención propia causal con consulta agrupada (8 cabeceras de consulta que comparten 4 cabeceras de clave/valor, dimensión de cabecera 80) seguida de una red feed-forward SwiGLU con dimensión intermedia 1.920. Incorpora normalización QK para estabilizar los logits de atención, RoPE con theta 100.000 como codificación posicional, RMSNorm con epsilon 1e-6 y embeddings de entrada/salida compartidos. Soporta caché KV para generación autorregresiva. La arquitectura es personalizada y requiere `trust_remote_code=True` al cargar el repositorio.

El entrenamiento procesó 99.999.449.088 tokens en 184.954 pasos de optimizador (checkpoint final en el paso 184.953), con una fase final denominada "Quality finish". Los corpus declarados son HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/smollm-corpus y HuggingFaceTB/finemath. No se indica en la información disponible si se aplicó RLHF, DPO u otro ajuste posterior; el autor lo describe explícitamente como modelo base sin ajuste por instrucciones ni de chat. El cómputo de entrenamiento estimado con la aproximación 6ND es de 83.382,91 PFLOPs.

## Capacidades

- Generación de texto por continuación (modelo base, sin plantilla de chat ni instrucciones).
- Razonamiento básico y tareas de elección múltiple evaluadas en benchmarks (ARC Easy, ARC Challenge, PIQA, HellaSwag).
- Aritmética y manipulación de dígitos, favorecida por el tokenizador BPE con conciencia de dígitos (evaluado en ArithMark 2 y ArithMark 3).
- Finalización de código, con resultados en Code Elo (Base Bench 1.1, categoría de código).
- Generación con caché KV, lo que reduce recálculo del prefijo en decodificación autorregresiva.
- Capacidad multilingüe: no disponible; solo declara inglés.
- Tool calling, function calling, modo de pensamiento (etiquetas think), visión y audio: no disponibles; no se documentan en la información proporcionada.

## Casos de uso

- Experimentación académica en escalado de SLM: entrenado con 100.000 millones de tokens y 139M de parámetros, sirve como punto de comparación reproducible en estudios de leyes de escalado y presupuestos de cómputo.
- Evaluación de tokenizadores con conciencia de dígitos: útil para investigar el impacto del tokenizador en tareas aritméticas mediante ArithMark 2/3.
- Generación de texto en entornos de recursos limitados: al ser un modelo de 139M con pesos safetensors de 0,6 GB, puede desplegarse en equipos de consumo para continuación de texto.
- Base para ajuste fino supervisado (SFT) interno: al ser un checkpoint base, permite experimentar con datasets propios antes de convertirlo en modelo de instrucciones.
- Estudio de arquitecturas personalizadas en Transformers: con GQA, QK norm, RoPE y SwiGLU implementados con código remoto, es un caso práctico para analizar implementaciones propias.
- Investigación de infracciones y despliegue con formatos ligeros: útil como banco de pruebas para configurar pipelines de inferencia y medición de Elo tipo Base Bench en un modelo pequeño.

## Benchmarks y rendimiento

Resultados publicados por el autor para el checkpoint final (paso 184.953). ARC Easy, ARC Challenge, PIQA y HellaSwag con zero-shot `acc_norm,none`; ArithMark 3 con precisión de continuación normalizada por longitud; ArithMark 2 con precisión de continuación sin normalizar.

| Benchmark | BananaMind-2-Pro | BananaMind-2-Pro-Preview | GPT-X2.5-135M | BananaMind-2-Medium | GPT-2 |
|---|---:|---:|---:|---:|---:|
| Parámetros entrenables | 139M | 139M | 135M | 49,6M | 124M |
| ARC Easy | 53,58% | 51,01% | 51,81% | 43,81% | 39,35% |
| ARC Challenge | 27,82% | 27,13% | 29,18% | 25,34% | 22,35% |
| PIQA | 67,52% | 66,76% | 69,42% | 61,86% | 62,08% |
| HellaSwag | 42,78% | 39,83% | 40,57% | 32,43% | 31,26% |
| ArithMark 3 | 38,20% | 38,90% | 38,10% | 36,20% | 35,70% |
| ArithMark 2 | 32,08% | 28,60% | N/A | 28,20% | 26,48% |
| INT Index | 24,96 | 23,04 | 25,17 | 15,37 | N/A |
| Code Elo | 1407 | 1295 | 1253 | 1034 | 996 |
| Base Bench 1.1 Elo | 1124 | 1106 | 1106 | 1034 | 996 |

Progresión del autor en Base Bench 1.1 en 41 evaluaciones completas de 350 ítems, desde 2,70B hasta 99,999B tokens: el punto final con batch 1 alcanzó 1132 Elo, 236/350 correctos (67,43%) y 64,69% de precisión ponderada. La tabla comparativa principal retiene la medición con batch 32 (1124 Elo).

Cómputo de entrenamiento estimado (6ND) e INT Index:

| Modelo | Cómputo estimado | INT Index |
|---|---:|---:|
| BananaMind-2-Pro Final | 83.382,91 PFLOPs | 24,96 |
| BananaMind-2-Pro Preview | 43.279,49 PFLOPs | 23,04 |
| GPT-X2.5-135M | 60.750,00 PFLOPs | 25,17 |
| GPT-X2-125M | 56.286,75 PFLOPs | 23,36 |
| GPT-X-125M | 11.210,56 PFLOPs | 19,94 |
| Supra2-100M | 18.000,00 PFLOPs | 19,41 |
| SmolLM-135M | 484.254,03 PFLOPs | 25,74 |
| BananaMind-2-Medium | 14.867,33 PFLOPs | 15,37 |
| OPT-125M | 135.000,00 PFLOPs | 13,80 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa de tamaño, 139M de parámetros en bfloat16 equivalen a unos 0,28 GB de pesos; en float32, unos 0,56 GB (el repo ocupa 0,6 GB).
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos 1-2 GB libres debería poder cargar el modelo en bfloat16 o float32, pero no se han publicado recomendaciones específicas.
- Cabe en GPU de consumo: por tamaño sí es compatible con GPUs de consumo, aunque el autor no proporciona datos de latencia ni VRAM validada.
- Opciones de despliegue: librería transformers con `trust_remote_code=True` (la model card indica esta vía); no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. La evaluación se realizó con CUDA, bfloat16 y batch size 1 (y también batch 32 en la tabla comparativa).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| BananaMind-2-Pro | 139M | 3.072 | INT 24,96; Code Elo 1407; Base Bench 1124 | bananamind-community-license-1.0 | Hugging Face (SLM-Records) |
| GPT-X2.5-135M | 135M | 2.048 | INT 25,17; PIQA 69,42%; ARC Easy 51,81% | no disponible | no disponible en la información |
| GPT-X2-125M | 125M | no disponible | INT 23,36 | no disponible | no disponible en la información |
| SmolLM-135M | 135M | no disponible | INT 25,74 | no disponible | no disponible en la información |
| OPT-125M | 125M | no disponible | INT 13,80 | no disponible | no disponible en la información |
| BananaMind-2-Medium | 49,6M | no disponible | INT 15,37; Base Bench 1034 | no disponible | del mismo autor |

En comparación directa, BananaMind-2-Pro supera a GPT-X2.5-135M en ARC Easy, HellaSwag, ArithMark 2, Code Elo y Base Bench 1.1 Elo, pero queda por debajo en ARC Challenge, PIQA e INT Index. Frente a SmolLM-135M, el INT Index es inferior (24,96 frente a 25,74) con un cómputo de entrenamiento mucho menor (83.382,91 frente a 484.254,03 PFLOPs).

## Limitaciones y advertencias

- Modelo base: no está ajustado por instrucciones ni es un modelo de chat; requiere prompts de continuación y no debe esperarse seguimiento de instrucciones.
- Ventana de contexto corta: 3.072 tokens, limitando tareas de documentos largos o conversaciones extendidas.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: no dispone de ajuste con RLHF/DPO documentado, por lo que puede generar contenido plausible pero incorrecto.
- Sesgos conocidos: no disponibles; entrenado con corpus web (fineweb-edu, dclm, smollm-corpus) que suelen contener sesgos.
- Licencia comunitaria (bananamind-community-license-1.0): revisar los términos exactos en el archivo LICENSE antes de uso comercial.
- Requiere ejecución de código remoto (`trust_remote_code=True`) por arquitectura personalizada, lo que implica riesgo de seguridad al cargar el repositorio.
- Los datos de benchmark son autoinformados por el autor y no se han verificado de forma independiente en la información disponible.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue fuera de transformers.
- Metadatos del Hub: 0 descargas y 0 likes en el momento de la consulta; tamaño de repo 0,6 GB.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2-Pro
- Repositorio de código o paper del modelo: no disponible en la información proporcionada.
- Demos o espacios: no disponibles en la información proporcionada.
