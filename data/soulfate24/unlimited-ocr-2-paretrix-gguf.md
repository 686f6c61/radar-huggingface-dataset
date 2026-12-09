# Soulfate24/Unlimited-OCR-2-Paretrix-GGUF

## Resumen

Unlimited-OCR-2-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo base baidu/Unlimited-OCR-2, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) desarrollado por Baidu. El autor de la cuantización es Soulfate24, que aplica su suite Paretrix para generar versiones comprimidas del modelo original con distintos equilibrios entre fidelidad y tamaño. El modelo base cuenta con aproximadamente 2.940 millones de parámetros (2,94 B), lo que lo sitúa en la categoría de modelos pequeños-medianos aptos para despliegue en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo OCR multimodal de Baidu en entornos con recursos limitados mediante llama.cpp, sin necesidad de GPU de datacenter. Las cuantizaciones van desde Q8_0 (≈2.989 MiB) hasta Femto-21pc (≈1.250 MiB), cubriendo un rango amplio de compromisos entre calidad y huella de memoria.

El pipeline declarado es image-text-to-text, con licencia MIT y soporte multilingüe. El repositorio ocupa 31,9 GB e incluye múltiples variantes cuantizadas, lo que permite elegir el nivel de compresión según el caso de uso. La información disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2.938.670.848 (≈2,94 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el régimen de veredicto de las mediciones Paretrix usa 4096 tokens) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y variantes Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo base baidu/Unlimited-OCR-2 más allá de su naturaleza de visión-lenguaje para image-text-to-text. Se desconoce el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni innovaciones técnicas concretas del modelo original. El dato verificable es el recuento de parámetros en safetensors: 2.938.670.848.

Lo que sí está documentado es el proceso de cuantización. La suite Paretrix es una cuantización empírica y sensible a activaciones para modelos GGUF. Para cada nivel (rung), se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y se mueve cada clase de tensor de forma aislada a cada tipo, midiendo contra los logits en BF16. Un problema de mochila exacto (knapsack) planifica cada nivel a partir de esas celdas y un duelo en el régimen de veredicto decide si el plan sustituye al campeón. El régimen de veredicto se mide a contexto 4096 y con la build 12420 de llama.cpp. La suite reporta 27 dominaciones estrictas de Pareto.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, dado el pipeline image-text-to-text y las etiquetas vision y ocr.
- Generación de texto a partir de imágenes (image-text-to-text) en modo conversacional.
- Soporte multilingüe declarado en la model card.
- Ejecución mediante llama.cpp, lo que habilita despliegue local en CPU y GPU.
- Disponibilidad de múltiples niveles de cuantización para ajustar calidad frente a memoria.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Digitalización de documentos escaneados: el modelo procesa imágenes de páginas y extrae el texto mediante el pipeline image-text-to-text; las variantes Quality-36pc y Compact-33pc ofrecen un buen equilibrio entre calidad y tamaño para lotes grandes.
- Extracción de texto en aplicaciones móviles o de escritorio: las variantes Mini-30pc, Nano-27pc y Pico-24pc (1.413–1.733 MiB) permiten ejecutar el modelo en equipos con poca memoria mediante llama.cpp.
- Procesamiento de facturas y formularios: al ser un modelo OCR multimodal, puede transcribir campos de documentos estructurados; conviene validar la salida con reglas posteriores dada la ausencia de benchmarks publicados.
- Accesibilidad: conversión de imágenes con texto (capturas, carteles, documentos) a texto legible para lectores de pantalla, aprovechando el soporte multilingüe.
- Archivado y búsqueda documental: integración en pipelines que convierten imágenes en texto indexable, eligiendo la cuantización según el throughput requerido.
- Despliegue en entornos con GPU de consumo: la variante Fidelity-48pc (2.684 MiB) mantiene una KLD de 0,0074 frente a BF16, adecuada cuando se prioriza fidelidad con memoria limitada.
- Prototipado e investigación: las variantes Paretrix permiten comparar el impacto de la cuantización en la calidad OCR sin reentrenar el modelo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de calidad de cuantización medidas contra los logits en BF16:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2989 | 101,0398† | −0,1541 | 0,0071 | 1,53 % | 94,6 % |
| Fidelity-48pc | 2684 | 101,1117† | −0,0822 | 0,0074 | 1,54 % | 94,5 % |
| Q6_K-imx (stock) | 2500 | 102,2643 | +1,0704 | 0,0191 | 2,38 % | 90,7 % |
| Precision-42pc | 2339 | 101,2183 | +0,0244 | 0,0097 | 1,77 % | 93,7 % |
| Q5_K_M-imx (stock) | 2124 | 103,3608 | +2,1669 | 0,0392 | 3,51 % | 86,9 % |
| Quality-36pc | 2052 | 101,2923 | +0,0984 | 0,0167 | 2,38 % | 91,8 % |
| Compact-33pc | 1893 | 101,8315 | +0,6376 | 0,0218 | 2,52 % | 90,5 % |
| Mini-30pc | 1733 | 103,5399 | +2,3460 | 0,0291 | 3,03 % | 88,9 % |
| IQ4_XS-imx (stock) | 1572 | 104,3518 | +3,1579 | 0,1234 | 6,01 % | 77,9 % |
| Nano-27pc | 1568 | 102,1511 | +0,9573 | 0,0426 | 3,53 % | 86,1 % |
| Pico-24pc | 1413 | 105,1644 | +3,9705 | 0,0726 | 4,79 % | 82,5 % |
| IQ3_M-imx (stock) | 1389 | 111,4107 | +10,2168 | 0,2382 | 8,99 % | 69,7 % |
| Femto-21pc | 1250 | 112,2088 | +11,0149 | 0,1375 | 6,49 % | 76,2 % |

