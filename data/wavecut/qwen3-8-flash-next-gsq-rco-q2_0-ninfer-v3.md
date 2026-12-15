# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3

## Resumen

Artefacto de cuantización en formato GGUF de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales y unos 6.000 millones activos por token, desarrollado originalmente por ISTA-DASLab sobre la familia Qwen3.8. Esta variante concreta, publicada por WaveCut, aplica una cuantización mixta Q2_0 (2,40 bits por peso sobre los pesos del transformer) optimizada para velocidad y pensada para ejecutarse en GPUs de consumo como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

El modelo combina 48 capas con 512 expertos enrutados cada una (10 activos por token), 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA), además de un tower de visión en BF16 que procesa imagen y vídeo. La relevancia de este artefacto radica en que permite servir un MoE de 125B en hardware de gama alta de consumo mediante el motor NInfer-all, con decodificación especulativa (DFlash2) y soporte de hasta ocho peticiones concurrentes.

La ficha describe el artefacto tal como se publica en Hugging Face, con fecha de creación en octubre de 2026 y última actualización en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 48 capas con 512 expertos enrutados (10 activos por token), 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA) |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_0 (expertos enrutados), Q2_0/Q3_K/Q4_0/Q4_K/Q5_0/Q5_K/Q6_K/Q8_0/IQ4_XS/IQ4_NL (expertos compartidos y capas), Q5_K/Q3_K (cabeza de salida y tabla de tokens), BF16 (router), Q8_0 (proyecciones hyper-connection), BF16 (tower de visión) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" con enlace a LICENSE) |
| Formato de pesos | GGUF (artefacto NInfer v3; incluye bloque MTP y drafter DFlash2) |

## Arquitectura y entrenamiento

Qwen3.8-Flash-Next es un modelo de mezcla de expertos con 48 capas, cada una con 512 expertos enrutados de los que se activan 10 por token, lo que da unos 6B parámetros activos sobre un total de 125B. La arquitectura es híbrida: 36 capas emplean Gated DeltaNet (una variante de atención lineal con estado recurrente) y 12 capas usan atención dispersa (QSA), combinando eficiencia de contexto largo con capacidad de atención selectiva. El artefacto incluye además un bloque MTP (Multi-Token Prediction) y el drafter DFlash2 para decodificación especulativa.

La cuantización aplicada por WaveCut mantiene los bloques ggml de cada tensor byte a byte respecto al GGUF de ISTA-DASLab, salvo las proyecciones hyper-connection, que se recuantizan de BF16 a Q8_0. Los expertos enrutados usan Q2_0 en las bancadas gate, up y down, con disposición expert-major para que cada experto ocupe un rango contiguo de bytes. El router se mantiene en BF16. El tower de visión es el de Qwen3.5/3.6, con 27 bloques de anchura 1152, que fusiona parches 2×2 sobre los 2560 del modelo de texto, y se incluye en BF16 (0,9 GB) como `mmproj-Qwen3.8-Flash-Next-BF16.gguf`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con un MoE de 125B parámetros totales y 6B activos.
- Procesamiento de imagen y vídeo mediante el tower de visión BF16 (pipeline image-text-to-text).
- Decodificación especulativa con DFlash2 (drafter incluido en el artefacto) y bloque MTP para acelerar la generación.
- Servicio concurrente de hasta ocho peticiones con reutilización de prefijo de prompt en NInfer-all.
- Salida estructurada (structured output) soportada por el motor NInfer-all.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 125B en GPU de consumo: el artefacto Q2_0 (2,40 bits por peso) está diseñado para ejecutarse en RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000 con el motor NInfer-all, permitiendo desplegar un modelo de gran escala sin infraestructura de centro de datos.
- Asistente multimodal con imagen y vídeo: el tower de visión BF16 (27 bloques, anchura 1152) permite procesar entradas de imagen y vídeo junto con texto en el mismo pipeline image-text-to-text.
- Servicio de chat concurrente: NInfer-all sirve hasta ocho peticiones simultáneas con reutilización de prefijo de prompt, adecuado para entornos de atención al cliente o asistentes internos con varios usuarios.
- Generación con salida estructurada: el soporte de structured output del motor permite integrar el modelo en pipelines que requieren JSON u otros formatos validables, como extracción de datos o automatización de formularios.
- Aceleración mediante decodificación especulativa: el drafter DFlash2 incluido y el bloque MTP reducen la latencia de generación en cargas de inferencia interactiva.
- Evaluación e investigación de cuantización extrema: el artefacto documenta la representación tensor a tensor (Q2_0 a Q6_K, IQ4_XS, IQ4_NL, Q8_0, BF16) y sirve como referencia para estudiar el impacto de cuantizaciones de 2,40 bits por peso en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 294,5 GB en disco; el artefacto está pensado para GPUs de consumo de gama alta (RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000), aunque no se especifica la VRAM exacta necesaria.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000 según las etiquetas del artefacto.
- Cabe en consumer GPU: sí, según las etiquetas del autor, en las GPUs mencionadas.
- Opciones de despliegue: NInfer-all (rama `master` de iamwavecut/ninfer-all, build desde el commit `5395ec30b`), imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan estos ficheros; llama.cpp, vLLM, Ollama y TGI no están indicados como compatibles en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona en NInfer-all (fork de NInfer); las builds estándar de NInfer lo rechazan. Requiere el commit `5395ec30b` o posterior de la rama `master`.
- Cuantización agresiva: 2,40 bits por peso sobre los pesos del transformer (Q2_0 en los expertos enrutados) puede degradar la calidad respecto al modelo en BF16; no se han publicado evaluaciones de calidad.
- Dependencia externa: la tabla n-gram no está incluida en este fichero; el componente `ngram` referencia una tabla publicada por separado (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all) con hash SHA-256 `dd55c289…6cc3`.
- Licencia: qwen-community-license-1.0; deben revisarse las restricciones de uso comercial en el fichero LICENSE antes de desplegar en producción.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible; no se puede planificar el uso en tareas de contexto largo sin verificar este dato.
- El proyecto depende de financiación externa según el autor (búsqueda de patrocinadores para costes de alquiler de GPU), lo que puede afectar al mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Tabla n-gram FP8 (Edge0): https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit `5395ec30b`: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit `57395b20b`: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer (upstream): https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
