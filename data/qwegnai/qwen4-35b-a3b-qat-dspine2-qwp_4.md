# qwegnai/Qwen4-35B-A3B-QAT-DSpine2-QWP_4

## Resumen
`Qwen4-35B-A3B-QAT-DSpine2-QWP_4` es un paquete de pesos de un borrador (*drafter*) especulativo `DSpine2` de 5 capas para el motor de inferencia Qwegn, inicializado desde `tencent/Qwen4-35B-A3B-DSpine2-b8` y afinado con reconocimiento de cuantización (QAT) mediante Qwegn-Gym para los objetivos `Qwen4-35B-A3B-QAT-QWP_4` y `Qwen4-35B-A3B-QAT-QWP-Mixed`. Lo publica el usuario `qwegnai` y está pensado exclusivamente para decodificación especulativa en Macs con Apple Silicon (M1–M6), no como modelo generativo autónomo.

El paquete contiene 561,0 M de parámetros en 347,41 MiB, con una arquitectura híbrida de atención QSA y recurrencia GDN-CLSM, un puente de prefijo disperso QSP (`core_k = 8192`, `top_m = 16`) y una cola de refinado `causal_dual`, con `zero_draft_kv = true` y sin duplicar la matriz `lm_head` del modelo objetivo. Su relevancia radica en que mantiene paridad exacta con la distribución del objetivo (0,0000 nats de KLD, 100 % de acuerdo top-1, 3/3 rutas greedy idénticas) mientras acelera la decodificación (τ = 4,83, 224,29 tok/s de geomean en 6 cargas de trabajo, 1,90× respecto a la ejecución serial).

Se distribuye bajo licencia Apache 2.0 en el contenedor propietario `QWP1` (`model.qwp`), por lo que no es cargable con llama.cpp, vLLM, MLX ni otras herramientas estándar: solo funciona con el motor Qwegn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo `DSpine2` de 5 capas: híbrido QSA + GDN-CLSM, puente de prefijo disperso QSP y cola `causal_dual` |
| Parametros totales | 561,0 M (561.003.636), sin duplicar pesos `lm_head` |
| Parametros activos | No aplica (no es MoE; el modelo objetivo asociado es MoE 35B-A3B) |
| Longitud de contexto | Contexto del objetivo: hasta 73.728 tokens en las pruebas (el drafter no mantiene KV propio: `zero_draft_kv = true`) |
| Tipos de cuantizacion | 58 tensores `HQ4A8_G64` (94,02 % de los parámetros, 527.433.728) y 123 tensores en crudo (5,98 %: 106 BF16, 16 F32, 1 I32); media de 5,19 bits por parámetro |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `QWP1` (`model.qwp`, 181 tensores); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento
El drafter combina un tronco híbrido de 5 capas con atención QSA (`head_dim = 256`, `rotary_dim = 64`, 16 cabezas Q y 2 KV, `qo_adapter = true`, `qsa_target_layers = [23, 27, 31, 35, 39]`) y recurrencia GDN-CLSM (`gdn_layer_map = [null, null, 34, 34, 38]`, modos `none`, `readonly`, `inblock_wy`; `clsm_gate_mode = "static"`, `base = 0.15`). El puente QSP aplica un prefijo disperso con `core_k = 8192`, `top_m = 16`, `hop_layers = [3, 4]`, `translator_rank = 384` y `spine_dim = 512`, inyectando en posición `pre_mlp`. La cola `causal_dual` (`intermediate = 4096`, 16 cabezas) refina las propuestas. Los hiperparámetros declarados incluyen `hidden = 2048`, `intermediate = 6144` con SiLU, `block_size = 8`, `num_proposals = 7`, `target_layer_ids = [19, 23, 27, 31, 35]`, `conv_kernel_size = 2`, `conv_group_size = 16`, `k_sel = 2048`, `w_loc = 512`, `pass1_topk_cand = 1024`, `aux_fusion_rank = 512`, `ctx_slot_rank = 512` y `draft_vocab_size = 98.304`.

