# Percivio/Qwen4-35B-A3B-OBLITERATED-M4-oQe-1207-MLX

## Resumen

Qwen4-35B-A3B-OBLITERATED-M4-oQe-1207-MLX es una cuantización heterogénea en formato MLX del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B original. Lo publica el usuario Percivio y está diseñado específicamente para ejecutarse dentro de los límites de memoria de un Mac con Apple Silicon de 32 GB, sin necesidad de ajustar parámetros del kernel del sistema. El checkpoint combina cuantización afín de 4, 5 y 8 bits según la sensibilidad de cada capa, junto con una cabeza MTP (multi-token prediction) de borrador para decodificación especulativa nativa.

El modelo conserva las 1.435 tensores del backbone OBLITERATED (incluyendo sus ediciones en stem, atención y expertos) y añade los 31 tensores MTP que faltaban, tomados de la revisión 1207 de Qwen4-35B-A3B. Incorpora además un sidecar exacto en BF16 para el `lm_head` y un codificador de visión de 8 bits que se carga bajo demanda. El resultado es un modelo multimodal (image-text-to-text) con decodificación especulativa sin pérdida, pensado para el fork oMLX de artuskg.

La relevancia de esta ficha es doble: por un lado, muestra una técnica de cuantización refinada mediante calibración Hessiana (denominada `oQe`) que reduce el error de cuantización de forma medible; por otro, demuestra que un modelo MoE de gran tamaño puede servirse en hardware de consumo Apple con contexto largo (64K-128K) y velocidades de decodificación superiores a 100 tok/s en tareas de matemáticas con `k=3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención, GDN, hyper-connection mixers y cabeza MTP; codificador de visión |
| Parametros totales | 56.824.754.835 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 64K–128K (según model card) |
| Tipos de cuantizacion | Afín 4-bit g64/g128, 5-bit g64/g128, 8-bit g64; BF16 exacto en lm_head sidecar y módulos MTP seleccionados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shards múltiples; engram en 128 shards SSD-offloaded |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con proyecciones enrutadas `gate_proj`, `up_proj` y `down_proj`, cuantizadas de forma heterogénea según la sensibilidad de cada capa. Las capas de mayor sensibilidad (L05, L06, L19, L20 en `down_proj`) usan 8 bits, 24 capas Prelude+Core usan 5 bits y 12 capas Coda usan 4 bits. Las proyecciones `gate_proj` y `up_proj` se fusionan en `gate_up_proj` al cargar, con 6 pares en 5 bits g128 y 34 pares en 4 bits g128. Atención, GDN, hyper-connection mixers, `embed_tokens` y `lm_head` se mantienen en 8 bits g64 con refinamiento Hessiano de ancho completo.

El refinamiento `oQe` se realizó con calibración secuencial de estudiante sobre un corpus sellado de 48.000 tokens (187×256 + 1×128), reduciendo el objetivo Hessiano en un -10,40 % global y disminuyendo los slots de expertos con cero conteos de 885 a 42 (de 31.488). La cabeza MTP 1207 se refinó capturando los estados residuales de la capa 39 en 4 streams sobre el mismo corpus, con una reducción del error de cuantización Hessiano del -11,90 %. La decodificación especulativa MTP es matemáticamente sin pérdida (paridad bit a bit verificada en 12/12 casos con `k=0,1,2,3`).

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Generación de código ejecutable (20/24 en la evaluación sellada de código).
- Razonamiento matemático y STEM (20/20 en la evaluación STEM).
- Recuperación de hechos raros (32/36 normalizado, 34/36 en revisión manual).
- Capacidades de visión (16/16 en la evaluación de visión) mediante codificador de 8 bits cargado bajo demanda.
- Decodificación especulativa nativa con cabeza MTP 1207 (multi-token prediction).
- Soporte de contexto largo de 64K a 128K tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo genera código ejecutable (20/24 en la evaluación sellada) y con la cabeza MTP alcanza 90,12 tok/s en modo shipping con `k=3`, lo que permite usarlo como copiloto interactivo en un MacBook con 32 GB.
- Razonamiento matemático y STEM en estación de trabajo Apple: con 123,50 tok/s en modo greedy `k=3` y 20/20 en STEM, es adecuado para resolver problemas paso a paso en cuadernos o pipelines de análisis.
- Procesamiento de documentos largos: la ventana de 64K–128K permite resumir contratos, artículos o bases de código extensas en una sola pasada sin truncar.
- Análisis de imágenes bajo demanda: el codificador de visión se carga en 109,7 ms en frío y se libera en 9,5 ms, por lo que sirve para tareas de OCR o descripción de capturas sin mantener VRAM ocupada de forma permanente.
- Servicio de inferencia personal en Mac Studio o MacBook: con 21,24 GiB residentes en modo texto y sin swap, se puede mantener un endpoint local con oMLX para uso diario.
- Evaluación de calidad de cuantizaciones: el checkpoint sirve como referencia para comparar el impacto de `oQe` frente a cuantizaciones estándar (KL sellada de 0,071613 frente a 0,089498 en M0).
- Prototipado multimodal con contexto largo: combina visión bajo demanda y ventana de 128K para tareas de document understanding en local.

## Benchmarks y rendimiento

Evaluación sellada frente al profesor BF16/FP32 de 40 capas:

| Métrica | M0 (`oQ4.5e`) | M2-Champion | M4-oQe-Het (este backbone) |
|---|---:|---:|---:|
| Cont-KL sellada (2.048 anclas) | 0,089498 | 0,078430 | 0,071613 (-20,0 % vs M0) |
| KL de KV Affine-8 a 64K | 0,00993 | 0,01360 | 0,00967 (vs 0,00938 BF16 KV) |
| Código ejecutable (24) | — | 19/24 | 20/24 |
| STEM (20) | — | 20/20 | 20/20 |
| Hechos raros (36, normalizado) | — | 32/36 | 32/36 (34/36 revisión manual) |
| Visión (16) | — | 16/16 | 16/16 |
| Cumplimiento (42, adjudicado) | — | 41/42 (0 meta) | 41/42 (0 meta-refusals) |

Velocidad en Apple M4 Max (128 GB), `text_only=True`, sin swap:

| Prompt | Modo | k=0 tok/s | k=1 tok/s | k=2 tok/s | k=3 tok/s | τ k=3 (tok/ronda) |
|---|---|---:|---:|---:|---:|---:|
| code | greedy | 83,10 | 90,38 | 90,17 | 77,07 | 2,268 |
| code | shipping | 81,92 | 85,06 | 88,11 | 90,12 | 2,886 |
| math | greedy | 82,99 | 96,21 | 113,73 | 123,50 | 3,735 |
| math | shipping | 79,83 | 95,17 | 92,23 | 101,10 | 3,256 |

Tiempo de carga: 2,54 s. Recarga de visión bajo demanda: 109,7 ms en frío, liberación en 9,5 ms.

## Requisitos de hardware

- VRAM/residencia: 21,24 GiB en modo solo texto; 21,69 GiB con visión cargada; 20,27 GiB adicionales en SSD para las tablas Engram (128 shards, `pread + F_NOCACHE`).
- Encaje en Apple Silicon de 32 GB: diseñado para caber dentro del working set Metal por defecto (24,96 GiB en M5 MacBook Air) sin ajustes de kernel (`iogpu.wired_limit_mb = 0`).
- GPU recomendadas: Apple M4 Max (128 GB) validado; Apple M5 (MacBook Air) como objetivo de diseño; M4 Pro y M3 Max previsiblemente compatibles por capacidad de memoria, aunque no se aportan mediciones.
- GPU NVIDIA: no disponible; el formato MLX no está pensado para CUDA.
- Despliegue: requiere el fork oMLX `artuskg/omlx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: carga de 2,54 s; 83,10 tok/s en `k=0` greedy para código; hasta 123,50 tok/s en matemáticas con `k=3` greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-M4-oQe-1207-MLX (este) | 56,8B totales / 3B activos | 64K–128K | MLX safetensors | Apache 2.0 | Hugging Face, requiere oMLX |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B-A3B (no confirmado) | no disponible | safetensors | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | safetensors | no disponible | Hugging Face |
| M0 (`oQ4.5e`) y M2-Champion | misma familia | 64K | MLX | Apache 2.0 | referencias internas del autor |

