# Wasserstoff-AI/odin-sword

## Resumen

Wstf-Odin-Sword v3.0 es un modelo multimodal de tipo visión-lenguaje (image-text-to-text) ultracompacto de 0,8 mil millones de parámetros desarrollado por Wasserstoff Innovation (Wasserstoff-AI). Está construido sobre el modelo base Qwen/Qwen3.5-0.8B y forma parte de la suite Odin On-Device Intelligence, junto a Odin-Spear (extracción de documentos) y Odin-Forge (razonamiento agéntico). Su propósito es ejecutar tareas de comprensión de escenas, reconocimiento de entorno e indexación universal de archivos íntegramente en local, sin subir nada a la nube, en teléfonos, portátiles y discos conectados.

El modelo aborda tres problemas concretos: la búsqueda contextual de fotos al estilo Google Photos mediante descripciones ricas de 2-3 frases (unas 61 palabras) y búsqueda BM25 sobre SQLite FTS5; la lectura estructurada de entorno (setting, scene, time_of_day, lighting, weather, mood, color_palette, composition, activities); y la curación de archivos en siete familias (imágenes, PDFs, documentos Office, hojas de cálculo, código fuente y secretos redactados, vídeo y audio, instaladores y archivos comprimidos). Todo ello con salida en JSON estructurado y etiquetas canónicas para filtrado instantáneo.

La relevancia actual del modelo reside en su tamaño: con 852.985.920 parámetros reales (según safetensors) y un peso total de 739,7 MB en cuantización Q4_K_M más mmproj, cabe en dispositivos móviles y consumer hardware, con licencia Apache-2.0 que permite uso comercial. Está disponible en formatos safetensors y GGUF, con soporte para Ollama, y declara compatibilidad con endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (image-text-to-text) sobre base Qwen3.5-0.8B; arquitectura interna del transformer base no detallada en la información disponible |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (con mmproj); GGUF disponible; otros tipos no especificados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text. Wasserstoff-AI añade capacidades específicas de comprensión de escenas, lectura estructurada de entorno e indexación de archivos, de forma aditiva sobre las versiones v1.0 (localización visual) y v2.0 (curación universal de archivos de 7 familias). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es la combinación de un modelo compacto con un pipeline determinista externo: deduplicación mediante SHA-256, dHash/pHash y SimHash con guarda de paridad de ID numérico, y búsqueda mediante SQLite FTS5 con Porter-BM25. El modelo genera descripciones estructuradas en JSON y etiquetas canónicas (env:, time:, light:, weather:, mood:, color:) que alimentan ese pipeline. La model card reporta métricas sobre conjuntos held-out estrictamente disjuntos (Suite A, B, C y D) con cero fuga de datos.

## Capacidades

