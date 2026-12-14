# OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-GGUF

## Resumen

Orkhon-Bilge-gemma3-27b-translate-GGUF es una cuantización en formato GGUF del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un derivado de Gemma 3 27B desarrollado por TÜBİTAK BİLGEM mediante preentrenamiento continuado y ajuste fino para traducción entre inglés y turco. La conversión la ha realizado OrkhonAI el 11 de diciembre de 2026 sin reentrenar los pesos, y publica dos ficheros: Q4_K_M (16,6 GB) y Q8_0 (28,7 GB).

El modelo resuelve el problema de traducción automática bidireccional EN↔TR con un modelo de 27.009.346.304 parámetros (aproximadamente 27B), empaquetado en GGUF para su ejecución en llama.cpp con capa de servidor compatible con la API de OpenAI. Es relevante porque permite desplegar localmente un modelo de traducción de gran tamaño en hardware de consumo o estaciones de trabajo con GPU, sin depender de servicios en la nube.

La ventana de contexto y los detalles de cuantización adicionales no están documentados en la información disponible; el ejemplo de uso de la model card emplea `-c 4096`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 27B) |
| Parámetros totales | 27.009.346.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de uso con 4096) |
| Tipos de cuantización | Q4_K_M, Q8_0 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | gemma (Gemma Terms of Use + TÜBİTAK Bilge Additional Terms) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 27B, que TÜBİTAK BİLGEM modificó mediante preentrenamiento continuado y ajuste fino para tareas de traducción inglés-turco. OrkhonAI ha convertido los pesos sin modificar (revisión `e9e6fcf` del modelo base) a GGUF y los ha cuantizado en Q4_K_M y Q8_0. No se ha realizado ningún reentrenamiento adicional en la conversión.

La model card indica que los ficheros son solo de texto: la entrada de imagen del modelo original no está incluida en esta conversión. La tokenización se verificó con 2.240 líneas (artículos de Wikipedia turca, texto de licencia, código, URL, números largos, finales de línea CRLF y scripts mixtos; 187.038 tokens), obteniendo los mismos identificadores de token con el tokenizador original de Hugging Face y con el fichero Q4_K_M en dos builds de llama.cpp. `llama-server` renderiza el mismo prompt de chat que la plantilla original y añade el `<bos>` inicial.

## Capacidades

- Traducción bidireccional inglés-turco y turco-inglés con instrucciones en lenguaje natural (se especifica `Turkish` o `English` como idioma destino).
- Generación de texto conversacional, con soporte de chat multi-turno mediante la plantilla de Gemma 3.
- Compatible con endpoints de la API de OpenAI a través de `llama-server` (`/v1/chat/completions`).
- Soporte de prompt de sistema y de temperatura configurable (los ejemplos usan temperatura 0).
- Capacidad de traducción de texto técnico cuando se acompaña de un glosario externo (la model card documenta el uso con el glosario EN→TR de manufactura de Makhendis, unas 810 entradas).
- No incluye entrada de imagen en esta conversión GGUF, aunque el modelo base Gemma 3 sí la soporta.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Traducción de documentación técnica EN→TR en pipelines locales: el modelo puede procesar párrafos con instrucciones de idioma destino y ejecutarse en `llama-server` exponiendo un endpoint compatible con OpenAI, integrándose en scripts de CI/CD o en un servicio interno sin salida a la nube.
- Localización de contenido web o de producto: con Q4_K_M (16,6 GB) se puede ejecutar en una estación con GPU de 24 GB y traducir lotes de textos cortos a temperatura 0 para obtener salidas deterministas y reproducibles.
- Atención al cliente bilingüe EN/TR: el soporte de chat multi-turno y prompt de sistema permite mantener conversaciones con contexto de hasta 4096 tokens en el ejemplo documentado, traduciendo mensajes de usuario o respuestas de un asistente.
- Traducción de documentación de manufactura con glosario: la model card demuestra que, con el glosario de Makhendis, términos como *slush skin*, *grain retention* y *take-out robot* se traducen según el glosario, mientras que sin él el modelo produce traducciones incorrectas ("kar tabakası", "tahıl tutumu", "paket robotu").
- Traducción de artículos y contenido enciclopédico: la verificación de tokenización cubrió artículos de Wikipedia turca, por lo que el modelo es adecuado para traducir textos largos de registro enciclopédico con revisión humana posterior.
- Traducción de fragmentos con código, URL y números: la tokenización estable con scripts mixtos, URL y números largos permite traducir textos técnicos que mezclan prosa con identificadores, aunque los identificadores deben revisarse manualmente.
- Evaluación de calidad de traducción en investigación: al ser un GGUF ejecutable en llama.cpp con temperatura 0, sirve como referencia local para comparar traducciones EN↔TR frente a otros modelos o servicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traducción en la información disponible para estos ficheros GGUF. La model card indica explícitamente que no midió la calidad de traducción de los ficheros cuantizados y remite a las puntuaciones del modelo a precisión completa en la tarjeta original.

