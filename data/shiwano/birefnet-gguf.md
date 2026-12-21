# shiwano/birefnet-gguf

## Resumen

`shiwano/birefnet-gguf` es un repositorio de conversiones a formato GGUF del modelo BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation), desarrollado originalmente por ZhengPeng7 y empaquetado por el usuario shiwano para su uso con `imaging.cpp`. Resuelve el problema de la segmentación dicotómica de imágenes de alta resolución: separar el primer plano del fondo de una imagen y devolver la máscara correspondiente. Se publican dos variantes en F16: la versión completa (`birefnet-f16.gguf`, 464,6 MiB, con backbone Swin-L) y la versión lite (`birefnet-lite-f16.gguf`, 85,9 MiB, con backbone Swin-T).

La relevancia de esta conversión es de infraestructura: permite ejecutar un modelo de segmentación de alta calidad fuera de PyTorch, mediante la CLI de `imaging.cpp`, con pesos en un único fichero GGUF y sin dependencias de frameworks de deep learning. Los metadatos del Hub indican 44.620.338 parámetros para los pesos completos. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación dicotómica con backbone Swin (Swin-L en la variante completa, Swin-T en la lite) y módulo de referencia bilateral |
| Parametros totales | 44.620.338 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | F16 (lineales y convoluciones en F16; sesgos, normalización y embeddings posicionales en F32) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | GGUF (ggml), dos ficheros: `birefnet-f16.gguf` y `birefnet-lite-f16.gguf` |

## Arquitectura y entrenamiento

BiRefNet es una arquitectura de segmentación de imagen diseñada para segmentación dicotómica de alta resolución (DIS), es decir, la separación binaria primer plano/fondo con bordes finos. Combina un backbone Swin Transformer (Swin-L en la variante completa, Swin-T en la lite) con módulos de referencia bilateral que propagan información entre las ramas de segmentación y de detección de bordes. El artículo de referencia es "Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (Zheng et al., CAAI Artificial Intelligence Research, 2024, arXiv:2401.03407).

Esta conversión concreta no entrena el modelo: parte de los checkpoints `ZhengPeng7/BiRefNet` (commit ee8863f) y `ZhengPeng7/BiRefNet_lite` (commit 2ae66b9), y los transforma a GGUF mediante `scripts/convert/birefnet.py` de `imaging.cpp` (commit 04394cdda748). Los cambios respecto a los pesos originales se limitan al redondeo de pesos lineales y convolucionales a F16, manteniendo sesgos, parámetros de normalización y embeddings posicionales en F32. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre fases de ajuste fino o RLHF en la información proporcionada.

## Capacidades

- Segmentación dicotómica de imagen: genera una máscara que separa el primer plano del fondo de una imagen de entrada.
- Eliminación de fondo (background removal) de alta resolución con bordes finos.
- Procesamiento de imagen mediante CLI (`imaging-cli -m <modelo> -i input.png -o output`).
- Dos variantes de compromiso calidad/tamaño: Swin-L (completa) y Swin-T (lite).
- Integración con `ggen`, que usa `birefnet-f16.gguf` como pesos por defecto de `birefnet/image.matte`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Eliminación de fondo en catálogos de producto: el modelo devuelve una máscara binaria del objeto sobre fondo uniforme o complejo, apta para generar imágenes de e-commerce con fondo transparente o blanco.
- Procesamiento por lotes en pipelines de diseño gráfico: la variante lite (85,9 MiB) permite ejecutar la segmentación en entornos con recursos limitados y encadenar la máscara con composición posterior.
- Recorte automático de retratos y avatares: la variante completa, con Swin-L y bordes finos, es adecuada para cabello y detalles de contorno en imágenes de personas.
- Extracción de sujetos para datasets de visión por computador: generar máscaras de primer plano para entrenar o evaluar otros modelos de segmentación o detección.
- Integración en herramientas de edición de imagen sin dependencias de PyTorch: el formato GGUF y la CLI de `imaging.cpp` permiten desplegar la segmentación en aplicaciones nativas o entornos embebidos.
- Preprocesado para modelos generativos: aislar el sujeto antes de aplicar edición, inpainting o composición con modelos de difusión.
- Automatización de flujos de matting en vídeo o fotografía: `ggen` usa estos pesos como valores por defecto para `birefnet/image.matte`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el fichero F16 completo ocupa 464,6 MiB y el lite 85,9 MiB, por lo que el peso en memoria es inferior a 1 GB en ambos casos, más el coste de activaciones durante la inferencia.
- GPU recomendadas: no disponible. Al ser un modelo de menos de 500 MiB en F16, es compatible en principio con GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño de pesos (464,6 MiB la variante completa), aunque no hay datos de latencia ni de memoria pico publicados.
- Opciones de despliegue: `imaging.cpp` (CLI `imaging-cli`) y `ggen`, que consume `birefnet-f16.gguf` como pesos por defecto de `birefnet/image.matte`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shiwano/birefnet-gguf` (BiRefNet F16) | 44.620.338 | No aplica | Segmentación dicotómica de imagen | MIT | GGUF en Hugging Face |
| `shiwano/birefnet-gguf` (BiRefNet lite F16) | No disponible | No aplica | Segmentación dicotómica de imagen | MIT | GGUF en Hugging Face |
| `ZhengPeng7/BiRefNet` (original) | No disponible en la información | No aplica | Segmentación dicotómica de imagen | MIT | Safetensors en Hugging Face |
| `ZhengPeng7/BiRefNet_lite` (original) | No disponible en la información | No aplica | Segmentación dicotómica de imagen | MIT | Safetensors en Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de segmentación de imagen, no un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La conversión redondea pesos lineales y convolucionales a F16; puede introducir diferencias numéricas menores frente a los checkpoints originales en safetensors.
- No se han publicado métricas de rendimiento ni comparativas en la información disponible, por lo que no se puede verificar la calidad de la segmentación tras la conversión.
- La variante lite usa Swin-T en lugar de Swin-L, con menor capacidad y presumiblemente menor precisión en bordes finos; no hay datos que cuantifiquen la diferencia.
- La licencia MIT permite uso comercial, pero se recomienda revisar la atribución exigida por el artículo y el copyright de los pesos originales (Copyright (c) 2024 ZhengPeng).
- El repositorio no registra descargas ni likes, y la fecha de creación indicada es 2026-12-20, por lo que no hay evidencia de uso en producción.
- No se especifican requisitos de memoria pico, latencia ni compatibilidad con aceleradores concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/birefnet-gguf
- Modelo base completo: https://huggingface.co/ZhengPeng7/BiRefNet
- Modelo base lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Repositorio original BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- `imaging.cpp`: https://github.com/shiwano/imaging.cpp
- `ggen`: https://github.com/shiwano/ggen
- Artículo (arXiv): https://arxiv.org/abs/2401.03407
- Checkpoint base completo (commit): https://huggingface.co/ZhengPeng7/BiRefNet/tree/ee8863f3d5a45cee9a24359528309b5b8b8ced06
- Checkpoint base lite (commit): https://huggingface.co/ZhengPeng7/BiRefNet_lite/tree/2ae66b9b0d60c56f52edeb37328a1fa5e425bfcc
- Checkout de `imaging.cpp` usado en la conversión: https://github.com/shiwano/imaging.cpp/tree/04394cdda748569b0c7faf068f4b644b5ac2e570
