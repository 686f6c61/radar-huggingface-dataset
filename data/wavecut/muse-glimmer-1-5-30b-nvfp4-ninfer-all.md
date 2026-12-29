# WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all

## Resumen

Muse Glimmer 1.5 30B NVFP4 for NInfer-all es una conversión optimizada del modelo multimodal Muse Glimmer 1.5 30B de Meta, un modelo denso de 30.000 millones de parámetros con capacidad de procesar texto, imágenes y vídeo, publicado en diciembre de 2026 bajo licencia Apache-2.0. Esta variante, preparada por WaveCut, empaqueta en un único archivo los pesos NVFP4 del modelo de lenguaje, la torre de visión y el drafter DFlash2 del lanzamiento original, todo en el formato propietario NInfer v4.

La relevancia de esta ficha radica en su enfoque de despliegue de precisión mixta sobre GPU NVIDIA: mantiene los códigos E2M1 y las escalas de bloque E4M3 del cuantizado NVFP4 original en las matrices de texto, conserva las matrices MXFP8 de la torre de visión y añade el drafter DFlash2 para decodificación especulativa, con un tamaño total de 17,98 GiB. Combinado con el runtime NInfer-all, permite ejecutar una ventana de contexto de hasta 131.072 tokens sobre una única tarjeta RTX 4090 de 24 GB.

El modelo base procede de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` y esta conversión no solo preserva la cuantización original, sino que reorganiza los pesos para su carga directa en el runtime NInfer-all, con soporte explícito de configuración de KV cache (F16 o sk4v4) y ajuste de esfuerzo de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y vídeo) con drafter DFlash2 |
| Parámetros totales | 30.000 millones (30B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens (configurable; ejemplo con 8.192 en CLI) |
| Tipos de cuantización | NVFP4 (E2M1 con escalas E4M3 en texto), MXFP8 y BF16 en visión, NVFP4 en head y drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario NInfer v4; 1 archivo de 17,98 GiB) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer densa de 30.000 millones de parámetros. En esta conversión NInfer v4 se conservan íntegramente las decisiones de cuantización del modelo original: las matrices de texto mantienen sus códigos E2M1, escalas de bloque E4M3 y multiplicador FP32, incluyendo las escalas de entrada calibradas de las capas MLP. La torre de visión conserva matrices MXFP8 (códigos y escalas E8M0), NVFP4 en fc1 y tensores BF16. La tabla de tokens y la cabeza de salida incorporan 64 filas de relleno a cero, quedando en 202.112 entradas.

El modelo incluye además el drafter DFlash2 del lanzamiento original, que opera con pesos NVFP4 y capas convolucionales y selector en BF16, y habilita decodificación especulativa para acelerar la generación. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo (`--reasoning-effort`, con valores como `low`).
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`, torre de visión integrada).
- Inferencia con contexto largo de hasta 131.072 tokens.
- Decodificación especulativa mediante el drafter DFlash2 incluido en el mismo archivo.
- Soporte de KV cache en formato F16 o `sk4v4` para reducir huella de memoria.
- Ejecución de peticiones individuales (`ninfer`) o servicio HTTP/binario (`ninfer-serve` con configuración).
- Compatibilidad con adaptadores LoRA en GGUF cargada vía `--lora` (el ecosistema del autor referencia un adaptador OpenUncensored de 7,79 MB con conmutación por petición).
- No se confirma soporte de tool calling, function calling ni modo agente en la información disponible.

## Casos de uso

