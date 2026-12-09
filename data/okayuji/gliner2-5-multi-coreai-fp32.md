# okayuji/gliner2.5-multi-coreai-fp32

## Resumen

GLiNER2.5 Multi Core AI FP32 es una conversión local del checkpoint GLiNER2.5 Multi de Fastino, publicada por el desarrollador okayuji para su uso con el runtime Core AI de Apple. GLiNER es una familia de modelos de extracción de información basada en arquitectura DeBERTa que realiza reconocimiento de entidades y clasificación de texto mediante prompts de etiquetas, sin necesidad de un LLM generativo. Este repositorio concreto empaqueta los pesos en formato `.aimodel` (FP32) junto con un tokenizador y un contrato de ejecución, orientado a inferencia on-device en macOS e iOS sobre Apple silicon.

El modelo resuelve tareas de extracción de spans y clasificación de texto de forma local, sin conexión a servicios en la nube, lo que resulta relevante para aplicaciones de privacidad estricta o despliegues embebidos. La conversión se verificó contra el modelo original en PyTorch: en 299 frases puntuadas, ambas versiones tomaron las mismas decisiones con diferencias de probabilidad de hasta 2,2e-5.

Es importante señalar que el autor documenta explícitamente que el umbral de calidad para japonés no se alcanzó en la evaluación de caso de uso (memos de inspección de vehículos). El repositorio es, por tanto, una publicación de conversión y verificación técnica, no una herramienta lista para producción en japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DeBERTa (GLiNER2.5 Multi) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (extract_long no portado) |
| Tipos de cuantización | FP32 únicamente en este repositorio |
| Idiomas soportados | japonés y multilingüe (según metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (Core AI), tokenizer.json, contract.json |

## Arquitectura y entrenamiento

El modelo subyacente es GLiNER2.5 Multi de Fastino, un modelo de extracción de información basado en un encoder DeBERTa que formula la extracción de entidades como una tarea de emparejamiento entre representaciones de spans y representaciones de etiquetas. Esta formulación permite definir entidades en tiempo de inferencia mediante prompts de etiquetas, sin reentrenamiento. La conversión a Core AI divide la inferencia en dos funciones estáticas, `encode` y `pair`, con pooling de candidatos en el lado del host y reescrituras de DeBERTa para GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El checkpoint original está fijado en el commit `2ca71aaf` y conserva la licencia Apache-2.0.

## Capacidades

- Extracción de spans de entidades definidas mediante prompts de etiquetas en tiempo de inferencia.
- Clasificación de texto y etiquetado a nivel de token.
- Procesamiento multilingüe, con soporte declarado de japonés y otros idiomas.
- Inferencia local on-device en Apple silicon mediante el runtime Core AI.
- Ejecución dividida en `encode` y `pair` con pooling de candidatos en host.
- No incluye soporte de tool calling ni de razonamiento multi-paso (no es un modelo generativo).
- No incluye visión, audio ni modo de razonamiento extendido.
- Limitado a textos de hasta 512 tokens; `extract_long` no está portado.

## Casos de uso

- Extracción de entidades en documentos locales: el modelo permite definir etiquetas como "presión", "temperatura" o "acción siguiente" y extraer sus valores de memos de inspección, manteniendo los datos en el dispositivo.
- Procesamiento de formularios y notas de campo en iOS/macOS: la app de ejemplo Swift demuestra la captura por voz y la confirmación hablada antes de registrar un resultado de inspección.
- Clasificación de texto sensible a la privacidad: al ejecutarse on-device, evita enviar contenido a servicios externos, adecuado para datos médicos, legales o industriales.
- Preetiquetado en pipelines de anotación: el modelo puede generar candidatos de spans que un humano revisa, acelerando el etiquetado de corpus multilingües.
- Extracción de información estructurada en logs y registros técnicos: útil para convertir memos no estructurados en campos normalizados (por ejemplo, `0.48メガパスカル` a `0.48`).
- Prototipado de asistentes de inspección en campo: la demo de camiones muestra la integración con entrada de voz y registro de resultados en un flujo móvil.
- Investigación en extracción zero-shot: sirve como referencia para reproducir y extender evaluaciones de GLiNER en entornos Apple.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Fidelidad de conversión (299 frases) | Mismas decisiones en todas las frases; diferencia máxima de probabilidad 2,2e-5 |
| Spans con extremo desplazado un carácter | 4 |
| Precisión de span (candidato primario, 199 memos) | 0,770 |
| Recall de span (cualquier candidato, 199 memos) | 0,871 |
| Campos principales no mencionados con falso candidato | 9 de 199 |
| Umbral pre-registrado (precisión / recall / falsos) | 0,90 / 0,80 / máx. 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Apple silicon obligatorio para la ruta Mac (probado en M4 Max de 128 GB).
- macOS 27 o superior, Xcode 27.
- Unos 1,25 GB para el repositorio y aproximadamente 1,5 GiB para la caché de especialización en primera carga (1.543.784 KiB medidos por proceso).
- No se especifican requisitos de VRAM para GPU NVIDIA; el formato `.aimodel` está orientado a Core AI de Apple.
- Despliegue mediante el runtime Core AI y la app de ejemplo CoreAISamples; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de datos de latencia o throughput agregados más allá de las mediciones de memoria indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLiNER2.5 Multi Core AI FP32 (este) | no disponible | 512 tokens | Apache-2.0 | Hugging Face, formato Core AI |
| GLiNER2.5 Multi (Fastino, original) | no disponible | no disponible | Apache-2.0 | Hugging Face, PyTorch |
| Otros modelos GLiNER | no disponible | no disponible | según variante | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no se alcanzó el umbral de calidad para japonés en la evaluación de caso de uso.
- Se observaron 9 falsos candidatos en 199 memos sobre campos no mencionados, por encima del umbral pre-registrado.
- Un score alto en un candidato individual no garantiza un formulario completo correcto (el ejemplo I001 obtuvo 0,9944 en presión pero falló en otros campos).
- Limitado a 512 tokens; `extract_long` no está portado, por lo que textos largos quedan fuera de alcance.
- No se garantiza paridad numérica en iPhone/iPad según la evaluación documentada.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación de spans en campos no presentes en el texto de entrada.
- La licencia Apache-2.0 permite uso comercial, pero la calidad en japonés no está validada para producción.
- La demo de la app registra inspecciones humanas; no diagnostica vehículos ni decide sobre su operatividad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/okayuji/gliner2.5-multi-coreai-fp32)
- [Checkpoint original GLiNER2.5 Multi](https://huggingface.co/fastino/gliner2.5-multi-v1)
- [Repositorio CoreAISamples (Swift)](https://github.com/oka-yuji/coreai-samples)
- [Guía de demo de camiones](https://github.com/oka-yuji/coreai-samples/blob/main/docs/truck-inspection.md)
- [Informe del modelo](https://github.com/oka-yuji/coreai-samples/blob/main/docs/model-reports/gliner25.md)
- [Dataset de evaluación japonés](https://huggingface.co/datasets/okayuji/ja-vehicle-inspection-memo-extraction-eval)
- [Demo de voz en iPhone en X](https://x.com/oka_yuuji/status/2112517908631040473)
- [Documentación de la CLI de Hugging Face](https://huggingface.co/docs/huggingface_hub/guides/cli)
