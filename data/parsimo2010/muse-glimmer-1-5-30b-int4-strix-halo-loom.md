# parsimo2010/Muse-Glimmer-1.5-30B-INT4-Strix-Halo-loom

## Resumen

Muse-Glimmer-1.5-30B-INT4-Strix-Halo-loom es un paquete comunitario de inferencia publicado por el usuario parsimo2010 que permite ejecutar el modelo oficial Meta Muse-Glimmer 1.5 30B (cuantizado en INT4, formato QAT) sobre hardware AMD Strix Halo (gfx1151) en Windows, usando el runtime HRX Loom. No es un modelo nuevo ni un fine-tuning: es un empaquetado de despliegue que incluye el código fuente de Loom, el tokenizador, la configuración y un archivo de bloqueo con revisiones, tamaños y hashes SHA-256 de los tres GGUF originales de Meta, que se resuelven directamente desde el repositorio oficial sin conversión de pesos.

El modelo base es un transformer de 30.000 millones de parámetros con capacidades de visión (proyector de visión 1.5), contexto nativo de 1.048.576 posiciones y decodificación especulativa DFlash-2 de profundidad siete. El paquete expone nueve presets (draft, text, batch, full, vision, long, long-draft, window, window-draft) que combinan ventana de contexto, profundidad de borrador y tamaño de lote de prefill según el caso de uso.

Su relevancia radica en que ofrece una vía reproducible para correr un modelo de 30B con visión y contexto de un millón de tokens en una APU con memoria unificada (Ryzen AI Max+ 395, 128 GB) bajo Windows, algo poco habitual en el ecosistema open source, con licencia MIT y sin necesidad de runtime personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyector de visión y decodificación especulativa DFlash-2 (no se detalla más en la información disponible) |
| Parametros totales | 30B (según el nombre del modelo; no se desglosa en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones nativas (presets full, window, window-draft); 262.144 en presets long/long-draft; 65.536 en el resto |
| Tipos de cuantizacion | INT4 (QAT, cuantización consciente de cuantización) en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tres archivos sin modificar del repositorio oficial de Meta) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de lo indicado en la model card del paquete: se trata de un modelo de 30B parámetros en formato GGUF cuantizado en INT4 mediante QAT (quantization-aware training), con un proyector de visión versión 1.5 que acepta imágenes fijas de hasta 4.096 tokens proyectados cada una. El paquete añade decodificación especulativa DFlash-2 de profundidad configurable (0 a 7), caché KV local acotada en FP16 para los presets de ventana, proyecciones agrupadas y atención acelerada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento específicas. La innovación relevante del paquete es de despliegue: el runtime Loom resuelve los GGUF directamente desde el repositorio de Meta mediante un archivo de bloqueo con hashes SHA-256, evitando conversiones y garantizando reproducibilidad.

## Capacidades

