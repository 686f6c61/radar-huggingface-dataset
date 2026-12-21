# pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP

## Resumen

NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP es una reconstrucción cuantizada en formato MLX de un modelo de lenguaje de tipo mixture-of-experts (MoE) de 422.000 millones de parámetros totales y 24.000 millones activos, derivado de la arquitectura Mistral Large 5 y del checkpoint base Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored. Lo publica el usuario pastashrimps como archivo de reconstrucción de 27,05 GB que, tras aplicar el comando de restauración, reconstruye un modelo completo de 199,858 GB en disco con 2.128 tensores.

El modelo combina 36 bancos de expertos enrutados en MXFP4 (diez expertos seleccionados por token), 52 capas de decodificador, un encoder de visión Pixtral de 30 capas en BF16, un proyector multimodal y una capa draft de multi-token prediction (MTP). La particularidad de esta conversión es una poda "ZeroPruned" que elimina canales de expertos cuyos pesos salientes son exactamente cero (16,76 % de los canales), reduciendo el tamaño frente a la release oQ4e estándar de 242,88 GB.

Es relevante para desarrolladores que quieran ejecutar un modelo frontera de ~422B en hardware Apple Silicon (MLX) con cuantización oQ4e/MXFP4 y visión, aunque exige un runtime específico (oMLX) y no funciona en ecosistemas estándar como vLLM o llama.cpp sin conversión adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mistral Large 5, transformer con 52 capas de decodificador, encoder de visión Pixtral y capa draft MTP |
| Parametros totales | 422B (según nomenclatura del modelo) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (oMLX), MXFP4 para expertos, BF16 para visión y proyector, 8-bit affine para embeddings y output head |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | safetensors (MLX), 43 shards; archivo de reconstrucción de 27,05 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 52 capas de decodificador con 36 bancos de expertos enrutados, cada uno con 512 expertos, de los que se seleccionan 10 por token. Los pesos de expertos se almacenan en MXFP4 con escalas compartidas por grupos de 32 valores y un mapa de bits que preserva las posiciones originales de los canales tras la poda. Incluye además expertos compartidos, routers, capas densas y normas. El vocabulario es de 262.144 tokens con 5.632 características por token.

El modelo incorpora un encoder de visión de 30 capas Pixtral con parches de 14 × 14 píxeles (272 tensores en BF16), un proyector de visión de cuatro tensores BF16 y una capa draft de multi-token prediction con 512 expertos MXFP4 de ancho completo. La conversión se realizó con oMLX 0.8.7 sobre un corpus de calibración multilingüe y de código de 2.121 secuencias de 512 tokens (1.085.952 tokens), que informó 269 proyecciones. La poda ZeroPruned eliminó 22.145.703 de 132.120.576 canales (16,76 %) mediante una prueba de ceros exactos en la columna W2 de cada experto; la reducción por capa varía entre el 75,65 % en la capa 9 y el 0,032 % en la capa 42. No se dispone de información sobre datos de preentrenamiento, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala con 24B de parámetros activos.
- Comprensión de imágenes mediante el encoder de visión Pixtral y el proyector multimodal.
- Decodificación especulativa mediante la capa draft de multi-token prediction (MTP).
- Capacidades multilingües y de código inferidas del corpus de calibración citado (no se detallan idiomas concretos).
- Variante "uncensored" derivada del ajuste de Xylolabs, sin garantía sobre respuestas concretas.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización oQ4e/MXFP4 permiten ejecutar el modelo en equipos con memoria unificada grande (el autor reporta 46,7 tokens/s en un M5 Ultra con prompts de 4.096 tokens), útil para prototipado sin GPU dedicada.
- Análisis de documentos con imágenes: el encoder Pixtral de 30 capas permite procesar capturas, diagramas o páginas escaneadas junto con texto en un único pipeline multimodal.
- Generación de código asistida: el corpus de calibración incluye código y el modelo mantiene 24B de parámetros activos, adecuado para autocompletado y refactorización en entornos de desarrollo locales.
- Investigación sobre cuantización y poda: el repositorio incluye auditorías de tensores, tabla por capa y registro de conversión, lo que lo convierte en material reproducible para estudiar el impacto de ZeroPruned y oQ4e en la calidad de predicciones.
- Despliegue de agentes con decodificación especulativa: la capa draft MTP acelera la generación en escenarios de múltiples pasos donde la latencia importa.
- Evaluación de modelos "uncensored" en entornos controlados: útil para estudiar sesgos y comportamiento de modelos sin filtros de seguridad en investigación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Velocidad en M5 Ultra (mediana de 3 prompts Python de 4.096 tokens) | 46,7 tokens/s |
| Velocidad de la build 8-bit anterior (mismo test) | 38,9 tokens/s |
| Posiciones verificadas con predicciones idénticas tras el empaquetado | 1.434 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo restaurado ocupa 199,858 GB en disco (43 shards de 199,822 GB); el selector de oMLX muestra 195,40 GB con un margen del 5 %. Se requiere memoria unificada de al menos ~200 GB para cargar los pesos completos.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada muy grande (el autor cita un M5 Ultra). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no, por el tamaño del modelo restaurado (~200 GB).
- Opciones de despliegue: runtime oMLX (lector personalizado) con el comando de restauración del archivo de 27,05 GB; se recomienda mantener Trust Remote Code desactivado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,7 tokens/s en M5 Ultra con prompts de 4.096 tokens (mediana de tres ejecuciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP | 422B totales / 24B activos | no disponible | 46,7 tok/s en M5 Ultra | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX, 27,05 GB de reconstrucción) |
| AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ4e-mtp | 422B totales / 24B activos | no disponible | no disponible | no disponible | Hugging Face (242,88 GB) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B totales / 24B activos | no disponible | no disponible | no disponible | Hugging Face (checkpoint nativo) |

La ventaja diferencial de esta build es el tamaño reducido (43,06 GB menos que la release oQ4e estándar con visión y MTP) gracias a la poda ZeroPruned, manteniendo los expertos y escalas originales.

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license es de categoría "other"; deben revisarse las restricciones comerciales en el archivo LICENSE.md antes de usar en producción.
- El modelo es una reconstrucción: requiere ejecutar el comando de restauración para descargar los expertos enrutados desde pesos públicos fijados; el archivo de 27,05 GB no es un modelo completo por sí solo.
- Necesita el lector personalizado de oMLX; no es compatible directamente con runtimes estándar como vLLM o llama.cpp.
- La etiqueta "uncensored" describe una edición del modelo base y no garantiza el comportamiento ante prompts concretos; puede producir contenido sensible.
- La poda ZeroPruned elimina canales con pesos exactamente cero; aunque el autor verificó 1.434 posiciones con predicciones idénticas, no hay evaluación exhaustiva de calidad frente al modelo sin podar.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- El modelo fue creado y actualizado el 21 de diciembre de 2026, con 0 descargas y 0 likes, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Release oQ4e de referencia: https://huggingface.co/AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ4e-mtp
- PR de oMLX citado: https://github.com/jundot/omlx/pull/6626