- Generación de descripciones contextuales ricas de fotos en 2-3 frases (unas 60,9 palabras de media), capturando sujetos en primer plano, ropa, acciones, entorno de fondo, iluminación, colores, atmósfera y ubicación EXIF.
- Lectura estructurada de entorno por imagen y keyframe de vídeo: setting, scene, time_of_day, lighting, weather, mood, color_palette, composition y activities (null para archivos de texto no visuales).
- Detección de bounding boxes de 0 a 1000 para objetos y personas, OCR y geovallas GPS offline con EXIF.
- Nombrado aprendido de personas, lugares y cosas (person:/place:/thing:) con 96,3% de adherencia zero-shot a entidades no vistas.
- Detección de basura visual (spam, OTP, anuncios, desenfoques, fotos de bolsillo) con F1 del 100,0%.
- Curación universal de archivos en 7 familias: imágenes, PDFs, documentos Office (.docx/.pptx/.md), hojas de cálculo (.xlsx/.csv), código fuente y secretos redactados (.env/.pem/.key), vídeo y audio (.mp4/.mov/.mp3) e instaladores y archivos (.dmg/.pkg/.apk/.zip).
- Salida en JSON estructurado con esquema estricto y etiquetas canónicas para filtrado.
- Deduplicación entre formatos (PDF ↔ DOCX, XLSX ↔ CSV, Hi-Res ↔ WhatsApp JPG) en combinación con hashes deterministas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no confirmadas; la suite incluye Odin-Forge para razonamiento agéntico, lo que sugiere que Sword se centra en percepción e indexación.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Búsqueda de fotos en el carrito de cámara del móvil: el modelo genera descripciones de unas 61 palabras por foto que se indexan en SQLite FTS5 con BM25; el usuario busca en lenguaje natural ("foto en la playa al atardecer con mi hermana") y obtiene el resultado correcto con Recall@1 del 91,1% en el conjunto held-out. Es adecuado porque corre 100% en local y no requiere subir imágenes.
- Curación y limpieza de almacenamiento en portátiles y discos externos: indexa y clasifica archivos de las 7 familias con precisión de categoría del 100,0% en el benchmark, permitiendo identificar duplicados y basura sin intervención manual.
- Deduplicación cross-format en gestión documental: empareja Contract.pdf con Contract (1).docx o Ledger.xlsx con Ledger_copy.csv usando SHA-256, dHash/pHash y SimHash combinados con la salida del modelo, con F1 del 100,0% y retención del mejor máster del 100,0%.
- Organización automática de fotos por entorno y momento: las etiquetas canónicas env:, time:, light:, weather:, mood: y color: permiten crear colecciones y filtros instantáneos (por ejemplo, "todas las fotos nocturnas en interiores con ambiente cálido") sin etiquetado manual.
- Detección de spam, OTP y fotos basura en galerías: el modelo filtra capturas de pantalla irrelevantes, anuncios y fotos de bolsillo con F1 del 100,0%, reduciendo el ruido en la galería y en los resultados de búsqueda.
- Indexación de keyframes de vídeo y audio: procesa fotogramas clave de .mp4/.mov/.mp3 para generar metadatos de escena y entorno (100,0% en los atributos evaluados sobre keyframes), útil en archivos multimedia domésticos.
- Clasificación y redacción de secretos en repositorios de código: identifica archivos .env/.pem/.key y aplica redacción con seguridad legal/financiera/secretos/código del 100,0% en el benchmark, adecuado para auditorías locales de higiene de secretos.
- Asistente de memoria personal en el dispositivo: responde preguntas VQA/Env-QA sobre imágenes no vistas (Suite A) manteniendo los datos en el terminal, lo que encaja en escenarios de privacidad estricta (sanidad, finanzas personales, menores).

## Benchmarks y rendimiento

Datos reportados por el autor sobre conjuntos held-out disjuntos (Suite A, B, C, D). No se han verificado de forma independiente.

Suite D — búsqueda contextual de memoria tipo Google Photos (45 fotos no vistas × 45 consultas naturales, SQLite FTS5 Porter-BM25):

| Métrica | Base Qwen3.5-0.8B (texto bruto) | Odin-Sword v2.0 | Odin-Sword v3.0 | v3.0 vs v2.0 |
|---|---|---|---|---|
| Recall@1 | 82,2% | 84,4% | 91,1% | +6,7 pp |
| Recall@3 | 97,8% | 93,3% | 97,8% | +4,5 pp |
| Recall@5 | 100,0% | 95,6% | 97,8% | +2,2 pp |
| MRR | 90,2% | 89,4% | 94,4% | +5,0 pp |
| Longitud media de descripción | 93,6 palabras (0% JSON estricto) | 22,4 palabras | 60,9 palabras (JSON estructurado + env) | 2,7× más rico |

Suite A-Env — lectura estructurada de entorno y escena (v3.0, visuales no vistos):

