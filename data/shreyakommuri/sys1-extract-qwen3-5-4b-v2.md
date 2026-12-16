# shreyakommuri/sys1-extract-qwen3.5-4b-v2

## Resumen

sys1-extract-qwen3.5-4b-v2 es un ajuste fino mediante LoRA fusionado sobre Qwen/Qwen3.5-4B, desarrollado por el usuario shreyakommuri y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en extracción de JSON guiada por esquema a partir de texto largo: correos electrónicos, facturas y extractos bancarios procesados con OCR, nóminas y transcripciones de llamadas y reuniones. Su enfoque es de "sistema 1": responde directamente con el JSON, sin modo de razonamiento.

El checkpoint conserva la arquitectura del modelo base (4.660 millones de parámetros incluyendo la torre de visión, aunque el uso previsto es solo texto) y la cabeza MTP del modelo original, lo que permite decodificación especulativa. Según el autor, en el conjunto de práctica de interfaze-ai/system-one-extraction (130 registros) mejora la precisión de valores del modelo base en texto (71,5 a 89,9), imagen (51,2 a 72,5) y audio (38,9 a 47,7).

Es relevante ahora porque el modelo está pensado para despliegue en producción con vLLM y decodificación guiada por JSON schema, con una ventana de contexto de hasta 262.144 tokens, lo que lo hace apto para documentos largos y pipelines de extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen3.5-4B, con atención y atención lineal; torre de visión incluida pero no usada) |
| Parametros totales | 4,66B (incluye torre de visión, según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (configurado con `--max-model-len 262144`) |
| Tipos de cuantizacion | no disponible (pesos en bf16 tras fusionar el LoRA; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `model-mtp.safetensors` para decodificación especulativa) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA (r=32, alpha=64) aplicado sobre todas las proyecciones del modelo de lenguaje del base Qwen3.5-4B: atención, atención lineal y MLP. El LoRA se fusionó en los pesos bf16, por lo que la arquitectura resultante es idéntica a la del modelo base. Se entrenó con 3.500 registros sintéticos (facturas, extractos bancarios, correos y llamadas) durante 2 épocas; las etiquetas (totales, recuentos, sumas filtradas, fechas) se calculan en código mediante generadores sintéticos, y no se usó ningún dato de SOB en el entrenamiento.

Una innovación destacable es que el checkpoint conserva la cabeza MTP del modelo base, lo que habilita decodificación especulativa con `--speculative-config '{"method":"qwen3_next_mtp","num_speculative_tokens":2}'`. Según el autor, en el conjunto de práctica con una sola petición el tiempo mediano baja de 1,11 s a 0,59 s y el máximo de 2,70 s a 1,11 s, sin pérdida de precisión en los valores. El modelo se entrenó sin razonamiento y la plantilla de chat tiene el modo de pensamiento desactivado por defecto.

## Capacidades

- Extracción de JSON guiada por esquema (structured output) a partir de texto largo, con decodificación guiada en vLLM.
- Procesamiento de documentos de negocio: facturas, extractos bancarios, nóminas y correos electrónicos.
- Procesamiento de transcripciones de llamadas y reuniones.
- Respuesta directa sin modo de razonamiento (estilo "sistema 1"), con etiquetas think desactivadas por defecto en la plantilla de chat.
- Compatible con chat-completions y `response_format` de tipo JSON schema.
- Decodificación especulativa mediante la cabeza MTP heredada del modelo base.
- Capacidad multimodal heredada del base (pipeline image-text-to-text), pero el uso previsto y las pruebas se realizan en modo solo texto.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas OCR: el modelo recibe el texto extraído por OCR de una factura y devuelve un JSON con los campos definidos en el esquema (importes, fechas, proveedor), aprovechando la decodificación guiada de vLLM para garantizar la validez del JSON.
- Procesamiento de extractos bancarios: extracción de movimientos y agregados a partir de documentos largos, usando la ventana de 262.144 tokens para cubrir extractos extensos; el autor advierte de debilidades en agregados con muchas filas.
- Procesamiento de nóminas: extracción estructurada de conceptos salariales y retenciones a partir de texto OCR de nóminas.
- Análisis de correos electrónicos: extracción de entidades y campos de negocio (remitente, fechas, importes, referencias) de correos largos o hilos completos.
- Resumen estructurado de transcripciones de llamadas y reuniones: conversión de transcripciones a JSON con campos definidos; el autor señala debilidades en campos de texto libre de reuniones cuando se evalúan por coincidencia exacta.
- Pipelines de automatización documental en producción: integración con vLLM como servicio de chat-completions con JSON schema, con la opción de decodificación especulativa MTP para reducir la latencia (mediana de 1,11 s a 0,59 s en las pruebas del autor).
- Extracción de datos de documentos escaneados: aunque las pruebas de imagen mejoran respecto al base (51,2 a 72,5 de precisión de valores), el uso recomendado en el comando de despliegue desactiva las entradas de imagen y vídeo.

## Benchmarks y rendimiento

Resultados del conjunto de práctica interfaze-ai/system-one-extraction (130 registros, precisión de valores):

| Modalidad | Qwen3.5-4B zero-shot | sys1-extract-qwen3.5-4b-v2 |
|---|---|---|
| Texto | 71,5 | 89,9 |
| Imagen | 51,2 | 72,5 |
| Audio | 38,9 | 47,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,3 GB y los pesos están en bf16, por lo que la inferencia en bf16 requiere del orden de 10 GB o más de VRAM (estimación no confirmada por el autor).
- GPU recomendadas: el autor probó el despliegue en RTX PRO 6000; no se indican otras GPU.
- Cabe en GPU de consumo: no disponible (no se confirma en la información proporcionada).
- Opciones de despliegue: vLLM (probado con vLLM 0.34.0); en sm_120 se recomienda `VLLM_USE_FLASHINFER_SAMPLER=0` porque el JIT de FlashInfer falló en la imagen del autor. Comando de ejemplo: `vllm serve shreyakommuri/sys1-extract-qwen3.5-4b-v2 --max-model-len 262144 --limit-mm-per-prompt '{"image":0,"video":0}'`.
- Latencia y throughput estimados: con decodificación especulativa MTP y una sola petición, mediana de 0,59 s (frente a 1,11 s sin ella) y máximo de 1,11 s (frente a 2,70 s), con precisión de valores sin cambios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de valores (texto, conjunto de práctica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-qwen3.5-4b-v2 | 4,66B (incl. visión) | 262.144 | 89,9 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base, zero-shot) | 4,66B (incl. visión) | no disponible | 71,5 | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Puntos débiles declarados por el autor: agregados con muchas filas en extractos bancarios y campos de texto libre en reuniones evaluados por coincidencia exacta.
- Entrenado con datos sintéticos (3.500 registros, 2 épocas); el rendimiento en datos reales de producción puede diferir.
- El modelo está entrenado sin razonamiento: no debe usarse con `--reasoning-parser` y el modo de pensamiento está desactivado por defecto en la plantilla de chat.
- Aunque el pipeline es image-text-to-text, el uso previsto es solo texto y el despliegue recomendado desactiva imagen y vídeo.
- Idiomas soportados: no disponible; no se documenta el comportamiento multilingüe.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; la decodificación guiada por JSON schema mitiga errores de formato, no de contenido.
- Restricciones de licencia: Apache 2.0 permite uso comercial; verificar las condiciones de la licencia del modelo base Qwen/Qwen3.5-4B.
- El recuento de parámetros no está verificado por la plataforma; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyakommuri/sys1-extract-qwen3.5-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de evaluación mencionado: interfaze-ai/system-one-extraction (no se proporciona URL en la información disponible)