El entrenamiento es un ajuste fino con reconocimiento de cuantización (QAT) en política (*on-policy*) realizado con Qwegn-Gym especializado en Apple Silicon (M1–M6) sobre la inicialización `tencent/Qwen4-35B-A3B-DSpine2-b8`. No se indica en la información disponible el número de tokens ni la composición del dataset de entrenamiento. La verificación se hace en dos pasadas: una lista corta de 98.304 tokens en la primera y una verificación exacta completa en la segunda, reutilizando el `lm_head` ya residente del modelo objetivo. En `llmprobe --compare` frente a la ejecución serial (`d = 0`) sobre `Qwen4-35B-A3B-QAT-v2-QWP_4` con `kv=q8` y sesiones concurrentes = 4, se reportan 0,0000 nats de KLD media y máxima, 100 % de acuerdo top-1 y 3/3 rutas greedy idénticas.

## Capacidades
- Decodificación especulativa como borrador de hasta 7 propuestas por bloque de 8 tokens para los modelos Qwen4-35B-A3B con QAT de Qwegn (`QAT-QWP_4` y `QAT-QWP-Mixed`, selección automática con `--mtp-backend dspine2`).
- Preserva exactamente la distribución de salida del modelo objetivo (KLD 0,0000 nats, paridad top-1 del 100 %).
- Aceptación media de τ = 4,83 en 6 cargas de trabajo; τ = 5,20 en `needle` de 16K y τ = 5,55 en código con KV `q4`.
- Inferencia estable en modo estocástico con temperatura: `T = 1,0`, `top-k = 20`, `top-p = 0,95` (242,1 tok/s, 2,00× serial).
- Cumplimiento del protocolo de la API de Qwegn: 291/291 aserciones MUST en 6 superficies (`models`, `chat`, `responses`, `messages`, `count-tokens`, `completions`), 0 errores HTTP 500/502/503.
- Idoneidad declarada para cargas de trabajo de tipo agéntico (69/88, 78,4 %, igual que la ejecución serial), código, matemáticas, recuperación en contexto largo, texto literal en modo `verbatim` y prosa.
- No incorpora capacidades propias de generación general, visión, audio ni tool calling: hereda la calidad final del modelo objetivo que verifica.

## Casos de uso
- Aceleración de servidores de chat en Mac con Apple Silicon: activando `--mtp-backend dspine2`, las peticiones a `Qwen4-35B-A3B-QAT-QWP_4` con el backend HTTP de Qwegn (73.728 tokens de contexto) aumentan el rendimiento a 224,29 tok/s de geomean, frente a 1,90× del modo serial, sin cambiar la distribución de salida.
- Asistentes de código en local: con un KV en `q4` se consiguen 274,5 tok/s (273,5 de mediana) y τ = 5,55, adecuado para completar fragmentos largos que dependen de un contexto extenso de repositorio.
- Recuperación de información en documentos largos (hasta 16K y más): 192,2 tok/s (188,8 de mediana) y τ = 5,20 en la prueba `needle` de 16K, por lo que el coste de la verificación por token es menor que el del decodificador serial.
- Agentes con múltiples pasos: con 69/88 en la suite agéntica (la misma puntuación que la ejecución serial) y 0 errores HTTP 5xx en 6 superficies de API, es viable en bucles de razonamiento y uso de herramientas del modelo objetivo.
- Despliegue con múltiples sesiones simultáneas: las pruebas se validaron con `--max-concurrent-sessions 4`, 0 B de KV en borrador y 0 asignaciones en estado estacionario, lo que reduce la memoria frente a un borrador con caché propia.
- Arranque instantáneo de servicios: 0,05 s de carga del borrador y 347,41 MiB de disco (108 MiB menos que duplicar el `lm_head` de 98K) permiten reinicios frecuentes en portátiles sin penalizar el tiempo de inicio.

## Benchmarks y rendimiento

Pruebas internas en Apple M5 Max con `qwg serve`, `kv=q8`, contexto de 73.728, `lsa=auto`, `reasoning=off` y 4 sesiones concurrentes (A/B intercalado con GPU silenciosa):

