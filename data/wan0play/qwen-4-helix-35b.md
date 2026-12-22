# Wan0play/Qwen-4-Helix-35B

## Resumen

El modelo `Wan0play/Qwen-4-Helix-35B` es un checkpoint publicado en Hugging Face por el autor `irasalsabila`, etiquetado como `helix-chimera-32b-a3b` y descrito por su model card como un motor de razonamiento MoE de 32,4B con aproximadamente 3B de parámetros activos, orientado a tareas de codificación, agentes de escritorio y control por visión. La model card lo presenta integrado con un entorno de escritorio llamado Argus, con decodificación especulativa y ventanas de contexto elásticas de hasta 2 millones de tokens. Los metadatos del Hub indican pesos totales de 20.989.018.112 parámetros y un tamaño de repositorio de 96,3 GB, con licencia Apache 2.0 y soporte exclusivo para inglés. No se dispone de información sobre datos de entrenamiento más allá de las referencias a la arquitectura y al sistema de memoria fuera de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con enrutado selectivo (`helix-chimera-32b-a3b`) |
| Parametros totales | 20.989.018.112 segun metadatos del Hub; la model card declara 32,42B de nucleo mas 20,48B de tabla de memoria Q8_0 en NVMe (52,90B en total) |
| Parametros activos | aproximadamente 3B |
| Longitud de contexto | hasta 2.000.000 de tokens en modo elastico; 128K en Tier-0 residente en VRAM |
| Tipos de cuantizacion | Q8_0 para la tabla de memoria PLE; KV `k8v4` con mascara 0x223; no se detallan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE derivada de `Helix-Chimera-29B-A3B`, renombrada a `Helix-Chimera-32B-A3B` por el uso de un nucleo de 32,42B con aproximadamente 3B activos. El enrutado se guia por sensibilidad: se retienen 9.408 de 10.240 expertos enrutados y se conservan los 14 niveles criticos de Hessian con 256/256 expertos en `CSQ556`. Adicionalmente, se emplea una tabla de memoria de 20,48B en formato Q8_0 sobre NVMe, lo que da un total de 52,90B de parametros. La decodificacion especulativa se implementa con `RadixArk` `DFlash2` y `MoE-Union 4/7/0.08`, con prefill de 1.612-1.647 tok/s y reutilizacion de KV de herramientas del 97-99%.

No se detallan en la informacion proporcionada los datos de entrenamiento, el numero de tokens del dataset, la composicion del corpus ni si se aplicaron tecnicas como RLHF o DPO. Las referencias disponibles se centran en el sistema de inferencia y en el entorno Argus, no en el proceso de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento gestionado por etiquetas think.
- Capacidades de codificacion evaluadas en el conjunto Hard Fluid-IQ: 4/4 en tareas de codigo y 4/4 en matematicas.
- Control de escritorio y agentes de ordenador (`computer-use`, `desktop-agent`) con acciones de pantalla, anotacion y control completo de aplicaciones no protegidas.
- Decodificacion especulativa (`speculative-decoding`) y contexto largo de hasta 2M de tokens.
- Soporte de function calling y reutilizacion de KV de herramientas del 97-99%.
- Capacidades de vision para grounding visual, con cascada de tres niveles (parches en cache, OCR local y modelos `GroundGUI-8B` / `Qwen4-VL`).
- Modo de pensamiento con rewind de ramas muertas en 9,6 ms mediante `ThoughtGuard`.
- Capacidades de edicion de video con BS.1770 LUFS y perfiles de color Log.

## Casos de uso

