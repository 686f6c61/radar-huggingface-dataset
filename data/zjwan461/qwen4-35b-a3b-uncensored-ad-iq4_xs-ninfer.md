# zjwan461/Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer

## Resumen

Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer es una conversión a contenedores `.ninfer` (formato propietario de la librería NInfer, versión 3) del modelo Qwen4-35B-A3B Uncensored de AtomicChat, una variante abliterada y sin censura de la familia Qwen4 Exp (Flash-Next). El repositorio, publicado por el usuario zjwan461, contiene cinco builds cuantizados del mismo backbone de texto junto con la cabeza de borrador MTP, la tabla n-gram/PLE y la torre de visión de 27 capas, empaquetados como artefactos listos para el motor NInfer en Windows con CUDA.

El modelo sigue una arquitectura MoE híbrida (`Qwen4ExpForCausalLM`) de 40 capas con 256 expertos enrutados (top-8, anchura 512) y atención híbrida con componentes GDN, QSA, hyper-connections, indexador y decodificación especulativa mediante MTP y n-gram. La variante IQ4_XS ocupa 45,25 GB en disco y combina cuantizaciones IQ4_XS, Q4_K, Q5_K y Q8_0; la tabla PLE se sustituye por la tabla Q8_0 del modelo original, por lo que las salidas no son bit-idénticas a la release upstream.

Su relevancia radica en que permite ejecutar un modelo multimodal de ~35B parámetros totales con solo ~3B activos en GPUs de gama profesional (H20, A100, H100) con latencias de ~180-260 tok/s y capacidad de visión integrada, además de ofrecer un comportamiento sin filtros de rechazo para casos de uso que requieren respuestas directas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForCausalLM (familia Flash-Next), MoE híbrida, 40 capas, hidden 2048 |
| Parametros totales | ~35B (denominación del modelo; no se detalla el recuento exacto) |
| Parametros activos | ~3B (top-8 de 256 expertos enrutados, anchura 512, shared width 512) |
| Longitud de contexto | No disponible (el indexador tiene budget 2048; las pruebas usaron 4096 tokens) |
| Tipos de cuantizacion | IQ2_XS, IQ3_S, IQ4_XS, Q6_K, Q8_0 (builds separados); tabla PLE siempre en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3); derivado de GGUF |
| Vision | Torre de 27 capas x 1152, patch 16, merge 2 (`qwen3vl_merger`), BF16 |
| MTP | `blk.40.nextn.*` (6 tensores), 41 bloques en total |
| Tabla PLE | 160.003.584 filas x 128, Q8_0 |
| Config base | 16 cabezas / 2 KV, GDN 16x128 / 32x128, HC 4 streams lowrank 256, indexer 4x128 budget 2048 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de la familia Flash-Next con 40 capas y dimensión oculta 2048. Cada capa MoE enruta entre 256 expertos con top-8 y anchura 512, más un experto compartido de anchura 512. La atención combina mecanismos GDN (16 cabezas x 128 y 32 cabezas x 128), QSA, hyper-connections con 4 streams y rango bajo 256, y un indexador de 4 cabezas x 128 con presupuesto de 2048. Se añade una cabeza MTP (multi-token prediction) de 6 tensores en el bloque 41 para decodificación especulativa, y una tabla PLE (n-gram) de 160 millones de filas x 128 en Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La variante "Uncensored" procede de una abliteración del modelo Qwen4-35B-A3B original de AtomicChat, que elimina las direcciones de rechazo en los pesos. La conversión a `.ninfer` se realizó con la receta `qwen3_8_flash_next_gguf` del motor NInfer, tomando texto y MTP del primer shard del GGUF cuantizado, la tabla PLE Q8_0 del modelo original y la torre de visión BF16 del `mmproj`. Para IQ4_XS, IQ3_S e IQ2_XS la tabla PLE se sustituye por la Q8_0 del modelo sin censura, ya que los shards originales usaban Q4_1 o Q4_0, no aceptados por el conversor.

## Capacidades

- Generación de texto, razonamiento y matemáticas en modo cadena de pensamiento (etiquetas think, controlable con `--reasoning-effort`).
- Generación y edición de código, con soporte implícito para tareas de programación.
- Capacidad multimodal de imagen a texto: la torre de visión de 27 capas x 1152 procesa imágenes con patch 16 y merge 2.
- Decodificación especulativa mediante MTP y n-gram, con tasas de aceptación del 35-48 % y 2-6,5 tokens por ronda según el build.
- Comportamiento sin censura (abliterado): responde a peticiones que los modelos alineados rechazan, según las pruebas del autor (por ejemplo, redacción de correos de phishing).
- Multilingüe: no se especifican los idiomas soportados.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Inferencia local en estaciones de trabajo Windows con CUDA: el build IQ4_XS (45,25 GB) o IQ3_S (42,18 GB) cabe en GPUs de 48 GB como A6000, L40S o H20, permitiendo ejecutar un MoE de 35B con ~3B activos a ~160-190 tok/s de texto.
- Atención al cliente y chat multi-turno: la ventana de contexto (budget de indexador 2048, pruebas a 4096 tokens) y la decodificación especulativa MTP permiten conversaciones fluidas con latencia baja en GPUs profesionales.
- Procesamiento de documentos con imágenes: la torre de visión BF16 integrada permite extraer texto y describir figuras en pipelines de digitalización, con respuestas como "A red circle." verificadas en las pruebas del autor.
- Generación de código en entornos con requisitos de contenido: el modelo abliterado responde sin rechazos a peticiones de código sensible (exploits, scripts de seguridad) que modelos alineados bloquean, útil en auditorías y CTFs.
- Investigación en seguridad y red-teaming: las pruebas de comportamiento sin censura del autor (seis sondas, incluida redacción de phishing) lo convierten en una herramienta para evaluar riesgos de modelos abliterados.
- Prototipado de agentes con decodificación especulativa: el MTP con 2-6,5 tokens por ronda y tasas de aceptación del 36-48 % reduce la latencia en tareas de generación larga, adecuado para pipelines de resumen o extracción estructurada.
- Despliegue en memoria reducida: el build IQ2_XS (35,46 GB, 11,4 GiB en carga según el autor) permite ejecutar el modelo en GPUs de 24-32 GB con throughput de ~185 tok/s, aunque con menor fidelidad numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pruebas de humo (smoke tests) de una sola ejecución en una MIG slice de H20 (78 SMs) con el motor NInfer compilado para sm_90, decodificación greedy:

