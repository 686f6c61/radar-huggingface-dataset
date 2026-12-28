# realmistaking/Muse-Glimmer-1.5-30B-DFlash2-794-563-309-200MiB-GGUF

## Resumen

Muse Glimmer 1.5 30B DFlash2 CompactVRAM (794/563/309/200 MiB) es una colección de pesos GGUF de un modelo auxiliar de decodificación especulativa (draft) pensada para acelerar la inferencia de Muse Glimmer 1.5 30B, el asistente de 30 000 millones de parámetros de meta-models. El autor, realmistaking, publica variantes comprimidas (309 MiB y 563 MiB, además de 794 y 200 MiB según el nombre del repositorio) que se emparejan con cuantizaciones existentes del modelo objetivo de Unsloth, Ora y AtomicChat.

El problema que resuelve es concreto: la decodificación especulativa con un borrador grande consume VRAM de servidor adicional que en GPUs de 16 GB resulta prohibitiva cuando la ventana se llena. Con el borrador compacto de 309 MiB el autor reporta ganancias de decodificación en caliente de 1,87× a 2,35× frente a la decodificación directa a 128K, con un coste de 396-402 MiB de VRAM pico extra de servidor, dejando los 52 bloques decodificadores y la salida del modelo objetivo en GPU sobre una RTX 4080 SUPER de 16 GB.

