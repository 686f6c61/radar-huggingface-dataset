# wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Infernix es un artefacto de inferencia empaquetado por wallawalla47 para Infernix, un motor de inferencia en C++/CUDA. Contiene el modelo Qwen4-35B-A3B de Qwen en la cuantización NVFP4 publicada por RadixArk, junto con el drafter MTP, el drafter DFlash2, la torre de visión y cabezas auxiliares, todo en un único fichero de 25,98 GB. El objetivo es ejecutar un modelo MoE multimodal de 35B parámetros con todos los expertos enrutados residentes en VRAM en una única GPU consumer, en concreto una RTX 5090 de 32 GB.

El modelo base es un transformer disperso (MoE) con 35B parámetros totales y 3B activos por token, más una torre de visión que lo habilita para tareas image-text-to-text. Incluye decodificación especulativa mediante dos drafters propios (MTP y DFlash2 con cabeza de propuesta) y una tabla n-gram de embeddings por capa (PLE) que se almacena como volumen separado y se lee en bloques aleatorios de 4 KiB desde NVMe.

La conversión es bit-exacta respecto a los pesos de RadixArk para el modelo principal y la torre de visión; solo los drafters se recuantizan. La relevancia actual reside en que demuestra un pipeline viable para servir un MoE multimodal de 35B en hardware consumer con decodificación especulativa por encima de 400 tok/s, aunque depende de un motor muy específico (Infernix) y de compilaciones concretas de GitHub main.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM) con torre de vision, MTP y DFlash2 para decodificacion especulativa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados 4-bit q4_g64_fp16, proyecciones 8-bit q8_g32_fp16), cabezas en 2-bit, tabla n-gram en FP8 o BF16 P12 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto propietario `.infernix` (25,98 GB) + volumen `.ngram` (34,49 GB BF16 P12 o 20,48 GB FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional por token manteniendo capacidad representacional alta. Sobre esa base, Qwen añade un módulo MTP (multi-token prediction) que actúa como drafter para decodificación especulativa, y RadixArk publica además un drafter DFlash2 con cabeza de propuesta para el modo `--lm-head-draft`. La torre de visión convierte el modelo en image-text-to-text.

Una innovación destacable es la tabla PLE n-gram de 160.003.584 filas que las embeddings por capa consultan; no cabe en el artefacto y se distribuye como volumen aparte que Infernix lee en bloques aleatorios de 4 KiB desde NVMe. El empaquetado es bit-exacto para el modelo principal y la visión respecto al checkpoint NVFP4 de RadixArk; solo los drafters se recuantizan, y estos nunca alteran la salida de una petición individual. El 2026-12-07 se actualizó el drafter MTP con los nuevos tensores BF16 de Qwen sincronizados bit a bit. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas (se midió con un problema verbal y una ecuación cuadrática).
- Generación de código (se midió con Python).
- Procesamiento multimodal image-text-to-text mediante torre de visión.
- Decodificación especulativa con dos drafters intercambiables: MTP (`--spec mtp`) y DFlash2 con cabeza de propuesta (`--spec auto`).
- Modo de borrador por cabeza de lenguaje (`--lm-head-draft`) con copias de cabezas en 2-bit.
- Soporte de adaptador de bucle (Looped Qwen4-35B-A3B, de Jason Titus, MIT) para razonamiento iterativo.
- Sidecar opcional de "refusal-cut" (ablación de rechazos).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en una sola GPU consumer: con una RTX 5090 de 32 GB y todos los expertos enrutados en VRAM, se puede servir el modelo sin offloading de expertos, algo inviable con cuantizaciones de mayor precisión.
- Asistente conversacional multimodal: la torre de visión permite adjuntar imágenes en conversaciones multi-turno, útil para soporte técnico con capturas de pantalla o análisis de documentos escaneados.
- Generación de código en estación de trabajo: el modelo decodifica código Python a velocidades de 405-481 tok/s con MTP y 764-918 tok/s con DFlash2, adecuado para autocompletado interactivo en un IDE local.
- Razonamiento matemático interactivo: los tiempos medidos en problemas verbales y ecuaciones cuadráticas indican latencia apta para tutoría o resolución paso a paso en local.
- Investigación en decodificación especulativa: el artefacto permite comparar MTP frente a DFlash2 y medir tasas de aceptación (3,19-4,73 tokens por ronda en MTP) en hardware Blackwell.
- Experimentación con adaptadores de bucle: el loop adapter de Jason Titus permite probar razonamiento iterativo sobre el mismo artefacto sin recuantizar.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre una RTX 5090, los datos no salen de la máquina, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de velocidad y perplejidad del propio autor, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion con MTP (`--spec mtp --draft-tokens auto`) | 405-481 tok/s | RTX 5090, greedy, 512 tokens, KV INT8, 3 prompts, 2 ejecuciones |
| Tokens aceptados por ronda (MTP) | 3,19-4,73 | mismas condiciones |
| Decodificacion con DFlash2 (`--spec auto`) | 764-918 tok/s | mismas condiciones |
| Decodificacion sin drafter | 213 tok/s | mismas condiciones |
| Perplejidad (tabla BF16 P12) | 4,7193 | BF16 KV |
| Perplejidad (tabla FP8) | 4,7195 | BF16 KV |
| Variante Dense8 (referencia) | 272 tok/s sin drafter; 977-979 tok/s con drafter en problema verbal; perplejidad 4,7177 | mismas condiciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el artefacto principal ocupa 25,98 GB; con overhead de runtime y KV cache cabe en 32 GB (RTX 5090) con todos los expertos residentes.
- Almacenamiento: se necesita además el volumen n-gram en NVMe (34,49 GB en BF16 P12 o 20,48 GB en FP8), leído en bloques aleatorios de 4 KiB; el autor recomienda explícitamente NVMe.
- GPU recomendada: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado. No se documenta compatibilidad con A100, H100 ni otras GPU en la información disponible.
- GPU consumer: sí, en RTX 5090. No se confirma que quepa en GPUs de 24 GB (RTX 4090) dado el tamaño del artefacto más overhead.
- Motor de despliegue: exclusivamente Infernix (C++/CUDA), compilado desde GitHub main en el commit `d592f0fab` o posterior; el adaptador de bucle requiere `7faa18ab7` o posterior. No hay release de Windows que lo ejecute todavía.
- No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Throughput medido: 213 tok/s sin drafter, 405-481 tok/s con MTP, 764-918 tok/s con DFlash2 en RTX 5090 con KV INT8 y 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Infernix (este) | 35B totales / 3B activos | no disponible | 213 tok/s base; 405-918 tok/s con drafter en RTX 5090 | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | 272 tok/s base; 977-979 tok/s con drafter; perplejidad 4,7177 | Apache 2.0 | Hugging Face, requiere Infernix |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Dependencia de un motor no estándar: solo funciona con Infernix compilado desde GitHub main en commits concretos; builds anteriores lo rechazan al no reconocer `Qwen4MoeForCausalLM`. No hay release de Windows que lo ejecute.
- El autor declara que el artefacto, la receta de conversión, el motor y buena parte de la model card se hicieron con IA y que es trabajo de hobby, probablemente incompleto o no del todo exacto.
- Requiere el volumen n-gram en NVMe aparte; sin él el modelo no funciona. El rendimiento depende de la latencia de lectura aleatoria del disco.
- La tabla PLE n-gram de 160 millones de filas puede introducir sesgos derivados de sus datos de origen; no se documentan análisis de sesgo.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar publicados en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Longitud de contexto no documentada.
- El drafter MTP se actualizó el 2026-12-07; descargas anteriores deben repetirse para obtener el nuevo drafter (nuevo `artifact_id` `a02b496189da4e44b921954583789f6b`).
- Aunque la licencia es Apache 2.0, conviene revisar `NOTICE` por los cambios introducidos en la conversión y las licencias de los componentes de terceros (DFlash2, loop adapter MIT).
- El sidecar de "refusal-cut" modifica el comportamiento de rechazo del modelo; su uso en producción puede tener implicaciones de seguridad y cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Modelo base de la cuantización: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
