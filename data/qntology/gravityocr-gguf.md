# Qntology/GravityOCR-gguf

## Resumen

GravityOCR-gguf es una distribución cuantizada en formato GGUF del modelo trillionlabs/GravityOCR, un backbone de OCR multilingüe de propósito general con arquitectura de tipo vision-language (CogViT como codificador visual y un decodificador de lenguaje). El paquete lo publica el usuario Qntology e incluye además una cabeza auxiliar propietaria denominada GLM-SigLiT V4.0 (siglit_head.safetensors, 5,86 MB), pensada para clasificación de dominios y lenguajes sobre la salida del modelo base.

El modelo resuelve el problema de extraer texto de imágenes en ocho idiomas (chino, inglés, francés, español, ruso, alemán, japonés y coreano) con un tamaño muy contenido: 375,5 millones de parámetros en el decodificador, lo que permite ejecución en GPU de consumo e incluso en hardware modesto. La distribución incluye varias recetas de cuantización (Q8_0, Q4_K, pyramid, bonsai, nvfp8 y nvfp4) con auditorías de error tensor a tensor publicadas por el autor.

Su relevancia actual radica en que ofrece un pipeline OCR completo y reproducible con verificación empírica de calidad (CER sobre conjuntos held-out multilingües) en un rango de tamaño que rara vez se documenta con este nivel de detalle. Está orientado a despliegues locales con candle, ROCm y Vulkan, además de CUDA, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador visual CogViT + decodificador de lenguaje transformer (GLM-OCR) con proyector de visión; cabeza auxiliar GLM-SigLiT |
| Parametros totales | 375.552.000 (decodificador, dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K, pyramid (vision-q8+head), bonsai (bonsai-text+head), NVFP8, NVFP4, BF16 (proyector de visión) |
| Idiomas soportados | multilingual, zh, en, fr, es, ru, de, ja, ko (la evaluación held-out menciona además ar) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (decodificador y proyector), safetensors (cabeza SigLiT y variantes NVFP8/NVFP4) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual CogViT con un decodificador de lenguaje de 375,5 millones de parámetros, unidos por un proyector de visión (mmproj) que en la variante BF16 ocupa 868 MB y en la variante pyramid Q8_0 unos 441 MB. La cabeza GLM-SigLiT V4.0 es compartida entre dos backbones y cubre 14 dominios por 8 idiomas en condiciones clean/rough. El runtime aplica LayerNorm de Chan-Welford, RoPE 2D fusionado y normalización L2 de forma nativa en GPU mediante el módulo vis_ops.

El autor documenta procesos de calibración con imatrix y GPTQ con BlockHessian Cholesky (B <= 256) para las matrices de proyección del decodificador, con auditorías de error relativo: la variante Q8_0 presenta un error lineal medio del 0,539 % y máximo del 0,572 % sobre 510 tensores, mientras que Q4_K sube al 7,472 % medio. La variante bonsai se destila sobre 104 recortes equilibrados de 13 idiomas (Stage 1 de 0,3330 a 0,2293; blk.15 top32_kl de 0,05756 a 0,00571). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Extracción de texto desde imágenes (OCR) en ocho idiomas declarados: chino, inglés, francés, español, ruso, alemán, japonés y coreano.
- Conversión imagen-a-texto como tarea principal del pipeline (image-to-text).
- Clasificación de dominio, idioma y condición de imagen (clean/rough) mediante la cabeza GLM-SigLiT.
- Ejecución en múltiples backends: candle, ROCm, Vulkan y CUDA con rutas optimizadas (matvec fusionado para M <= 8, tile16 F32 para 8 < M <= 16, GEMM BF16 con Tensor Cores para M > 16).
- Cuantización agresiva con preservación de fidelidad: la variante nvfp8 alcanza 64/64 en evaluación greedy de 64 recortes, igual que la referencia Q8_0.
- Soporte de despliegue en GPU de consumo (verificado en RX 6600 con ROCm y RTX 3050 Laptop con CUDA).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Digitalización de documentos multilingües: el modelo procesa imágenes de formularios y documentos en ocho idiomas con una CER global de 0,0703 en la variante bonsai sobre 72 recortes held-out, lo que lo hace adecuado para pipelines de archivo y extracción masiva.
- Procesamiento de formularios en producción: la evaluación sobre 218 recortes de forms_test con NLL de 0,06708 de referencia demuestra su uso en la extracción estructurada de campos de formularios escaneados.
- OCR en dispositivos de gama baja: con 377,51 MiB de pesos residentes en la variante bonsai y 437,49 MiB en nvfp4, cabe en GPUs de consumo como la RTX 3050 Laptop o la RX 6600, permitiendo OCR local sin servidor.
- Enriquecimiento de bases de datos documentales: la cabeza SigLiT clasifica dominio, idioma y calidad de imagen, lo que permite enrutar automáticamente documentos a colas de revisión según su condición (clean/rough).
- Aplicaciones de accesibilidad: conversión de texto impreso a voz o texto digital en tiempo real en dispositivos con GPU integrada, gracias al reducido tamaño del decodificador.
- Análisis de imágenes con texto en aplicaciones móviles o de escritorio: el soporte de Vulkan y ROCm permite desplegar el modelo en entornos heterogéneos sin depender de CUDA.
- Investigación en cuantización: las auditorías tensor a tensor y las recetas imatrix/GPTQ publicadas convierten este paquete en un caso de estudio reproducible para evaluar el impacto de NVFP4/NVFP8 en tareas de visión y lenguaje.

## Benchmarks y rendimiento

Los datos publicados por el autor se centran en evaluaciones internas de OCR y fidelidad de cuantización, no en benchmarks estándar como MMLU o HumanEval.

| Evaluación | Referencia (Q8_0 + BF16) | pyramid | nvfp8 | nvfp4 | bonsai |
|---|---|---|---|---|---|
| NLL (218 recortes forms_test) | 0,06708 | +0,00066 | +0,00222 | +0,00585 | no disponible |
| Acuerdo TF | 100,00 % | 99,60 % | 99,25 % | 98,21 % | no disponible |
| Greedy 64 recortes | 64/64 | 62/64 | 64/64 | 60/64 | no disponible |
| CER global (72 recortes, 12 idiomas) | 0,0957 (377/3940, 42/72 exactos) | no disponible | no disponible | no disponible | 0,0703 (277/3940, 45/72 exactos) |
| SigLiT cos (min/mean/patch) | 1,00000 / 1,00000 / 1,00000 | 0,99742 / 0,99994 / 0,99914 | 0,99742 / 0,99994 / 0,99914 | 0,99765 / 0,99996 / 0,99907 | 0,99765 / 0,99996 / 0,99907 |

CER por idioma en la variante bonsai (held-out 12 idiomas): fr 0,000, de 0,003, ja 0,038, zh 0,075, ar 0,519. La variante bonsai mejora la CER de Q8_0 en 11 de 12 idiomas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 437-590 MiB de pesos residentes para las variantes nvfp4 y pyramid, más overhead del runtime y del proyector de visión (441 MiB en pyramid).
- GPU recomendadas: RTX 3050 Laptop (verificada con CUDA), RX 6600 (verificada con ROCm), y por capacidad, cualquier GPU con al menos 2-3 GB de VRAM libre; A100/H100 no son necesarias pero son compatibles.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas de 4 GB o más.
- Opciones de despliegue: runtime propio basado en candle con soporte ROCm, Vulkan y CUDA; los GGUF son compatibles con el ecosistema llama.cpp/Ollama en la medida en que soporten la arquitectura glm_ocr, aunque el autor documenta su propio runtime zorogravity-gguf.
- Latencia y throughput: en la evaluación greedy de 64 recortes sobre RTX 3050 Laptop, pyramid tarda 70,21 s, nvfp8 66,08 s y nvfp4 65,54 s, lo que equivale a aproximadamente 1,0-1,1 s por recorte en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GravityOCR-gguf (este) | 375,5 M (decodificador) | no disponible | 8 declarados | Apache 2.0 | GGUF + safetensors |
| trillionlabs/GravityOCR | no disponible | no disponible | no disponible | no disponible | safetensors |
| Alternativas OCR de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoría, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El rendimiento en árabe es claramente inferior (CER 0,519 en la variante bonsai), por lo que no se recomienda para ese idioma sin validación adicional.
- Las evaluaciones publicadas son internas y de tamaño reducido (72 y 218 recortes), no benchmarks estándar, lo que limita la comparabilidad con otros modelos.
- La cuantización Q4_K presenta un error relativo medio del 7,472 %, muy superior al 0,539 % de Q8_0; para producción se recomienda pyramid, nvfp8 o bonsai.
- No se documentan sesgos conocidos, pero al ser un modelo OCR multilingüe entrenado sobre datos no especificados, puede heredar sesgos de sus corpus de entrenamiento.
- Riesgo de alucinación en texto: los modelos OCR pueden generar caracteres o palabras no presentes en la imagen, especialmente en regiones de baja calidad; la cabeza SigLiT ayuda a detectar condición rough pero no elimina el riesgo.
- La licencia Apache 2.0 permite uso comercial, pero la cabeza GLM-SigLiT y el runtime son componentes del autor Qntology cuya licencia específica no se detalla más allá de la del repositorio.
- El despliegue óptimo depende del runtime propio del autor (zorogravity-gguf); la compatibilidad con otras herramientas GGUF no está garantizada para todas las variantes (nvfp8, nvfp4, bonsai).
- No se especifican la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta planificar cargas de documentos muy extensos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qntology/GravityOCR-gguf
- Modelo base: https://huggingface.co/trillionlabs/GravityOCR
- Cabeza GLM-SigLiT: https://huggingface.co/Qntology/GravityOCR-KO-GLM-SigLiT
