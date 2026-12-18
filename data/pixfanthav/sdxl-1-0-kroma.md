# Pixfanthav/SDXL-1.0-Kroma

## Resumen

SDXL-1.0-Kroma es una conversión del modelo de difusión Stability AI SDXL 1.0 (Stable Diffusion XL base 1.0) realizada por el usuario Pixfanthav para la aplicación Metheus (anteriormente Kroma), que ejecuta modelos de imagen en la NPU de teléfonos con procesador Snapdragon. No se trata de un modelo entrenado desde cero, sino de una redistribución de los pesos de SDXL reorganizados en el formato y layout propietarios del motor Metheus, con cuantizaciones en 8 y 4 bits de los bloques del transformer.

El repositorio ocupa 8,3 GB e incluye el transformer en fp16, variantes cuantizadas transformer_q8 y transformer_q4, los text encoders (con su versión q8), el VAE y una carpeta extra. Los ficheros están en formato ONNX y no están pensados para cargarse con software distinto de Metheus: la propia aplicación los descarga automáticamente. La relevancia de esta ficha es limitada fuera del ecosistema Metheus, ya que el modelo base SDXL 1.0 es el elemento con valor técnico real y esta conversión solo aporta el empaquetado para NPU móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (SDXL 1.0 base, U-Net con text encoders CLIP) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | fp16, q8 (8 bits), q4 (4 bits) en los bloques del transformer |
| Idiomas soportados | No disponibles (prompts en texto; el modelo base SDXL admite principalmente ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | ONNX, con layout propietario del motor Metheus |

## Arquitectura y entrenamiento

El modelo subyacente es SDXL 1.0 base de Stability AI, un modelo de difusión latente que genera imágenes a partir de ruido en el espacio latente mediante una U-Net condicionada por dos text encoders CLIP (uno de ellos OpenCLIP ViT-bigG). Esta conversión no modifica la arquitectura ni reentrena los pesos: según la model card, los pesos se almacenan en otro formato numérico y se reorganizan al layout del motor Metheus, y se ofrecen versiones cuantizadas a 8 y 4 bits de los bloques del transformer, compartiendo el resto con la versión fp16.

No se proporciona información sobre el proceso de entrenamiento original de SDXL 1.0 en esta ficha (número de tokens, composición del dataset, uso de RLHF o DPO), ni sobre técnicas de aceleración como decodificación especulativa. La única innovación destacable de esta conversión es el empaquetado para ejecución en NPU de Snapdragon mediante el motor Metheus.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image), heredada de SDXL 1.0.
- Generación de imágenes en resoluciones nativas de SDXL (hasta 1024x1024 en el modelo base).
- Ejecución en la NPU de teléfonos Snapdragon mediante la app Metheus.
- Selección de precisión en la descarga: fp16, q8 o q4 según el formato elegido en la pantalla de descarga de la app.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales (thinking, visión, audio) más allá de la generación de imagen.

## Casos de uso

- Generación de imágenes en dispositivos móviles: la app Metheus descarga los ficheros y ejecuta SDXL 1.0 en la NPU de un Snapdragon, permitiendo crear imágenes sin conexión a la nube en el propio teléfono.
- Prototipado de prompts en movilidad: desarrolladores que quieran probar prompts de SDXL en un dispositivo móvil antes de llevarlos a un entorno de servidor con GPU.
- Aplicaciones de creación de contenido en el dispositivo: stickers, ilustraciones o fondos generados localmente, aprovechando la cuantización q4 para reducir el consumo de memoria.
- Evaluación de la cuantización q8 frente a fp16: comparar la calidad de salida de las variantes cuantizadas del transformer en el motor Metheus para decidir el formato de descarga.
- Integración en el ecosistema Metheus: cualquier flujo de la app que requiera los pesos de SDXL en su layout específico, como la carga automática desde la pantalla de descarga.
- Investigación sobre inferencia de modelos de difusión en NPU: usar este repositorio como referencia de cómo se reorganizan los pesos de SDXL para un motor de NPU móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 8,3 GB, y las variantes q8 y q4 reducen el tamaño del transformer respecto a fp16.
- GPU recomendadas: no aplica directamente, ya que el modelo está empaquetado para la NPU de teléfonos Snapdragon mediante Metheus.
- Cabe en consumer GPU: no disponible; los ficheros no están pensados para cargarse con software distinto de Metheus.
- Opciones de despliegue: únicamente la app Metheus (https://github.com/Pixfanthav/Metheus); no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-1.0-Kroma | No disponible | No aplica | No disponible | CreativeML Open RAIL++-M | Hugging Face, formato ONNX para Metheus |
| stabilityai/stable-diffusion-xl-base-1.0 | No disponible | No aplica | No disponible | CreativeML Open RAIL++-M | Hugging Face, formato diffusers/safetensors |
| Otras conversiones de SDXL para motores móviles | No disponible | No aplica | No disponible | Depende del autor | No disponible |

La comparativa más directa es con el modelo base original de Stability AI, del que esta conversión deriva: misma licencia y misma arquitectura, pero distinto formato de pesos y distinto público objetivo (NPU móvil frente a GPU/servidor).

## Limitaciones y advertencias

- Los ficheros están en el layout del motor Metheus y no están pensados para cargarse con otro software; usarlos fuera de Metheus no está soportado.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso que se aplican a todo lo generado con el modelo; es necesario revisar LICENSE y NOTICE antes de uso comercial.
- Metheus es un proyecto independiente y no está respaldado por los creadores de SDXL (Stability AI).
- Al ser una conversión cuantizada (q8, q4) de un modelo ya existente, puede haber pérdida de calidad respecto al SDXL 1.0 original en fp16; no se documentan métricas de dicha pérdida.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma específicas más allá de las del modelo base SDXL 1.0, que no se detallan en la información proporcionada.
- El número de descargas (149) y likes (0) indica un uso muy limitado y poca validación comunitaria.
- No se proporcionan datos de benchmarks ni de rendimiento en NPU, por lo que no es posible evaluar su calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pixfanthav/SDXL-1.0-Kroma
- Proyecto Metheus (GitHub): https://github.com/Pixfanthav/Metheus
- Modelo base SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
