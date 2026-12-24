# Pixfanthav/Mage-Flow-Edit-Turbo-Kroma

## Resumen

Mage-Flow Edit-Turbo-Kroma es una redistribución del modelo de edición de imágenes Mage-Flow (desarrollado originalmente por Microsoft) empaquetada por el usuario Pixfanthav para la aplicación Metheus, anteriormente conocida como Kroma. La aplicación ejecuta modelos de imagen sobre la NPU de teléfonos con procesador Qualcomm Snapdragon, y estos ficheros están dispuestos en el formato propio del motor Metheus.

El repositorio contiene el transformer en fp16 y en bloques cuantizados a 8 bits, el codificador de texto basado en Qwen3-VL-4B (text encoder y vision encoder) y un VAE exportado a ONNX. No es un modelo utilizable en otros entornos: los pesos están reorganizados según el formato de Metheus y la propia model card advierte de que el software de terceros no puede cargarlos directamente.

Es relevante para el desarrollo en el borde (edge AI) en móviles Android con NPU, aunque el modelo original se publica bajo MIT con la advertencia de Microsoft de que es sólo para investigación y no para despliegue en productos o servicios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer de difusión image-to-image con codificador de texto Qwen3-VL-4B (componente vision incluido) y VAE en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 y 8 bits (i8 por bloques en el transformer) |
| Idiomas soportados | no disponible |
| Licencia | MIT para Mage-Flow; Apache 2.0 para las partes de Qwen3-VL-4B |
| Formato de pesos | layout propietario de Metheus (transformer fp16/i8, text_encoder fp16/q8) y VAE en ONNX |

## Arquitectura y entrenamiento

Mage-Flow es un modelo de edición de imágenes (pipeline image-to-image) de Microsoft. En este repositorio se redistribuye con los pesos reformateados por Metheus: el transformer está disponible en fp16 y en ficheros por bloques a 8 bits (transformer_i8, que comparte las capas no cuantizadas con la versión fp16). El codificador de texto corresponde a la parte de texto de Qwen3-VL-4B (última capa y normalización final, en fp16 o 8 bits, según la carpeta text_encoder / text_encoder_q8), y las capas restantes se encontraban en Krea-2-Turbo-Kroma. El componente de visión de Qwen3-VL-4B está en la carpeta vision. El VAE se exporta a ONNX.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas específicas, ya que la model card no los recoge. Las únicas modificaciones aplicadas por Metheus que se documentan son el cambio de formato numérico, la reorganización al layout del motor y la exportación del VAE a ONNX.

## Capacidades

- Edición y generación de imágenes (pipeline image-to-image) con el modelo base Mage-Flow.
- Codificación de texto basada en Qwen3-VL-4B, incluyendo la torre de visión de Qwen3-VL-4B.
- Ejecución optimizada en la NPU de procesadores Snapdragon mediante la aplicación Metheus.
- Selección entre formato fp16 y 8 bits desde la pantalla de descarga de la app.
- No disponibles en la documentación: tool calling, uso como agente, soporte multilingüe explícito, modo thinking, audio u otras modalidades.

## Casos de uso

- Edición de imágenes en móviles con NPU Snapdragon: Metheus descarga e infiere el modelo en el dispositivo, y permite elegir entre fp16 y 8 bits según los recursos disponibles.
- Retoque y transformación local de fotos: al tratarse de un pipeline image-to-image, encaja en aplicaciones de edición que modifican una imagen de entrada preservando estructura.
- Pruebas de concepto en investigación de modelos de imagen en el borde: el modelo base está bajo MIT, aunque Microsoft restringe su uso a fines de investigación.
- Experimentación con cuantización a 8 bits: la distribución incluye bloques cuantizados (transformer_i8, text_encoder_q8) útiles para evaluar calidad frente a fp16 en entornos con memoria limitada.
- Integración en la propia aplicación Metheus como caso de uso directo, ya que el repositorio está diseñado exclusivamente para ese motor.
- Evaluación de arquitecturas de codificador de texto con Qwen3-VL-4B como componente de edición de imágenes, revisando la torre de visión en la carpeta vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 14,1 GB en total, incluyendo las variantes fp16 y 8 bits y los componentes de Qwen3-VL-4B y el VAE.
- El tamaño de VRAM concreto no está disponible en la documentación.
- Diseñado para ejecutarse en la NPU de teléfonos con Qualcomm Snapdragon a través de la aplicación Metheus.
- La app descarga los ficheros por sí misma y se seleccionan los formatos (fp16 o 8 bits) desde la pantalla de descarga.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Origen | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mage-Flow Edit-Turbo-Kroma | Pixfanthav (redistribución de Mage-Flow) | image-to-image, formato Metheus | MIT (Mage-Flow) + Apache 2.0 (Qwen3-VL-4B) | Hugging Face, repo de 14,1 GB |
| Mage-Flow (base) | Microsoft / Comfy-Org | image-to-image | MIT con restricción de uso | Hugging Face (Comfy-Org/Mage-Flow) |
| Krea-2-Turbo-Kroma | no disponible | no disponible | no disponible | no disponible (mencionado como origen de capas del text encoder) |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Los ficheros están en el layout de Metheus y la model card indica explícitamente que no deben cargarse en otro software.
- Microsoft advierte en su README sobre los modelos Mage: "These models are released for research purposes only and are not intended for product or service deployment." Esto supone una restricción importante para uso comercial, pese a la licencia MIT.
- Aunque el repositorio es un proyecto independiente, no está avalado ni fabricado por Microsoft.
- La cuantización a 8 bits puede degradar la calidad frente a fp16; no se publican métricas para compararlas.
- El repositorio tiene 0 descargas y 0 likes, sin historial de validación por la comunidad.
- Las partes de Qwen3-VL-4B están bajo Apache 2.0 y el resto bajo MIT; hay que revisar LICENSE, LICENSE-Qwen3-VL y NOTICE antes de reutilizar.
- No se indican idiomas soportados ni sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Pixfanthav/Mage-Flow-Edit-Turbo-Kroma
- Repositorio Metheus: https://github.com/Pixfanthav/Metheus
- Modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/Mage-Flow