Es relevante ahora porque demuestra que se puede mantener contexto largo (128K con historial real de 130 560 tokens) en hardware de consumo sin sacrificar el motor de llama.cpp estándar, y porque ambas variantes cumplen la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer usado como borrador (draft) de decodificación especulativa DFlash2 sobre un modelo objetivo de 52 bloques decodificadores |
| Parametros totales | No disponible (el modelo base objetivo es de 30B; el borrador no declara su recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K medido en pruebas; la model card menciona escenarios de 32K, 64K y 128K (y etiquetas de 512K) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_M, Q3_K_XL (objetivo); el borrador se distribuye como GGUF compacto de 200/309/563/794 MiB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo generativo completo, sino un asistente DFlash2 de decodificación especulativa que se acopla a Muse Glimmer 1.5 30B en llama.cpp. La arquitectura del objetivo es un transformer de 52 bloques decodificadores más cabeza de salida; el borrador propone tokens candidatos que el objetivo verifica, lo que reduce el número de pasos de decodificación secuencial. La model card cita una "conversión local opcional" de llama.cpp con `--size 563` que expande los pesos a 615,92 MiB para la variante de 563 MiB, y dos variantes de servidor: "stock" (llama.cpp estándar) y "ZE" (zero-entropy, incluida en paquetes opcionales).

No se dispone de datos sobre el entrenamiento del borrador: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La innovación técnica documentada es la propia compresión del borrador (CompactVRAM) y la medición sistemática de velocidad y verificaciones a 32K, 64K y 128K sobre nueve cuantizaciones del objetivo de tres proveedores distintos.

## Capacidades

- Aceptación de borradores para decodificación especulativa en llama.cpp con el motor estándar, sin compilación adicional.
- Funcionamiento con contexto largo: el autor valida comportamiento a 128K con 130 560 tokens de historial previo.
- Compatibilidad con múltiples cuantizaciones del objetivo: UD-IQ2_XXS, UD-IQ2_XS, UD-IQ3_M, UD-Q3_K_XL de Unsloth; Ora 2.5 y Ora 3.1; GSQ-RCO 7.95 (estándar y uncensored) e IQ3_S de AtomicChat.
- Verificación de calidad mediante comprobaciones cortas de 15 preguntas a 128K (puntuaciones de 24/30 a 30/30 en dos ejecuciones por configuración).
- Modo "zero-entropy" (ZE) que requiere el servidor incluido en paquetes opcionales, con ganancias adicionales de velocidad.
- No es un modelo conversacional ni de razonamiento por sí mismo: su función es acelerar otro modelo. No se documentan tool calling, agentes, visión, audio ni capacidades multilingües (solo inglés en el objetivo).

## Casos de uso

- Servir Muse Glimmer 1.5 30B a contexto de 128K en una única RTX 4080 SUPER de 16 GB: el borrador de 309 MiB añade 396-402 MiB de VRAM pico y permite mantener los 52 bloques decodificadores y la salida en GPU, algo inviable con un borrador de mayor tamaño.
- Despliegue de asistentes de contexto largo en entornos con presupuesto de memoria estricto: la variante "stock" funciona con la instalación de llama.cpp existente echando mano de dos flags, sin recompilar.
- Servicios de chat o análisis de documentos largos (hasta 128K tokens) donde la latencia de decodificación pesa: las medidas van de 67,5 a 103,5 tok/s a 32K y de 73,2 a 84,2 tok/s a 128K en modo stock.
- Inferencia por lotes en una granja de GPUs de 16 GB: el ahorro de 396 MiB frente a borradores mayores permite alojar el objetivo completo sin segmentar la bajada de KV.
- Evaluación comparativa de cuantizaciones: el repositorio incluye barridos de 32K/64K/128K sobre nueve cuantizaciones de tres proveedores, útil para decidir qué GGUF objetivo usar en producción.
- Casos con requisito de aislamiento de contenido: la tabla reporta resultados para AtomicChat GSQ-RCO 7.95 estándar y "Uncensored" con el mismo borrador, de modo que el borrador no impone sesgo adicional al objetivo.
- Optimización de p95 en chat interactivo: el salto de 309 ZE a 563 ZE reporta subidas de +7,3 % a +29,6 % según objetivo y contexto con 260-308 MiB extra de VRAM.

## Benchmarks y rendimiento

Los datos publicados son de velocidad (tok/s en decodificación caliente, RTX 4080 SUPER de 16 GB, contexto indicado con historial real) y comprobaciones de calidad de 15 preguntas a 128K. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

Decodificación en stock 309 a 128K frente a decodificación directa:

| Objetivo Glimmer | Stock 309 a 128K (tok/s) | Victorias vs directa | Comprobaciones |
|---|---:|---:|---:|
| Ora 2.5 | 84,2 | 2,18× | 30/30 |
| Ora 3.1 | 80,6 | 2,23× | 30/30 |
| UD-IQ2_XXS | 79,2 | 2,18× | 24/30 |
| UD-IQ2_XS | 77,5 | 2,21× | 30/30 |
| UD-IQ3_M | 75,1 | 2,35× | 28/30 |
| UD-Q3_K_XL | 67,5 | 2,16× | 26/30 |
| AC GSQ-RCO 7.95 | 75,3 | 1,87× | 30/30 |
| AC IQ3_S | 73,2 | 2,26× | 26/30 |
| AC GSQ-RCO 7.95 Uncensored | 81,4 | 1,98× | 30/30 |

Comparativa 309 ZE frente a 563 ZE a 128K (mismo objetivo y contexto):

| Runtime | Objetivo | 309 tok/s | 563 tok/s | Ganancia | VRAM extra | Comprobaciones |
|---|---|---:|---:|---:|---:|---:|
| Stock | Ora 2.5 | 84,2 | 97,5 | +15,8 % | +306 MiB | 30/30 |
| Stock | UD-IQ3_M | 75,1 | 84,3 | +12,2 % | +306 MiB | 28/30 |
| Stock | AC GSQ-RCO 7.95 | 75,3 | 88,3 | +17,3 % | +308 MiB | 30/30 |
| Stock | AC IQ3_S | 73,2 | 78,2 | +6,9 % | +306 MiB | 26/30 |
| ZE | Ora 3.1 | 101,7 | 119,9 | +17,9 % | +260 MiB | 30/30 |
| ZE | UD-IQ3_M | 95,2 | 120,4 | +26,5 % | +260 MiB | 30/30 |
| ZE | AC GSQ-RCO 7.95 | 89,3 | 107,4 | +20,3 % | +264 MiB | 28/30 → 30/30 |
| ZE | AC IQ3_S | 85,4 | 110,6 | +29,6 % | +264 MiB | 28/30 |
| ZE | AC GSQ-RCO 7.95 Uncensored | 96,1 | 107,0 | +11,3 % | +266 MiB | 30/30 |

Resultados adicionales: a 32K, stock 309 alcanza 103,5 tok/s (Ora 2.5), 98,5 (UD-IQ2_XXS), 92,0 (UD-IQ3_M), 86,9 (UD-Q3_K_XL), 96,6 (AC GSQ-RCO 7.95), 83,5 (AC IQ3_S) y 97,8 (AC GSQ-RCO Uncensored). En una repetición separada de 448 tokens a 128K, las 14 configuraciones de AtomicChat puntuaron 15/15 en las preguntas originales y entre 14/20 y 19/20 en 20 preguntas adicionales.

## Requisitos de hardware

- VRAM añadida por el borrador: 396-402 MiB en servidor para la variante de 309 MiB a 128K (frente a la decodificación directa); 306-308 MiB adicionales para pasar de 309 a 563 en modo stock, 260-266 MiB en modo ZE. La model card cifra el coste de 563 como 264-266 MiB más que 309 ZE.
- GPU probada: RTX 4080 SUPER de 16 GB, con los 52 bloques decodificadores y la cabeza de salida residentes en GPU.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB (la model card y las etiquetas apuntan a 12 GB y 16 GB de VRAM) cuando el objetivo se cuantiza a 2-3 bits (UD-IQ2_XXS a UD-IQ3_M, GSQ-RCO 7.95, IQ3_S).
- No recomendado: UD-Q3_K_XL a 128K excedió el presupuesto estimado para 563 MiB y se omitió; en 309 ZE completó una ejecución y la repetición falló por presión de VRAM (DNF, excluida de las comparaciones de doble ejecución).
- Opciones de despliegue: llama.cpp (servidor estándar con dos flags para 309 stock), paquetes opcionales con el servidor zero-entropy (ZE) para 309 ZE y 563 ZE, y conversión local opcional con `--size 563` (expande los pesos a 615,92 MiB). vLLM, Ollama y TGI no aparecen en la información.
- Latencia y throughput: decodificación en caliente de 67,5 a 120,4 tok/s según objetivo, contexto y runtime. No se publican latencias de primer token ni throughput de prefill.

## Comparativa con modelos similares

No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) del borrador para comparar cualitativamente. La comparación disponible es entre variantes del propio borrador y del objetivo:

| Alternativa | Tamaño del borrador | Ganancia a 128K | VRAM extra | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo, variante 309 stock | 309 MiB | 1,87×-2,35× vs decodificación directa | 396-402 MiB | Apache 2.0 | GGUF en Hugging Face |
| Este repo, variante 563 stock | 563 MiB (615,92 MiB expandidos) | +6,9 % a +17,3 % sobre 309 stock | +306-308 MiB | Apache 2.0 | GGUF en Hugging Face |
| Este repo, variante 563 ZE | 563 MiB con servidor ZE | +11,3 % a +29,6 % sobre 309 ZE | +260-266 MiB | Apache 2.0 | Paquete opcional |
| Borrador "grande" (sin compactar) | No disponible | Referencia de la comparativa: la ganancia se mide frente a la decodificación directa | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia Apache 2.0, pero hereda las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B-assistant; verifíquense antes de un uso comercial.
- Solo inglés en el modelo objetivo declarado.
- Al ser un borrador de decodificación especulativa, su relación de aceptación depende de la cuantización del objetivo: las comprobaciones oscilan entre 24/30 (UD-IQ2_XXS) y 30/30; igual número de aciertos puede ocultar respuestas distintas, según advierte la propia model card.
- La variante ZE exige el servidor de los paquetes opcionales; no funciona con llama.cpp estándar.
- El repositorio supera los 3,3 GB y no incluye el objetivo: hay que descargar por separado un GGUF de Muse Glimmer 1.5 30B (Unsloth UD, Ora o AtomicChat).
- Riesgo de alucinación propio del modelo objetivo; no lo evalúa el borrador.
- El alcance del recuento de parámetros del repo está sin verificar: no se debe deducir VRAM ni tamaño de pesos a partir de él.
- No se han documentado sesgos específicos en la información disponible.
- No hay datos de entrenamiento, por lo que no se puede auditar la composición del dataset.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-794-563-309-200MiB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Objetivo Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de Ora: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- GGUF de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- AtomicChat Uncensored: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Repo hermano CompactVRAM 309/563: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF
- Instrucciones de ejecución (RUN.md): https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/RUN.md
- Barrido de contexto (RESULTS.md): https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/evidence/context-sweep/RESULTS.md
- Métodos de cuantización: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/evidence/quant-sweep/METHODS.md
- Resultados Ora y Unsloth: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/evidence/quant-sweep/RESULTS.md
- Resultados AtomicChat: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/evidence/atomicchat-128k/RESULTS.md