| Metrica | Resultado |
|---|---|
| Geomean de 6 cargas de trabajo | 224,29 tok/s (mejor) / 219,08 tok/s (mediana), 1,90× serial |
| Aceptación media | τ = 4,83 (+13,9 % frente a DSpine v1, +10,0 % frente a DFlash2) |
| `needle` 16K | 192,2 tok/s (188,8 de mediana), τ = 5,20 (+12,1 % frente a DSpine v1) |
| Código con KV `q4` | 274,5 tok/s (273,5 de mediana), τ = 5,55 (+10,6 % frente a DSpine v1) |
| Muestreo estocástico (`T=1,0`, `top-k=20`, `top-p=0,95`) | 242,1 tok/s (238,3 de mediana), τ = 4,85, 2,00× serial |
| KLD frente a serial `d=0` | 0,0000 nats (media y máxima) |
| Acuerdo top-1 y rutas greedy | 100,0 % y 3/3 idénticas |
| Conformidad de protocolo | 291/291 (100 %) MUST, 0 errores HTTP 500/502/503 |
| Capacidad / agéntico | 34/37 (91,9 %, `strong`) / 69/88 (78,4 %) |
| Fidelidad de motor | 36/36 (100 %) |
| Asignaciones en estado estacionario | 0 |

## Requisitos de hardware
- Plataforma obligatoria: Apple Silicon M1–M6 con Metal 4; el paquete se carga de forma nativa en el motor Qwegn. No se han publicado resultados para GPU NVIDIA, AMD ni CPU.
- Memoria: 347,41 MiB en disco para el borrador, sin caché KV propia (0 B); se suma a la memoria del modelo objetivo `Qwen4-35B-A3B` cuantizado (cuantización QWP_4, no indicada en detalle en la información disponible).
- Despliegue: exclusivamente mediante el motor Qwegn (`qwg serve`, `--mtp-backend dspine2`, `--max-concurrent-sessions`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX, porque el formato `QWP1` no es safetensors, GGUF ni MLX.
- Latencia de carga: 0,05 s del borrador (3,6× más rápido que `DSpine v1`).
- Rendimiento de referencia: 224,29 tok/s de geomean y hasta 274,5 tok/s en código con KV `q4` en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-QAT-DSpine2-QWP_4` (este) | 561,0 M | Hasta 73.728 (heredado del objetivo) | τ = 4,83; 224,29 tok/s geomean; 347,41 MiB | Apache 2.0 | Contenedor `QWP1`, solo Qwegn; Apple Silicon |
| `QAT-DSpine v1` | No disponible | No disponible | Un 13,9 % menos de aceptación; 397,86 MiB; carga 3,6× más lenta | No disponible | Qwegn |
| `DFlash2` | No disponible | No disponible | Un 10,0 % menos de aceptación en la media y hasta un 15,5 % menos en `needle` 16K | No disponible | Qwegn |
| `tencent/Qwen4-35B-A3B-DSpine2-b8` (base) | No disponible | No disponible | Base sin QAT; sirve de inicialización | Apache 2.0 | `DSpine2` en Qwegn |

No se han identificado en la información disponible otros borradores especulativos comparables fuera del ecosistema Qwegn (por ejemplo, EAGLE o Medusa para Qwen4).

## Limitaciones y advertencias
- El modelo es un borrador especulativo: no debe usarse como generador independiente ni en tareas distintas de la decodificación especulativa de los objetivos `Qwen4-35B-A3B-QAT-QWP_4` y `QAT-QWP-Mixed`.
- Formato propietario `QWP1`: no es convertible a safetensors, GGUF ni MLX y solo funciona en Qwegn sobre Apple Silicon con Metal 4.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- Las cifras de rendimiento proceden de un único dispositivo (Apple M5 Max) y de cargas de trabajo internas; no hay resultados reproducibles por terceros ni benchmarks estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, ya que la salida final la valida el verificador.
- La licencia Apache 2.0 cubre los pesos, pero el uso comercial está condicionado a la disponibilidad y licencia del motor Qwegn.
- No se proporciona la SHA-256 de todos los artefactos del repositorio (solo la de `model.qwp`: `59da91911410a6fbe0f259dca202eda2687bfb557524d2ecee2703783ee2ce7e`), ni el número de tokens de entrenamiento o la composición del dataset.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-DSpine2-QWP_4
- Modelo base: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Objetivo principal de QAT: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Objetivo mixto de QAT: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Motor Qwegn: https://github.com/qwegnai/qwegn
