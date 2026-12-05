# punal100/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters

## Resumen

MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters es una coleccion de artefactos binarios ligeros (unos 18 MB en total) publicada por el usuario punal100 para ejecutar el modelo base OpenBMB MiniCPM5-15B-A2.5B en una NVIDIA Jetson Orin Nano Super con solo 8 GB de RAM. No se trata de un modelo de pesos completos, sino de un conjunto de adaptadores en espacio de pesos, overlays de precision y deltas que se aplican en memoria sobre los GGUF originales de OpenBMB sin modificar los pesos base. El objetivo es doble: ampliar el contexto efectivo hasta 524.288 tokens (512K) y mejorar la precision de razonamiento en cuantizacion de 4 y 8 bits.

El modelo base es un Mixture of Experts (MoE) de 15.000 millones de parametros totales con 2.500 millones activos por token, distribuido bajo licencia Apache-2.0. La propuesta de este repositorio es un ejercicio de "weight-space programming": en lugar de reentrenar o cuantizar de nuevo, se inyectan pequenos artefactos (adaptadores loopbin de 421 KB, un overlay F16 de 17 MB, un delta de 1,5 KB) que modifican el comportamiento en tiempo de carga.

La relevancia actual radica en que demuestra que un MoE de 15B puede operar con contexto de 512K en hardware de borde de 8 GB, con un aumento de velocidad de decodificacion de entre el 76% y el 124% respecto al port CUDA inicial, y una mejora de precision del 81,0% al 88,1% en un conjunto de 42 tareas de verificacion. Todo el codigo del motor, scripts y benchmarks esta disponible en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptadores de bucle (looped transformer), basado en MiniCPM5 |
| Parametros totales | 15.000 millones (modelo base) |
| Parametros activos | 2.500 millones (MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) con `--kvq` y NVMe Tier 2; 4.096 tokens en base sin stack |
| Tipos de cuantizacion | Q4_K_M-LCO (principal), Q8_0-LCO; overlay F16 opcional |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (adaptador RLVR marcado como "Research") |
| Formato de pesos | GGUF (modelo base) + artefactos binarios propios: `.loopbin`, `.f16ovl`, `.wspbin` |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con capas de mezcla de expertos (MoE) que activa 2.500 millones de parametros de un total de 15.000 millones. Sobre esta base, el repositorio aplica una tecnica de "looped transformer": el adaptador `minicpm5_loop_12_18_t2_spsa_v1.loopbin` reutiliza las capas 12 a 17 con un factor T=2, generando 34 capas efectivas sin incrementar el uso de memoria KV. Este adaptador se entreno con SPSA/MeZO, un metodo de optimizacion sin gradientes pensado para hardware con recursos limitados.

El resto de artefactos incluyen un overlay F16 (`ovl_set1_shexp20_27_bf16.f16ovl`) que sustituye en tiempo de carga los pesos `ffn_down_shexp` de los bloques 20 a 27 en BF16 por F16, eliminando el acoplamiento de super-bloques de 256 pesos de Q4_K/Q6_K. Tambien hay un delta de programacion en espacio de pesos de 8 bits (`wsp_03_shexp65.wspbin`) que amortigua 48 columnas atipicas (0,0006% de los pesos) multiplicandolas por 0,65 para corregir ciclos repetitivos en Q8. Adicionalmente, se incluye un checkpoint experimental entrenado con RLVR (refuerzo con verificacion por pruebas unitarias de Python en sandbox) sobre 1.171 tareas de codigo, matematicas y abstencion, y una lista de expertos calientes para precalentamiento de cache MoE.

## Capacidades

