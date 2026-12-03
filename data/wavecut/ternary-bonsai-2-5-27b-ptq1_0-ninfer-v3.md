# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 es un artefacto de inferencia empaquetado por WaveCut para el motor NInfer, derivado del modelo Ternary Bonsai 2.5 27B de PrismML en su variante PTQ1_0, una cuantización ternaria de aproximadamente 1,75 bits por peso. El modelo subyacente es un transformer multimodal de 27.000 millones de parámetros orientado a tareas de imagen-texto-a-texto, con una ventana de contexto de 262.144 tokens y una torre de visión heredada de Qwen3.8-27B. La relevancia de este artefacto radica en que comprime un modelo de ese tamaño en un único fichero de 6,17 GiB, lo que permite ejecutarlo en GPUs de consumo como la RTX 3090 o la RTX 4090.

El paquete no es un modelo entrenado desde cero, sino una conversión del GGUF ternario de PrismML al formato propietario `.ninfer` del motor NInfer, con componentes auxiliares en BF16 y FP32 (controles GDN, normas, convolución) y una cabeza MTP en Q4_0 para decodificación especulativa. Incluye además una cabeza de propuesta derivada de la propia cabeza de salida y la torre de visión en formatos Q4/Q5/Q6/Q8.

La licencia Apache 2.0 y el reducido espacio en disco lo convierten en una opción atractiva para desplegar un modelo de 27B multimodal en hardware asequible, aunque su uso está condicionado a la rama `master` de NInfer-all, ya que las builds estándar de NInfer rechazan el formato `gguf_ptq1_0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con capas GDN y cabeza MTP; cuantización ternaria PTQ1_0 |
| Parametros totales | 27.000 millones (aproximado, según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | PTQ1_0 ternario (~1,75 bits/peso) para proyecciones de texto, cabeza de salida y tabla de tokens; BF16/FP32 para controles GDN, normas y convolución; Q4_0 para cabeza MTP; Q4/Q5/Q6/Q8 para torre de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3), 6.625.487.872 bytes (6,17 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 64 capas con proyecciones de texto cuantizadas en bloques ternarios PTQ1_0: 128 valores ternarios empaquetados en 28 bytes, con cinco dígitos en base 3 por byte y una escala binary16 por bloque. Las proyecciones están rotadas con Hadamard tal como las almacena PrismML, y el motor restaura cada fila de token con los signos del ancho oculto. Los controles GDN (A/B), normas, convolución, `A_log` y `dt_bias` se conservan en BF16 y FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` desde `-exp(A_log)`).

La cabeza MTP proviene del bloque 64 del GGUF `-mtp` de PrismML, con matrices en Q4_0 copiadas byte a byte, y fue afinada por PrismML a partir de la cabeza de Bonsai 2. La cabeza de propuesta reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la rotación de la cabeza. La torre de visión es la de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de 262.144 tokens.
- Procesamiento de imagen y vídeo mediante la torre de visión de Qwen3.8-27B (pipeline image-text-to-text).
- Decodificación especulativa con cabeza MTP y hasta 3 tokens de borrador por ronda.
- Soporte de modo thinking (desactivable mediante configuración del servidor).
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://localhost:8080/v1`.
- Soporte de adaptador de bucle (loop adapter) que ejecuta las capas 24-39 tres veces por token.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede mantener conversaciones multi-turno con imágenes y texto gracias a su ventana de 262.144 tokens, adecuado para entornos donde la privacidad impide usar APIs en la nube.
- Análisis de documentos largos con imágenes: procesar informes, contratos o artículos con figuras intercaladas y responder preguntas sobre el contenido completo, aprovechando el contexto extendido y la torre de visión.
- Generación de código en estación de trabajo: desplegado en una RTX 4090 o RTX 5090, permite autocompletado y generación de módulos Python con decodificación especulativa MTP para reducir latencia.
- Transcripción y descripción de vídeo: la torre de visión admite vídeo, lo que permite generar descripciones, resúmenes o subtítulos de clips en pipelines locales.
- Razonamiento matemático asistido: el modo thinking y la ventana larga permiten resolver problemas paso a paso con contexto de enunciados extensos.
- Servicio interno de inferencia con API compatible OpenAI: el servidor NInfer expone endpoints OpenAI y Anthropic, facilitando la integración en aplicaciones existentes sin reescribir clientes.
- Investigación en cuantización ternaria: el artefacto sirve como referencia reproducible para estudiar el impacto de PTQ1_0 frente a PQ2_0 en latencia y calidad.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de velocidad de decodificación medida en noviembre de 2026, con una petición a la vez, greedy, thinking desactivado, KV `rk8v4` y ventana de 262.144 tokens, en cada tarjeta a su límite de potencia por defecto. La información proporcionada se interrumpe en la fila "short chat", por lo que no se dispone de los valores numéricos completos.

