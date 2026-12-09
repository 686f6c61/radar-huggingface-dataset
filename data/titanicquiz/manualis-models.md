# titanicquiz/manualis-models

## Resumen

`titanicquiz/manualis-models` es un repositorio de distribucion de pesos, no un modelo entrenado por el autor. Contiene copias empaquetadas de modelos abiertos de terceros, verificadas mediante SHA-256 contra los originales, destinadas a ser consumidas por una aplicacion cliente. El autor declara explicitamente que mantiene las licencias originales de cada artefacto incluido.

El contenido abarca tres familias: un modelo de generacion con recuperacion aumentada (OCC-RAG-2B en cuantizacion GGUF Q4_K_M), un modelo de embeddings (Qwen3-Embedding-0.6B en GGUF Q8_0) y un pipeline OCR en formato ONNX (PP-OCRv5 mobile via RapidOCR v3.10.1). La suma de parametros reportada en safetensors (1.881.825.088) corresponde al conjunto del repo, no a una unica red.

Su relevancia es operativa: actua como espejo reproducible de dependencias de inferencia para una aplicacion concreta, con fijacion de commits de origen. No aporta innovacion arquitectonica ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogeneo: LLM transformer (OCC-RAG-2B), modelo de embeddings (Qwen3-Embedding-0.6B) y pipeline OCR CNN+CTC (PP-OCRv5 mobile) |
| Parametros totales | 1.881.825.088 (suma del repo segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (OCC-RAG-2B), GGUF Q8_0 (Qwen3-Embedding-0.6B), ONNX float (OCR det/rec) |
| Idiomas soportados | no disponible |
| Licencia | other (agregada); componentes individuales Apache-2.0 |
| Formato de pesos | GGUF, ONNX, safetensors (metadatos) |

## Arquitectura y entrenamiento

No hay entrenamiento propio. El repositorio redistribuye artefactos ya entrenados por terceros: `occ-ai/OCC-RAG-2B-GGUF` en el commit `c64423b0283e30640bafd5514235d6a450a99708`, `Qwen/Qwen3-Embedding-0.6B-GGUF` en el commit `370f27d7550e0def9b39c1f16d3fbaa13aa67728`, y los modelos ONNX de deteccion y reconocimiento de PP-OCRv5 mobile empaquetados en RapidOCR v3.10.1.

La unica garantia tecnica declarada es la integridad binaria: mismos tamanos y mismos SHA-256 que los originales. No se documentan tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de inferencia. Cualquier detalle arquitectonico de cada componente debe consultarse en su model card de origen.

## Capacidades

- Generacion de texto y respuesta aumentada por recuperacion mediante OCC-RAG-2B, orientado a flujos RAG.
- Generacion de embeddings vectoriales con Qwen3-Embedding-0.6B para indexacion y busqueda semantica.
- Deteccion de texto en imagen (ocr-det.onnx) y reconocimiento de caracteres (ocr-rec.onnx) sobre documentos escaneados.
- Integracion en aplicaciones de escritorio o moviles gracias a los formatos GGUF y ONNX, que permiten inferencia sin GPU dedicada.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags), lo que sugiere consumo via API compatible con el ecosistema Hugging Face.
- Capacidades de tool calling, agentes, vision general, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente documental con RAG: combinar OCC-RAG-2B como generador y Qwen3-Embedding-0.6B como recuperador para responder preguntas sobre un corpus privado, con el OCR extrayendo texto de PDFs escaneados antes de la indexacion.
- Digitalizacion de archivo administrativo: el pipeline PP-OCRv5 mobile procesa lotes de documentos en local, sin enviar imagenes a servicios externos, lo que simplifica el cumplimiento de proteccion de datos.
- Busqueda semantica interna: usar Qwen3-Embedding-0.6B en Q8_0 para construir un indice vectorial de manuales o tickets y resolver consultas por similitud semantica en lugar de coincidencia exacta.
- Distribucion reproducible de dependencias de IA: el repo sirve como origen fijado por commit y hash para que los pipelines de build de una aplicacion descarguen siempre los mismos binarios y detecten corrupcion o sustitucion.
- Inferencia en equipos sin GPU: las cuantizaciones GGUF Q4_K_M y Q8_0 permiten ejecutar generacion y embeddings en CPU mediante llama.cpp u Ollama, adecuado para entornos de escritorio.
- Procesamiento OCR en movil: los modelos ONNX de deteccion y reconocimiento son lo bastante ligeros para ejecutarse en dispositivos de gama media dentro de una app nativa.
- Prototipado rapido de un pipeline multimodal texto+imagen: encadenar OCR, embeddings y generacion sobre el mismo repositorio evita gestionar tres fuentes de descarga distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: OCC-RAG-2B en Q4_K_M ocupa aproximadamente 1,2-1,5 GB en disco y puede residir en VRAM o RAM segun el backend; Qwen3-Embedding-0.6B en Q8_0 ronda los 0,6-0,7 GB; los modelos ONNX de OCR son de pocos MB a decenas de MB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM cubre el conjunto completo; A100 o H100 solo tienen sentido para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y equivalentes; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF, ONNX Runtime para el OCR, y servidores compatibles con la API de Hugging Face para el endpoint. vLLM y TGI no estan confirmados para estos artefactos en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| titanicquiz/manualis-models | 1,88 mil M agregados | no disponible | GGUF, ONNX, safetensors | other (componentes Apache-2.0) | Espejo de terceros con hash fijado |
| occ-ai/OCC-RAG-2B-GGUF | ~2 mil M | no disponible | GGUF | Apache-2.0 | Original del generador RAG |
| Qwen/Qwen3-Embedding-0.6B-GGUF | ~0,6 mil M | no disponible | GGUF | Apache-2.0 | Original del modelo de embeddings |
| RapidOCR v3.10.1 (PP-OCRv5 mobile) | no disponible | no aplica | ONNX | Apache-2.0 | Original del pipeline OCR |

La comparativa relevante no es de rendimiento sino de trazabilidad: frente a descargar cada componente por separado, este repo concentra las tres dependencias con commits y hashes verificables.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: no hay model card tecnica propia, ni datos de evaluacion, ni garantias de calidad mas alla de la integridad binaria.
- La licencia agregada es `other`; el uso comercial depende de la licencia de cada componente (Apache-2.0 en los tres casos documentados), pero debe verificarse en los repositorios de origen.
- El pipeline y los idiomas soportados no estan declarados; el comportamiento multilingue de OCC-RAG-2B y del OCR debe contrastarse con sus model cards originales.
- Riesgo de alucinacion inherente al componente generativo; en un flujo RAG la calidad depende de la recuperacion y del OCR previo.
- Al ser un espejo, puede quedar desactualizado respecto a los originales; la fijacion por commit es una ventaja de reproducibilidad pero tambien impide recibir correcciones aguas arriba.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documentan limitaciones de contexto ni de sesgo porque no hay informacion al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/titanicquiz/manualis-models
- Modelo original del generador RAG: https://huggingface.co/occ-ai/OCC-RAG-2B-GGUF
- Modelo original de embeddings: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF
- Repositorio de RapidOCR: https://github.com/RapidAI/RapidOCR
- Paper de PP-OCRv5: no disponible en la informacion proporcionada
