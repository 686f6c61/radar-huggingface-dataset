# sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt

## Resumen

Qwen4-35B-A3B UD-Q4_K_XL para Basalt es un empaquetado en formato `.basalt` versión 2 del modelo Qwen4-35B-A3B de Qwen, cuantizado en UD-Q4_K_XL por Unsloth y convertido por el usuario sergei23090 para el motor de inferencia Basalt y su bifurcación para arquitecturas Ada Lovelace, Basalt-Ada. El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, con una ventana de contexto de hasta 1.048.576 tokens y capacidades multimodales (visión) y multilingües.

El paquete no es un fichero GGUF: solo carga en Basalt y Basalt-Ada, y no es compatible con llama.cpp, Ollama ni LM Studio. Su interés reside en que combina varias técnicas de optimización para inferencia local: cuantización dinámica de 4 bits, una tabla n-gram de embeddings por capa (PLE) en BF16, un drafter de decodificación especulativa DFlash 2 y una LoRA de corrección multilingüe fusionada en la cabeza de salida. El resultado es un artefacto de 63,1 GiB que puede ejecutarse en una GPU de consumo de 16 GB repartiendo expertos entre VRAM y RAM, con un rendimiento medido de 49,9 tokens por segundo en una RTX 4070 Ti SUPER.

