# Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom

## Resumen

NemoChonk Nano 95B-A7B Preview (Abliterated) — Halogen Loom es una conversión cuantizada en precisión mixta (Loom 0.3.0) del checkpoint abliterado de Quat3rnion/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Quat3rnion en Hugging Face. Está empaquetada específicamente para el runtime Halogen sobre aceleradores AMD Strix Halo (gfx1151), con un preset de chat optimizado que emplea cuatro carriles, contexto de 1.048.576 tokens por carril, cachés KV en Q8_0 y decodificación especulativa híbrida (6-gram + MTP a profundidad 7).

El modelo es multimodal de tipo image-text-to-text: incluye el codificador de visión Pixtral, un patch merger y un adaptador de lenguaje, con pesos en BF16 para la parte visual (276 tensores, 3,11 GiB) y pesos de texto en MXFP4 coalescido junto a tensores de precisión mixta. El paquete completo ocupa aproximadamente 68,6 GiB repartidos en 32 ficheros de parámetros. La nomenclatura 95B-A7B sugiere una arquitectura MoE con unos 95.000 millones de parámetros totales y unos 7.000 millones activos, aunque la model card no detalla la configuración de expertos.

Es relevante porque demuestra un flujo de cuantización mixta (MXFP4 + Q8_0 + BF16) orientado a hardware de consumo con memoria unificada, y porque el checkpoint base ha sido sometido a un proceso de "abliteration" que elimina o atenúa los mecanismos de rechazo, lo que reduce las salvaguardas del modelo y puede afectar a la precisión. Se trata de un derivado independiente y no de una publicación oficial de Mistral.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MoE según nomenclatura 95B-A7B; detalles de expertos no disponibles); codificador de visión Pixtral |
| Parámetros totales | ~95B (según nombre del modelo; no confirmado en la model card) |
| Parámetros activos | ~7B (según nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | 1.048.576 tokens por carril (4 carriles en el preset de chat) |
| Tipos de cuantización | MXFP4 (expertos coalescidos), Q8_0 (cachés KV e indexer), BF16 (visión), pesos de texto en precisión mixta |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | safetensors (32 ficheros de parámetros; 31 de texto + `parameter/vision.safetensors`) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base: no se indican tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. La información disponible se centra en el empaquetado y la cuantización.

El paquete utiliza el formato Loom 0.3.0 para el runtime Halogen. Los 31 ficheros de texto contienen los expertos en MXFP4 coalescido y pesos de texto en precisión mixta; `parameter/vision.safetensors` aporta 276 tensores BF16 (3,11 GiB) para el codificador Pixtral, el patch merger y el adaptador de lenguaje. El preset de chat configura cuatro carriles con 1.048.576 tokens de contexto cada uno, cachés KV e indexer en Q8_0, y decodificación especulativa híbrida combinando 6-gram y MTP (multi-token prediction) a profundidad 7. El modelo base incorpora una edición "abliterated" que elimina o reduce los mecanismos de rechazo, lo que puede degradar la precisión y disminuir las salvaguardas.

## Capacidades

- Generación de texto y razonamiento en modo chat con separación de razonamiento, llamadas a herramientas y texto de respuesta (política Mistral v15).
- Entrada de imágenes: hasta 32 ocurrencias de imagen por petición a lo largo de todo el historial de chat, enviadas como partes `image_url` con URLs `data:` en base64. Las imágenes repetidas cuentan cada vez.
- Soporte de tool calling: Halogen 0.23.8 acepta `auto` y `none` para `tool choice`; no reenvía los niveles de esfuerzo de Mistral (el valor por defecto es `high`).
- Contexto largo: 1.048.576 tokens por carril, con 4 carriles simultáneos en el preset de chat.
- Decodificación especulativa híbrida (6-gram + MTP a profundidad 7) para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento separado del texto de respuesta según la política Mistral v15.

## Casos de uso

- Análisis de documentos extensos con imágenes: el contexto de 1.048.576 tokens por carril permite procesar manuales, informes o expedientes completos junto con capturas y diagramas, usando las partes `image_url` para adjuntar hasta 32 imágenes por petición.
- Asistentes de chat multi-turno con historial largo: el preset de cuatro carriles y las cachés KV en Q8_0 mantienen conversaciones prolongadas sin reiniciar el contexto, adecuado para atención al cliente o soporte técnico con historial extenso.
- Automatización de agentes con herramientas: el soporte de tool calling con `tool choice` en `auto`/`none` permite integrar el modelo en flujos de agente que invocan APIs externas y encadenan varios pasos.
- Procesamiento de capturas de pantalla y UI: el codificador Pixtral con 276 tensores BF16 permite describir o extraer información de interfaces, útil en tareas de QA visual y accesibilidad.
- Generación de código asistida por imágenes: combinando entrada visual (diagramas, errores en pantalla) con generación de texto, el modelo puede explicar trazas o proponer correcciones en un contexto de desarrollo.
- Despliegue local en hardware AMD Strix Halo: el paquete está optimizado para gfx1151 con Halogen 0.23.8, lo que permite ejecutar un modelo de ~95B totales en un equipo con memoria unificada sin GPU de datacenter.
- Extracción de información estructurada de documentos mixtos: texto e imágenes en una misma petición con contexto largo, útil para digitalización y clasificación de expedientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `peonist-ai/textiles` (carpeta `programs/Quat3rnion/nemochonk/`) para benchmarks completos, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: el paquete de pesos ocupa aproximadamente 68,6 GiB (31 ficheros de texto + 3,11 GiB de visión en BF16). A esto hay que sumar las cachés KV e indexer en Q8_0 y el overhead del runtime, por lo que se requiere memoria unificada o VRAM superior a ~70 GiB.
- GPU objetivo: AMD Strix Halo (gfx1151), con el runtime Halogen 0.23.8 en contenedor Podman usando `/dev/kfd` y `/dev/dri`.
- GPU consumer: el tamaño del paquete (~68,6 GiB) excede la VRAM de tarjetas consumer convencionales (RTX 4090 con 24 GiB, por ejemplo); es viable en equipos con memoria unificada grande como Strix Halo.
- Opciones de despliegue: Halogen 0.23.8 mediante la imagen `ghcr.io/peonist-ai/halogen-flash-server:0.23.8`; el formato Loom 0.3.0 es específico de Halogen. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa híbrida (6-gram + MTP a profundidad 7) está pensada para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo se posiciona frente a otros MoE de ~95B totales / ~7B activos con contexto de 1M, pero no se aportan cifras que permitan comparar parámetros, contexto, rendimiento ni licencia de forma rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview (Abliterated) — Halogen Loom | ~95B totales / ~7B activos (según nombre) | 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (Quat3rnion) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint base está "abliterated": la edición elimina o reduce los mecanismos de rechazo, lo que puede disminuir las salvaguardas y afectar a la precisión. No es una publicación oficial de Mistral.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; el proceso de abliteration puede incrementar el riesgo.
- Licencia `mistral-5-ecosystem-open-weight-license` (campo `license: other`): es necesario revisar `LICENSE.md` antes de cualquier uso, especialmente comercial, ya que las restricciones no están detalladas en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingüe.
- Compatibilidad limitada: el paquete usa el formato Loom 0.3.0 y está pensado para Halogen 0.23.8 sobre AMD Strix Halo (gfx1151); no se indica soporte en otros runtimes.
- Limitaciones del runtime: Halogen 0.23.8 puede informar `images: false` aunque la entrada de imagen funcione; no reenvía los niveles de esfuerzo de Mistral y acepta solo `auto` y `none` en `tool choice`.
- Gestión de ficheros: hay que usar un directorio nuevo y no mezclar ficheros de revisiones anteriores.
- Límite de imágenes: máximo 32 ocurrencias de imagen por petición en todo el historial; las imágenes repetidas cuentan cada vez.
- Tamaño del paquete (~68,6 GiB): requiere hardware con memoria unificada o VRAM muy superior a la de tarjetas consumer habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated-Halogen-Loom
- Checkpoint base (abliterated): https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-abliterated/tree/945f590642a107e70afecc58303282876cf4a112
- Repositorio de programas, scripts de empaquetado y benchmarks: `peonist-ai/textiles` (carpeta `programs/Quat3rnion/nemochonk/`)
- Imagen del servidor Halogen: `ghcr.io/peonist-ai/halogen-flash-server:0.23.8`