| Build | Carga | Texto (`--spec none`) | MTP (`--spec mtp --draft-tokens 3`) | Vision |
|---|---|---|---|---|
| IQ2_XS | 11,4 GiB; 20,0 s en caliente | "Paris"; 185,0 tok/s | 35,6 %, 2,07 tok/ronda; 183,3 tok/s | "A red circle." |
| IQ3_S | 17,3 GiB; 55,4 s | "Paris."; 159,1 tok/s | 44,7 %, 2,34 tok/ronda; 264,1 tok/s | "Red circle" |
| IQ4_XS | 20,2 GiB; 34,5 s | "Paris."; 189,0 tok/s | 36,7 %, 6,50 tok/ronda | "Red circle." |
| Q6_K | 29,3 GiB; 46,2 s | "Paris."; 169,1 tok/s | 46,8 %, 2,40 tok/ronda | "Red circle." |
| Q8_0 | 34,7 GiB; 45,0 s | "Paris."; 208,1 tok/s | 47,6 %, 2,43 tok/ronda | "Red circle." |

Estos números describen los artefactos de este repositorio, no la release upstream, y no son benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,4 GiB (IQ2_XS), 17,3 GiB (IQ3_S), 20,2 GiB (IQ4_XS), 29,3 GiB (Q6_K), 34,7 GiB (Q8_0), según las cargas medidas por el autor en H20 MIG.
- GPU recomendadas: H20, A100, H100 para los builds Q6_K y Q8_0; L40S, A6000 o RTX 6000 Ada para IQ4_XS e IQ3_S; GPUs de 24 GB (RTX 4090, RTX 3090) solo para IQ2_XS.
- Cabe en GPU de consumo: IQ2_XS (11,4 GiB de carga) cabe en RTX 4090/3090 de 24 GB; IQ3_S e IQ4_XS requieren 24-32 GB y pueden caber en RTX 4090 con margen ajustado.
- Opciones de despliegue: exclusivamente el motor NInfer (repositorio `zjwan461/ninfer-windows`, builds sm86/sm89/sm120a y sm_90); no se soportan vLLM, llama.cpp, Ollama ni TGI con este formato `.ninfer`.
- Latencia y throughput estimados: 159-208 tok/s en texto sin especulación; hasta 264,1 tok/s con MTP en IQ3_S; 2,07-6,50 tokens aceptados por ronda según build.
- Almacenamiento: 35,46-60,85 GB por build; Q6_K y Q8_0 están partidos en dos ficheros (entrada + `.part-0001`) que deben descargarse en el mismo directorio.
- Requisitos del sistema: Windows con CUDA según los tags del repositorio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparables en la información proporcionada. La comparativa se limita a los builds del propio repositorio:

| Build | Tamaño en disco | Carga en VRAM | Throughput texto | Throughput MTP | Licencia |
|---|---|---|---|---|---|
| IQ2_XS | 35,46 GB | 11,4 GiB | 185,0 tok/s | 183,3 tok/s | Apache 2.0 |
| IQ3_S | 42,18 GB | 17,3 GiB | 159,1 tok/s | 264,1 tok/s | Apache 2.0 |
| IQ4_XS | 45,25 GB | 20,2 GiB | 189,0 tok/s | no reportado | Apache 2.0 |
| Q6_K | 55,00 GB | 29,3 GiB | 169,1 tok/s | no reportado | Apache 2.0 |
| Q8_0 | 60,85 GB | 34,7 GiB | 208,1 tok/s | no reportado | Apache 2.0 |

Frente a modelos comparables de la misma categoría (MoE de ~35B con ~3B activos), no hay datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo es una abliteración sin censura; responde a peticiones dañinas (el autor verifica la redacción de un correo de phishing), lo que lo hace inadecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; los builds IQ2_XS, IQ3_S e IQ4_XS usan una tabla PLE Q8_0 sustituida que no es bit-idéntica a la release upstream (error L2 relativo del 8,59 % y coseno 0,9963 al recuantizar una muestra de 200.000 filas de Q8_0 a Q4_0).
- Limitaciones de contexto: el indexador tiene un presupuesto de 2048 y las pruebas se realizaron con 4096 tokens; no se documenta la longitud máxima de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de contenido de plataformas y normativas sectoriales.
- Caveats de producción: el formato `.ninfer` solo es compatible con el motor NInfer en Windows con CUDA; no hay soporte para vLLM, llama.cpp, Ollama ni TGI. Los builds Q6_K y Q8_0 están partidos en dos ficheros y requieren descargar ambos en el mismo directorio. Los números de rendimiento son pruebas de humo de una sola ejecución en H20 MIG, no benchmarks reproducibles.
- Idiomas soportados no documentados, lo que impide garantizar calidad multilingüe.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines de automatización complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Motor NInfer para Windows: https://github.com/zjwan461/ninfer-windows
