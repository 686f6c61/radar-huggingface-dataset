# Nicolassuez/Qwen4-35B-A3B-W4A16-Dense

## Resumen

Qwen4-35B-A3B-W4A16-Dense es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y empaquetado por el usuario independiente Nicolassuez. El modelo base es un transformer híbrido con mezcla de expertos (MoE) que combina atención clásica, Gated DeltaNet (atención lineal tipo SSM) y un índice de atención dispersa, además de una torre de visión, lo que le permite procesar entradas de imagen y texto. Resuelve el problema de servir un modelo de gran tamaño en una sola GPU Hopper reduciendo el peso en disco y en memoria mediante cuantización INT4 e INT8 sin reentrenamiento ni calibración.

La variante Dense lleva la cuantización más allá de los expertos enrutados: aplica INT4 a las proyecciones densas (Gated DeltaNet, atención y expertos compartidos) y un lm_head INT8, de modo que en la decodificación de un token se leen muchos menos bytes de matrices BF16. El resultado son 43,2 GB en disco, de los cuales 22,7 GB van a la GPU y 20,5 GB de tabla de embeddings n-gram permanecen en memoria del host. Es relevante para quienes necesitan desplegar un modelo de 56.800 millones de parámetros totales con contexto de hasta 262.144 tokens en hardware de una sola tarjeta, usando SGLang con decodificación especulativa.

El modelo se distribuye con licencia Apache 2.0, mantiene el tokenizador, procesador, plantilla de chat y código originales de Qwen, y está pensado específicamente para el build `qwen4` de SGLang sobre H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal), atención clásica, atención dispersa (QSA indexer), torre de visión, hyper-connections, PLE y capa MTP |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | 3 B (denominación A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de SGLang) |
| Tipos de cuantizacion | INT4 grupo 32 simétrico (expertos enrutados, proyecciones densas), INT8 grupo 128 (lm_head), FP8 E4M3 (tabla de embeddings n-gram), BF16 (resto de componentes) |
| Idiomas soportados | No disponible en la información proporcionada; la model card menciona evaluaciones en francés y otros 9 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), compatible con transformers y SGLang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de mezcla de expertos con 56,8 B de parámetros totales y 3 B activos por token. Combina capas de atención clásica con Gated DeltaNet (un mecanismo de atención lineal con estado recurrente), un indexador de atención dispersa (QSA), expertos compartidos, hyper-connections y una capa de predicción multi-token (MTP). Incluye además una torre de visión y una tabla de embeddings n-gram con proyecciones PLE, lo que explica su pipeline image-text-to-text.

