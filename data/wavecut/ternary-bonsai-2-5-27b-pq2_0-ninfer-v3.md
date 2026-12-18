# WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PQ2_0 NInfer v3 es un artefacto de inferencia publicado por WaveCut que empaqueta el modelo PrismML Ternary Bonsai 2.5 27B en su variante cuantizada PQ2_0 (2,125 bits por peso) para el motor NInfer, concretamente para el fork NInfer-all. No es un modelo entrenado desde cero, sino una conversión y reempaquetado del GGUF original de PrismML a un único fichero `.ninfer` de 7,37 GiB que incluye pesos de texto, torre de visión, cabeza MTP y cabeza de propuesta.

El modelo base es un transformer de 64 capas con pesos ternarios (PQ2_0, códigos ternarios con escalas binary16 por grupo de 128) y controles GDN en BF16/FP32, derivado de la familia Qwen3.8-27B según la model card. Su relevancia práctica es que permite ejecutar un modelo de 27B en GPUs de consumo (RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000) con una ventana de contexto de 262.144 tokens, algo inviable con pesos en BF16.

La advertencia principal es que el artefacto solo funciona con NInfer-all (rama `master` de iamwavecut/ninfer-all): las compilaciones estándar de NInfer rechazan el fichero porque el formato `t2_g128_fp16` y el uso auxiliar `hadamard_signs` solo existen en esa línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 64 capas con pesos ternarios (PQ2_0) y controles GDN; torre de vision Qwen3.8-27B; cabeza MTP de una capa |
| Parametros totales | 27B (nominal, segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | PQ2_0 (2,125 bits por peso) en proyecciones de texto, cabeza de salida y tabla de tokens; MTP en bloques Q4_0; torre de vision en Q4/Q5/Q6/Q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (fichero único de 7.916.473.344 bytes / 7,37 GiB), derivado de GGUF |

## Arquitectura y entrenamiento

El artefacto conserva la arquitectura del modelo base PrismML Ternary Bonsai 2.5 27B: 64 capas de proyecciones de texto representadas como códigos ternarios PQ2_0 con escalas binary16 por grupo de 128, rotadas con Hadamard tal como PrismML las almacena. Cada proyección lleva un vector de signos de su anchura de entrada, y el motor restaura cada fila de token recolectada con los signos de la anchura oculta. Los controles GDN (A/B, normas, convolución, `A_log`, `dt_bias`) se almacenan en BF16 y FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` a partir de `-exp(A_log)`).

La cabeza MTP procede del bloque 64 del GGUF `-mtp` de PrismML, con matrices en bloques Q4_0 copiadas byte a byte; PrismML la ajustó finamente a partir de la cabeza de Bonsai 2. La cabeza de propuesta reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la rotación de la cabeza, y MTP redacta a través de ella salvo que se pase `--full-draft-head`. La torre de visión es el `mmproj` de Qwen3.8-27B en formatos de grupo Q4/Q5/Q6/Q8. La plantilla de chat es la `qwen3_8.jinja` fijada por NInfer. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo de 27B con ventana de 262.144 tokens.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión Qwen3.8-27B incluida en el artefacto.
- Decodificación especulativa mediante cabeza MTP de una capa, con cabeza de propuesta de 131.072 tokens.
- Ejecución con múltiples peticiones simultáneas y prefill acelerado gracias al formato PQ2_0 (según la model card, PQ2_0 es más rápido con MTP, con varias peticiones y en prompts).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens) gracias a su ventana, lo que permite incluir historial extenso, documentación de producto y políticas sin truncar.
- Análisis de documentos extensos con imágenes: al combinar torre de visión y contexto de 262K, es adecuado para extraer información de informes, facturas o capturas junto con texto de referencia largo.
- Generación de código en producción: puede desplegarse como servicio de completado o chat en un motor NInfer-all; la decodificación especulativa con MTP reduce la latencia en prompts y en concurrencia, aunque no hay datos publicados de tool calling.
- Asistente local en estación de trabajo: con 7,37 GiB de pesos cabe en GPUs de consumo como RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000, lo que permite ejecutar un modelo de 27B en local sin depender de la nube.
- Procesamiento por lotes de prompts largos: el formato PQ2_0 está optimizado para prefill y concurrencia, por lo que es adecuado para tareas de resumen o clasificación sobre muchos documentos en paralelo.
- Evaluación e investigación de cuantización ternaria: el artefacto incluye informe de conversión y `SHA256SUMS`, lo que facilita reproducir y auditar la conversión desde el GGUF original de PrismML.
- Servicio multimodal ligero: la torre de visión en Q4/Q5/Q6/Q8 permite añadir entrada de imagen a un asistente de texto sin cargar un segundo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta comparaciones cualitativas entre las dos variantes del mismo modelo: PQ2_0 es más rápido con MTP, con varias peticiones simultáneas y en prompts, mientras que PTQ1_0 decodifica una petición más rápido sin drafter en todas las tarjetas medidas y deja más espacio para ventanas más largas. No se incluyen cifras de latencia, throughput ni puntuaciones de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.ninfer` ocupa 7,37 GiB, por lo que los pesos caben en GPUs de 12 GB o más; el margen para KV cache de 262.144 tokens y para la torre de visión no está cuantificado en la información disponible.
- GPU recomendadas según las etiquetas del repositorio: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: sí, en las tarjetas citadas (3090, 4090, 5090).
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), instalado desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan el fichero. Requiere driver NVIDIA de la rama CUDA 13, versión 580 o superior.
- Latencia y throughput estimados: no disponible; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 NInfer v3 (este) | 27B | 262.144 | PQ2_0 (2,125 bits/peso) | apache-2.0 | NInfer-all |
| Ternary Bonsai 2.5 27B PTQ1_0 NInfer-all | 27B | no disponible | PTQ1_0 | apache-2.0 | NInfer-all |
| PrismML Ternary Bonsai 2.5 27B GGUF | 27B | no disponible | GGUF ternario | no disponible | llama.cpp y compatibles |
| Qwen3.8-27B (modelo de referencia de la torre de visión) | 27B | no disponible | Q4/Q5/Q6/Q8 en el artefacto oficial | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye modelos de otros autores con datos verificables. Frente a PTQ1_0, PQ2_0 prioriza velocidad con MTP, concurrencia y prefill; frente al GGUF original, el artefacto `.ninfer` está empaquetado para NInfer-all y no es portable a otros motores.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona con NInfer-all; NInfer estándar lo rechaza porque `t2_g128_fp16` y `hadamard_signs` no existen en esa línea.
- Requiere driver NVIDIA de CUDA 13 (580 o superior); no hay soporte documentado para otras plataformas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados: no disponible; el repositorio no declara idiomas.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial, pero conviene verificar la licencia del modelo base PrismML y del componente de visión Qwen3.8-27B, no detalladas aquí.
- El modelo no incluye adaptador DFlash2.
- La cabeza de propuesta cubre solo los 131.072 tokens más frecuentes del ranking de NInfer; para el resto se requiere `--full-draft-head`.
- El autor solicita patrocinio para costear las GPUs de desarrollo de NInfer-all, lo que indica que el mantenimiento del motor depende de financiación externa.
- No hay datos de entrenamiento, dataset ni proceso de alineación, lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Modelo base (PrismML Ternary Bonsai 2.5 27B GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de referencia de las mediciones: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