- Asistente multimodal con contexto largo: el modelo puede mantener conversaciones multi-turno que incorporan imágenes o vídeos y hasta 131.072 tokens de historia, adecuado para análisis documental o revisión de material gráfico extenso.
- Análisis de vídeo en inspección técnica: gracias a la torre de visión y al contexto extendido, puede procesar secuencias de fotogramas y responder preguntas sobre eventos en el vídeo dentro de la misma ventana.
- Razonamiento sobre documentación con imágenes de referencia: aplicaciones donde el usuario aporta capturas de pantalla, diagramas o planos y solicita explicaciones o extracción de información combinando texto e imagen.
- Despliegue en estación de trabajo con una sola GPU: al caber en 17,98 GiB, se puede ejecutar en una RTX 4090 con margen para la KV cache, útil para prototipado y pruebas locales sin infraestructura de clúster.
- Generación acelerada mediante drafter DFlash2: escenarios donde la latencia de generación importa (chat interactivo, resúmenes) se benefician de la decodificación especulativa integrada.
- Servicios de inferencia con KV cache comprimida (`sk4v4`): permite aumentar el contexto efectivo por tarjeta, interesante para despliegues con presupuesto de VRAM ajustado.
- Evaluación comparativa de cuantizaciones: esta variante sirve como referencia para medir calidad y velocidad frente a conversiones IQ3_XXS, IQ2_S o IQ2_XS orientadas a tarjetas de 16 o 12 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,98 GiB para los pesos completos (texto, torre de visión y drafter DFlash2; 1,7 GiB corresponden al drafter).
- Con una secuencia y KV cache F16 de 131.072 tokens sobre RTX 4090 de 24 GB quedan 1,90 GiB libres; con `--kv-dtype sk4v4` y 131.072 tokens, quedan 3,61 GiB libres.
- GPU recomendadas: NVIDIA RTX 4090 de 24 GB (escenario validado por el autor); cualquier GPU NVIDIA con al menos 24 GB de VRAM para el paquete completo. Para tarjetas de 16 GB hay archivo IQ3_XXS; para 12 GB, IQ2_S o IQ2_XS.
- Compatibilidad con CUDA: imágenes Docker `cuda13.4` y `cuda12.9` (esta última para Pascal y Volta).
- Opciones de despliegue: runtime NInfer-all 2026-12-19.6 o posterior (Linux o Windows), imagen de contenedor `ghcr.io/iamwavecut/ninfer-all`, y `ninfer-serve` con fichero de configuración. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; el autor menciona mediciones de velocidad con `ninfer-serve` 2026-12-28.8 y contexto de 65.536 tokens fechadas el 28 de diciembre de 2026, sin cifras concretas en el extracto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de 30B multimodales cuantizados para el mismo runtime, más allá de las variantes del propio autor (IQ3_XXS, IQ2_S, IQ2_XS, adaptador LoRA OpenUncensored) y el modelo original de Meta.

## Limitaciones y advertencias

- El formato `.ninfer` y el runtime NInfer-all son propietarios: no hay interoperabilidad anunciada con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Requiere NInfer-all 2026-12-19.6 o superior; versiones anteriores no cargan el archivo.
- La cuantización NVFP4 introduce pérdida de precisión frente a pesos BF16/FP16; el impacto exacto en calidad no está documentado en la información disponible.
- No se dispone de información sobre idiomas soportados ni sobre sesgos del modelo.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones públicas en la ficha.
- El contexto efectivo está condicionado por la VRAM: con KV cache F16 en RTX 4090 a 131.072 tokens quedan 1,90 GiB libres, lo que limita margen para secuencias adicionales o sobrecarga del sistema.
- El archivo añade 64 filas de relleno a la tabla de tokens y a la cabeza (202.112 entradas); cualquier integración downstream debe respetar ese tamaño.
- La licencia Apache-2.0 del modelo original se mantiene, pero las restricciones de uso comercial del runtime NInfer-all dependen de ese proyecto y no de la licencia de los pesos.
- El autor menciona que sostiene los costes de GPU del proyecto mediante patrocinio; conviene verificar la sostenibilidad del runtime antes de depender de él en producción.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Pesos originales NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Archivo NInfer v4 (17,98 GiB): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-NVFP4-ninferall-v4.ninfer
- Modelo relacionado (ablation OpenUncensored): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all
- Adaptador LoRA OpenUncensored: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all
- Variante IQ3_XXS (16 GB): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Variante IQ2_S (12 GB): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all
- Variante IQ2_XS (12 GB): https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-19.6: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.6
- Release 2026-12-28.8: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-28.8
- Guía de Muse Glimmer en NInfer: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html
- Documentación de perfiles de dispositivo: https://iamwavecut.github.io/ninfer-all/docs/device-profiles.html
- Contacto del autor: https://selit.ski/#contact
