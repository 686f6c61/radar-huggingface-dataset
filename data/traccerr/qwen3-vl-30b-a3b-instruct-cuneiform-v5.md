# TRACCERR/Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5

## Resumen

Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5 es un ajuste fino (LoRA fusionado) del modelo vision-language Qwen3-VL-30B-A3B-Instruct de Alibaba Qwen, especializado en escritura cuneiforme sumerio-acadia: reconocimiento óptico (OCR) de tablillas y traducción entre imagen y texto en lengua sumeria (código `sux`). Lo publica el usuario TRACCERR bajo la licencia propia `traccerr-tful-1.1`, con acceso restringido (gated) en Hugging Face.

El modelo parte de una arquitectura Mixture-of-Experts (MoE) de Qwen3-VL con 30B parámetros totales y aproximadamente 3B activos por token, lo que permite inferencia relativamente económica pese al tamaño del repositorio (263,1 GB, que incluye pesos en safetensors y cuantizaciones GGUF con imatrix). El ajuste se realizó con Unsloth sobre el dataset `TRACCERR/Sumtables-Cuneiform-Master-v2`.

Su relevancia es de nicho pero muy específica: aplica un modelo de visión-lenguaje de frontera a un dominio historicista (asiriología) donde los OCR genéricos fallan por la naturaleza pictográfica y tridimensional de las tablillas. La versión v5 y la fecha de actualización (diciembre de 2026) indican una iteración reciente del ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts vision-language (base Qwen3-VL) |
| Parámetros totales | 30B (según nomenclatura del modelo base; recuento sin verificar) |
| Parámetros activos | A3B, aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (con imatrix); safetensors en precisión de entrenamiento |
| Idiomas soportados | Inglés (en), sumerio (sux) |
| Licencia | traccerr-tful-1.1 (licencia personalizada, acceso gated) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-VL-30B-A3B-Instruct: un codificador visual acoplado a un decoder de lenguaje con mezcla de expertos, con unos 3B parámetros activos por token. Sobre esa base se aplicó un ajuste fino con LoRA (herramienta Unsloth) orientado a la tarea de lectura y traducción de cuneiforme, según los tags del repositorio.

El dataset de entrenamiento declarado es `TRACCERR/Sumtables-Cuneiform-Master-v2`, presumiblemente compuesto por pares imagen-texto de tablillas sumerias y sus transcripciones o traducciones. No se dispone de información pública sobre número de tokens, composición exacta del dataset, uso de RLHF/DPO ni detalles del proceso de fusionado del adaptador. La presencia de cuantizaciones GGUF con imatrix sugiere que el autor ha preparado el modelo para despliegue en llama.cpp.

## Capacidades

- Reconocimiento óptico de escritura cuneiforme sobre imágenes de tablillas.
- Traducción y transcripción en el par inglés-sumerio (`en` / `sux`).
- Generación de texto y razonamiento multimodal propios del modelo base Qwen3-VL.
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`).
- Capacidades de tool calling y agentes: no confirmadas explícitamente para este ajuste concreto; heredadas del base Qwen3-VL pero no verificadas en la información disponible.

## Casos de uso

- Digitalización de archivos arqueológicos: procesar fotografías de tablillas y obtener transcripciones cuneiformes en texto plano, acelerando la catalogación en museos y colecciones.
- Investigación asiriológica asistida: generar borradores de transcripción y traducción que el especialista revisa, reduciendo el tiempo de lectura manual de tablillas.
- Construcción de corpus paralelos imagen-texto: extraer automáticamente pares de tablilla y transcripción para entrenar o validar otros modelos.
- Búsqueda semántica sobre colecciones: indexar imágenes de tablillas a partir de su contenido transcrito y traducido.
- Herramientas educativas de sumerio: asistente que muestra una tablilla y explica el contenido con traducción al inglés.
- Control de calidad en publicaciones epigráficas: comparar transcripciones manuales existentes con la salida del modelo para detectar discrepancias.
- Análisis de signos en lotes: clasificación y extracción de signos cuneiformes en pipelines por lotes sobre repositorios fotográficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no hay cifras oficiales. Con 30B parámetros totales, las cuantizaciones GGUF (Q4-Q8) permiten despliegue en configuraciones de 24-48 GB según precisión; el repositorio completo ocupa 263,1 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, GPUs de 24 GB o más (RTX 4090, A6000, A100 40/80 GB, H100) para cuantizaciones y despliegue en precisión completa.
- Cabe en GPU de consumo: probablemente con cuantización GGUF agresiva, aunque no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF con imatrix disponible), vLLM y TGI (compatibilidad estándar con Qwen3-VL), así como endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| TRACCERR/Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5 | 30B (≈3B activos, sin verificar) | No disponible | traccerr-tful-1.1 | Gated |
| Qwen/Qwen3-VL-30B-A3B-Instruct (base) | 30B (≈3B activos) | No disponible | Licencia Qwen (según modelo base) | Abierto/según condiciones |
| Otros modelos especializados en cuneiforme | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia personalizada `traccerr-tful-1.1`: no es una licencia estándar (Apache, MIT, Llama); las condiciones de uso comercial deben revisarse en el repositorio.
- Dominio muy restringido: el ajuste está orientado a cuneiforme; el rendimiento en otras tareas puede degradarse respecto al modelo base.
- Idiomas limitados a inglés y sumerio; no hay evidencia de soporte multilingüe general tras el ajuste.
- Benchmarking ausente: no hay métricas publicadas de precisión en transcripción o traducción.
- Riesgo de alucinación en signos cuneiformes poco comunes o imágenes de baja calidad, inherente a modelos de visión-lenguaje.
- Sesgos y errores de traducción no documentados; se recomienda supervisión humana en contextos académicos.
- El tamaño del repositorio (263,1 GB) implica requisitos de almacenamiento significativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TRACCERR/Qwen3-VL-30B-A3B-Instruct-Cuneiform-v5
- Dataset: `TRACCERR/Sumtables-Cuneiform-Master-v2` (referenciado en los tags)
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- No se proporcionan otros enlaces (papers, blogs, repos, demos) en la información disponible.
