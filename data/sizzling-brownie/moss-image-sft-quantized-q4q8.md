# Sizzling-Brownie/MOSS-Image-SFT-Quantized-Q4Q8

## Resumen

MOSS-Image-SFT-Quantized-Q4Q8 es una versión cuantizada de MOSS-Image-SFT, un modelo de generación de imágenes texto-a-imagen de 5.000 millones de parámetros desarrollado por el equipo OpenMOSS. La cuantización la publica el usuario Sizzling-Brownie y su objetivo es reducir los requisitos de memoria hasta el punto de que el modelo pueda ejecutarse en una GPU Tesla T4 de 16 GB, como las disponibles en el nivel gratuito de Google Colab.

La estrategia de cuantización combina dos técnicas: el codificador de texto se comprime a 4 bits en formato NF4 con doble cuantización mediante bitsandbytes, mientras que el denoiser (transformer) se cuantiza a int8. El VAE se mantiene sin cuantizar. El resultado son unos 11-13 GB de VRAM en una T4 y un tiempo de generación de aproximadamente un minuto por imagen (hasta unos tres minutos en el peor caso).

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y código de pipeline parcheado para corregir un fallo del código original al leer el dtype de cómputo de pesos cuantizados. Es relevante porque permite probar un modelo de difusión de 5B en hardware de consumo o gratuito sin necesidad de GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (pipeline MOSSImagePipeline, librería diffusers) |
| Parametros totales | 5B (según la model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 4-bit con doble cuantización (codificador de texto), int8 (denoiser), VAE sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único por componente) |

## Arquitectura y entrenamiento

El modelo base MOSS-Image-SFT es un modelo de difusión texto-a-imagen de 5.000 millones de parámetros compuesto por tres componentes: un codificador de texto, un denoiser basado en transformer y un VAE. En esta versión cuantizada, el codificador de texto se comprime a NF4 con doble cuantización y el denoiser a int8, ambos mediante bitsandbytes; el VAE permanece en precisión original.

Los cambios respecto al modelo original incluyen la consolidación de pesos en un único archivo safetensors por componente (eliminando los índices de shards obsoletos) y un parche en `pipeline_moss_image.py` para que el dtype de cómputo no se lea de los pesos cuantizados, ya que un peso int8 no es un dtype de activación válido y el código original fallaba. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image).
- Resoluciones probadas: 768×768 y 1024×576.
- Ejecución en GPU Tesla T4 en fp16 (la T4 no tiene bf16 nativo).
- Compatible con la librería diffusers mediante `DiffusionPipeline` y pipeline personalizado.
- No se ha probado en esta versión: prompting con layout-JSON, LoRAs, ComfyUI ni la demo Gradio del proyecto original.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo de generación de imágenes, no de lenguaje).

## Casos de uso

- Prototipado en Colab gratuito: investigadores y desarrolladores pueden probar un modelo de difusión de 5B en una T4 sin pagar GPU de gama alta, generando imágenes de 768×768 en aproximadamente un minuto.
- Generación de ilustraciones para maquetas y prototipos: útil para crear imágenes de relleno en interfaces, presentaciones o documentación técnica con prompts descriptivos.
- Experimentación educativa con cuantización: sirve como caso práctico para estudiar el impacto de NF4 e int8 en modelos de difusión y comparar fidelidad frente al modelo original.
- Generación de fondos y escenas para vídeo o web: con resoluciones como 1024×576 se pueden producir fondos panorámicos para cabeceras o thumbnails.
- Pruebas de concepto de pipelines de difusión personalizados: el repositorio incluye código de pipeline parcheado que puede servir de base para integrar el modelo en flujos propios.
- Evaluación de calidad bajo cuantización: útil para medir la pérdida de fidelidad (especialmente en texto renderizado pequeño) antes de decidir si desplegar la versión completa en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no ha sido evaluado formalmente ni en calidad ni en velocidad frente al original.

## Requisitos de hardware

- VRAM estimada: 11-13 GB en una Tesla T4.
- GPU recomendadas: Tesla T4 (16 GB); no se han probado otras GPU en la información disponible.
- Cabe en GPU de consumo: no se especifica, pero el requisito de 11-13 GB queda por encima de GPUs de 8 GB y dentro del rango de GPUs de 12-16 GB.
- Opciones de despliegue: diffusers con `trust_remote_code=True`, `bitsandbytes`, `accelerate` y `transformers`. Versiones probadas: diffusers 0.43.0, transformers 5.24.1, bitsandbytes 0.51.0.
- Latencia y throughput estimados: aproximadamente 1 minuto por imagen en T4 (hasta ~3 minutos), con 20 pasos de inferencia y resolución 768×768 en el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT-Quantized-Q4Q8 | 5B | No disponible | NF4 + int8 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| MOSS-Image-SFT (base) | 5B | No disponible | Sin cuantizar | Apache 2.0 | Hugging Face (OpenMOSS-Team) |
| Alternativas de difusión de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de difusión de la misma categoría.

## Limitaciones y advertencias

- La cuantización puede reducir la fidelidad respecto al modelo original, de forma más notable en texto pequeño renderizado en las imágenes.
- No hay benchmarks formales de calidad ni de velocidad frente al modelo base.
- El modelo base recomienda bf16 para transformer y codificador de texto, y fp32 para el VAE; esta versión se probó en fp16 porque la T4 no soporta bf16 nativo, lo que puede introducir diferencias numéricas.
- Los valores por defecto del modelo base son 50 pasos, CFG 3 y 1024×1024; el showcase usó menos pasos y resoluciones menores por limitaciones de tiempo y memoria de la T4.
- Requiere `trust_remote_code=True` y ejecutar código del propio repositorio (`pipeline_moss_image.py`), lo que implica revisar el código antes de usarlo en producción.
- No se ha probado con layout-JSON prompting, LoRAs, ComfyUI ni la demo Gradio del proyecto original.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria de su funcionamiento.
- Licencia Apache 2.0: permite uso comercial, pero el crédito del modelo corresponde al equipo OpenMOSS.

## Enlaces

- Hugging Face: https://huggingface.co/Sizzling-Brownie/MOSS-Image-SFT-Quantized-Q4Q8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-Image
- Paper arXiv: https://arxiv.org/abs/2610.23374
