# WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all es un artefacto empaquetado en formato `.ninfer` (versión 3) creado por WaveCut a partir de la cuantización mixta IQ3_S de ISTA-DASLab del modelo Qwen3.8-27B (3,5 bits por peso de media) y del adaptador de borrado especulativo DFlash2 de z-lab. El paquete conserva los bloques ggml originales de cada tensor sin recuantizar, añade la torre de visión en BF16 y el cabezal MTP Q6_K, e incluye una cabeza de propuesta basada en las filas Q4_K del cabezal de salida para los 131.072 tokens más frecuentes.

El modelo es multimodal de imagen y texto con una ventana de contexto de 262.144 tokens y está orientado a ejecutarse íntegramente en GPU de consumo (RTX 3090, 4090 y 5090), con un único archivo de 15.017.456.896 bytes (13,99 GiB) y 10,95 GiB de pesos de texto residentes sin visión ni borradores. Su relevancia radica en que permite servir contexto largo y visión en equipos de 24 GB mediante decodificación especulativa y cuantización de precisión mixta, aunque con una dependencia estricta del motor NInfer-all (fork de iamwavecut), ya que el NInfer estándar rechaza el archivo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8-27B con 64 capas de texto, cabezal MTP y bloques GDN (atencion lineal/estado) en la rama de control; adaptador DFlash2 para borrado especulativo |
| Parametros totales | 27B (según el nombre y el receta `qwen3_8_27b_gguf`) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ4_XS, Q4_K, IQ2_S, Q2_K, IQ2_XS, IQ2_XXS e IQ1_M (precisión mixta por tensor, 3,5 bits/peso de media); cabezal de salida Q4_K/IQ2_S; cabezal MTP Q6_K; adaptador DFlash2 Q8; torre de visión BF16 con proyección Q4/Q5/Q6/Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (bloques ggml empaquetados, no recuantizados) |

## Arquitectura y entrenamiento

El artefacto empaqueta un modelo de 64 capas de texto cuyas proyecciones conservan los bloques ggml de la cuantización IQ3_S de ISTA-DASLab, con un tipo de cuantización distinto por tensor (mayoritariamente IQ3_S, IQ3_XXS, IQ4_XS y Q4_K en las proyecciones principales, y menores IQ2_S, Q2_K, IQ2_XS, IQ2_XXS e IQ1_M hasta promediar 3,5 bits por peso). Los controles de la rama GDN (A/B, normas, convolución, `A_log` y `dt_bias`) se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp, con permutación registrada para la proyección de salida. Se añade el adaptador DFlash2 en Q8 (borrado especulativo), el cabezal MTP Q6_K y una cabeza de propuesta con las filas Q4_K del cabezal de salida para los 131.072 tokens más frecuentes del ranking de NInfer.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF/DPO o destilación. La conversión se realiza con `tools.convert` del repositorio NInfer-all, usando la receta `qwen3_8_27b_gguf`, y el artefacto usa la plantilla de chat `qwen3_8.jinja` fijada por NInfer. La innovación técnica clave es la compatibilidad byte a byte con los bloques de cuantización del GGUF original sin recuantizar, junto con la decodificación especulativa vía DFlash2 y la cabeza de propuesta.

## Capacidades

- Generación de texto multimodal: la pipeline es `image-text-to-text` y el paquete incluye torre de visión en BF16 con proyección cuantizada, por lo que soporta entrada de imágenes además de texto.
- Contexto largo de hasta 262.144 tokens en un único flujo, según la card.
- Decodificación especulativa mediante adaptador DFlash2 y cabeza de propuesta con los 131.072 tokens más frecuentes.
- Cabezal MTP (multi-token prediction) en Q6_K.
- Ejecución en GPU NVIDIA desde Pascal hasta Blackwell con el fork NInfer-all.
- Razonamiento multi-paso y tool calling: no disponible en la información proporcionada; la card no lo detalla.

## Casos de uso

