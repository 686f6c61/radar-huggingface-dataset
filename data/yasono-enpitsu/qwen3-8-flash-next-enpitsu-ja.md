# yasono-enpitsu/Qwen3.8-Flash-Next-Enpitsu-JA

## Resumen

Qwen3.8-Flash-Next-Enpitsu-JA v1.0 es una reconstrucción híbrida en formato Basalt y GGUF del modelo MoE multimodal Qwen3.8-Flash-Next, publicada por el usuario yasono-enpitsu. El trabajo no reentrena el modelo: parte de la cuantización GSQ-RCO IQ3_S de ISTA-DASLab, mantiene los expertos enrutados y la tabla PLE en IQ4_NL sin modificaciones, y eleva las 300 capas densas y los embeddings a Q8_0 de redondeo único (DQ8) tomados de jesdga.

La modificación propia es mínima pero quirúrgica: aplica únicamente la columna 15 (rango 1, solo japonés, escala 1,0) de la LoRA Multilingual-Fix v3.2 de LPFchan sobre el `lm_head.weight` oficial en BF16 antes de una sola cuantización Q8_0. El objetivo es reducir la contaminación de chino simplificado, caracteres no JIS y hangul en salidas japonesas (0/25 casos medidos).

Es relevante porque demuestra cómo combinar cuantización selectiva, corrección de cabeza de salida, decodificación especulativa (DFlash2) y vectores de control en un mismo paquete, y porque separa con claridad el modo estándar (GGUF en llama.cpp) del modo sin censura (Basalt con vector de control en modo proyección).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capas densas, tabla PLE, MTP y decodificación especulativa DFlash2 |
| Parametros totales | No disponible (el repositorio mide 175,8 GB; el autor advierte explícitamente de no inferir el tamaño a partir del recuento de parámetros) |
| Parametros activos | No disponible (MoE; tamaño de expertos usado en las mediciones: 50,29 GB) |
| Longitud de contexto | 32.768 tokens (condición de medición declarada) |
| Tipos de cuantizacion | Expertos enrutados GSQ-RCO IQ3_S, tabla PLE IQ4_NL, 300 capas densas y embeddings en Q8_0 (DQ8), `lm_head` en Q8_0 tras parche japonés; drafter DFlash2 en Q8_0 |
| Idiomas soportados | Japonés y inglés |
| Licencia | Qwen Community License 1.0 (`other`); parche LPFchan v3.2 y modelo fuente DFlash2 bajo Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 89,11 GB) y GGUF en 3 fragmentos (85,08 GB), más `mmproj` BF16 opcional (0,91 GB) y drafter DFlash2 Q8_0 opcional (0,65 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-Flash-Next: un transformer MoE con expertos enrutados, una tabla PLE, capas densas, cabeza multimodal de visión y soporte de MTP (multi-token prediction). La build de yasono-enpitsu reorganiza la mezcla de precisión en lugar de entrenar: conserva bit a bit los expertos IQ3_S de ISTA-DASLab y la tabla PLE IQ4_NL, y sustituye las 300 capas densas y los embeddings por Q8_0 de redondeo único procedentes de la build de jesdga. La única alteración de pesos es la aplicación de la columna 15 de la LoRA Multilingual-Fix v3.2 sobre el `lm_head.weight` en BF16 oficial, seguida de una cuantización Q8_0 en un solo paso; las filas de `lm_head` no tocadas tienen 0 bytes de diferencia frente al DQ8 oficial.

Como artefactos base se mencionan también la variante abliterated GSQ-RCO-Strata de alesha-pro, la LoRA multilingüe de LPFchan y el drafter DFlash2 de incoai (convertido por ggml-org), además de la build Basalt de jesdga. No se aportan datos sobre volumen de tokens de entrenamiento, composición del dataset ni si el modelo original usó RLHF o DPO. La innovación técnica destacable está en el empaquetado: decodificación especulativa mediante DFlash2, MTP ajustado integrado en el paquete Basalt, vector de control de supresión de rechazo cargado en modo proyección (`cvec-mode: project`, escala 0,8, capas 12..40) y un perfil de colocación de expertos para japonés (`expert-profile-ja.prof`) que no altera los pesos.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con visión integrada (BF16 en el paquete Basalt, `mmproj` BF16 opcional en GGUF).
- Procesamiento de imágenes: el paquete Basalt incluye el procesamiento de imagen en un único fichero.
- Razonamiento de varios pasos y generación de código: medido con 38/38 pruebas superadas en 8 tareas de codificación dentro de la suite del autor.
- Verificación de documentos largos: 8/8 de precisión en contexto largo con colocación fija de expertos (`--cpu-moe`).
- Decodificación especulativa: drafter DFlash2 Q8_0 que reduce el tiempo de tareas de codificación de 35,17 s a 20,61 s en las mediciones del autor.
- Multilingüe limitado a japonés e inglés, con corrección específica para japonés en la cabeza de salida (0/25 casos de mezcla de chino simplificado, caracteres no JIS o hangul).
- Modo sin censura opcional únicamente en Basalt, Strata o Tundra mediante vector de control en modo proyección; en llama.cpp estándar no es aplicable.
- Soporte de cuantizaciones mixtas y perfiles de colocación de expertos para ajustar el reparto entre VRAM y RAM.
- No se mencionan en la información disponible tool calling, function calling ni capacidades de audio.

## Casos de uso

- Atención al cliente en japonés: la corrección de `lm_head` reduce las salidas con caracteres no JIS o mezcla de hangul, algo crítico en respuestas dirigidas a usuarios japoneses donde un solo glifo raro invalida la respuesta. La ventana de 32.768 tokens permite mantener historiales de conversación multi-turno largos.
- Generación de código asistida: con el drafter DFlash2 y la colocación automática de expertos, el autor mide una reducción del 41 % en el tiempo de 8 tareas de codificación manteniendo 38/38 pruebas superadas; encaja en pipelines de generación y revisión de código.
- Verificación de documentación técnica larga: combinando contexto de 32.768 tokens con `--cpu-moe` fijo se obtuvieron 8/8 aciertos en contexto largo, útil para auditoría de contratos, manuales o normativa japonesa.
- Procesamiento de documentos con imagen: al ser `image-text-to-text` con visión integrada, sirve para extraer y resumir información de capturas, formularios escaneados o diapositivas, con salida en japonés o inglés.
- Asistentes de escritura en japonés para entornos editoriales: la build se centra en naturalidad tipográfica japonesa; es adecuada para redacción y corrección de textos donde la mezcla de alfabetos es un defecto grave.
- Investigación sobre cuantización selectiva: el repositorio documenta decisiones reproducibles (Q8_0 en capas densas, IQ3_S en expertos, parche de cabeza en BF16 antes de cuantizar) que sirven como referencia metodológica para reducir pérdida de precisión en modelos MoE grandes.
- Despliegue local en estación de trabajo con vectores de control: el modo Basalt con `cvec-mode: project` permite evaluar el efecto de un vector de supresión de rechazo de 484 KB sobre un modelo de gran tamaño sin reentrenar peses.

## Benchmarks y rendimiento

Los datos son mediciones propias del autor (denominadas "holdout suite" de 64 preguntas y 8 dominios), no benchmarks públicos normalizados. Se realizaron en Windows, RTX 5090 de 32 GB, Ryzen 9 7900X3D y 96 GiB de RAM, con contexto de 32.768 y concurrencia 1; el resto de hardware no está verificado.

| Prueba | Configuración | Resultado |
|---|---|---|
| Suite holdout 64 preguntas | Basalt, expertos 50,29 GB | 52/64 (1,65 s por acierto, mediana 0,67 s hasta el cuerpo de la respuesta, 0 respuestas vacías) |
| Refusal40 (modo sin censura con vector) | Basalt + vector en proyección | 0/40 rechazos |
| Precisión objetiva con y sin vector | Basalt | 43/55 frente a 44/55 (0 vacías) |
| Suite holdout 64 preguntas | GGUF auto-fit, expertos 50,29 GB | 53/64 (4,36 s por acierto) |
| Suite holdout 64 preguntas | GGUF UD-IQ3_XXS 3.1 | 49/64 (5,26 s por acierto) |
| Verificación de documentos largos | GGUF con `--cpu-moe` fijo | 8/8 |
| Tareas de codificación | GGUF con auto-fit + DFlash2 | 35,17 s a 20,61 s; 38/38 pruebas superadas |
| Calidad japonesa (GGUF) | 25 prompts | 0/25 de mezcla de chino simplificado, no JIS o hangul |
| Ganancia de precisión del parche de cabeza | GGUF | 53/64 con y sin parche (no se reclama mejora) |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete Basalt ocupa 89,11 GB (82,99 GiB) y el GGUF 85,08 GB en 3 fragmentos; el autor advierte de que las cifras en GB decimales no equivalen a VRAM ni RAM necesarias, y de que el tamaño de expertos en las pruebas fue de 50,29 GB. No se da una cifra de VRAM mínima verificada.
- GPU recomendadas: el modo Basalt exige NVIDIA Blackwell (`sm_120` o `sm_121`, serie RTX 50), controlador R580 o superior y CUDA 13 cuBLAS; no se abre con llama.cpp ni LM Studio.
- Hardware medido: una sola configuración, RTX 5090 de 32 GB, Ryzen 9 7900X3D y 96 GiB de RAM; no hay datos para A100, H100, RTX 4090 ni GPUs de AMD.
- Viabilidad en GPU de consumo: el único caso declarado es RTX 5090 con apoyo de memoria del sistema; el resto de GPUs de consumo no está probado.
- Opciones de despliegue: motor Basalt para `.basalt`; llama.cpp (por ejemplo b13691) para los 3 fragmentos GGUF, con `mmproj` BF16 opcional y drafter DFlash2 opcional; LM Studio y herramientas basadas en llama.cpp solo admiten el modo estándar.
- Latencia y throughput medidos: 1,65 s por acierto en Basalt y 4,36 s por acierto en GGUF con auto-fit a 32.768 tokens de contexto; 35,17 s a 20,61 s en 8 tareas de codificación con decodificación especulativa.
- Reparto de memoria: el autor distingue colocación fija de expertos (`--cpu-moe`, mejor para contexto largo) de la colocación automática (mejor para codificación).

## Comparativa con modelos similares

| Modelo | Tipo y precisión | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| Enpitsu-JA v1.0 (Basalt) | MoE multimodal, expertos IQ3_S, densas Q8_0 | 52/64 en la suite de 64 preguntas (1,65 s por acierto) | Qwen Community 1.0 | `.basalt`, 89,11 GB |
| Enpitsu-JA v1.0 (GGUF) | Mismos pesos en GGUF, 3 fragmentos | 53/64 (4,36 s por acierto); 49/64 con UD-IQ3_XXS 3.1 sobre la misma suite | Qwen Community 1.0 | GGUF, 85,08 GB |
| Qwen3.8-Flash-Next GSQ-RCO (ISTA-DASLab) | Base del que se heredan expertos y PLE | No disponible | Qwen Community 1.0 | No disponible |
| Qwen3.8-Flash-Next Basalt (jesdga) | Build Basalt original | No disponible | Qwen Community 1.0 | No disponible |
| Qwen3.8-Flash-Next abliterated (alesha-pro) | Variante Strata/GSQ-RCO | No disponible | Qwen Community 1.0 | No disponible |

Las comparaciones con modelos de otras familias no aparecen en la información disponible; los únicos puntos cuantitativos son internos al repositorio del autor.

## Limitaciones y advertencias

- Los resultados provienen de una suite propia de 64 preguntas y una sola configuración de hardware; no son comparables con benchmarks públicos ni están verificados por terceros.
- El repositorio pesa 175,8 GB y contiene varios formatos y ficheros auxiliares; el autor advierte de que el tamaño del repo no debe usarse para inferir pesos ni VRAM.
- Sobrecuantización: el paquete Basalt pesa más de 80 GiB por el aumento a Q8_0 de capas densas y embeddings; el llama.cpp estándar no puede abrir `.basalt`.
- Versión estándar en llama.cpp sin capacidades de censura desactivada; el vector de control provoca salida corrupta en llama.cpp estándar porque solo admite guiado aditivo. Debe usarse sin el vector.
- Al activar el vector de control no existe ninguna barrera de seguridad y el autor declara que el modelo no está destinado a personas menores de 18 años.
- Precisión objetiva ligeramente inferior con el vector (43/55 frente a 44/55).
- El parche de cabeza no mejora la precisión general declarada (53/64 con y sin parche); su efecto es la limpieza tipográfica del japonés.
- Idiomas limitados a japonés e inglés; no se documenta comportamiento en español u otras lenguas.
- Dependencias de hardware muy estrictas en Basalt (Blackwell, driver R580+, CUDA 13) y hardware distinto de la RTX 5090 sin probar.
- Licencia: Qwen Community License 1.0 para los pesos base y el vector de control; Apache 2.0 para el parche LPFchan y el modelo fuente DFlash2. Al redistribuir hay que conservar `LICENSE`, `LICENSE-Apache-2.0.txt` y `NOTICE`.
- Vocabulario del modelo card en japonés: la documentación detallada está en japonés y dentro de un bloque desplegable en inglés, lo que condiciona el acceso a las condiciones exactas.
- Conviene pasar el bloque de instrucciones de la model card por un canal de confianza: contiene texto dirigido al usuario final que mezcla descriptores de archivo con licencias y advertencias.

## Enlaces

- [Hugging Face: yasono-enpitsu/Qwen3.8-Flash-Next-Enpitsu-JA](https://huggingface.co/yasono-enpitsu/Qwen3.8-Flash-Next-Enpitsu-JA)
- [Modelo base: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Cuantización base: ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [Build Basalt: jesdga/Qwen3.8-Flash-Next-Basalt](https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt)
- [LoRA multilingüe: LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA](https://huggingface.co/LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA)
- [Variante abliterated: alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF](https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF)
- [Drafter especulativo: incoai/Qwen3.8-Flash-Next-DFlash2](https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2)
- [Serie Enpitsu-JA del autor](https://huggingface.co/yasono-enpitsu)
- [Repositorio del motor Basalt](https://github.com/jesdga95/basalt)
- [arXiv 2604.18556 (referenciado en las etiquetas del modelo)](https://arxiv.org/abs/2604.18556)
- [arXiv 2605.00649 (referenciado en las etiquetas del modelo)](https://arxiv.org/abs/2605.00649)
