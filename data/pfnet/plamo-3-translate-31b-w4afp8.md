# pfnet/plamo-3-translate-31b-W4AFP8

## Resumen

PLaMo 3 Translate 31B W4AFP8 es la variante cuantizada del modelo de traducción especializado PLaMo 3 Translate 31B, desarrollado por Preferred Networks (PFN). El modelo base se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos orientados a traducción. Esta versión concreta aplica cuantización INT4 a los pesos y FP8 a las activaciones (W4AFP8), reduciendo el tamaño del repositorio a 17,2 GB frente a los aproximadamente 63 GB que ocuparía la versión BF16.

El modelo cubre traducción entre 53 idiomas, incluyendo español, y permite incorporar contexto circundante y glosarios para mejorar la calidad terminológica. También ofrece la posibilidad de elegir entre estilo llano y estilo cortés en la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens combinando entrada y salida, lo que permite traducir pasajes largos en una sola pasada.

Es relevante ahora porque combina un tamaño de 31.757 millones de parámetros con una cuantización agresiva que lo hace viable en infraestructura más modesta, manteniendo el mismo comando de lanzamiento en vLLM que la versión BF16. No obstante, conviene subrayar que es un modelo dedicado exclusivamente a traducción: no ha sido ajustado por instrucciones para diálogo ni para otras tareas downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family PLaMo 3, requiere custom_code) |
| Parametros totales | 31.757.456.384 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | W4AFP8 (pesos INT4, activaciones FP8); el modelo base dispone de BF16, FP8, W4A16, NVFP4, GGUF y MLX-4bit en repos separados |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | plamo-community-license (other) |
| Formato de pesos | safetensors con compressed-tensors (INT4/FP8) |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de 31.757 millones de parámetros perteneciente a la familia PLaMo 3, con soporte de código personalizado (custom_code) en la librería transformers. El modelo base PLaMo 3 Translate 31B parte de PLaMo 3 NICT, un preentrenado desarrollado conjuntamente por PFN y NICT, y se entrena posteriormente con decenas de miles de millones de tokens de datos centrados en traducción. La longitud máxima de entrenamiento fue de 32.768 tokens sumando entrada y salida.

Esta variante W4AFP8 aplica cuantización de pesos a INT4 y de activaciones a FP8 mediante la librería compressed-tensors, lo que reduce drásticamente el espacio en disco y los requisitos de memoria. La model card indica que el comando de lanzamiento en vLLM es idéntico al de la versión BF16, lo que facilita el despliegue sin cambios en el código de integración. No se detallan en la información proporcionada datos sobre composición exacta del dataset, uso de RLHF/DPO ni innovaciones de decodificación específicas.

## Capacidades

- Traducción entre 53 idiomas, incluyendo español, japonés, inglés, chino, árabe, hindi y la mayoría de lenguas europeas y asiáticas relevantes.
- Traducción bidireccional entre japonés y otros 14 idiomas evaluados, así como entre inglés y esos mismos idiomas.
- Incorporación de contexto circundante para desambiguar términos y mantener coherencia en pasajes largos.
- Soporte de glosarios para forzar terminología específica en la traducción.
- Selección de estilo llano o cortés en la salida en japonés.
- Traducción de pasajes largos en una sola pasada gracias a la ventana de 32.768 tokens combinados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo dedicado exclusivamente a traducción.
- No ha sido ajustado por instrucciones para chat ni para tareas distintas de la traducción; el texto de entrada se trata siempre como material a traducir.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede procesar pasajes largos de hasta 32.768 tokens combinados, lo que permite traducir secciones completas manteniendo coherencia terminológica mediante glosarios.
- Localización de productos y software: con soporte de 53 idiomas y glosarios, se puede integrar en pipelines de localización para traducir cadenas de interfaz y textos de marketing con terminología consistente.
- Traducción jurídica y administrativa con glosario: la posibilidad de forzar terminología específica resulta útil en dominios donde la precisión terminológica es crítica, como contratos o normativa.
- Atención al cliente multilingüe: se puede usar como motor de traducción detrás de un sistema de tickets o chat para normalizar mensajes entrantes en 53 idiomas antes de procesarlos.
- Investigación académica multilingüe: traducción de abstracts y artículos entre japonés, inglés y español, con contexto suficiente para mantener la coherencia de referencias y citas.
- Subtitulado y traducción de contenido audiovisual: la ventana de contexto permite traducir bloques de diálogo manteniendo coherencia entre intervenciones consecutivas.
- Traducción de correspondencia comercial con estilo cortés en japonés: útil para comunicaciones formales con socios japoneses, eligiendo el registro adecuado.
- Procesamiento por lotes de corpus multilingües: al ser una variante cuantizada, permite desplegar el modelo en GPUs de menor capacidad y procesar grandes volúmenes con menor coste de memoria.

