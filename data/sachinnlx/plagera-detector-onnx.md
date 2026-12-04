# sachinnlx/plagera-detector-onnx

## Resumen

Plagera-detector-onnx es una exportación a ONNX con cuantización int8 del modelo `fakespot-ai/roberta-base-ai-text-detection-v1`, un clasificador de texto basado en RoBERTa-base (arquitectura transformer encoder de aproximadamente 125 millones de parámetros) entrenado para distinguir texto generado por IA de texto escrito por humanos. Lo publica el usuario `sachinnlx` bajo licencia Apache-2.0, y su propósito declarado es ejecutarse íntegramente en el navegador mediante Transformers.js, dentro del producto PlagEra.

El interés de esta ficha no radica en un modelo novedoso, sino en el formato: al estar exportado a ONNX y cuantizado a int8, el clasificador puede desplegarse en cliente (WebAssembly/WebGPU) sin backend, lo que reduce costes de infraestructura y evita enviar el texto del usuario a un servidor. Es, por tanto, una pieza de infraestructura para detección de contenido sintético en aplicaciones web.

La información pública disponible es mínima: la model card se limita a una línea que identifica el modelo base y el propósito de la exportación. No hay datos publicados sobre el dataset de entrenamiento, los idiomas soportados ni métricas de evaluación, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), exportado a ONNX |
| Parametros totales | ~125 millones (heredados de RoBERTa-base; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite 512 tokens; no confirmado para esta exportación) |
| Tipos de cuantizacion | int8 (exportación ONNX cuantizada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

El modelo subyacente es `fakespot-ai/roberta-base-ai-text-detection-v1`, un RoBERTa-base adaptado como clasificador binario de secuencias (texto humano frente a texto generado por IA). RoBERTa es un transformer encoder con atención bidireccional completa, preentrenado de forma enmascarada y afinado aquí para una tarea de clasificación de una sola etiqueta. La exportación de `sachinnlx` conserva esa arquitectura y aplica cuantización int8 sobre el grafo ONNX para reducir el tamaño (el repositorio ocupa 0,1 GB) y acelerar la inferencia en entornos con recursos limitados.

No se dispone de información sobre el corpus de entrenamiento del modelo base: número de tokens, composición del dataset, proporción de texto humano frente a sintético, generadores utilizados para producir los ejemplos negativos, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. Tampoco se documenta el procedimiento exacto de cuantización (calibración estática o dinámica, granularidad por canal o por tensor) ni la pérdida de precisión asociada.

## Capacidades

- Clasificación binaria de texto: distingue entre texto escrito por humanos y texto generado por IA.
- Inferencia en navegador mediante Transformers.js sobre el grafo ONNX, sin necesidad de servidor.
- Ejecución con cuantización int8, adecuada para entornos con memoria y cómputo limitados.
- Integración sencilla en pipelines de JavaScript/TypeScript a través de la API de Transformers.js.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidades multilingües: no disponibles (no documentadas).
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Detección de contenido sintético en aplicaciones web: el modelo puede clasificar un fragmento de texto directamente en el cliente, sin enviar los datos a un servidor, lo que resulta adecuado para plataformas que manejan contenido sensible.
- Moderación de comentarios y publicaciones: integrado en el frontend de un foro o red social, permite marcar automáticamente aportaciones sospechosas de haber sido generadas por IA antes de su publicación.
- Verificación de trabajos académicos: como primera pasada en herramientas de revisión, señala textos candidatos a revisión manual por parte del docente, dejando la decisión final a un humano.
- Filtrado de contenido en pipelines de datos: en la construcción de datasets de entrenamiento, el clasificador puede descartar muestras generadas sintéticamente y preservar únicamente texto humano.
- Extensiones de navegador: al ejecutarse en el propio navegador, permite analizar el texto de una página o de un correo sin depender de una API externa.
- Análisis de reseñas y opiniones: detección de reseñas de producto o comentarios generados automáticamente en plataformas de comercio electrónico.
- Prototipado rápido: al ser un artefacto ONNX de pequeño tamaño, sirve para validar flujos de detección de IA en demos y pruebas de concepto sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor no incluye métricas de precisión, recall, F1 ni comparaciones con otros detectores, y tampoco se dispone de datos de latencia o throughput de la exportación int8.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; en torno a 150-300 MB con la cuantización int8, aunque no se ha publicado una medición oficial.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En servidor, cualquier GPU moderna (T4, A10, L4) es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU y CPU.
- Despliegue: Transformers.js en navegador (WebAssembly o WebGPU), ONNX Runtime, y potencialmente llama.cpp no aplica por no ser un modelo generativo. vLLM y TGI no están orientados a este tipo de clasificador exportado a ONNX.
- Latencia y throughput: no disponibles; dependerá del dispositivo cliente y del backend de ejecución (WASM frente a WebGPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| plagera-detector-onnx | ~125 M | no disponible | Detección de texto IA | Apache-2.0 | ONNX int8 |
| fakespot-ai/roberta-base-ai-text-detection-v1 | ~125 M | 512 tokens | Detección de texto IA | Apache-2.0 | safetensors |
| Detectores basados en RoBERTa-large (p. ej. OpenAI detector, variantes comunitarias) | ~355 M | 512 tokens | Detección de texto IA | variable | safetensors / PyTorch |

La ventaja diferencial de esta exportación frente al modelo base es el formato ONNX int8, que habilita la ejecución en navegador; el modelo base ofrece mayor fidelidad numérica y requiere un runtime de PyTorch o similar. No se dispone de datos de rendimiento comparado entre estas alternativas.

## Limitaciones y advertencias

- La model card es prácticamente inexistente: no documenta dataset, idiomas, métricas ni procedimiento de cuantización, lo que dificulta evaluar su fiabilidad.
- Los detectores de texto generado por IA tienen tasas de falsos positivos y falsos negativos notables, y suelen degradarse frente a generadores nuevos o texto editado por humanos.
- La cuantización int8 puede alterar las probabilidades de salida respecto al modelo original; no se ha publicado la pérdida de precisión.
- Riesgo de sesgo: al no conocerse la composición del corpus de entrenamiento, no puede descartarse un sesgo hacia determinados estilos, registros o variedades lingüísticas.
- Idioma: no se especifica qué idiomas cubre; es probable que el modelo base esté orientado al inglés, pero no está confirmado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base.
- Para producción: no debe usarse como único criterio en decisiones con consecuencias (académicas, laborales o legales); se recomienda combinarlo con revisión humana.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026; no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sachinnlx/plagera-detector-onnx
- Modelo base: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1
- Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de ONNX Runtime: https://onnxruntime.ai/