Las mediciones se realizaron a contexto 4096 y con la build 12420 de llama.cpp. El símbolo † indica valores marcados como tales en la tabla original. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 1.250 MiB (Femto-21pc) y 2.989 MiB (Q8_0) solo para los pesos; hay que añadir la memoria del contexto y del procesador de visión.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva para las variantes más pequeñas; para Q8_0 o Fidelity-48pc se recomienda 6–8 GB. GPU de datacenter (A100, H100) no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon.
- Opciones de despliegue: llama.cpp (build de referencia 12420), y por extensión herramientas compatibles con GGUF. El modelo base usa transformers; no se documenta soporte de vLLM o TGI para estas cuantizaciones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de alternativas comparables en la información proporcionada. La comparación solo puede establecerse entre las propias variantes de cuantización:

| Variante | Tamaño (MiB) | KLD | Comentario |
|---|---:|---:|---|
| Q8_0 (stock) | 2989 | 0,0071 | Máxima fidelidad, mayor huella |
| Fidelity-48pc | 2684 | 0,0074 | Fidelidad casi idéntica con ~10 % menos tamaño |
| Quality-36pc | 2052 | 0,0167 | Buen equilibrio calidad/tamaño |
| Nano-27pc | 1568 | 0,0426 | Domina a IQ4_XS-imx en KLD con tamaño similar |
| Femto-21pc | 1250 | 0,1375 | Mínima huella, mayor degradación |

Comparativa con modelos de la misma categoría (otros OCR vision-language): no disponible.

## Limitaciones y advertencias

- No se han publicado benchmarks de tareas OCR, por lo que la calidad real en documentos concretos debe validarse empíricamente.
- Las variantes de menor tamaño (Pico-24pc, Femto-21pc) presentan una degradación notable: ΔPPL de +3,97 y +11,01 respectivamente, y KLD de 0,0726 y 0,1375.
- La información sobre sesgos del modelo base no está disponible.
- Riesgo de alucinación en la transcripción de texto: sin benchmarks no puede cuantificarse; se recomienda verificación posterior en entornos de producción.
- El listado concreto de idiomas soportados no se detalla más allá de "multilingual".
- La longitud de contexto del modelo base no está documentada; las mediciones Paretrix usan 4096 tokens, que no debe confundirse con el máximo del modelo.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base baidu/Unlimited-OCR-2, ya que la cuantización hereda sus restricciones.
- El soporte está orientado a llama.cpp; otras herramientas de inferencia pueden no ser compatibles con estas cuantizaciones.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Soulfate24/Unlimited-OCR-2-Paretrix-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
