# WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PQ2_0 NInfer v3 es un artefacto de inferencia del modelo Ternary Bonsai 2.5 27B de PrismML, empaquetado en formato `.ninfer` (v3) por WaveCut para el motor NInfer. Se trata de una cuantización ternaria a 2,125 bits por peso (formato PQ2_0) del modelo original, con proyecciones de texto, cabeza de salida, torre de visión y cabeza MTP (multi-token prediction) integradas en un único fichero de 7,37 GiB. El modelo subyacente es un transformer de 27B parámetros con arquitectura híbrida que incluye capas GDN (gated delta network) y ventana de contexto de 262.144 tokens.

La relevancia de este artefacto radica en que permite ejecutar un modelo de 27B parámetros con capacidades multimodales (image-text-to-text) en GPUs de consumo como la RTX 3090 o la RTX 4090, gracias a la compresión ternaria y a un motor de inferencia especializado (NInfer) con decodificación especulativa mediante MTP. El fichero incluye además una cabeza de propuesta derivada de la cabeza de salida para los 131.072 tokens más frecuentes, lo que acelera la decodificación especulativa.

El modelo base se distribuye bajo licencia Apache 2.0, y este artefacto de cuantización conserva la misma licencia. Está pensado para despliegues en producción con servidor compatible con las APIs de OpenAI y Anthropic, y requiere una versión específica de NInfer (rama `master` de `iamwavecut/ninfer-all`) que soporte el formato `t2_g128_fp16` y las señales de Hadamard; las builds estándar de NInfer rechazan este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GDN (gated delta network), atención con rotación de Hadamard; incluye torre de visión y cabeza MTP |
| Parametros totales | 27B (modelo base); el artefacto cuantizado ocupa 7,37 GiB |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (ventana nativa del release); ampliable con `--kv-dtype rk4v4 --rope-yarn` y mayor `--max-context`/`--kv-capacity` |
| Tipos de cuantizacion | Ternaria PQ2_0 (2,125 bits por peso) para proyecciones de texto, cabeza de salida y tabla de tokens; BF16/FP32 para controles GDN, normas, convolución, `A_log`, `dt_bias`; Q4_0 para cabeza MTP; Q4/Q5/Q6/Q8 para torre de visión |
| Idiomas soportados | no disponible (la model card no enumera idiomas; los benchmarks incluyen una respuesta en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (v3), fichero único de 7.916.473.344 bytes; modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo base Ternary Bonsai 2.5 27B es un transformer de 27B parámetros con 64 capas de proyecciones de texto y arquitectura híbrida que combina capas GDN (gated delta network) con atención estándar. La cuantización ternaria PQ2_0 almacena los códigos ternarios con escalas binary16 por grupo de 128 pesos, y las proyecciones se almacenan con rotación de Hadamard (cada proyección lleva el vector de signos de su ancho de entrada, y el motor restaura cada fila de token con los signos del ancho oculto). Los controles GDN (`A_log`, `dt_bias`), las normas y las convoluciones se conservan en BF16/FP32 para preservar la precisión.

El artefacto incluye una cabeza MTP (multi-token prediction) de una capa con matrices en bloques Q4_0, copiada byte a byte del GGUF `-mtp` del release; PrismML la fine-tuneó a partir de la cabeza de Bonsai 2. También incluye una cabeza de propuesta construida a partir de las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la rotación de la cabeza, que se usa para el borrador especulativo salvo que se pase `--full-draft-head`. La torre de visión es la del Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: modelo de 27B parámetros con ventana de 262.144 tokens, adecuado para tareas de razonamiento de contexto largo.
- Generación de código: los benchmarks de la model card incluyen la generación de un módulo Python como prueba de decodificación.
- Matemáticas: los benchmarks incluyen un problema de palabras (word problem) como prueba de decodificación.
- Multimodalidad: pipeline `image-text-to-text`; la torre de visión (Qwen3.8-27B) permite procesar imágenes y vídeo con el flag `--vision`.
- Decodificación especulativa: cabeza MTP con `--spec mtp --draft-tokens 3`, y cabeza de propuesta para los 131.072 tokens más frecuentes.
- Servidor compatible con APIs de OpenAI y Anthropic en `http://localhost:8080/v1`.
- Soporte de contexto largo: 262.144 tokens nativos, ampliable con `rk4v4` y RoPE YaRN.
- Adaptador de bucle opcional (`--loop-adapter`) que ejecuta las capas 24-39 tres veces por token (adaptador de Jason Titus, requiere release 2026-11-30.2 o superior).
- Soporte multilingüe: no confirmado explícitamente; los benchmarks incluyen una respuesta en ruso.
- Tool calling / function calling: no se menciona explícitamente en la información disponible.

## Casos de uso

- Asistente de código en producción: el modelo puede generar módulos Python y mantener conversaciones multi-turno con contexto largo (262.144 tokens), integrándose en pipelines de CI/CD mediante el servidor compatible con OpenAI API.
- Análisis de documentos extensos: con 262.144 tokens de ventana, puede procesar informes, contratos o bases de código completas en una sola pasada, y responder con razonamiento sobre el contenido.
- Procesamiento de imágenes y vídeo: con `--vision`, la torre Qwen3.8-27B permite describir imágenes, extraer texto de capturas o analizar fotogramas de vídeo, con la opción `--vision-residency overlay` para mantener la torre en memoria host fijada y ahorrar VRAM.
- Despliegue en estaciones de trabajo con GPU de consumo: cabe en una RTX 3090 o RTX 4090 (7,37 GiB de pesos), lo que permite ejecutar un modelo de 27B en hardware asequible para prototipado e investigación.
- Servicio de chat multiusuario: el artefacto está optimizado para varias peticiones simultáneas (ocho carriles de 16.384 tokens en los benchmarks), adecuado para un endpoint interno de atención al cliente o asistente de documentación.
- Razonamiento multi-paso con contexto largo: la ventana de 262.144 tokens y la decodificación especulativa MTP permiten tareas de agente que requieran mantener estado y documentos extensos, aunque el soporte explícito de tool calling no está documentado.
- Experimentación con cuantización ternaria: investigadores pueden usar el artefacto para estudiar el rendimiento de pesos ternarios a 2,125 bits por peso en tareas de generación y multimodalidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (noviembre de 2026, una petición a la vez, greedy, thinking off, KV `rk8v4`, ventana de 262.144 tokens, cada tarjeta a su límite de potencia por defecto):

| Métrica | RTX 3090 | RTX 4090 | RTX 5090 | RTX PRO 6000 |
|---|---:|---:|---:|---:|
| Chat corto, sin drafter (tok/s) | 92,8 | 109,2 | 166,1 | 167,2 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de la tabla anterior son exclusivamente de velocidad de decodificación.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 7,37 GiB; a ello hay que sumar la caché KV (configurable con `--kv-capacity`, hasta 262.144 tokens con `rk8v4`) y el estado GDN (`--gdn-state-fp16`). La VRAM total depende de la ventana configurada y de si se activa la visión.
- GPU recomendadas: RTX 3090 (420 W), RTX 4090 (450 W), RTX 5090 (575 W), RTX PRO 6000 Blackwell Workstation Edition (600 W); todas con perfil de dispositivo integrado en NInfer.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090, según los benchmarks publicados.
- Otras GPU: se calibran una vez en el primer arranque y guardan el resultado en el volumen `ninfer-cache`.
- Opciones de despliegue: motor NInfer (rama `master` de `iamwavecut/ninfer-all`), imagen Docker `ghcr.io/iamwavecut/ninfer-all`; requiere driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit. Las builds estándar de NInfer rechazan este fichero.
- Latencia y throughput: 92,8 tok/s en RTX 3090, 109,2 tok/s en RTX 4090, 166,1 tok/s en RTX 5090 y 167,2 tok/s en RTX PRO 6000 para chat corto sin drafter. Con MTP y ocho peticiones simultáneas (ocho carriles de 16.384 tokens) el rendimiento no se detalla numéricamente en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 (este artefacto) | 27B | 262.144 | Ternaria PQ2_0 (2,125 bits/peso) | Apache 2.0 | Hugging Face, formato `.ninfer` v3 |
| Ternary Bonsai 2.5 27B PTQ1_0 (NInfer v3) | 27B | 262.144 (mayor margen para ventanas largas) | Ternaria PTQ1_0 | Apache 2.0 | Hugging Face, formato `.ninfer` v3 |
| Ternary Bonsai 2.5 27B GGUF (PrismML) | 27B | no disponible | Ternaria en GGUF | Apache 2.0 | Hugging Face, GGUF |

Según la model card, PQ2_0 es más rápido con MTP, con varias peticiones simultáneas y en prompts; PTQ1_0 decodifica una petición más rápido sin drafter en todas las tarjetas medidas y deja más margen para ventanas largas. No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona con la rama `master` de `iamwavecut/ninfer-all`; las builds estándar de NInfer lo rechazan porque `t2_g128_fp16` y el uso auxiliar `hadamard_signs` solo existen en esa línea.
- Requisitos de driver: necesita driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para el despliegue con Docker.
- Precisión ternaria: la cuantización a 2,125 bits por peso puede degradar la calidad frente al modelo en BF16; no se han publicado benchmarks de calidad que cuantifiquen esta pérdida.
- Sin adaptador DFlash2: Bonsai 2.5 no dispone de adaptador DFlash2.
- Idiomas: no se documenta la lista de idiomas soportados; solo se confirma una respuesta en ruso en los benchmarks, por lo que el rendimiento en otros idiomas es desconocido.
- Tool calling: no se documenta soporte explícito de function calling, lo que limita su uso en pipelines de agentes que dependan de esta capacidad.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la model card; aplican los riesgos habituales de los modelos de lenguaje de 27B.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un motor (NInfer) cuya licencia y condiciones de uso no se detallan en la información disponible.
- La cabeza de propuesta cubre solo los 131.072 tokens más frecuentes; para el resto se requiere `--full-draft-head`.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3)
- [Modelo base (PrismML Ternary Bonsai 2.5 27B GGUF)](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- [Variante PTQ1_0 en NInfer v3](https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3)
- [Repositorio NInfer (Neroued)](https://github.com/Neroued/ninfer)
- [Repositorio NInfer-all (iamwavecut)](https://github.com/iamwavecut/ninfer-all)
- [Commit de referencia 312a964da6](https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e)
- [Documentación del adaptador de bucle](https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md)
- [Lista de GPU con perfil integrado](https://github.com/iamwavecut/ninfer-all/blob/master/docs/gpus.md)
- [Adaptador Looped-Qwen3.8-27B-Adapter-NInfer-v3](https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3)
