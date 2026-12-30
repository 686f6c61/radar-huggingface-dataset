# VixoStudio/WinLLM-Glint-1.0-GGUF

## Resumen

WinLLM Glint 1.0 es una adaptación en formato GGUF de la modelo multimodal lingüístico-visual SmolVLM-500M-Instruct de Hugging Face, publicada por VixoStudio dentro de su "línea WinLLM" y orientada a su uso como asistente local privado en ejecución con llama.cpp. La model card indica explícitamente que se trata de un checkpoint base (no de un modelo afinado de la línea WinLLM): se ofrecen los pesos cuantizados en Q4_K_M del modelo base, destinados como punto de partida para afinado o para validar el pipeline de ejecución.

Arquitectónicamente hereda de SmolVLM-500M-Instruct: un modelo de visión y lenguaje compacto de 409,25 millones de parámetros totales (0,5B nominales), con ventana de contexto de 2048 tokens (máximo 4096), soporte multimodal image-text-to-text y un proyector de visión mmproj cuantizado en Q8_0 que debe cargarse aparte con la flag `--mmproj`. Está etiquetado para ruso e inglés, con licencia Apache-2.0.

Su relevancia es práctica: demuestra un pipeline de bajo consumo (unos 2 GB de RAM recomendados y un fichero principal de 289 MiB) para lanzar un VLM en CPU o en GPU consumer mediante llama-server con API HTTP compatible con OpenAI. No obstante, su estado "base" y el tamaño reducido implican un techo de calidad bajo, por lo que su utilidad real es como pieza de laboratorio y para prototipar asistentes locales con capacidad de describir imágenes, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de SmolVLM-500M-Instruct); detalle interno no disponible en la informacion proporcionada |
| Parametros totales | 409.252.800 (0,5B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (maximo 4096) |
| Tipos de cuantizacion | Principal Q4_K_M; proyector de vision mmproj Q8_0 |
| Idiomas soportados | Ruso, ingles (segun etiquetas del Hub y la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 0,4 GB; fichero principal 289,20 MiB (303.252.160 bytes) |

## Arquitectura y entrenamiento

El modelo es una conversión a GGUF de `HuggingFaceTB/SmolVLM-500M-Instruct`, una familia de VLMs compactos. Según la model card, la preparación de WinLLM corresponde a VixoStudio y no se realizó afinado adicional sobre los pesos del modelo base, conservándose autoría y licencia originales. El estado declarado es "base — checkpoint abliterated inicial": se publican pesos base en GGUF como sustrato para afinado y comprobación del pipeline, con comportamiento y calidad equivalentes al modelo base.

Para el modo visión se suministra un proyector `mmproj` (Q8_0) que debe pasarse a llama.cpp con `--mmproj`. El formato de prompt recomendado es `smolvlm`. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni técnicas de RLHF o DPO en la información proporcionada; tampoco se documenta ningún proceso de abliteratera más allá de la mención del propio estado del checkpoint. Sí se indica que existe un repositorio con posible `chat_template.jinja` / `chat_template.json` externo, activable con `--jinja`.

## Capacidades

- Generación de texto conversacional, con respuesta en el idioma del usuario (ruso e inglés etiquetados).
- Comprensión de imágenes en modo image-text-to-text: entrada combinada de foto y texto mediante el proyector mmproj.
- Capacidad declarada de responder en matemáticas, física, química, idiomas, historia, programación y temas generales (según la descripción del autor; no respaldado por benchmarks).
- Ejecución local mediante llama.cpp (`llama-cli` y `llama-server`), con servidor HTTP compatible con OpenAI.
- Soporte de plantillas de chat Jinja (`--jinja`).
- No se documenta soporte de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Descripción y etiquetado de imágenes en local: usar el proyector mmproj con llama-server para obtener descripciones en ruso o inglés de fotos, etiquetar un corpus pequeño o generar alt-text en prototipos.
- Asistente de escritorio privado sin conexión: integrar llama-server (compatible con OpenAI) en una aplicación de escritorio que use el modelo como chat generalista y como "ojo" para capturas de pantalla, con consumo de 2 GB de RAM.
- Punto de partida para afinado experimental: emplear los pesos Q4_K_M como base abliterated de referencia para validar pipelines de fine-tuning o de cuantización adicional.
- Pruebas de pipeline y CI: el tamaño manejable (289 MiB) permite incorporar el modelo en tests de integración de runners GGUF que validen `--mmproj`, plantillas Jinja y el endpoint HTTP sin consumir recursos significativos.
- Prototipado de accesibilidad: generar descripciones breves de imágenes en una app de lectura asistida en ruso o inglés, con latencia baja en CPU.
- Evaluación de cuantización y del efecto abliterated: comparar respuestas del checkpoint Q4_K_M frente al modelo base original para medir degradación por cuantización y por el proceso de abliteratera.
- Demo educativa de VLM pequeño: servidor local con llama-server para demostrar en talleres cómo funciona una arquitectura visión-lenguaje de 0,5B y cómo se compone el prompt `smolvlm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2 GB de RAM recomendados según la model card; el fichero Q4_K_M pesa 289,20 MiB y el proyector mmproj Q8_0 añade un consumo no especificado.
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de un modelo de 0,5B cualquier GPU consumer reciente es suficiente, aunque no se documenta ningún dato específico.
- Cabe en GPU consumer: previsiblemente sí en la mayoría de tarjetas actuales dado el tamaño del fichero y los 2 GB de RAM recomendados; no hay valores oficiales por modelo de GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja` y `--mmproj`), endpoints compatibles con OpenAI; también vLLM, Ollama o TGI podrían servir GGUF, aunque la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinLLM Glint 1.0 (GGUF) | 409.252.800 | 2048 (max 4096) | Si (necesita mmproj) | Apache-2.0 | GGUF en Hub (repositorio VixoStudio) |
| HuggingFaceTB/SmolVLM-500M-Instruct (modelo base) | 500M nominales | No disponible en la informacion | Si | Apache-2.0 | Hub (pesos originales) |
| SmolVLM-256M-Instruct | No disponible en la informacion | No disponible | Si | Apache-2.0 | Hub (otros repos de la familia) |

La comparativa se limita al modelo base y a otros miembros de la familia SmolVLM citados en la información; no se dispone de datos de rendimiento para ordenar alternativas.

## Limitaciones y advertencias

- Estado declarado "base": no es un WinLLM afinado; el comportamiento y la calidad equivalen al modelo base SmolVLM-500M-Instruct.
- Alucinación: la model card advierte explícitamente de que puede inventar hechos y citas; es imprescindible verificar información importante.
- Limitaciones de modelos pequeños y de cuantización: repeticiones, pérdida de precisión en cadenas de razonamiento largas e inestabilidad en idiomas raros y dominios estrechos.
- Idiomas: sólo se etiquetan ruso e inglés; el rendimiento fuera de esos idiomas no está garantizado.
- Contexto corto: 2048 tokens (máximo 4096), insuficiente para documentos extensos o conversaciones largas.
- El checkpoint abliterated y un posible afinado posterior no garantizan la ausencia de contenido inapropiado o inexacto; la responsabilidad de filtrado recae en el usuario.
- No es asesoramiento legal, médico ni financiero; para decisiones críticas se recomienda consultar a especialistas.
- Licencia Apache-2.0: permite uso comercial manteniendo avisos de copyright y texto de licencia. La model card menciona además licencias tipo `gemma` con sus propios términos, pero el modelo global se distribuye bajo Apache-2.0.
- Pesos ofrecidos "tal cual", sin garantías de idoneidad para una tarea concreta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia pública de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Glint-1.0-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- llama.cpp (herramienta de ejecución referenciada en la model card): no se incluye URL en la documentación proporcionada.
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
