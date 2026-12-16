# nuvoid/radiance-unlimited-ocr-bf16

## Resumen

`nuvoid/radiance-unlimited-ocr-bf16` es una conversión al contenedor RAD2 del motor Radiance del modelo `baidu/Unlimited-OCR`, un sistema de reconocimiento óptico de caracteres (OCR) multimodal publicado por Baidu bajo licencia MIT. El repositorio no contiene pesos en formatos convencionales (safetensors o GGUF), sino un único fichero `unlimited-ocr-bf16.rad` de 6,22 GiB en precisión BF16, generado con la receta `unlimited-ocr-bf16.recipe` de `stilldeadcode/radiance:2.9.0`.

El modelo combina un tronco de texto Llama-MoE de 12 capas con arquitectura estilo DeepSeek-V2 (64 expertos enrutados más un experto compartido) y una torre de visión denominada DeepEncoder, lo que lo convierte en un modelo de imagen a texto orientado específicamente a OCR. La conversión registra un codificador de imagen (`RAD_MM_IMAGE`, patch_dim 768) sobre el tronco textual y debe servirse a través de la ruta multimodal del servidor Radiance.

Su relevancia es limitada y muy específica: se trata de una conversión técnica para usuarios del motor Radiance 2.9.0, sin cuantización disponible (el plugin cuantizado no se distribuye con esa versión) y con cero descargas y cero likes en el momento de la consulta. No aporta mejoras sobre el modelo original de Baidu; su interés radica en habilitar la inferencia de Unlimited-OCR dentro del ecosistema Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-MoE de 12 capas (estilo DeepSeek-V2: 64 expertos enrutados + experto compartido) con torre de visión DeepEncoder; arquitectura registrada en Radiance: `unlimitedocr` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 64 expertos enrutados + 1 compartido; no se indica el número de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Solo BF16. No se distribuye plugin cuantizado en Radiance 2.9.0; una sonda IQ8R (int8 rotado, group=128, escalas bf16) es rechazada por el plugin `unlimitedocr_bf16` |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de `baidu/Unlimited-OCR`) |
| Formato de pesos | Contenedor RAD2 (`.rad`), fichero `unlimited-ocr-bf16.rad` de 6.675.875.840 bytes (6,22 GiB); sha256 `b3e2f11e5cf4a8938fb7c9cada128ef9758585b05c24adb9227e9a15ce1af6ce` |

## Arquitectura y entrenamiento

La model card describe el tronco textual como un Llama-MoE de 12 capas con arquitectura de mezcla de expertos al estilo DeepSeek-V2, con 64 expertos enrutados y un experto compartido. Sobre ese tronco se monta el DeepEncoder, la torre de visión del modelo, que en Radiance se registra como codificador de imagen `RAD_MM_IMAGE` con patch_dim 768. El modelo es, por tanto, un sistema imagen-a-texto especializado en OCR, no un modelo de propósito general.

La conversión se realizó el 16 de diciembre de 2026 a partir del checkpoint `baidu/Unlimited-OCR` en el commit `17613a82366d5139300f00cf8984aef90dbfe57f`, mediante `rad-convert` con la receta `unlimited-ocr-bf16.recipe`, que no aplica ninguna regla de cuantización: todos los pesos del decodificador se mantienen en BF16 tal como los entrega el checkpoint original, y tanto el tronco MoE como la torre de visión se convierten íntegros. La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO; esa información correspondería, en su caso, a la model card del modelo original de Baidu.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): el modelo recibe imágenes y devuelve texto, según la descripción de la arquitectura en la model card.
- Procesamiento multimodal con torre de visión DeepEncoder integrada (patch_dim 768).
- No se documentan capacidades de generación de texto general, razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- No se documentan modos especiales como thinking mode, audio u otras modalidades.

## Casos de uso

- Digitalización de documentos escaneados: el modelo convierte imágenes de páginas en texto plano, adecuado para pipelines de archivo y gestión documental que necesiten extraer contenido de facturas, contratos o formularios.
- Extracción de texto en flujos de automatización con Radiance: al servirse a través de la ruta multimodal del servidor Radiance, puede integrarse en servicios ya desplegados sobre ese motor sin necesidad de un runtime adicional.
- Procesamiento por lotes de imágenes en entornos con GPU: al ser un modelo BF16 de 6,22 GiB, cabe en GPUs de consumo con suficiente VRAM y permite procesar lotes de imágenes en un servidor propio.
- Evaluación y prototipado de OCR en investigación: útil para comparar el comportamiento de Unlimited-OCR frente a otros sistemas de OCR dentro de un entorno reproducible (contenedor RAD2 con hash verificado).
- Reproducción de resultados: el contenedor incluye sha256 y el commit exacto del checkpoint de origen, lo que facilita la trazabilidad en experimentos que requieran fijar la versión del modelo.
- Base para futuras conversiones cuantizadas: la receta y el contenedor sirven como referencia para generar variantes cuantizadas cuando Radiance publique el plugin correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 6,22 GiB solo para los pesos en BF16, más el espacio de activaciones y del codificador de imagen; una estimación conservadora sitúa el requisito en torno a 8-12 GiB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Por tamaño, el modelo es viable en GPUs de consumo con 12-16 GiB o más (por ejemplo, RTX 4080/4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 12 GiB o más de VRAM, dado que los pesos ocupan 6,22 GiB en BF16.
- Opciones de despliegue: servidor Radiance 2.9.0 a través de su ruta multimodal para la arquitectura `unlimitedocr`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es RAD2 y no safetensors ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `nuvoid/radiance-unlimited-ocr-bf16` | no disponible (MoE de 12 capas, 64+1 expertos) | no disponible | RAD2 (BF16) | MIT | Conversión para Radiance 2.9.0; sin cuantización |
| `baidu/Unlimited-OCR` | no disponible | no disponible | no disponible | MIT | Modelo original de Baidu; fuente de la conversión |
| Otros modelos OCR open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La única comparación directa posible es con el modelo original `baidu/Unlimited-OCR`, del que esta ficha no puede detallar parámetros ni contexto porque la model card de la conversión no los incluye. No se dispone de información sobre alternativas de la misma categoría (OCR multimodal) en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado en la model card; en tareas de OCR, los modelos pueden generar texto plausible que no aparece en la imagen, por lo que conviene validar la salida en producción.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; el campo de idiomas del repositorio está vacío.
- Restricciones de licencia: licencia MIT heredada de `baidu/Unlimited-OCR`, que permite uso comercial con atribución y sin garantías.
- Sin cuantización disponible: el plugin `unlimitedocr_bf16` de Radiance 2.9.0 solo sirve expertos en BF16 plano; el intento de servir una variante cuantizada (IQ8R) es rechazado. La propia receta indica que las recetas de cuantización quedan como trabajo pendiente upstream.
- Dependencia de un runtime específico: el contenedor RAD2 solo es utilizable con el motor Radiance; no hay pesos en safetensors ni GGUF para otros runtimes.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento en producción.
- La conversión exige servir el modelo por la ruta multimodal del servidor Radiance; el plugin rechaza imágenes si el contenedor se convirtió sin la torre de visión (este sí la incluye).

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/nuvoid/radiance-unlimited-ocr-bf16
- Modelo original de Baidu: https://huggingface.co/baidu/Unlimited-OCR
- Motor Radiance (referencia en la model card): `stilldeadcode/radiance:2.9.0` (repositorio no enlazado en la información proporcionada)