Sí se documentan mediciones de velocidad de generación en Mac Studio con M2 Ultra, 128 GB, Metal, todas las capas en GPU, temperatura 0 y siete traducciones cortas por fichero:

| Fichero | Velocidad de generación |
|---|---|
| Q4_K_M | 24,5 tokens/s |
| Q8_0 | 19,7 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,6 GB para Q4_K_M y 28,7 GB para Q8_0, más el espacio de contexto y de caché KV (el ejemplo usa `-c 4096`).
- GPU recomendadas: para Q4_K_M, GPU con 24 GB o más (RTX 4090, RTX 3090, A10G, L4, A100 40/80 GB, H100); para Q8_0, GPU con 32 GB o más (A100 40/80 GB, H100, RTX 5090 si se dispone de 32 GB).
- Cabe en GPU de consumo: Q4_K_M sí cabe en RTX 4090/3090 (24 GB) con contexto moderado; Q8_0 no cabe en GPU de consumo de 24 GB salvo con descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) probado en Homebrew build 0.9.0 (commit `cd959bae9`) y build desde fuente en el commit `3a4d304`. Ollama y LM Studio no fueron probados según la model card.
- Latencia y throughput estimados: 24,5 tokens/s (Q4_K_M) y 19,7 tokens/s (Q8_0) en M2 Ultra con todas las capas en GPU. No se documentan mediciones en GPU NVIDIA.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como referencia estructural, el modelo base es Gemma 3 27B (licencia Gemma, 27B parámetros, multimodal en su versión original), del que esta conversión GGUF elimina la entrada de imagen y añade cuantización Q4_K_M/Q8_0 para ejecución local con llama.cpp. No se han encontrado en la información disponible otros modelos comparables de traducción EN↔TR en formato GGUF con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es una conversión de terceros: TÜBİTAK BİLGEM no creó, probó ni respalda estos ficheros GGUF.
- Los ficheros son solo de texto; la capacidad de entrada de imagen del modelo original no está disponible en esta conversión.
- La calidad de traducción de los ficheros cuantizados no está medida; las puntuaciones publicadas corresponden al modelo a precisión completa.
- Riesgo de traducción literal de modismos: la model card muestra que la expresión inglesa "let the cat out of the bag" se tradujo palabra por palabra ("kediyi torbadan çıkardı"), y recomienda revisar los modismos manualmente.
- Dependencia de glosarios para terminología técnica: sin glosario, términos de manufactura se traducen de forma incorrecta ("kar tabakası", "tahıl tutumu", "paket robotu").
- Restricciones de licencia: los ficheros y sus derivados están sujetos a los Gemma Terms of Use, la Gemma Prohibited Use Policy y los TÜBİTAK Bilge Additional Terms for Gemma-based models. El uso comercial requiere revisar y aceptar dichos términos.
- Cobertura lingüística limitada a turco e inglés; no se documenta soporte para otros idiomas.
- La ventana de contexto no está especificada en la información disponible; el ejemplo de uso emplea 4096 tokens.
- No se ha probado en Ollama ni en LM Studio, por lo que la compatibilidad con esas herramientas no está garantizada.
- El modelo puede alucinar en traducciones de texto ambiguo o fuera de dominio; la model card recomienda revisión humana de cada traducción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Dataset de glosario EN→TR de manufactura: https://huggingface.co/datasets/makhendis/Makhendis-Bilge-Imalat-Ceviri-Seti
