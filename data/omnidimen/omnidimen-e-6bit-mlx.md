# OmniDimen/OmniDimen-e-6bit-MLX

## Resumen

OmniDimen-e-6bit-MLX es una conversión cuantizada a 6 bits en formato MLX del modelo OmniDimen-e, un modelo multimodal (image-text-to-text) centrado en emociones, afinado por el equipo OmniDimen a partir de Qwen3.8-27B. La cuantización la firma Omnitopia y no incluye ajuste fino adicional: es una conversión directa del checkpoint original a un formato optimizado para Apple Silicon, lo que permite ejecutarlo en Macs con memoria unificada sin necesidad de GPUs dedicadas.

El modelo combina un language model de aproximadamente 27.356 millones de parámetros con una torre de visión que se mantiene en BF16, mientras que el LM se cuantiza con precisión de 6 bits mediante cuantización afín round-to-nearest (RTN) con grupos de 64 pesos. Se distribuye en 5 shards de safetensors con 22,78 GB de pesos en disco y está pensado para clientes compatibles con MLX-VLM.

Su relevancia actual es práctica: ofrece una vía para desplegar un modelo multimodal de ~27B en hardware de consumo de Apple (probado en un M1 Max con 64 GB de memoria unificada) con mayor precisión de pesos que la variante de 4 bits, a cambio de un mayor consumo de memoria. La licencia es MIT, lo que facilita su uso comercial, aunque hereda las advertencias del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.8-27B; tag de arquitectura qwen3_5 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín RTN, grupos de 64 pesos (LM); torre de visión y proyección en BF16; existe variante de 4 bits |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT (se incluye LICENSE-Qwen con Apache 2.0 del modelo base Qwen) |
| Formato de pesos | safetensors (MLX), 5 shards, 22,78 GB en disco |

## Arquitectura y entrenamiento

El modelo es una conversión MLX del checkpoint OmniDimen-e, que a su vez es un ajuste fino de Qwen3.8-27B orientado a emociones. La parte de lenguaje se cuantiza con el método RTN afín a 6 bits con grupo de 64, mientras que la torre de visión y sus pesos de proyección se mantienen en BF16 para preservar la calidad de la entrada visual. El preprocesamiento visual (archivos sidecar de imagen y vídeo) procede de Qwen/Qwen3.8-27B en el commit 37561816e66b5b9153b1b64c10968c18c1e6f4a0.

La receta de conversión usa la ruta RTN de MLX-VLM con los parámetros `--quantize --quant-method rtn --q-bits 6 --q-group-size 64 --q-mode affine`. No se ha realizado ningún ajuste fino adicional durante la cuantización. El checkpoint no contiene pesos draft MTP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (image-text-to-text), con OCR de imagen única validado en las pruebas locales.
- Procesamiento de vídeo: el modelo incluye archivos sidecar de preprocesamiento de vídeo, aunque la inferencia de vídeo no se probó en las comprobaciones locales.
- Enfoque en emociones, según la descripción del modelo base.
- Soporte de tool calling: no validado en esta build (no se ha benchmarkeado el tool calling de extremo a extremo).
- Razonamiento multi-paso y agentes: no disponible información específica.
- Capacidades multilingües limitadas a zh y en según la model card.

## Casos de uso

- OCR y extracción de texto en imágenes sobre Mac: el modelo ha superado una prueba de OCR de imagen única con MLX-VLM en un M1 Max, por lo que es adecuado para digitalizar documentos o capturas en local sin subir datos a la nube.
- Asistente conversacional local en chino o inglés: al ejecutarse en Apple Silicon con MLX, permite desplegar un chatbot privado en un Mac de sobremesa o portátil de gama alta.
- Análisis de imágenes con matiz emocional: dado el enfoque del modelo base en emociones, puede emplearse para clasificar o describir el tono afectivo de contenido visual en aplicaciones de investigación.
- Prototipado multimodal en investigación: la licencia MIT y el formato MLX facilitan experimentar con un modelo de ~27B en hardware de consumo sin infraestructura GPU.
- Evaluación comparativa de cuantizaciones: sirve para medir la diferencia de calidad y memoria entre la variante de 4 bits (17,07 GB de pico) y la de 6 bits (23,73 GB de pico) en tareas concretas.
- Procesamiento por lotes de imágenes en local: para pipelines de moderación o etiquetado de imágenes donde la privacidad impide usar APIs externas, siempre que el contexto y el volumen se ajusten a la memoria disponible.
- Base para ajuste fino posterior: al ser un checkpoint MLX cuantizado, puede servir como punto de partida para experimentos de adaptación en entornos Apple, aunque la cuantización limita la precisión para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones locales cualitativas: generación de texto en chino y OCR de imagen única superadas con MLX 0.32.5 y MLX-VLM 0.8.2 en un Apple M1 Max de 64 GB de memoria unificada. Los picos de memoria medidos son 17,07 GB para la variante de 4 bits y 23,73 GB para la de 6 bits. No se establece paridad con el modelo de precisión completa.

## Requisitos de hardware

- VRAM/memoria estimada: 23,73 GB de pico medido en MLX para la variante de 6 bits; 22,78 GB de pesos en disco.
- Hardware validado: Apple M1 Max con 64 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX está orientado a Apple Silicon.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual; requiere Apple Silicon con memoria unificada suficiente (se recomienda al menos 32 GB, idealmente 64 GB).
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm.generate`), cliente oMLX chat; otras herramientas MLX compatibles.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniDimen-e-6bit-MLX | 27,36B | no disponible | 6 bits RTN MLX | MIT | Hugging Face, MLX |
| OmniDimen-e-4bit-MLX | 27,36B (aprox.) | no disponible | 4 bits MLX | MIT | Hugging Face, MLX |
| OmniDimen-e (base) | 27,36B (aprox.) | no disponible | BF16 | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de los picos de memoria medidos. No se han identificado en la información disponible otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Solo se han validado pruebas cortas de generación de texto en chino y OCR de imagen única; el contexto largo y el tool calling de extremo a extremo no se han benchmarkeado en esta build.
- La inferencia de vídeo no forma parte de las comprobaciones locales, pese a incluir archivos de preprocesamiento de vídeo.
- No se establece paridad con el modelo de precisión completa; la cuantización a 6 bits puede degradar la calidad frente a BF16.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- El modelo está enfocado en emociones, lo que puede introducir sesgos en la interpretación afectiva de textos e imágenes.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- El consumo de memoria crece con la longitud de contexto y las entradas de imagen.
- Licencia MIT declarada por el modelo base, con Apache 2.0 de Qwen incluida como LICENSE-Qwen; conviene revisar ambas para uso comercial.
- El checkpoint no contiene pesos draft MTP, por lo que no se puede usar decodificación especulativa con esos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/OmniDimen/OmniDimen-e-6bit-MLX
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e
- Commit del modelo base: https://huggingface.co/OmniDimen/OmniDimen-e/tree/3f0a4d7ac7279723e89ecfab20bf2225f1f11579
- Variante de 4 bits: https://huggingface.co/OmniDimen/OmniDimen-e-4bit-MLX
- Qwen3.8-27B (origen del preprocesamiento visual): https://huggingface.co/Qwen/Qwen3.8-27B
- Commit de Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