- Generacion de texto y razonamiento determinista en ingles.
- Razonamiento matematico: 12 de 12 tareas resueltas en el preset por defecto.
- Generacion de codigo: 6 de 10 tareas superadas en el preset por defecto, con soporte de RLVR para tareas de codigo con pruebas unitarias.
- Capacidad de abstencion (evitar alucinaciones): 0 alucinaciones registradas en el conjunto de 42 tareas.
- Contexto largo extremo: hasta 512K tokens con recuperacion exacta en pruebas NIAH (3 de 3).
- Modo de razonamiento (thinking) con etiquetas think, optimizado para reducir sobrepensamiento (hasta -55% en tokens de pensamiento en algunas tareas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: adaptadores de bucle, overlay de precision, deltas en espacio de pesos y precalentamiento de expertos MoE.

## Casos de uso

- Inferencia de LLM en dispositivos de borde: el stack permite ejecutar un MoE de 15B en una Jetson Orin Nano Super de 8 GB, util para robots, drones o pasarelas IoT que necesiten generacion de texto local sin conexion a la nube.
- Analisis de documentos muy largos: con 512K tokens de contexto se pueden procesar libros completos, expedientes o bases de codigo en una sola pasada, manteniendo los pesos en disco NVMe y recargando la cache KV en 2,81 segundos.
- Asistencia matematica determinista: el preset por defecto resuelve el 100% de las tareas matematicas del conjunto de verificacion, adecuado para tutoria o verificacion de calculos en entornos educativos.
- Generacion de codigo con verificacion automatica: el checkpoint RLVR, entrenado con pruebas unitarias en sandbox, mejora la tasa de exito en tareas de codigo no vistas, util en pipelines de CI/CD que validen el codigo generado.
- Sistemas de recuperacion aumentada (RAG) de contexto largo: la combinacion de 512K de contexto y la recarga rapida de sesion (85,5 ms para 10K tokens) permite mantener conversaciones o sesiones de analisis persistentes en hardware de bajo consumo.
- Despliegue con restricciones de memoria estrictas: el invariante de "cero mutacion de pesos base" permite mantener los GGUF originales en solo lectura y aplicar mejoras reversibles, lo que simplifica la auditoria y el cumplimiento en produccion.
- Prototipado e investigacion en tecnicas de adaptacion: los artefactos loopbin y wspbin sirven como referencia para experimentar con programacion en espacio de pesos y transformers con bucles en GPUs de consumo.

## Benchmarks y rendimiento

Resultados del conjunto de verificacion de 42 tareas en Jetson Orin Nano Super (8 GB, MAXN_SUPER), temperatura 0,0, max_tokens 1024:

| Metrica | Base Q4_K_M | Stack final (looped + 512K) | Ganancia |
|---|---|---|---|
| Velocidad de decodificacion | 5,97 tok/s | 10,5-13,3 tok/s (34 capas) / 13,38 tok/s (28 capas) | +76% a +124% |
| Precision global (42 tareas) | 34/42 (81,0%) | 37/42 (88,1%) | +7,1 pp |
| Matematicas (12 tareas) | 10/12 (83,3%) | 12/12 (100,0%) | +16,7 pp |
| Codigo (10 tareas) | 4/10 (40,0%) | 6/10 (60,0%) | +20,0 pp |
| Ciclos de repeticion / alucinaciones | 0,0% / 0 | 0,0% / 0 | -55,4% en tokens de pensamiento (rep_04) |
| Contexto maximo en 8 GB | 4.096 tokens | 524.288 tokens | 128x |
| Restauracion de sesion en frio | Reprefill completo (~4,15 h a 512K) | 85,5 ms (10K) / 2,81 s (512K) | 5.320x mas rapido |

Matriz de presets:

| Preset | Stack | TG medio (pico) | Global (42) | Math | Code | Hallu | Repeat | Ciclos |
|---|---|---|---|---|---|---|---|---|
| q4_looped (por defecto) | Q4_K_M-LCO + spsa_v1 (34L) + Hard EE | 10,95 t/s (12,5+) | 37/42 (88,1%) | 12/12 | 6/10 | 11/12 (0 hallu) | 8/8 | 0,0% |
| q4_looped_512k | + --kvq + NVMe Tier 2 | 1,8-2,9 t/s (10-32K) / 0,9-1,3 t/s (512K) | 512.006 tokens (7,09 GiB pico) | 12/12 | 3/10 | 12/12 (0 hallu) | 8/8 | 0,0% |
| q4_looped_fast | + CUDA-Graph Hard EE (cos=0,555, 60,3% skip) | 10,91-11,58 t/s (13,32) | 35/42 (83,3%) | 12/12 | 4/10 | 11/12 (0 hallu) | 8/8 | 0,0% |
| q8_looped | Q8_0-LCO + spsa_v1 + Hard EE | 3,13 t/s (3,39) | 2/4 hard s | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden al conjunto de verificacion propio del autor.

## Requisitos de hardware

- VRAM/RAM estimada: el stack opera en 8 GB de RAM compartida (Jetson Orin Nano Super), con un pico de 7,09 GiB en modo 512K y 6,63 GiB en la prueba NIAH de 512K.
- GPU recomendadas: NVIDIA Jetson Orin Nano Super (8 GB) es el objetivo declarado; no se especifican otras GPU.
- GPU de consumo: el stack esta disenado especificamente para la Jetson Orin Nano Super; no hay datos sobre compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: motor parcheado `llama.cpp-omni` (con soporte para `LLAMA_WSP_F16_OVERLAY`, `LLAMA_WSP_DELTA`, `LLAMA_MOE_PREWARM`); los GGUF base son compatibles con llama.cpp estandar.
- Almacenamiento: se requiere NVMe para el Tier 2 de cache KV en modo 512K.
- Latencia y throughput: 10,5-13,3 tok/s en modo por defecto; 1,8-2,9 tok/s en contexto de 10-32K y 0,9-1,3 tok/s a 512K; recarga de sesion de 85,5 ms (10K) y 2,81 s (512K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base OpenBMB) | 15B total / 2,5B activos | 4.096 tokens en Jetson (segun el autor) | Apache-2.0 | Hugging Face (openbmb) | Punto de partida sin adaptadores |
| MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters (este repo) | 15B total / 2,5B activos | 524.288 tokens | Apache-2.0 | Hugging Face (punal100) | Stack de adaptadores para Jetson |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El checkpoint RLVR esta marcado como "Research" y su licencia no es Apache-2.0 pura; revisar antes de uso comercial.
- Los benchmarks provienen de un conjunto propio de 42 tareas del autor, no de evaluaciones estandarizadas; la comparabilidad con otros modelos es limitada.
- El rendimiento esta medido exclusivamente en Jetson Orin Nano Super con MAXN_SUPER; no hay datos de otras plataformas.
- El modo 512K reduce drasticamente el throughput (0,9-1,3 tok/s) y requiere NVMe.
- El delta `wsp_03_shexp65.wspbin` no debe aplicarse sobre Q4; solo en Q8.
- El preset `q4_looped_fast` sacrifica precision (83,3% frente a 88,1%) a cambio de velocidad.
- Riesgo de alucinacion: el autor reporta 0 alucinaciones en su conjunto, pero no hay evaluacion independiente.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB; los artefactos son binarios propietarios del motor parcheado y requieren el fork `llama.cpp-omni` para funcionar.
- La fecha de creacion (2026-12-05) es posterior a la actual; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/punal100/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters
- Repositorio GitHub (motor, scripts, entrenadores y benchmarks): https://github.com/punal100/MiniCPM5-Jetson-Orin-Looped-512K
- Pesos base oficiales OpenBMB (GGUF Q4_K_M-LCO): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
