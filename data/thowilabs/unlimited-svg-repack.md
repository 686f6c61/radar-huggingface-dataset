# ThowiLabs/Unlimited-SVG-Repack

## Resumen

Unlimited-SVG-Repack es un paquete portable y autocontenido publicado por ThowiLabs que empaqueta el modelo `baidu/Unlimited-SVG` en formato GGUF cuantizado Q4_K_M junto con un runtime de llama.cpp compilado, un proyector de visión en F16, scripts de arranque y un túnel público. El modelo base es un modelo multimodal de 3,34 mil millones de parámetros totales (unos 0,5 mil millones activos por token, al ser de arquitectura MoE) derivado de DeepSeek-OCR, especializado en convertir imágenes en código SVG editable.

La relevancia del paquete es práctica: elimina el paso de compilación y las dependencias del toolkit CUDA, de modo que basta con una GPU NVIDIA con driver instalado y glibc >= 2.38 para servir el modelo con una API compatible con OpenAI. Incluye un contexto nativo de 32768 tokens y un script `serve.sh` que calcula automáticamente el contexto en función de la VRAM disponible.

El modelo resuelve el problema de la vectorización y reconstrucción de imágenes a SVG mediante generación de código estructurado, con una regla de prompt estricta: el texto debe ser literalmente `<image> SVG:` para activar el modo SVG; de lo contrario el modelo responde en modo OCR (texto y coordenadas, sin SVG).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-OCR (deepseek2-ocr): transformer MoE multimodal con proyector de visión; 12 capas, 10 cabezas KV, head_dim 128 |
| Parametros totales | 2.934.734.080 (~3,34B) |
| Parametros activos | ~0,5B por token (MoE) |
| Longitud de contexto | 32768 tokens nativos; `serve.sh` calcula el contexto desde la VRAM (mínimo 8192, tope 32768) |
| Tipos de cuantizacion | Q4_K_M (1,82 GiB); proyector de visión en F16 (787 MiB); caché KV configurable en f16, q8_0 o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); runtime llama.cpp Apache 2.0; scripts y cuaderno MIT |
| Formato de pesos | GGUF (modelo y mmproj); runtime llama.cpp build 12600 |

## Arquitectura y entrenamiento

El modelo base es `baidu/Unlimited-SVG`, una variante de DeepSeek-OCR con arquitectura deepseek2-ocr: 12 capas, 10 cabezas KV y dimensión de cabeza 128, con un proyector de visión que se sirve en precisión F16. Al ser MoE, activa aproximadamente 0,5 mil millones de parámetros por token sobre un total de 3,34 mil millones, lo que reduce el coste de inferencia por token. La cuantización Q4_K_M reduce el modelo a 1,82 GiB.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable del paquete es la integración lista para usar con llama.cpp (build 12600 con soporte de la arquitectura DeepSeek-OCR), el cálculo automático de contexto según VRAM y la gestión de caché KV por tipo de cuantización (61440, 32640 y 17280 bytes por token para f16, q8_0 y q4_0 respectivamente).

## Capacidades

- Conversión de imágenes a SVG editable: genera código SVG válido a partir de una imagen de entrada cuando el prompt es literalmente `<image> SVG:`.
- Modo OCR: con el prompt `SVG:` (sin `<image>`), el modelo responde con texto y coordenadas en lugar de SVG.
- Procesamiento multimodal de imágenes: acepta imágenes como parte `image_url` en la API compatible con OpenAI.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Servicio mediante API compatible con OpenAI en `/v1` (chat completions).
- Soporte de caché KV cuantizada para reducir uso de VRAM.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos y diagramas: convertir capturas o imágenes raster de logotipos, iconos y diagramas en SVG editable para su uso en diseño gráfico, con salida de código limpio y escalable.
- Digitalización de bocetos e ilustraciones: transformar dibujos escaneados o fotografiados en SVG para editores vectoriales, aprovechando el contexto de 32768 tokens para imágenes complejas.
- Extracción OCR estructurada: usar el modo OCR (prompt `SVG:`) para obtener texto y coordenadas de documentos e imágenes, útil en pipelines de digitalización de facturas o formularios.
- Generación de gráficos para documentación técnica: producir SVG de esquemas y diagramas para documentación, presentaciones o webs, integrándolo vía API compatible con OpenAI en herramientas internas.
- Prototipado rápido en cuadernos: el cuaderno `Unlimited-SVG-Repack.ipynb` permite probar conversiones imagen-SVG en cualquier entorno con GPU NVIDIA, útil para investigación y evaluación.
- Automatización de conversión por lotes: el script `cli.sh` permite convertir archivos en un solo paso (`./cli.sh foto.png foto.svg 0.4`), adecuado para procesar colecciones de imágenes.
- Servicio local o expuesto por túnel: `serve.sh` levanta llama-server con túnel público opcional, útil para demos o integraciones ligeras sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una verificación funcional: con una imagen de prueba (rectángulo azul, círculo rojo, triángulo verde, texto "Hola SVG", 1024x1024) el modelo generó un SVG válido de 757 bytes con las cuatro formas y el texto correcto, con 243 tokens de salida. En un servidor caliente, una imagen nueva produce el primer token en aproximadamente 1 segundo.

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 1,82 GiB y el proyector de visión 787 MiB; a ello se suma la caché KV según contexto y tipo (por ejemplo, q8_0 a 32768 tokens ≈ 1,07 GB; f16 ≈ 2,01 GB) y una reserva de 1024 MiB usada por `serve.sh`.
- GPU recomendadas: cualquier GPU NVIDIA con driver instalado y `libcuda.so.1`; el runtime incluye las librerías CUDA 12 necesarias sin requerir el toolkit CUDA.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo cuantizado; no se especifican modelos concretos en la información disponible.
- Sistema: Linux x86_64, glibc >= 2.38, `curl` y `python3`; para el cuaderno, Python 3.11+ con `gradio`.
- Opciones de despliegue: llama.cpp (build 12600 incluido: `llama-server`, `llama-mtmd-cli`), API compatible con OpenAI en `/v1`, túnel público opcional vía `tunnel.py`.
- Latencia y throughput: primer token en ~1 s en servidor caliente con la imagen de prueba; no se dispone de más datos de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base `baidu/Unlimited-SVG` deriva de DeepSeek-OCR, pero no se han facilitado cifras de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-Repack (este) | 3,34B totales (~0,5B activos) | 32768 | MIT | GGUF + runtime llama.cpp | Hugging Face |
| `baidu/Unlimited-SVG` | 3,34B totales (~0,5B activos) | 32768 | MIT | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La regla de prompt es estricta: sin el texto literal `<image> SVG:` el modelo entra en modo OCR y no genera SVG.
- Riesgo de alucinación en la reconstrucción: el SVG generado puede no reproducir fielmente formas, colores o texto de la imagen original.
- Solo se ha verificado una imagen de prueba concreta; no hay evidencia publicada de robustez ante imágenes complejas, fotografías o documentos densos.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Requisitos de plataforma restrictivos: Linux x86_64, glibc >= 2.38 y GPU NVIDIA; no se menciona soporte para CPU, macOS ni otras plataformas.
- El paquete incluye un túnel público por defecto (`TUNNEL=1`); debe desactivarse en entornos de producción para no exponer el servidor.
- La licencia MIT de los pesos permite uso comercial, pero el runtime llama.cpp se distribuye bajo Apache 2.0 y conviene revisar ambas licencias.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThowiLabs/Unlimited-SVG-Repack
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- llama.cpp: https://github.com/ggml-org/llama.cpp