Esta variante concreta no entrena ni destila nada: es una cuantización data-free con redondeo al más cercano (round to nearest). Para INT4, cada grupo de 32 pesos usa una escala `absmax * r / 7`, con `r` buscado entre 11 ratios de 1,0 a 0,75 y seleccionando la escala redondeada a BF16 con menor error cuadrático. Se aplica a los expertos enrutados (40 capas más la capa MTP) y a 257 matrices densas (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj` de Gated DeltaNet, `q/k/v/o_proj` de atención y `gate/up/down_proj` de expertos compartidos). El lm_head se cuantiza a INT8 con escala `absmax / 127.5` por grupo de 128. La tabla de embeddings n-gram se copia byte a byte desde Qwen4-35B-A3B-FP8 en FP8 E4M3. Permanecen en BF16 las proyecciones `in_proj_a/b` de GDN, el indexador de atención dispersa, routers y gates de expertos compartidos, hyper-connections, proyecciones PLE, torre de visión, embeddings y el `fc` del MTP. El error relativo RMSE medio es 0,090 (máx. 0,126) en expertos enrutados, 0,108 (máx. 0,142) en las 257 matrices densas y 0,76 % de error relativo medio en el lm_head (coseno 0,99998).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable y desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión integrada.
- Generación de código y matemáticas, con soporte de parser de razonamiento `qwen4` en SGLang.
- Tool calling / function calling, con parser de tool calls `qwen4` y un 90,1 % de acierto medido en 81 casos de prueba.
- Capacidades de agente y razonamiento multi-paso, apoyadas por contexto de hasta 262.144 tokens.
- Capacidades multilingües: la model card reporta evaluaciones en francés y otros 9 idiomas.
- Decodificación especulativa compatible con el draft model DFlash2 de RadixArk.
- Predicción multi-token (MTP) integrada en la arquitectura.

## Casos de uso

- Inferencia de un modelo de 56,8 B en una sola H100 PCIe de 80 GB: con 22,7 GB de pesos en GPU y 20,5 GB de tabla en RAM del host, permite servir el modelo sin sharding tensor-parallel (`--tp 1`), simplificando el despliegue.
- Atención al cliente multimodal: el modelo acepta imagen y texto y mantiene conversaciones multi-turno con contexto de hasta 262.144 tokens, suficiente para historiales largos o documentos adjuntos.
- Agentes con tool calling: el parser `qwen4` y el 90,1 % de acierto en tool calls lo hacen adecuado para orquestar APIs y flujos multi-paso en producción.
- Asistentes de código en pipelines de CI/CD: la capacidad de generación de código y el soporte de function calling permiten integrarlo en revisiones automáticas, generación de tests o resolución de incidencias.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre información de capturas, formularios o diagramas junto con texto.
- Razonamiento matemático y lógico verificado: el modo thinking y los 24 ítems verificables de matemáticas y lógica de la evaluación interna lo orientan a tareas de cálculo y deducción.
- Servicio de alto throughput con decodificación especulativa: DFlash2 con bloques de 6 tokens y caché KV en FP8 permite alcanzar 313,3 tok/s en modo sin thinking y 269,4 tok/s con thinking en una H100.
- Despliegue multilingüe: la evaluación en francés y otros 9 idiomas respalda su uso en aplicaciones con varios idiomas, aunque no se detalla la lista completa.

## Benchmarks y rendimiento

Datos medidos por el autor en una H100 PCIe 80 GB con SGLang build `qwen4`, flujo único, 20 peticiones greedy de 400 tokens por modo, medianas. La calidad se midió con thinking desactivado: 444 ítems calificados (24 de matemáticas y lógica verificables, 420 de MMLU-Pro) y 81 casos de tool calling, a fecha 2026-12-04.

| lm_head | Memoria GPU | tok/s sin/con thinking | Paso | Calidad calificada | Tool calls |
|---|---:|---:|---:|---:|---:|
| BF16 (no publicado) | 30,4 GiB | 273,9 / 256,9 | 8,53 ms | 66,9 % | 93,8 % |
| INT8 (este repositorio) | 30,0 GiB | 313,3 / 269,4 | 8,04 ms | 68,2 % | 90,1 % |

Frente al build W4A16, esta variante reduce el paso en aproximadamente 1,1 ms (0,6 ms por las proyecciones densas INT4 y 0,5 ms por el lm_head INT8) y usa 2,4 GiB menos de pesos. Las diferencias de calidad ítem a ítem se consideran ruido de muestreo (calidad: 39 perdidos, 45 ganados, McNemar p 0,59; tool calls: 6 perdidos, 3 ganados, p 0,51). En texto de Wikipedia con teacher forcing, el top-1 coincide con el del lm_head BF16 en el 92,3 % de posiciones en francés y el 92,0 % en otros 9 idiomas. La perplejidad sube un 0,5 % en francés y un 0,02 % en multilingüe.

## Requisitos de hardware

- VRAM estimada: 22,7 GB de pesos en GPU para esta variante (25,2 GB para el build W4A16) más caché KV y estados; el autor reporta 30,0 GiB de memoria GPU total en la medición.
- RAM del host: 20,5 GB para la tabla de embeddings n-gram más unos 5 GB de memoria de proceso.
- GPU recomendada: una H100 PCIe de 80 GB (Hopper) con `--tp 1`. El autor menciona específicamente una tarjeta Hopper única.
- No se documenta compatibilidad con GPU de consumo; el requisito de SGLang build `qwen4` y las funciones de atención lineal con backends flashinfer/triton apuntan a hardware de centro de datos.
- Opciones de despliegue: SGLang build `qwen4` (PR 55182, imagen `lmsysorg/sglang:qwen4`) con decodificación especulativa DFlash2. La librería declarada es transformers, pero no se documentan opciones para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 313,3 tok/s sin thinking y 269,4 tok/s con thinking; paso de 8,04 ms con INT8 frente a 8,53 ms con BF16. Con las fusiones de paso DFlash (`SGLANG_OPT_DFLASH_COMMIT_METADATA=1 SGLANG_OPT_DFLASH_AUX_GRAPH=1`) el paso baja a 8,00 ms sin efecto medible en calidad.
- Configuración de servicio: contexto de 262.144 tokens, `--max-total-tokens 300000`, caché KV en FP8 E4M3, máximo de 4 peticiones concurrentes y `--max-mamba-cache-size 24`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-Dense (este) | 56,8 B totales, 3 B activos | 262.144 | INT4 denso + INT8 lm_head + FP8 embeddings | Apache 2.0 | Hugging Face, 43,2 GB |
| Nicolassuez/Qwen4-35B-A3B-W4A16 | 56,8 B totales, 3 B activos | No disponible | INT4 solo en expertos enrutados | Apache 2.0 | Hugging Face, 25,2 GB en GPU |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B totales, 3 B activos | No disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales, 3 B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita a las cifras del propio autor frente a su build W4A16 y al lm_head BF16.

## Limitaciones y advertencias

- Cuantización data-free sin calibración: el error relativo RMSE alcanza 0,142 en el peor caso de las matrices densas y 0,126 en expertos enrutados, lo que puede degradar tareas sensibles a precisión.
- El prefill no es determinista a nivel de token: dos ejecuciones del propio modelo difieren tanto como el modelo cuantizado frente al BF16, según el autor.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-04, por lo que carece de validación comunitaria independiente.
- Requiere un build específico de SGLang (`qwen4`, PR 55182) y un parche de una línea en `sglang/srt/layers/logits_processor.py` para que DFlash2 acepte un lm_head empaquetado con `weight_packed`; sin ese cambio, la decodificación especulativa falla en el primer paso.
- La lista completa de idiomas soportados no está disponible; la evaluación multilingüe se limita a francés y otros 9 idiomas sin especificar.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- El despliegue medido usa 4 peticiones concurrentes como máximo y depende de la memoria del host para la tabla de embeddings n-gram; ampliar la concurrencia o el contexto requiere validar la memoria disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base enlazada por el autor.
- No se han publicado resultados de MMLU, HumanEval o GSM8K estándar; la evaluación de calidad es interna (MMLU-Pro parcial, matemáticas verificables y tool calls).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nicolassuez/Qwen4-35B-A3B-W4A16-Dense
- Build W4A16 previo: https://huggingface.co/Nicolassuez/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build de SGLang para Qwen4 (PR 55182): no disponible como enlace directo en la información proporcionada; imagen `lmsysorg/sglang:qwen4`