## Benchmarks y rendimiento

La model card incluye una figura comparativa de calidad de traducción frente a TranslateGemma y HY-MT2, pero no proporciona los valores numéricos en texto. Los datos disponibles indican:

- La fila superior muestra la calidad de traducción japonés-inglés como media de PFTB, SaaS y WMT24++ COMET-22.
- La fila central muestra la traducción entre japonés y otros 14 idiomas, como media de FLORES+ chrF++ en ambas direcciones.
- La fila inferior muestra la traducción entre inglés y otros 14 idiomas, con la misma métrica.
- Los 15 idiomas seleccionados para FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado y tradicional, alemán, francés, vietnamita y ruso.
- La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura.

No se han publicado resultados numéricos de benchmarks en la información disponible; no se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,2 GB en pesos W4AFP8, por lo que se necesita al menos esa cantidad más overhead de activaciones y caché KV; una estimación razonable parte de 20-24 GB para secuencias cortas y crece con la longitud de contexto.
- GPU recomendadas: A100 (40/80 GB), H100, L40S y GPUs con al menos 24 GB para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) para secuencias moderadas; en contextos largos de 32.768 tokens la caché KV puede exigir más memoria.
- Opciones de despliegue: vLLM (soporte explícito según la model card, con el mismo comando que la versión BF16), transformers con custom_code. Para otras opciones (llama.cpp, Ollama, TGI) no se confirma soporte en la información disponible, aunque existen variantes GGUF y MLX en repos separados del mismo modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos disponibles | Notas |
|---|---|---|---|---|---|
| PLaMo 3 Translate 31B W4AFP8 | 31,7B | 32.768 | plamo-community-license | safetensors W4AFP8 | Variante cuantizada INT4/FP8 del 31B |
| PLaMo 3 Translate 31B BF16 | 31,7B | 32.768 | plamo-community-license | safetensors BF16 | Referencia de calidad completa |
| PLaMo 3 Translate 8B | no disponible | 32.768 | plamo-community-license | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX | Alternativa más ligera de la misma familia |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | Comparado en la figura de benchmarks de la model card |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | Comparado en la figura de benchmarks de la model card |

La model card menciona TranslateGemma y HY-MT2 como modelos de traducción especializados frente a los que se compara, pero no proporciona sus especificaciones técnicas en la información disponible.

## Limitaciones y advertencias

- Modelo dedicado exclusivamente a traducción: no ha sido ajustado por instrucciones para chat ni para otras tareas; el texto de entrada se trata siempre como material a traducir, incluso si contiene instrucciones.
- No soporta tool calling, agentes ni razonamiento multi-step.
- La cuantización W4AFP8 puede introducir degradación de calidad frente a la versión BF16; la model card no cuantifica esta pérdida en la información disponible.
- Límite de 32.768 tokens combinando entrada y salida: los pasajes más largos deben dividirse, lo que puede afectar a la coherencia entre fragmentos.
- Licencia plamo-community-license: uso personal, educativo y no comercial gratuito sin registro previo; el uso comercial está sujeto a condiciones adicionales que deben consultarse en el enlace de licencia.
- Riesgo de alucinación y de traducciones inexactas en dominios muy especializados o con terminología no cubierta por el glosario.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El modelo requiere custom_code en transformers, lo que puede complicar integraciones que no usen vLLM.
- La información sobre rendimiento numérico en benchmarks no está publicada en texto en la model card, solo en figura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-31b-W4AFP8
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: README_ja.md (en el repositorio)
- Variante 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante 31B FP8: https://huggingface.co/pfnet/plamo-3-translate-31b-FP8
- Variante 31B W4A16: https://huggingface.co/pfnet/plamo-3-translate-31b-W4A16
- Variante 31B GGUF: https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF
- Variante 31B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-31b-MLX-4bit
