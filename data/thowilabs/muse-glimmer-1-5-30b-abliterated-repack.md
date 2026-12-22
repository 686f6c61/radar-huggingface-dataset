# ThowiLabs/Muse-Glimmer-1.5-30B-Abliterated-repack

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-repack es un empaquetado listo para ejecutar del modelo multimodal Muse-Glimmer 1.5 30B en su variante "abliterated" (sin capas de rechazo), distribuido en formato GGUF para llama.cpp. Lo publica ThowiLabs a partir del trabajo de Kujirachan (cuantización CHiPS-Abliterated) y de unsloth (proyector de visión y GGUF base), tomando como origen el modelo meta-models/Muse-Glimmer-1.5-30B. El repositorio no entrena ni afina un modelo nuevo: agrupa pesos cuantizados, un drafter especulativo DFlash-2, un proyector multimodal y un runtime de llama.cpp precompilado con un script de arranque adaptativo según la VRAM disponible.

El paquete pesa 31,7 GB e incluye dos tiers de cuantización (UD-IQ4_XS e IQ2_M) para cubrir desde GPUs de 20 GiB o más hasta equipos con 11-16 GiB o incluso CPU. Su interés práctico es que reduce la fricción de despliegue de un modelo multimodal de ~27.850 millones de parámetros: un único `serve.sh` detecta la VRAM, elige la cuantización adecuada y levanta un servidor con API compatible con OpenAI, incluyendo decodificación especulativa y soporte de texto, imagen y vídeo en el tier grande.

La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text, con 2.885 descargas registradas en el Hub. No se dispone de idiomas soportados declarados ni de resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; familia Muse-Glimmer 1.5) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones, según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en tier >=20 GiB VRAM; 65.536 en tier 11-16 GiB; 8.192 en CPU |
| Tipos de cuantizacion | UD-IQ4_XS, UD-IQ2_M (principales); Q4_K_M para el drafter DFlash-2 y para el proyector mmproj |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería gguf, runtime llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 30B en la documentación proporcionada: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas de atención o dimensión del modelo. Los metadatos indican que es un modelo multimodal con pipeline image-text-to-text, con un proyector de visión separado (`mmproj-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`) que habilita la entrada de texto, imagen y vídeo.

