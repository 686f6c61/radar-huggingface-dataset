# xdev-asia/Qwen3-0.6B-litert-lm-int4

## Resumen

Qwen3-0.6B-litert-lm-int4 es una conversión del modelo Qwen3-0.6B de Alibaba Qwen al formato `.litertlm` propietario de LiteRT-LM, el runtime de inferencia on-device de Google AI Edge. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los originales de Qwen3-0.6B, únicamente convertidos y cuantizados a 4 bits con la receta blockwise `dynamic_wi4b32_afp32`. El autor de la conversión es xdev-asia, un perfil independiente, y el bundle se publica bajo licencia Apache-2.0, la misma del modelo base.

El interés de esta ficha es acotado pero relevante: permite ejecutar un modelo de la familia Qwen3 en dispositivos de borde mediante LiteRT-LM, sin necesidad de un servidor de inferencia ni de GPUs dedicadas. El resultado es un único fichero de 344 MB con contexto por defecto de 4096 tokens y una caché KV de 32771 posiciones, lo que lo sitúa en la categoría de modelos pequeños para despliegue local en móvil, portátil o embebido.

Conviene subrayar que el autor marca el estado como experimental: el bundle se generó e inspeccionó, pero no se ha validado en dispositivo. Además, el repositorio no incluye model card con datos de entrenamiento, benchmarks ni evaluación de calidad tras la cuantización, por lo que cualquier decisión de producción debe partir de una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); empaquetada en formato LiteRT-LM |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens por defecto; cache KV de 32771 posiciones; longitudes de prefill 128 y 1024 |
| Tipos de cuantizacion | Solo int4, receta blockwise `dynamic_wi4b32_afp32` (pesos 4 bits por bloque de 32, activaciones fp32) |
| Idiomas soportados | no disponible (la model card no los declara; hereda los del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (fichero `Qwen3-0.6B-int4.litertlm`, 344 MB, SHA-256 `a11211e28aeb97887ccf6c7ac61b8561f52a140cb5e07bfaf12bad207fbff629`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-0.6B original, un transformer decoder-only de 0,6 mil millones de parámetros. Esta conversión no introduce cambios arquitectónicos: el proceso consiste en exportar los pesos de Hugging Face con `litert-torch export_hf` y aplicar la receta de cuantización `dynamic_wi4b32_afp32`, que agrupa los pesos en bloques de 32 elementos a 4 bits y mantiene las activaciones en fp32. El resultado es un grafo de prefill y decode solo texto, con soporte para longitudes de prefill de 128 y 1024 tokens.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni las fases de alineación (RLHF/DPO) en la documentación proporcionada; esos detalles corresponden a la model card del modelo base Qwen3-0.6B, no incluida aquí. La conversión se realizó con `litert-torch-nightly` 0.11.0.dev20261205, tardó 4 minutos y alcanzó un pico de 26 GB de memoria en un MacBook M3 Max con 36 GB de RAM. El runtime mínimo requerido es LiteRT-LM 0.19.0.

## Capacidades

- Generación de texto solo texto: el bundle es explícitamente text-only, sin visión ni audio.
- Razonamiento y generación de código heredados del modelo base Qwen3-0.6B, si bien no hay evaluación publicada tras la cuantización.
- Soporte de tool calling y function calling: no disponible en la documentación; depende de las capacidades del modelo base y del soporte del runtime LiteRT-LM.
- Soporte de agentes y razonamiento multi-paso: no disponible; el contexto por defecto de 4096 tokens limita cadenas de razonamiento largas.
- Capacidades multilingües: no disponibles en la model card; heredadas del modelo base.
- Modo thinking (etiquetas think): no documentado en esta conversión.
- Inferencia on-device con prefill por lotes de 128 o 1024 tokens.

## Casos de uso

- Asistentes locales en móvil o portátil: el fichero de 344 MB y el runtime LiteRT-LM permiten ejecutar generación de texto en el propio dispositivo, sin conexión ni servidor, útil para aplicaciones de notas o chat offline.
- Clasificación y extracción de información en el borde: con contexto de 4096 tokens se pueden procesar correos, mensajes o fragmentos de documento y devolver etiquetas o campos estructurados sin enviar datos a la nube.
- Autocompletado y redacción asistida en aplicaciones de escritorio: la latencia de un modelo de 0,6 B en int4 es compatible con sugerencias interactivas en CPU o GPU integrada.
- Prototipado de pipelines LiteRT-LM: sirve como banco de pruebas para validar el formato `.litertlm`, la receta de cuantización y el runtime 0.19.0 antes de invertir en modelos mayores.
- Filtrado y moderación local de texto: un modelo pequeño puede actuar como primera capa de cribado en dispositivos con recursos limitados, derivando los casos dudosos a un modelo mayor en servidor.
- Educación y demos de IA on-device: permite mostrar inferencia de un modelo Qwen3 en hardware de consumo sin infraestructura cloud, con un único fichero versionado por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad tras la cuantización, ni comparaciones con el modelo base en fp16, ni datos de latencia o throughput en dispositivo.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 344 MB; se debe prever memoria adicional para el runtime, la caché KV (32771 posiciones) y los buffers de activación. Como referencia, la conversión completa requirió 26 GB de pico en el proceso de exportación, no en inferencia.
- GPU recomendadas: no disponible. LiteRT-LM está orientado a aceleradores de borde (CPU, GPU integrada, NPU) más que a GPUs de centro de datos.
- Cabe en GPU de consumo: sí, por tamaño; la ejecución dependerá del soporte de LiteRT-LM para el backend concreto (CPU, GPU o NPU del dispositivo).
- Opciones de despliegue: LiteRT-LM 0.19.0 o superior, con el fichero `.litertlm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es específico de LiteRT-LM.
- Latencia y throughput: no disponibles; el autor indica que el bundle no se ha validado en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-0.6B-litert-lm-int4 (este) | 0,6 B | 4096 por defecto | `.litertlm` int4 | Apache-2.0 | Experimental, sin validar en dispositivo |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | safetensors | Apache-2.0 | Modelo original de referencia |
| Otras conversiones LiteRT-LM de la familia Qwen3 | 0,6 B | variable | `.litertlm` | Apache-2.0 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar calidad o rendimiento frente al modelo base u otras conversiones.

## Limitaciones y advertencias

- Estado experimental: el autor declara que el bundle no se ha validado en dispositivo; no hay garantía de que funcione correctamente en hardware real.
- Sin evaluación de calidad: no se han publicado métricas que cuantifiquen la pérdida de precisión introducida por la cuantización int4.
- Solo texto: no admite visión, audio ni otras modalidades.
- Contexto limitado: 4096 tokens por defecto, insuficiente para documentos largos o cadenas de agente extensas.
- Idiomas no declarados: la model card no especifica cobertura lingüística; debe verificarse con el modelo base antes de usarlo en producción multilingüe.
- Riesgo de alucinación: inherente a un modelo de 0,6 B; la cuantización puede agravarlo y no hay datos que lo midan.
- Sesgos: no documentados en esta conversión; heredados del modelo base y de su dataset de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-0.6B y del runtime LiteRT-LM.
- Dependencia de runtime: requiere LiteRT-LM 0.19.0 o superior; no es portable a otros motores de inferencia sin reconversión.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/xdev-asia/Qwen3-0.6B-litert-lm-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Scripts de conversión del autor: https://github.com/xdev-asia/xedge-model
