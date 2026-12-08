# raspy135/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es una compilación cuantizada en precisión mixta del fine-tune comunitario `nokeepai/Qwen4-35B-A3B-Unbound`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B` del equipo Qwen. El autor de esta versión es el usuario de Hugging Face raspy135, que la publica como checkpoint compatible con ModelOpt para su propio motor de inferencia, SmallTide. El objetivo es claro: reducir el peso en disco y en memoria de un modelo MoE de gran tamaño sin recurrir a una recuantización GGUF, manteniendo intactas las capas críticas en BF16.

El modelo base es un transformer de mezcla de expertos (MoE) con 56.823.261.843 parámetros totales según los safetensors (la nomenclatura comercial "35B-A3B" sugiere unos 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque el recuento real de tensores es mayor). Esta versión ocupa 46,9 GB repartidos en 11 shards, frente a los 106 GB del checkpoint BF16 original, lo que supone una reducción de aproximadamente 2,3 veces.

La relevancia de esta ficha radica en dos factores: por un lado, demuestra una estrategia de cuantización selectiva (NVFP4 para los expertos enrutados, FP8 para la tabla PLE, BF16 para el resto) que permite ejecutar un MoE grande en GPUs de consumo; por otro, hereda el carácter "uncensored" del fine-tune Unbound, lo que implica riesgos de seguridad explícitos que el propio autor advierte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida GDN/QSA, tabla PLE de n-gramas, torre de visión de 27 capas y cabecera MTP para decodificación especulativa |
| Parámetros totales | 56.823.261.843 (según safetensors); nomenclatura comercial 35B-A3B |
| Parámetros activos | no disponible (la nomenclatura sugiere ~3B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (E2M1, bloque 16 con escalas F8_E4M3 y F32), FP8 E4M3, BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, esquema ModelOpt con `config.json` y `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas (layers 0-39) que contienen 10.240 expertos enrutados. Incorpora componentes poco habituales: atención GDN y QSA, una tabla PLE (probablemente "positional language embedding" o similar) de n-gramas de 160M × 128 entradas en la capa 1, una torre de visión de 27 capas y una cabecera MTP (multi-token prediction) para decodificación especulativa. La tabla PLE tiene un "bake" en las capas 10 y 28 según la model card.

El reparto de precisión es la innovación principal de esta compilación: los 10.240 expertos enrutados se cuantizan a NVFP4 (16,91 GiB), la tabla PLE se mantiene en FP8 E4M3 (19,07 GiB), y las capas densas, expertos compartidos, GDN, QSA, HC, `embed_tokens`, `lm_head`, la torre de visión y la cabecera MTP se conservan en BF16 exacto (unos 7,7 GiB en total). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune Unbound. La decodificación especulativa se apoya en el drafter DFlash 2 (`RadixArk/Qwen4-35B-A3B-Dflash2`).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think), con temperatura específica recomendada de 0,93 durante la fase de razonamiento.
- Capacidad de visión gracias a la torre de visión de 27 capas conservada en BF16.
- Generación de código y matemáticas (implícito en la familia Qwen4, sin benchmarks publicados en la información disponible).
- Soporte multilingüe limitado a inglés, chino y categoría "multilingual" genérica.
- Decodificación especulativa mediante cabecera MTP y drafter DFlash 2, orientada a reducir latencia.
- Comportamiento "uncensored": sigue instrucciones que el modelo base rechaza, sin capa de seguridad añadida.
- No se confirma en la información disponible soporte explícito de tool calling o function calling, ni de razonamiento multi-paso agéntico más allá del modo thinking.

## Casos de uso

- Investigación sobre alineación y seguridad: el carácter uncensored permite estudiar cómo responde un MoE grande sin capas de rechazo, en entornos controlados y con moderación externa obligatoria.
- Despliegue en GPUs de consumo: gracias a la cuantización NVFP4/FP8 y al motor SmallTide, puede ejecutarse en tarjetas de 12 GB o 16 GB con LRU in-place por capa, lo que habilita experimentación local con un MoE de gran tamaño.
- Servicio de API compatible con OpenAI: SmallTide expone un endpoint en `http://127.0.0.1:8000`, lo que permite integrar el modelo en pipelines existentes que ya hablan el protocolo OpenAI.
- Procesamiento de documentos con componente visual: la torre de visión en BF16 permite tareas de comprensión de imágenes y texto combinados, aunque sin benchmarks publicados que confirmen su calidad.
- Generación de texto creativo sin filtros: para proyectos editoriales o de ficción que requieran respuestas no restringidas, siempre con revisión humana posterior.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de NVFP4 frente a BF16 en un MoE concreto, dado que las capas densas y de visión se conservan exactas.
- Prototipado de decodificación especulativa: la combinación de cabecera MTP y drafter DFlash 2 permite estudiar el impacto en throughput de estas técnicas en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo son 46,9 GB en disco; en SmallTide la tabla PLE (19,07 GiB) se transmite desde NVMe sin ocupar VRAM, por lo que el consumo efectivo ronda los 24-28 GiB según configuración.
- GPUs recomendadas: el autor cita soporte para NVIDIA CUDA de 12 GB a 96 GB y AMD RDNA 4 con HIP, incluyendo DGX Spark / GB10.
- Cabe en GPUs de consumo: sí, en tarjetas de 12 GB y 16 GB mediante In-Place Per-Layer LRU con 0,00% de pesos de experto omitidos; también en 24 GB y 32 GB con perfiles automáticos.
- Opciones de despliegue: SmallTide (motor nativo del autor), runtimes compatibles con ModelOpt NVFP4. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 y la cabecera MTP están diseñadas para reducirlos, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4 (este) | 56.823.261.843 | no disponible | NVFP4 + FP8 + BF16 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (nomenclatura) | no disponible | BF16 (106 GB) | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound | ~35B (nomenclatura) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~35B (nomenclatura) | no disponible | NVFP4 + FP8 | no disponible | Hugging Face |

La diferencia principal frente al base y al Unbound es el tamaño (46,9 GB frente a 106 GB) y la precisión mixta; frente a RadixArk, comparte esquema de cuantización pero parte del fine-tune Unbound en lugar del modelo estándar. No hay datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Modelo uncensored: sigue instrucciones que el Qwen4 base rechaza y no incorpora capa de seguridad; el autor advierte explícitamente de no exponerlo a usuarios finales sin moderación propia.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks publicados no puede acotarse su magnitud.
- Sesgos: no documentados en la información disponible; al derivar de Qwen4 y de un fine-tune comunitario, cabe esperar los sesgos del corpus original y del proceso de "desbloqueo".
- Idiomas: solo inglés, chino y "multilingual" genérico; el castellano no está confirmado como idioma soportado.
- Contexto: la longitud de ventana no se especifica, lo que impide planificar cargas de trabajo con documentos largos.
- Dependencia del ecosistema SmallTide: el checkpoint está pensado para ese motor y para runtimes ModelOpt NVFP4; no se confirma compatibilidad con vLLM, llama.cpp u Ollama.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada al integrador toda la responsabilidad legal y ética sobre las salidas.
- Cero descargas y cero likes en el momento de la ficha: no hay validación comunitaria de la calidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/raspy135/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor SmallTide: https://github.com/raspy135/SmallTide
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
