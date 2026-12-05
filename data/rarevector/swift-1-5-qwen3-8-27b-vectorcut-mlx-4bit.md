# rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit

## Resumen

Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Swift-1.5-Qwen3.8-27B-VectorCut-BF16, publicado por rarevector (Rare Vector Labs). Se construye sobre Qwen3.8-27B de Qwen (Apache 2.0) y aplica el pipeline propio "VectorCut", una ablacion quirurgica que modifica 105 tensores de la MLP con compuerta (gated MLP) para producir una variante sin censura, preservando intactos los 333 tensores de vision y los 15 tensores del cabezal MTP (multi-token prediction).

El modelo resuelve un problema concreto del ecosistema Apple Silicon: muchas cuantizaciones de modelos sin censura degradan o eliminan accidentalmente el cabezal MTP (que acelera la decodificacion) y el codificador de vision. Esta version mantiene ambos en BF16 y ofrece un peso compacto de aproximadamente 15 GB con 4,695 bits por peso (group_size=64), lo que permite ejecutar un VLM de 27.781 millones de parametros en Macs con memoria unificada generosa.

Es relevante por su combinacion de tres factores poco frecuentes: capacidades de vision preservadas tras la cuantizacion, decodificacion acelerada por MTP y una licencia propia (Swift Open License 1.0) que se aparta de las licencias permisivas habituales, lo que obliga a revisar condiciones antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.8-27B, con cabezal MTP y codificador de vision |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks del autor llegan a prefill de 65.536 tokens |
| Tipos de cuantizacion | MLX 4-bit (4,695 bpw, group_size=64); la familia incluye 6-bit, 8-bit y BF16 |
| Idiomas soportados | Multilingue: en, zh, ja, ko, pt, ru, ar, fr, de, es |
| Licencia | Swift Open License 1.0 (derivada de Qwen3.8-27B, Apache 2.0) |
| Formato de pesos | MLX safetensors (libreria mlx) |
| Tamano del repo | 33,6 GB |
| Pipeline | image-text-to-text |
| Vision | 333 tensores en BF16 (preservados) |
| MTP | 15 tensores preservados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer denso de aproximadamente 27,8 mil millones de parametros con atencion estandar y un codificador de vision para entrada image-text-to-text. Sobre esa base, Rare Vector Labs aplica "VectorCut", una ablacion quirurgica que modifica 105 tensores de la gated MLP para eliminar comportamientos de rechazo o censura. La auditoria SHA-256 del autor contra el modelo upstream ukisai/Swift-1.5-Qwen3.8-27b confirma 1.199 tensores totales, 333 tensores de vision identicos, 15 tensores MTP identicos y cero tensores protegidos alterados.

La innovacion tecnica principal no esta en el entrenamiento (no se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible), sino en el proceso de cuantizacion: se preserva el cabezal MTP intacto para mantener la decodificacion especulativa nativa y se mantiene el codificador de vision en BF16, evitando la degradacion tipica de las cuantizaciones agresivas. El resultado es una build MLX de 4 bits que conserva velocidad y capacidades visuales.

## Capacidades

- Generacion de texto conversacional multi-turno en diez idiomas (en, zh, ja, ko, pt, ru, ar, fr, de, es).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) con codificador de vision preservado en BF16.
- Razonamiento y generacion de codigo, heredados de la base Qwen3.8-27B (los benchmarks del autor usan contexto de codigo Python).
- Decodificacion acelerada mediante el cabezal MTP preservado, con soporte nativo en oMLX.
- Modo sin censura: la ablacion VectorCut reduce los rechazos del modelo base.
- Soporte de tool calling y function calling: no confirmado de forma explicita en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas de forma explicita en la informacion disponible.
- Procesamiento de contexto largo: los benchmarks alcanzan prefill de 65.536 tokens, aunque la ventana nominal no se declara.

## Casos de uso

- Asistencia de codigo en local sobre Mac: con contexto de hasta decenas de miles de tokens y throughput de generacion de 92-201 tok/s en un M5 Ultra, el modelo puede gestionar revisiones de repositorios y generacion de funciones Python sin salir del equipo.
- Analisis de documentos con imagenes: al conservar el codificador de vision en BF16, es adecuado para extraer informacion de capturas, diagramas o PDFs renderizados combinados con texto.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de la ablacion VectorCut sobre el comportamiento de rechazo manteniendo el resto de capacidades intactas.
- Prototipado de asistentes multilingues: cubre diez idiomas, lo que permite construir demos de atencion al cliente o traduccion asistida en una sola maquina.
- Despliegue en estaciones de trabajo Apple Silicon: con ~15 GB de pesos y picos de 18-24 GB de memoria MLX segun contexto, cabe en Macs con 32 GB o mas de memoria unificada.
- Servicio con batching continuo: el benchmark del autor muestra batching continuo hasta 4 peticiones con speedup de 1,42x en TG, apto para pequenos servicios internos.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad entre 4, 6 y 8 bits en el mismo modelo.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son de rendimiento de inferencia en oMLX sobre un M5 Ultra de 256 GB, con el modelo Swift-1.5-Qwen3.8-27B-VectorCut-oQ4e-mtp:

| Test (prefill/generacion) | TTFT (ms) | TPOT (ms) | PP tok/s | TG tok/s | E2E (s) | Pico MLX |
|---|---|---|---|---|---|---|
| PP1024 / TG128 | 782,9 | 9,10 | 1307,9 | 110,7 | 1,945 | 18,16 GB |
| PP4096 / TG128 | 2646,5 | 10,58 | 1547,7 | 95,2 | 3,996 | 19,20 GB |
| PP16384 / TG128 | 11079,4 | 10,35 | 1478,8 | 97,4 | 12,406 | 20,07 GB |
| PP32768 / TG128 | 23601,3 | 5,00 | 1388,4 | 201,7 | 24,253 | 21,23 GB |
| PP65536 / TG128 | 54639,9 | 10,86 | 1199,4 | 92,8 | 56,057 | 23,61 GB |

Batching continuo (PP1024 / TG128):

| Batch | TG tok/s | Speedup | PP tok/s | PP tok/s por peticion | TTFT (ms) | E2E (s) |
|---|---|---|---|---|---|---|
| 1x | 110,7 | 1,00x | 1307,9 | 1307,9 | 782,9 | 1,945 |
| 2x | 93,6 | 0,85x | 1361,4 | 680,7 | 1483,1 | 4,207 |
| 4x | 157,7 | 1,42x | 1371,8 | 342,9 | 2562,6 | 6,168 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 15 GB de pesos en 4 bits; pico medido de 18,16 GB con contexto de 1.024 tokens y 23,61 GB con 65.536 tokens.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor reporta pruebas en un M5 Ultra de 256 GB. Se recomienda un minimo de 32 GB de memoria unificada para margen con contexto largo.
- GPU dedicadas: no es el objetivo de esta build MLX; para NVIDIA convendria usar el maestro BF16 o una cuantizacion GGUF/AWQ equivalente (no disponible en la informacion).
- Despliegue: libreria MLX y motor oMLX (https://github.com/jundot/omlx). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta build.
- Latencia y throughput: TTFT de 783 ms con prefill de 1.024 tokens; generacion de 92-201 tok/s en single request; batching continuo hasta 4 peticiones con 1,42x de speedup en TG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Vision | MTP | Licencia |
|---|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit | 27,78 B | No declarado (hasta 65.536 en benchmarks) | MLX 4-bit (~15 GB) | Si, BF16 | Si, preservado | Swift Open License 1.0 |
| Swift-1.5-Qwen3.8-27B-VectorCut-BF16 (mismo autor) | 27,78 B | No declarado | BF16 (~55 GB) | Si | Si | Swift Open License 1.0 |
| Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit (mismo autor) | 27,78 B | No declarado | MLX 8-bit (~28 GB) | Si, BF16 | Si | Swift Open License 1.0 |
| Qwen3.8-27B (base upstream) | ~27,8 B | No disponible | Safetensors BF16 | Si | No disponible | Apache 2.0 |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion VectorCut elimina mecanismos de rechazo; el modelo puede generar contenido sensible sin filtros, lo que exige politicas de uso y moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de 27 B; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La ventana de contexto nominal no se declara; los benchmarks llegan a 65.536 tokens de prefill, pero no se garantiza ese limite como contexto efectivo.
- Licencia Swift Open License 1.0: no es una licencia permisiva estandar; es obligatorio revisar LICENSE y NOTICE antes de cualquier uso comercial. La base Qwen3.8-27B es Apache 2.0, pero la obra derivada impone condiciones adicionales.
- Build especifica para Apple Silicon (MLX); no es portable a CUDA sin reconvertir pesos.
- El modelo esta pensado para oMLX; otros motores MLX pueden no aprovechar el cabezal MTP preservado.
- Solo 167 descargas y 0 likes en el momento de la ficha: ecosistema de validacion muy limitado, sin evaluaciones independientes conocidas.
- Fecha de creacion del repositorio (2026-11-26) posterior a la mayoria de referencias publicas; conviene verificar la procedencia del modelo base upstream ukisai/Swift-1.5-Qwen3.8-27b.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit
- Modelo base BF16: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-BF16
- Variante MLX 8-bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-6bit
- Repositorio upstream citado por el autor: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor oMLX: https://github.com/jundot/omlx
- Pagina del autor en Hugging Face: https://huggingface.co/RareVector
- Apoyo al autor: https://ko-fi.com/rarevector