- Generación de texto con razonamiento configurable (parámetro `reasoning_effort`, por ejemplo `low`).
- Soporte de visión: procesamiento de imágenes fijas (PNG locales, múltiples imágenes por petición) con hasta 4.096 tokens proyectados por imagen en los presets `full` y `vision`.
- Contexto largo nativo de hasta 1.048.576 posiciones en los presets `full`, `window` y `window-draft`.
- Decodificación especulativa DFlash-2 con profundidad de 0 a 7 para acelerar la generación en presets con borrador (`draft`, `batch`, `full`, `long-draft`, `window-draft`).
- Compatibilidad con la API OpenAI de chat completions (`/v1/chat/completions`) y endpoint de estado (`/v1/status`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no documentado explícitamente en la model card; el preset `draft` se describe para "texto, herramientas y razonamiento" cotidianos, lo que sugiere uso con herramientas, pero sin detalle técnico.

## Casos de uso

- Asistente de texto local en Windows sobre Strix Halo: con el preset `draft` (65.536 posiciones, profundidad de borrador 7) se puede servir un chatbot con API compatible OpenAI en `127.0.0.1:18085`, adecuado para uso personal o de desarrollo sin depender de la nube.
- Análisis de documentos muy largos: el preset `window-draft` ofrece 1.048.576 posiciones con caché KV local acotada y decodificación especulativa, pensado para una conversación muy larga a la vez sobre libros, expedientes o repositorios de texto.
- Procesamiento de imágenes con preguntas en lenguaje natural: los presets `full` y `vision` aceptan imágenes PNG locales (por ejemplo, 1.792 × 1.792) y permiten comparar varias imágenes en una misma petición añadiendo varias partes `image_url`.
- Razonamiento matemático y consultas puntuales: el ejemplo de la model card (17 × 23 con `reasoning_effort: low`, temperatura 0 y 512 tokens máximos) ilustra el uso para preguntas deterministas y de baja latencia.
- Servicio de inferencia por lotes con filas especulativas simultáneas: el preset `batch` (profundidad 3, lote de prefill 1.024) está orientado a varias filas de decodificación especulativa concurrentes, útil para evaluaciones o generación por lotes.
- Despliegue reproducible en entornos de investigación: el archivo `model.json.lock` con revisiones, tamaños y SHA-256 permite auditar exactamente qué pesos se ejecutan, lo que encaja en pipelines de validación o entornos con requisitos de trazabilidad.
- Prototipado de agentes con contexto largo sin GPU dedicada: al caber en memoria unificada de 128 GB con reserva de 64 GB para gráficos, permite experimentar con ventanas de 262.144 o 1.048.576 posiciones en una estación de trabajo Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete está probado en Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 128 GB de memoria unificada y una reserva de gráficos de 64 GB. El parámetro `-Memory` de `serve.ps1` permite fijar un límite de pool de Loom en bytes.
- GPU recomendadas: específicamente AMD Strix Halo (gfx1151) bajo Windows 11 build 26300; no se documenta soporte para A100, H100 ni RTX 4090 en esta información.
- Cabe en GPU de consumo: sí, en APUs Strix Halo con memoria unificada; no hay datos para GPUs de consumo discretas.
- Almacenamiento: al menos 20 GB libres para los pesos, más espacio para compilación y cachés de descarga.
- Opciones de despliegue: HRX Loom 0.3.0 (`loom-fetch` y `loom-serve`), con descarga vía `loom-fetch huggingface:...` o vía CLI de Hugging Face (`hf download`). Se menciona un lanzador opcional `serve.ps1` en PowerShell. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; la model card advierte de que la primera petición puede incluir compilación y carga, y que el sondeo activo de finalización consume tiempo de CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia es el modelo base oficial `meta-models/Muse-Glimmer-1.5-30B-GGUF`, del que este paquete reutiliza los tres GGUF sin modificar; la diferencia es el runtime y los presets de despliegue para Strix Halo en Windows.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| parsimo2010/Muse-Glimmer-1.5-30B-INT4-Strix-Halo-loom | 30B | hasta 1.048.576 | MIT | Hugging Face (paquete comunitario) |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | no disponible | Hugging Face (modelo base oficial) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; se recomienda temperatura 0 y `reasoning_effort: low` para consultas deterministas, según el ejemplo de la model card.
- La capacidad de contexto incluye entrada, encuadre, imágenes, razonamiento y contenido generado; cuatro filas de planificación comparten el presupuesto, por lo que se recomienda una sola conversación muy larga a la vez y dejar margen para la salida y turnos posteriores. El límite de salida configurado por defecto es de 4.096 tokens.
- El preset `full` usa un lote de prefill de 256; la model card advierte de que solo se han probado combinaciones seleccionadas de contexto, lote y profundidad de borrador.
- El servidor debe mantenerse en un endpoint privado (`127.0.0.1`) y ejecutarse un solo servidor a la vez en el puerto de ejemplo.
- Los archivos de pesos enlazados deben mantenerse en solo lectura y con los nombres exactos de `model.json.lock`.
- Licencia MIT del paquete; no se especifica la licencia de los pesos originales de Meta en la información disponible, por lo que conviene verificar el repositorio base antes de uso comercial.
- Soporte de hardware restringido a Strix Halo (gfx1151) en Windows 11 con driver 32.0.31021.5001 y hrx-loom 0.3.0; no hay garantía de funcionamiento en otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un paquete recién publicado y sin validación comunitaria amplia.

## Enlaces

- Repositorio del paquete: https://huggingface.co/parsimo2010/Muse-Glimmer-1.5-30B-INT4-Strix-Halo-loom
- Modelo base oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Revisión fijada de los pesos: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Runtime HRX Loom: https://github.com/ROCm/hrx-system
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