La relevancia de esta ficha es doble: documenta el modelo base Qwen4-35B-A3B y, sobre todo, muestra el estado del arte en empaquetados especializados para motores de inferencia alternativos, donde el formato de pesos, la gestión de memoria y el drafter especulativo condicionan por completo el despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en el pack Basalt) |
| Parámetros totales | 35.000 millones (aproximado, según nombre del modelo) |
| Parámetros activos | 3.000 millones (aproximado, según nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (límite del modelo base); configurado a 262.144 en el ejemplo de la model card |
| Tipos de cuantización | UD-Q4_K_XL (dinámica de Unsloth) para tensores base y expertos; Q6_K para la cabeza de salida; BF16 para la tabla n-gram PLE y el proyector de visión; Q8_0 de origen para matrices SSM e hyper-connection (decuantizadas a BF16) |
| Idiomas soportados | Multilingüe (sin lista detallada) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` versión 2 (no GGUF); 63,1 GiB, 67.729.436.559 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria elevada. La arquitectura `qwen4exp` del pack incluye matrices SSM e hyper-connection que el motor Basalt lee en BF16, además de una tabla de embeddings por capa (PLE) que en este empaquetado se ha sustituido por la versión BF16 de ISTA-DASLab, de 40,96 GiB.

El entrenamiento original del modelo base no está documentado en la información disponible (número de tokens, composición del dataset, RLHF/DPO). Lo que sí documenta la model card es el post-procesado del pack: cuantización UD-Q4_K_XL de Unsloth, decuantización a BF16 con redondeo al par más cercano de las matrices SSM e hyper-connection, fusión de una LoRA de corrección multilingüe (rango 37, alpha 37) sobre `lm_head` con una ronda extra de cuantización a Q6_K, sustitución de la tabla PLE por la BF16 de ISTA-DASLab, inclusión del drafter DFlash 2 (5 capas, bloque 8, ventana deslizante 2048) para decodificación especulativa y del proyector de visión BF16 de Unsloth (0,84 GiB). El pack registra la provenance de los GGUF de origen y el error absoluto máximo por tensor tras la decuantización.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto muy largo (hasta 1.048.576 tokens según el modelo base).
- Capacidades multimodales: incluye proyector de visión BF16, por lo que acepta entradas de imagen.
- Soporte multilingüe, reforzado con la LoRA de corrección multilingüe fusionada en la cabeza de salida.
- Decodificación especulativa mediante el drafter DFlash 2, que acelera la generación en el motor Basalt.
- Modo de razonamiento con etiquetas think (según el modelo base Qwen4, no detallado en la model card del pack).
- Ejecución con caché KV en fp16 o int8, con int8 recomendado para reducir memoria.
- Servidor HTTP integrado en Basalt con soporte de sesiones por `session_id` o `x-session-id` y hasta 64 slots paralelos (`max-running`).

## Casos de uso

- Inferencia local en GPU de consumo: el pack está diseñado para ejecutarse en tarjetas de 16 GB como la RTX 4070 Ti SUPER, repartiendo expertos entre VRAM y RAM. Es adecuado para desarrolladores que quieren probar un MoE de 35B sin hardware de datacenter.
- Despliegue en estaciones de trabajo con GPU Ada (RTX 40 series, RTX 6000 Ada): Basalt-Ada compila para `sm_89` y mantiene todos los expertos en VRAM en tarjetas de 48 GB, lo que permite servir el modelo con contexto largo y decodificación especulativa activa.
- Procesamiento de documentos largos: con una ventana de hasta 1.048.576 tokens, el modelo puede resumir, extraer información o responder preguntas sobre corpus extensos en una sola pasada, sin chunking.
- Asistentes multimodales: el proyector de visión permite describir imágenes, responder preguntas sobre capturas o extraer texto de figuras en flujos de trabajo locales.
- Servicio multiusuario ligero: el servidor de Basalt admite hasta 64 slots paralelos con un pool KV compartido y afinidad de sesión, lo que sirve para prototipos de atención al cliente o herramientas internas.
- Investigación en decodificación especulativa: el pack incluye el drafter DFlash 2 y permite activar o desactivar el drafting (`spec`), lo que lo convierte en un banco de pruebas para medir el impacto del speculative decoding en latencia y throughput.
- Evaluación de cuantizaciones: al documentar la provenance y el error por tensor, el pack es útil para estudiar el impacto de la cuantización dinámica UD-Q4_K_XL y de la fusión de LoRA en la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una prueba de humo (smoke test) en Ubuntu 24.04 con RTX 4070 Ti SUPER de 16 GB, contexto de 2048 tokens, KV int8 y drafting desactivado:

| Métrica | Valor |
|---|---|
| Tiempo de carga del modelo | 48 s |
| Memoria colocada | 22,4 GiB (13,7 GiB VRAM + 8,7 GiB RAM) |
| Velocidad de decodificación | 49,9 tok/s |

El autor advierte explícitamente que se trata de una prueba de humo, no de un benchmark, y que no se ha vuelto a medir la calidad frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada: en torno a 13,7 GiB de VRAM más 8,7 GiB de RAM en una GPU de 16 GB con contexto de 2048 tokens y KV int8. Con 48 GB de VRAM los expertos caben íntegramente en la GPU.
- GPU recomendadas: RTX 4090, RTX 6000 Ada y otras tarjetas Ada (sm_89) para Basalt-Ada; A100 y H100 requieren una compilación de Basalt para su arquitectura, ya que la build de Basalt-Ada solo soporta sm_89.
- GPU de consumo: sí, cabe en una RTX 4070 Ti SUPER de 16 GB repartiendo expertos entre VRAM y RAM; en tarjetas de 24 GB el reparto es más holgado.
- Almacenamiento: el pack ocupa 63,1 GiB; la tabla n-gram PLE de 40,96 GiB se lee por defecto desde SSD (`--ple-io direct`), por lo que se recomienda SSD NVMe. Con `--ple-io ram` se carga en RAM para acelerar la lectura.
- Opciones de despliegue: exclusivamente Basalt y Basalt-Ada. No es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI.
- Latencia y throughput: 49,9 tok/s de decodificación en el smoke test descrito; el throughput con drafting activo y contexto largo no está medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q4_K_XL Basalt (este pack) | 35B totales / 3B activos | Hasta 1.048.576 | `.basalt` v2 | Apache-2.0 | Solo Basalt / Basalt-Ada |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | Hasta 1.048.576 | safetensors (no confirmado) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B UD-Q4_K_XL (GGUF de Unsloth) | 35B totales / 3B activos | Hasta 1.048.576 | GGUF | Apache-2.0 | llama.cpp, Ollama, LM Studio y otros motores GGUF |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada. La diferencia clave frente al GGUF de Unsloth es el formato propietario `.basalt`, la tabla PLE en BF16, el drafter DFlash 2 integrado y la fusión de la LoRA multilingüe, a cambio de perder compatibilidad con el ecosistema GGUF.

## Limitaciones y advertencias

- Solo funciona en Basalt y Basalt-Ada; no es un GGUF y no carga en llama.cpp, Ollama ni LM Studio.
- La build de Basalt-Ada está compilada para `sm_89`; en GPUs de otra arquitectura (A100, H100, tarjetas anteriores a Ada) el motor rechazará la GPU al arrancar, aunque el pack en sí es independiente de la arquitectura.
- La cabeza de salida fusionada acumula una ronda extra de cuantización respecto a la cuantización base, lo que puede degradar ligeramente la calidad.
- El autor no ha vuelto a medir la calidad frente al modelo BF16, por lo que el impacto real de la cuantización y de la fusión de la LoRA no está cuantificado.
- La tabla n-gram PLE de 40,96 GiB se lee desde SSD por defecto; sin NVMe el rendimiento puede degradarse notablemente.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- La cobertura idiomática concreta no está detallada; la LoRA de corrección multilingüe sugiere que el modelo base tenía carencias en algunos idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue queda condicionado a la disponibilidad y madurez de los motores Basalt y Basalt-Ada.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su funcionamiento.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización UD-Q4_K_XL de Unsloth: https://huggingface.co/unsloth
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