- Asistente de código en local sobre RTX 3090/4090/5090: el archivo de 13,99 GiB (10,95 GiB de pesos de texto residentes) permite cargar un modelo de 27B cuantizado a 3,5 bits en 24 GB de VRAM, dejando espacio para el contexto y los borradores.
- Análisis de documentos e imágenes extensos: con 262.144 tokens de ventana y soporte de visión se puede procesar manuales, capturas o informes largos en una sola pasada sin trocear.
- Investigación on-premise sin fuga de datos: al ejecutarse en GPU de consumo con Docker y la imagen `ghcr.io/iamwavecut/ninfer-all`, se despliega en estaciones de trabajo locales sin servicios en la nube.
- Evaluación de técnicas de cuantización mixta: el artefacto permite comparar por capas tipos IQ3_S/IQ3_XXS/IQ4_XS/Q4_K/IQ2_S frente al GGUF original sin recuantizar, útil para estudios de precisión efectiva.
- Servir contexto largo con latencia reducida: el uso de DFlash2 y la cabeza de propuesta sobre los 131.072 tokens más frecuentes acelera la generación en flujos de conversación o resumen continuo.
- Benchmarking de inferencia en GPUs de consumo: las etiquetas del repositorio (rtx-3090, rtx-4090, rtx-5090) indican soporte y pruebas orientadas a estas tarjetas, adecuado para comparar latencia entre arquitecturas Ampere y Ada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB para el archivo completo; 10,95 GiB residentes de pesos de texto sin torre de visión ni borradores. Con contexto completo de 262.144 tokens se requiere además la caché KV correspondiente, no cuantificada en esta ficha.
- GPU recomendadas por el autor: RTX 3090 (24 GB), RTX 4090 (24 GB) y RTX 5090 (32 GB). La tarjeta soporta desde Pascal hasta Blackwell.
- Cabida en GPU de consumo: sí, en tarjetas de 24 GB o más; la card menciona explícitamente RTX 3090, 4090 y 5090.
- Motor de despliegue: NInfer-all (fork de `iamwavecut/ninfer`), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta) y Releases en GitHub. Se requiere driver NVIDIA de la rama CUDA 13 (580 o superior) y el NVIDIA Container Toolkit. El NInfer upstream no admite este archivo.
- Otros motores (llama.cpp, vLLM, Ollama, TGI): no soportados según la información disponible, ya que el formato `.ninfer` es específico de NInfer y los tipos `gguf_*` solo existen en el fork.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| WaveCut Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all | 27B | 262.144 | `.ninfer`, NInfer-all | Apache 2.0 | Incluye visión, MTP y DFlash2; 13,99 GiB |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27B | no disponible | GGUF (IQ3_S), llama.cpp | no disponible | Base del paquete; no recuantizado aquí |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Adaptador | no disponible | Adaptador de borrado especulativo integrado en Q8 |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el NInfer upstream rechaza el archivo; cualquier otro motor (llama.cpp, vLLM, Ollama, TGI) no lo soporta según la información disponible.
- Cuantización agresiva: 3,5 bits por peso con tensores IQ2_S, Q2_K, IQ2_XS, IQ2_XXS e IQ1_M puede degradar la precisión en tareas sensibles; no hay benchmarks publicados que lo cuantifiquen.
- Requisitos de sistema estrictos: driver NVIDIA de la rama CUDA 13 (580 o superior), NVIDIA Container Toolkit y el `--ulimit memlock=-1` indicado en la card.
- Sesgos y riesgo de alucinación: no hay datos en la información proporcionada; al ser un modelo Qwen3.8 cuantizado, se heredan los sesgos del modelo base, no documentados aquí.
- Idiomas: el repositorio no declara idiomas soportados.
- Contexto: aunque se anuncia una ventana de 262.144 tokens, la memoria KV adicional puede exceder los 24 GB de las tarjetas objetivo.
- Licencia Apache 2.0 declarada, pero la cadena de derivación incluye dos modelos base cuyo estado de licencia no se detalla en la info proporcionada.
- Proyecto comunitario con financiación solicitada por el autor: riesgo de discontinuidad en comparación con motores con mantenimiento empresarial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Adaptador DFlash2 (z-lab): https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de tipos `gguf_*`: https://github.com/iamwavecut/ninfer-all/commit/8706bfc078bc35bd571494f9904217e9fbe11c41
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto para patrocinios: https://selit.ski/#contact
- Artículos referenciados en los tags: arXiv:2604.18556 y arXiv:2605.00649 (no verificados en esta ficha)