El repack incorpora un drafter especulativo DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`), que el autor aclara explícitamente que no es MTP (multi-token prediction), sino un modelo auxiliar para decodificación especulativa en llama.cpp. La variante "abliterated" procede de la cuantización CHiPS-Abliterated de Kujirachan, que elimina las capas de rechazo del modelo original; no se documenta el método exacto de abliteración ni los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. El runtime incluido es llama.cpp b13550 con CUDA 12.8 precompilado para Ubuntu x64.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal de texto, imagen y vídeo mediante el proyector mmproj (disponible en el tier de >=20 GiB VRAM; desactivado en el tier IQ2_M).
- Razonamiento configurable: el autor indica razonamiento `xhigh` por defecto y permite `reasoning_effort: low` para respuestas rápidas.
- Decodificación especulativa mediante el drafter DFlash-2, que acelera la generación en los tiers con GPU.
- Servidor con API compatible OpenAI en `/v1` e interfaz web en `/`.
- Arranque adaptativo por VRAM mediante `serve.sh`, con detección automática del tier.
- Tunel temporal para exponer el servidor mediante `tunnel.py`.
- Cuaderno Jupyter listo para ejecutar (`Muse-Glimmer-1.5-30B-Abliterated.ipynb`).
- No se documenta soporte de tool calling, function calling, agentes o capacidades de audio en la información disponible.

## Casos de uso

- Despliegue local de un asistente multimodal en estación de trabajo con GPU de 20 GiB o más: el tier IQ4_XS con visión y contexto de 262.144 tokens permite conversaciones largas con entrada de imágenes y vídeo sin infraestructura en la nube.
- Análisis de documentos e imágenes en un servidor propio: el proyector mmproj habilita tareas de descripción, extracción y preguntas sobre imágenes, útil para prototipos de visión por computador sin depender de APIs externas.
- Experimentación con modelos sin capas de rechazo: la variante abliterated está orientada a investigación sobre alineación y comportamiento de modelos, no a producción con requisitos de moderación.
- Evaluación rápida de modelos de ~28B en formato GGUF: el paquete incluye runtime, drafter y script de arranque, lo que permite comparar cuantizaciones (IQ4_XS frente a IQ2_M) y medir latencia y calidad sin montar un stack desde cero.
- Inferencia en hardware limitado (11-16 GiB VRAM o CPU): el tier IQ2_M con contexto de 65.536 tokens (GPU) u 8.192 (CPU) permite ejecutar el modelo en portátiles o equipos sin GPU dedicada, a costa de calidad y sin visión.
- Servicio conversacional compatible con OpenAI: al exponer `/v1`, puede conectarse a clientes y frameworks que esperan la API de OpenAI, facilitando pruebas de integración en pipelines existentes.
- Aceleración de generación en producción experimental: el drafter DFlash-2 reduce el coste por token en los tiers con GPU mediante decodificación especulativa, relevante para cargas de generación larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona un archivo de verificación (`tests/verification-2026-12-21.md`) pero no incluye sus resultados numéricos en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada: tier principal UD-IQ4_XS para GPU de 20 GiB o más (con visión, drafter y contexto de 262.144 tokens); tier UD-IQ2_M para GPU de 11-16 GiB (con drafter, sin visión, contexto de 65.536) o CPU (contexto de 8.192).
- GPU recomendadas: no se especifican modelos concretos; el runtime incluido es llama.cpp b13550 con CUDA 12.8 para Ubuntu x64, por lo que se asume compatibilidad con GPUs NVIDIA con drivers CUDA 12.8.
- Cabe en GPU de consumo: sí, en GPUs con 11-16 GiB de VRAM usando IQ2_M (por ejemplo, gama RTX 4080/4070 Ti o superiores en VRAM); el tier IQ4_XS requiere 20 GiB o más, fuera de la mayoría de GPUs de consumo.
- Opciones de despliegue: llama.cpp (runtime precompilado b13550 incluido), servidor compatible con OpenAI mediante `serve.sh`, cuaderno Jupyter incluido. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras, aunque la inclusión del drafter DFlash-2 sugiere que la decodificación especulativa se usa para mejorar el throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia directa es el modelo base y sus variantes:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThowiLabs/Muse-Glimmer-1.5-30B-Abliterated-repack | ~27,85B | hasta 262.144 (según tier) | apache-2.0 | GGUF | Repack con runtime, drafter y script de arranque |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF | no disponible | no disponible | no disponible | GGUF | Origen de la cuantización abliterated |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | no disponible | GGUF | Origen del proyector de visión |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible | Modelo base original |

Comparativa con alternativas de la misma categoría (mismo tamaño o misma tarea): no disponible.

## Limitaciones y advertencias

- La variante abliterated elimina las capas de rechazo del modelo original, por lo que puede generar contenido que el modelo base rechazaría; no es adecuada para producción con requisitos de moderación o cumplimiento.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad del modelo ni el impacto de la abliteración en la calidad.
- El tier IQ2_M es una cuantización muy agresiva (2 bits) que degrada la calidad respecto a IQ4_XS; además, en ese tier la visión está desactivada y el contexto se reduce a 65.536 tokens en GPU y 8.192 en CPU.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe fiable más allá del inglés sin verificación propia.
- Licencia Apache 2.0 declarada en el repack, pero las licencias de los modelos base y de las cuantizaciones intermedias no se detallan en la información disponible; conviene verificar la cadena de licencias antes de uso comercial.
- El paquete depende de un runtime concreto (llama.cpp b13550, CUDA 12.8, Ubuntu x64); otras plataformas requerirán compilar llama.cpp por separado.
- El drafter DFlash-2 no es MTP, según el autor; su beneficio real en throughput no está cuantificado en la documentación.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (21 de diciembre de 2026), lo que sugiere un proyecto reciente con poca validación comunitaria.
- La fecha de creación (2026) y el nombre del modelo base (meta-models/Muse-Glimmer-1.5-30B) no se corresponden con modelos conocidos ampliamente; verificar la procedencia antes de confiar en el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThowiLabs/Muse-Glimmer-1.5-30B-Abliterated-repack
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Cuantización abliterated de Kujirachan: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