- Asistencia de codificacion en tiempo real: integrado en el entorno Argus, el modelo sugiere y corrige codigo mientras el desarrollador escribe, gracias a la decodificacion especulativa y al modo de pensamiento que reenruta ramas muertas en 9,6 ms.
- Edicion de video con color grading: el modelo participa en el flujo de edicion de Argus Cinema, aplicando perfiles Log y midiendo el audio con BS.1770 LUFS.
- Control de escritorio automatizado: mediante las funciones `screen_control`, `screen_action` y `screen_annotate`, el modelo puede operar aplicaciones de escritorio no protegidas con un HUD transparente y deteccion de bucles.
- Atencion al cliente en ingles: con ventanas de contexto de 128K en Tier-0 y hasta 2M en modo elastico, el modelo gestiona conversaciones multisession.
- Generacion de codigo en pipelines de CI/CD: soporta tool calling y reutilizacion de KV del 97-99%, lo que reduce la latencia en bucles de herramientas.
- Analisis de documentos largos: con 2M de tokens de contexto elastico, el modelo puede procesar manuales tecnicos y documentos extensos en ingles.
- Depuracion de razonamiento circular: el sistema `ThoughtGuard` detecta espirales de hedging y reenruta ramas muertas antes de que se produzcan truncamientos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Hard Fluid-IQ (`v3_24hard`) | 23/24 (95,83%) | 4/4 ARC Spatial, 4/4 Hard Coding, 4/4 Unseen, 4/4 Math, 4/4 Interactive, 3/4 Deep Memory |
| Standard Workstation (`v2_44tasks`) | 41/44 (93,18%) | 100% tests deterministas, 0 truncamientos |
| Anti-Hallucination & Exact-Edit (14 tareas) | 13/14 (92,9%) | 6/6 Hallucination, 3/3 Coding, 2/2 Loop |
| Velocidad de decodificacion (Codigo / Prosa / Prosa 28K) | 105-118 / 67-70 / 77,6 tok/s | En Intel Arc Pro B60 de 24 GiB |
| Prefill y reutilizacion de KV | 1.612-1.647 tok/s · 97-99% | Tabla PLE Q8_0 en NVMe |
| Huella VRAM en B60 | 22,12-22,58 GiB | Incluye KV, con 128K en Tier-0 |

Los datos anteriores provienen de la model card del autor y no de una evaluacion independiente. No se han publicado resultados de benchmarks externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,12-22,58 GiB en Intel Arc Pro B60, con 0 MiB de GPU para la tabla de memoria PLE Q8_0 en NVMe.
- GPU recomendadas: Intel Arc Pro B60 de 24 GiB para el modo completo; la model card menciona kernels SYCL y Battlemage. No se detallan requisitos para A100, H100 o RTX 4090.
- Opciones de despliegue: motor propietario `helix-engine.exe` con backend SYCL para Intel Arc; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El repositorio incluye formato GGUF, pero no se detalla el runtime asociado.
- Latencia y throughput: decodificacion de 105-118 tok/s en codigo y 67-70 tok/s en prosa; prefill de 1.612-1.647 tok/s; rewind de pensamientos en 9,6 ms.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La unica referencia interna es la version anterior `Helix-Chimera-29B-A3B`, que la model card compara con el modelo actual.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se declara soporte multilingue.
- Los pesos y las metricas proceden de la model card del autor; los resultados de Hard Fluid-IQ y Standard Workstation no estan verificados de forma independiente.
- El despliegue esta ligado a `helix-engine.exe` y a kernels SYCL para Intel Arc, lo que limita su portabilidad a otras GPU.
- Las capacidades de control de escritorio (`screen_control`, `screen_action`) implican riesgos de seguridad; la model card menciona bloqueos de ventanas protegidas y aprobaciones, pero no se detalla la robustez frente a ataques.
- El riesgo de alucinacion se mitiga con el conjunto de 14 tareas anti-hallucination, pero no se elimina.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan las condiciones de atribucion ni las dependencias del runtime.
- La ventana de contexto de 2M de tokens es elastica y depende de memoria NVMe; en configuraciones de hardware menores puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/irasalsabila/Qwen-4-Helix-35B
- Release Notes: ./RELEASE_NOTES.md
- Guia visual PDF: ./docs/Qwen_4_Helix_35B_Visual_Guide.pdf
- Referencia tecnica: ./argus/ARGUS_TECHNICAL_REFERENCE.md
- Benchmark Suite: ./benchmarks/Benchmarks.md
- YouTube: https://www.youtube.com/@UnbiasedByDefault