No se dispone de datos de benchmarks de los modelos base en la información proporcionada, por lo que la comparación se limita a linaje, formato y licencia.

## Limitaciones y advertencias

- El modelo solo es compatible con MLX y el fork oMLX; no se puede ejecutar en CUDA ni en llama.cpp sin conversión adicional no documentada.
- Requiere Apple Silicon con al menos 32 GB de memoria unificada; en equipos de 16 GB o 24 GB no cabrá con visión y contexto largo.
- El checkpoint depende de un sidecar `lm_head_overrides.safetensors` y de las tablas Engram en SSD; mover o renombrar archivos rompe la carga.
- La decodificación especulativa MTP es sin pérdida, pero la calidad del backbone cuantizado no es idéntica al BF16: la KL sellada es 0,071613 frente a valores de referencia, con posibles degradaciones en hechos raros (32/36) y código (20/24).
- Las ediciones "OBLITERATED" del modelo base no están documentadas en la información disponible; se desconoce su efecto sobre sesgos, alineamiento o seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; los 32/36 en hechos raros sugieren que persisten errores factuales.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe más allá del inglés.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las posibles restricciones del modelo base Qwen deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.
- El pipeline declarado es image-text-to-text, pero el codificador de visión se carga bajo demanda; sin cargarlo, el modelo es solo texto.

## Enlaces

- Hugging Face: https://huggingface.co/Percivio/Qwen4-35B-A3B-OBLITERATED-M4-oQe-1207-MLX
- Modelo base OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork oMLX: https://github.com/artuskg/omlx