| Métrica | RTX 3090 | RTX 4090 | RTX 5090 | RTX PRO 6000 |
|---|---:|---:|---:|---:|
| Short chat (media de 5 respuestas de 512 tokens) | no disponible | no disponible | no disponible | no disponible |
| Decodificación en profundidad (~400 palabras tras documento largo) | no disponible | no disponible | no disponible | no disponible |
| Ocho peticiones simultáneas (8 carriles de 16.384 tokens) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 6,17 GiB; con KV cache `rk8v4`, estado GDN en FP16 y cabeza MTP, el consumo adicional depende de la ventana configurada. Para 262.144 tokens se recomienda al menos 24 GB de VRAM.
- GPUs con perfil de dispositivo integrado: RTX 3090 (420 W), RTX 4090 (450 W), RTX 5090 (575 W) y RTX PRO 6000 Blackwell Workstation Edition (600 W).
- Cabe en GPUs de consumo: sí, en RTX 3090, RTX 4090 y RTX 5090 según los perfiles incluidos.
- Otras GPUs: se calibran una vez en el primer arranque y guardan el resultado en el volumen `ninfer-cache`.
- Despliegue: motor NInfer-all (rama `master` de iamwavecut/ninfer-all), mediante binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Requiere driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit.
- Opciones de contexto: `--kv-dtype rk4v4 --rope-yarn` con mayor `--max-context` y `--kv-capacity` para ventanas extendidas.
- Visión: `--vision` activa imágenes y vídeo; `--vision-residency overlay` mantiene la torre en memoria de host fijada y toma memoria de dispositivo por codificación.
- Latencia y throughput: no disponibles en la información proporcionada (tabla truncada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 (este) | ~27B | 262.144 | Ternaria PTQ1_0 (~1,75 bits) | Apache 2.0 | `.ninfer` |
| Ternary Bonsai 2.5 27B PQ2_0 (WaveCut) | ~27B | 262.144 | PQ2_0 | Apache 2.0 | `.ninfer` |
| Ternary Bonsai 2.5 27B GGUF (PrismML) | ~27B | no disponible | PTQ1_0 / PQ2_0 en GGUF | Apache 2.0 | GGUF |

El artefacto PQ2_0 del mismo autor decodifica más rápido con MTP, con varias peticiones simultáneas y en prompts, mientras que PTQ1_0 decodifica más rápido sin drafter en todas las tarjetas medidas y deja más margen para ventanas largas. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Requiere la rama `master` de NInfer-all: las builds estándar de NInfer rechazan el formato `gguf_ptq1_0` y el auxiliar `hadamard_signs`.
- La cuantización ternaria de 1,75 bits puede degradar la calidad frente al modelo en BF16; no se han publicado evaluaciones de calidad en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no se han documentado mitigaciones específicas.
- Idiomas soportados no documentados; el chat template es `qwen3_8.jinja`, pero no se confirma cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el formato `.ninfer` y el motor NInfer-all condicionan la portabilidad.
- El modelo base es un GGUF ternario de PrismML; la conversión no incluye adaptador DFlash2.
- La tabla de rendimiento de la model card está truncada en la información disponible, por lo que no se pueden verificar latencias ni throughput.
- El uso de `--loop-adapter` requiere la release 2026-11-30.2 o superior del motor.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all (rama master): https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Documentación de GPUs: https://github.com/iamwavecut/ninfer-all/blob/master/docs/gpus.md
- Documentación de modelo bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Adaptador de bucle: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
