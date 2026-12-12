# pandakingpunc/megazeka-svg-GGUF

## Resumen

Megazeka-SVG v1.2 es un modelo multimodal especializado en la conversión de imágenes y descripciones textuales a gráficos vectoriales SVG, desarrollado por el usuario independiente pandakingpunc. Se construye sobre google/gemma-4-E4B-it mediante ajuste fino con LoRA (SFT sobre 16.000 ejemplos canónicos de 128×128 píxeles) y un posterior entrenamiento con GRPO (300 pasos) usando recompensas de renderizado y CLIP-L. El resultado se distribuye en formato GGUF junto con un codificador visual mmproj, lo que permite ejecutarlo en llama.cpp con soporte multimodal.

El modelo resuelve una tarea muy concreta: generar SVG simples compuestos únicamente por elementos `<path>` en un lienzo de 128×128, a partir de una imagen de entrada o de una descripción breve en turco o inglés. Es relevante como ejemplo de especialización de un modelo base pequeño (7.500 millones de parámetros) mediante RL con recompensas visuales, aunque el propio autor lo etiqueta como beta y reconoce que no ha alcanzado los objetivos de calidad previstos para la conversión imagen→SVG.

La relevancia práctica es limitada: el modelo no supera al modelo base en generación texto→SVG y su fidelidad de forma en imagen→SVG es baja (IoU de primer plano de 0,30 en 50 imágenes de test). Aun así, el paquete GGUF + mmproj, la aplicación de escritorio para Windows y la publicación del pipeline de entrenamiento lo convierten en un punto de partida útil para quien quiera continuar el trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-E4B-it) con torre visual y adaptador mmproj |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server; no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (modelo de texto); F16 para el codificador visual mmproj |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de texto) + mmproj GGUF F16 (codificador visual); LoRA adaptador también en Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it en bf16, una arquitectura transformer multimodal con torre de visión. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 16 sobre 16.000 ejemplos SVG canónicos de 128×128 derivados de starvector/text2svg-stack: el 50 % eran pares imagen→SVG y el otro 50 % pares texto→SVG. En la versión v1.1, 8.000 descripciones de texto se reescribieron con el modelo base E4B en turco e inglés breves, y se eliminaron logotipos de marcas. El entrenamiento se realizó en una Colab Pro con GPU L4.

La versión v1.2 añade un entrenamiento con GRPO (Group Relative Policy Optimization) de 300 pasos sobre el LoRA de v1.1, usando como recompensa una combinación de renderizado y similitud CLIP-L (openai/clip-vit-large-patch14). Durante esta fase solo se entrenaron las capas de lenguaje; las capas visuales y de audio quedaron congeladas. El pipeline usa TRL y Unsloth. El modelo final se convirtió a GGUF con llama.cpp b13171 e incluye un codificador visual mmproj separado, imprescindible para la entrada de imágenes.

## Capacidades

- Conversión imagen→SVG: genera SVG de 128×128 compuestos únicamente por elementos `<path>` a partir de iconos simples de color plano.
- Conversión texto→SVG (experimental): produce SVG básicos a partir de descripciones breves en turco o inglés.
- Entrada multimodal: requiere el archivo mmproj junto con el modelo de texto para procesar imágenes.
- Generación de XML/SVG válido: la tasa de XML válido medida es del 100 % con el cortador de bucles activado.
- Capacidades heredadas del modelo base Gemma 4 E4B (conversación, instrucciones) potencialmente presentes, aunque no evaluadas ni documentadas por el autor.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas a turco e inglés según la model card.
- Modo thinking, visión general, audio: no disponible (no documentado); la torre visual se usa solo para la tarea SVG.

## Casos de uso

- Generación de iconos vectoriales simples: a partir de una imagen de referencia de un icono plano (corazón, flecha, estrella), el modelo produce un SVG de trazos simples. Adecuado para prototipado rápido, no para producción final dada la baja fidelidad de forma.
- Automatización de assets en pipelines de diseño: integrado vía llama-server, puede generar borradores SVG de 128×128 que un diseñador refine después; el cortador de bucles incorporado evita repeticiones en la salida.
- Aplicación de escritorio para Windows: el repositorio megazeka-svg-app selecciona automáticamente la cuantización según la VRAM disponible y descarga el modelo, lo que facilita probar la conversión imagen→SVG en equipos de consumo.
- Investigación en RL con recompensas visuales: el código de entrenamiento, el pipeline de datos y la función de recompensa están publicados en GitHub, lo que permite reproducir o extender el entrenamiento GRPO con CLIP-L sobre otros modelos base.
- Generación de SVG a partir de descripciones textuales breves: para bocetos de formas geométricas simples en turco o inglés, aunque el modelo base Gemma 4 E4B obtiene mejores métricas CLIP en esta tarea.
- Docencia y experimentación con modelos multimodales en llama.cpp: sirve como ejemplo funcional de despliegue de un modelo con mmproj en llama.cpp b13171 o superior, con cuantizaciones que caben en 6-12 GB de VRAM.
- Pruebas de cuantización multimodal: los archivos Q4_K_M, Q5_K_M y Q8_0 permiten comparar el impacto de la cuantización en una tarea visual concreta; el autor documenta diferencias de SSIM de hasta 0,04 entre cuantizaciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 ejemplos de test (50 imágenes + 50 textos) más 12 prompts fijos en turco, con t=0,7, top_p=0,95, top_k=64, repetition_penalty=1,05 y max_new_tokens=2048:

| Metrica | Base E4B | v1.1 + cortador | v1.2 + cortador |
|---|---:|---:|---:|
| XML valido | 86 % | 100 % | 100 % |
| Tasa de render | 85 % | 100 % | 100 % |
| Render vacio | 0 | 2 | 4 |
| Imagen→SVG SSIM (todas) | 0,363 | 0,539 | 0,541 |
| Texto→SVG CLIP (todas) | 0,288 | 0,266 | 0,267 |
| 12 prompts fijos CLIP | 0,261 | 0,252 | 0,253 |
| Longitud mediana texto→SVG | – | 432 tokens | 171 tokens |
| Longitud mediana imagen→SVG | – | 619 tokens | 377 tokens |
| Tiempo (100 + 12) | 1.017 s | 1.966 s | 1.334 s |

Prueba de humo de conversión GGUF en llama.cpp b13171, RTX 4060 8 GB, Vulkan, sobre las primeras 10 imágenes (SSIM medio en Colab bf16: 0,5216) y 12 prompts fijos:

| Cuantizacion | Render 10 imagenes | SSIM 10 imagenes | Diferencia vs Colab | Render 12 prompts | Velocidad |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 100 % | 0,5468 | +0,0252 | 100 % | 47,8 tok/s |
| Q5_K_M | 100 % | 0,4897 | -0,0319 | 100 % | 47,8 tok/s |
| Q8_0 | 100 % | 0,4778 | -0,0438 | 100 % | 37,1 tok/s |

El autor advierte que las métricas SSIM están infladas por el fondo blanco y que la métrica relevante para calidad visual es el IoU de primer plano, que se sitúa en 0,30 sobre 50 imágenes de test. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 requiere ≥ 12 GB; Q5_K_M requiere 8 GB; Q4_K_M funciona con ≤ 6 GB o en CPU.
- El codificador visual mmproj F16 ocupa 0,92 GiB adicionales y es obligatorio para la entrada de imágenes.
- GPU recomendadas: RTX 4060 8 GB (probada por el autor con Vulkan), cualquier GPU con 8-12 GB de VRAM para las cuantizaciones medias; A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, con Q4_K_M o Q5_K_M en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp (versión b13171 o superior, por el fallo de mmproj CUDA en versiones antiguas, issue #21402), llama-server con `--jinja -ngl 99`, y la aplicación de escritorio megazeka-svg-app para Windows.
- Latencia y throughput: 47,8 tok/s con Q4_K_M y Q5_K_M, 37,1 tok/s con Q8_0 en RTX 4060 8 GB con Vulkan; el conjunto de 112 pruebas tarda 1.334 s en Colab.
- Se recomienda activar la lógica del cortador de bucles (colab/dongu_kesici.py) durante la inferencia; está integrada en la aplicación de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-SVG v1.2 | 7.518 M | 4096 (usado) | Imagen/texto→SVG de 128×128 | Apache 2.0 | GGUF + mmproj en HF |
| google/gemma-4-E4B-it (base) | 7.518 M | no disponible | Multimodal general | Apache 2.0 | Pesos en HF |
| starvector/text2svg-stack | no disponible | no disponible | Texto→SVG (dataset y modelo de referencia) | no disponible | HF |

No se dispone de datos de benchmarks comparativos con otras alternativas especializadas en generación de SVG dentro de la información proporcionada. El propio autor indica que Megazeka-SVG v1.2 queda por detrás del modelo base Gemma 4 E4B en la tarea texto→SVG según la métrica CLIP (0,267 frente a 0,288).

## Limitaciones y advertencias

- Modelo en estado beta: el autor declara explícitamente que no se alcanzaron los objetivos; el IoU de primer plano es de 0,30 y las formas se distorsionan (corazones se vuelven óvalos, flechas se vuelven triángulos, estrellas se fragmentan).
- Texto→SVG por detrás del modelo base: CLIP-B/32 de 0,267 frente a 0,288 del base E4B; en los 12 prompts fijos, 0,253 frente a 0,261.
- Salida restringida: solo elementos `<path>` en un lienzo de 128×128; no admite gradientes, texto, filtros ni detalle fotográfico.
- Riesgo de bucles de repetición de números en la generación; se recomienda el cortador de bucles durante la inferencia.
- Las métricas SSIM están infladas por el fondo blanco; no deben usarse como indicador principal de calidad.
- Idiomas limitados a turco e inglés; no hay soporte documentado de castellano.
- Compatibilidad de llama.cpp: versiones anteriores a b13171 pueden sufrir cuelgues de mmproj con CUDA (issue #21402); es necesario actualizar.
- Licencia Apache 2.0 permite uso comercial, pero la baja calidad de salida hace desaconsejable su uso en producción sin revisión humana.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que indica ausencia de validación por parte de la comunidad.
- El modelo base Gemma 4 E4B puede arrastrar sesgos propios no evaluados en esta ficha; el autor no documenta análisis de sesgo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-svg-GGUF
- Adaptador LoRA en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-svg
- Código de entrenamiento y evaluación en GitHub: https://github.com/pandakingpunc/megazeka-svg
- Aplicación de escritorio para Windows: https://github.com/pandakingpunc/megazeka-svg-app
- Informe de tamaño de entrada: https://github.com/pandakingpunc/megazeka-svg/blob/main/reports/v1.2/girdi_boyutu.md
- Cortador de bucles: https://github.com/pandakingpunc/megazeka-svg/blob/main/colab/dongu_kesici.py
- Release de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
- Issue de llama.cpp sobre mmproj CUDA: https://github.com/ggml-org/llama.cpp/issues/21402
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de referencia: https://huggingface.co/starvector/text2svg-stack
- Modelo CLIP-L usado como recompensa: https://huggingface.co/openai/clip-vit-large-patch14