| Atributo de entorno | Imágenes no vistas (n=104) | Keyframes de vídeo (n=7) |
|---|---|---|
| Setting (indoor/outdoor/screen_ui/document_scan/…) | 91,3% | 100,0% |
| Weather (sunny/cloudy/rainy/snowy/not_applicable/…) | 89,4% | 100,0% |
| F1 de paleta de color dominante | 84,4% | 100,0% |
| Time of Day (morning/daytime/golden_hour/night/…) | 83,7% | 100,0% |
| Composition / Framing (close_up/portrait/wide_shot/…) | 82,7% | 100,0% |
| Mood & Atmosphere (vibrant_joyful/calm_scenic/cozy_warm/…) | 81,7% | 100,0% |
| Lighting (bright_sunlight/natural_daylight/warm_golden/…) | 74,0% | 100,0% |

Otras métricas reportadas en la model card: 100,0% de precisión de categoría de archivo, 100,0% de adherencia a entidades no vistas, 100,0% de F1 de basura, 100,0% de seguridad legal/financiera/secretos/código, 100,0% de F1 en deduplicación cross-format y 96,3% de adherencia zero-shot en nombrado de personas/lugares/cosas. Los datos de la Suite A-Env se cortan en el atributo "Overall 6-Attri" en la información proporcionada, por lo que el agregado no está disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo en Q4_K_M más mmproj ocupa 739,7 MB, por lo que la inferencia cabe holgadamente en GPUs de 4 GB de VRAM o incluso en ejecución CPU/RAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con enorme margen; también A100/H100, aunque el modelo está sobredimensionado para ellas. El diseño apunta a móviles y portátiles.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más; también en iGPU y en CPU.
- Opciones de despliegue: transformers (librería declarada), GGUF con Ollama (tag presente), llama.cpp para GGUF, y endpoints compatibles (tag endpoints_compatible). vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks independientes ni de especificaciones completas de alternativas en la información proporcionada. Comparativa cualitativa con modelos de la misma categoría (visión-lenguaje compactos para uso en dispositivo):

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Wstf-Odin-Sword v3.0 | 0,85 B | No disponible | Apache-2.0 | Escenas, entorno e indexación universal de archivos en dispositivo |
| Qwen3.5-0.8B (base) | 0,8 B | No disponible | No disponible en la información | Modelo base multimodal generalista |
| Wstf-Odin-Spear | No disponible | No disponible | No disponible | Extracción de documentos (misma suite) |
| Wstf-Odin-Forge | No disponible | No disponible | No disponible | Razonamiento agéntico (misma suite) |

No se dispone de datos de rendimiento comparables de terceros (MMLU, HumanEval, GSM8K, etc.) para establecer una comparación cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; el soporte multilingüe no está garantizado.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo pequeño entrenado sobre datos no especificados, es probable que reproduzca sesgos presentes en su corpus, pero no hay evidencia publicada.
- Riesgo de alucinación: las descripciones generadas y los campos estructurados (mood, weather, lighting) son predicciones del modelo y pueden ser incorrectas; las métricas reportadas son del autor y no han sido verificadas de forma independiente.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide planificar escenarios de conversación o documentos largos.
- Dependencia del pipeline: métricas como la deduplicación al 100,0% combinan el modelo con hashes deterministas (SHA-256, dHash/pHash, SimHash) y SQLite FTS5; el rendimiento end-to-end depende de esa infraestructura, no solo del modelo.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B por si impusieran restricciones adicionales no reflejadas en la información disponible.
- Producción: los benchmarks se basan en conjuntos pequeños (n=45, n=104, n=92, n=15 clusters) y de un único autor; la generalización a dominios muy distintos (por ejemplo, imágenes médicas o documentos legales no ingleses) no está validada.
- El modelo está orientado a percepción e indexación, no a razonamiento agéntico complejo; para esa función la suite propone Odin-Forge.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-sword
- Wasserstoff Innovation: https://thewasserstoff.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio, paper, blog o demo adicionales: no disponibles en la información proporcionada.
