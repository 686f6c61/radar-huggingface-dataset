# RX5950XT/Unlimited-OCR-2-GGUF

## Resumen

Unlimited-OCR-2-GGUF es la versión cuantizada en formato GGUF del modelo multimodal `baidu/Unlimited-OCR-2`, un sistema de visión-lenguaje especializado en OCR y análisis de documentos. Lo publica el usuario RX5950XT en Hugging Face, no Baidu, y su valor es doble: por un lado ofrece pesos listos para ejecutar en llama.cpp (BF16, Q8_0 y Q4_K_M), y por otro incluye un parche de código que añade a llama.cpp el soporte de la arquitectura `unlimited-ocr2`, que la rama principal todavía no reconoce.

El modelo base tiene 2.938.670.848 parámetros (unos 2,94 mil millones) y emplea un decodificador tipo DeepSeek-V2 MoE de 12 capas, acompañado de un codificador visual híbrido SAM + CLIP. Su innovación principal está en el mecanismo de atención: codificación posicional 2D por página (page-2D RoPE) y enrutamiento disperso DASH (SR-SWA), que limita cada token a una ventana local de 128 tokens más 12 bloques de imagen relevantes seleccionados por un router con entmax-1.5.

Es relevante ahora porque permite ejecutar un OCR de calidad documental en hardware modesto (2-3 GiB de pesos) sin depender de servicios en la nube, y porque demuestra que la cuantización selectiva —atención y router en Q8_0/BF16, expertos MoE en Q4_K_M— preserva más del 99 % de la precisión de texto. El precio es una dependencia estricta de un parche no fusionado en llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (DeepSeek-V2, 12 capas) + encoder visual SAM + CLIP; atención DASH SR-SWA y page-2D RoPE |
| Parámetros totales | 2.938.670.848 (~2,94 mil millones) |
| Parámetros activos | no disponible (MoE; los expertos de routing concentran más del 90 % de los parámetros) |
| Longitud de contexto | 32 768 tokens (uso recomendado en CLI); 65 536 en ejemplo multipágina |
| Tipos de cuantización | BF16 (sin pérdida), Q8_0, Q4_K_M mejorado; mmproj en F16; imatrix multimodal incluida |
| Idiomas soportados | Multilingüe (evaluado con documentos en chino e inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); patch C++ y binarios Windows x64 precompilados |

## Arquitectura y entrenamiento

El decodificador replica la estructura de DeepSeek-V2 MoE con 12 capas, pero sustituye la atención estándar por dos mecanismos propios. El primero es page-2D RoPE: la posición de cada token se codifica como una tupla (posición dentro de la página, paridad de la página), con 63 pares de frecuencias para la posición intra-página y 1 par para el número de página. El segundo es DASH (SR-SWA): cada token atiende a una ventana local de los 128 tokens más recientes y a 12 bloques de la imagen de la página actual (32 tokens cada uno) elegidos por un router que convierte probabilidades entmax-1.5 en sesgos logarítmicos sobre las puntuaciones de atención. El codificador visual combina SAM y CLIP y se distribuye como proyector mmproj separado en F16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada. La model card del autor de la cuantización sí documenta el proceso de calibración: la imatrix multimodal se calculó con 48 páginas de OmniDocBench (artículos, libros de texto, periódicos, apuntes, presentaciones, exámenes y estados financieros en chino e inglés), incluyendo las imágenes y usando como objetivo la salida OCR del modelo BF16 con teacher forcing, unos 123 000 tokens en total. En la receta Q4_K_M, los expertos MoE se cuantizan según las reglas Q4_K_M, mientras que atención (q/k/v/o), expertos compartidos, FFN densa de la capa 0, embeddings y capa de salida se mantienen en Q8_0, y el router DASH (proyecciones q/k, norm y head_cls) permanece en BF16/F32 sin cuantizar.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas y documentos, con salida estructurada por bloques.
- Análisis de maquetación (document parsing): cada bloque se emite como `<BLOCK>tipo[x0, y0, x1, y1]<FORK>contenido`, con coordenadas relativas en el rango 0-1000.
- Procesamiento multipágina: una página por `<PAGE>`, con soporte de documentos de varias páginas en una sola pasada (contexto de hasta 65 536 tokens en el ejemplo oficial).
- Dos modos de inferencia: gundam (hasta 16 recortes por página, pensado para una sola página) y base (una vista global de 1024×1024 por página, con `--image-max-tokens 273`, recomendado para multipágina).
- Capacidades multilingües, con evaluación documentada en chino e inglés.
- Integración con tool calling / function calling: no documentado en la información disponible.
- Modo de razonamiento explícito o thinking mode: no documentado en la información disponible.
- Soporte de audio o vídeo: no disponible.
- Servidor compatible con la API de OpenAI (`llama-server`, endpoint `/v1/chat/completions`), apto para integración en aplicaciones existentes.

## Casos de uso

- Digitalización de archivos administrativos: el modelo recibe escaneos de expedientes y devuelve texto con etiquetas de bloque y coordenadas, lo que permite reconstruir tablas, encabezados y pies de página en un pipeline de gestión documental sin depender de servicios externos.
- Extracción de datos de facturas y estados financieros: la salida estructurada por bloques con coordenadas relativas facilita mapear cada campo (importe, fecha, CIF) a un esquema de base de datos; la model card cita estados financieros entre los tipos de documento usados en la calibración.
- Procesamiento de artículos académicos y libros de texto: con contexto de 65 536 tokens y modo multipágina, se pueden enviar varias páginas de un PDF convertido a imagen y obtener la transcripción completa en una sola llamada, preservando el orden de lectura.
- OCR de apuntes manuscritos y presentaciones: el modo gundam, con hasta 16 recortes por página, mejora la resolución efectiva en páginas densas o con anotaciones, útil para digitalizar material de clase.
- Servicio interno de OCR autoalojado: desplegado con `llama-server` en un equipo con GPU consumer, expone una API compatible con OpenAI que cualquier aplicación interna puede consumir sin enviar documentos confidenciales a terceros.
- Preprocesado para RAG sobre documentos escaneados: la salida con etiquetas de bloque permite trocear el texto por secciones lógicas antes de indexarlo en un sistema de recuperación, en lugar de cortar por número de caracteres.
- Extracción de periódicos y revistas: la detección de bloques con coordenadas ayuda a separar columnas, titulares y cuerpos de texto en maquetaciones complejas, un caso presente en el conjunto de calibración.

## Benchmarks y rendimiento

Los datos publicados por el autor de la cuantización comparan las versiones GGUF con el modelo original en transformers (bf16) y entre cuantizaciones sobre 64 páginas de OmniDocBench no usadas en la calibración. La métrica «texto» elimina etiquetas de bloque, coordenadas y espacios; la métrica «completa» los incluye.

| Comparación | Métrica | Resultado |
|---|---|---|
| BF16 GGUF vs original HF, página única (modo gundam) | Similitud de caracteres | 100 % (idéntico carácter a carácter, 3948 caracteres) |
| BF16 GGUF vs original HF, página única (modo base) | Similitud de caracteres | 99,86 % (3 diferencias, todas coordenadas ±1) |
| BF16 GGUF vs original HF, documento de 3 páginas | Similitud de caracteres | 99,85 % (11 diferencias, coordenadas ±1-2) |
| Q8_0 vs BF16, 64 páginas | Texto, media / mediana | 99,46 % / 100 % |
| Q8_0 vs BF16, 64 páginas | Completa, media / mediana | 99,08 % / 99,84 % |
| Q4_K_M mejorado vs BF16, 64 páginas | Texto, media / mediana | 99,18 % / 100 % |
| Q4_K_M mejorado vs BF16, 64 páginas | Completa, media / mediana | 97,81 % / 99,48 % |

El autor también documenta el impacto de ignorar la arquitectura correcta al convertir a llama.cpp, comparando variantes de atención con el código original de HF:

| Modo de inferencia | Página única | Documento de 3 páginas |
|---|---|---|
| Original (DASH + page RoPE) | 100 % | 100 % |
| Atención completa + page RoPE | 99,5-99,9 % | 25,4 % (falla desde la página 2) |
| Atención completa + RoPE estándar (equivalente a v1) | 5,6 % | no disponible |

Comparativa de recetas Q4 sobre el mismo conjunto de evaluación:

| Variante Q4 | Tamaño | Completa media | Texto media | Peor página (texto) |
|---|---|---|---|---|
| Q4_K_M estándar | 1,82 GiB | 96,82 % | 98,40 % | 70,28 % |
| Q4_K_M + imatrix | 1,82 GiB | 96,18 % | 97,83 % | 67,12 % |
| Q4_K_M + capas clave en Q8_0 | 2,01 GiB | 97,81 % | 98,88 % | 70,71 % |
| Q4_K_M + imatrix + capas clave en Q8_0 (adoptada) | 2,01 GiB | 97,81 % | 99,18 % | 79,39 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,8-3,5 GiB con Q8_0 (2,92 GiB de pesos más 787 MiB del mmproj y caché KV), alrededor de 2,8-3,2 GiB con Q4_K_M (2,01 GiB de pesos más mmproj) y unos 6,3-7 GiB con BF16 (5,48 GiB más mmproj).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q8_0 o Q4_K_M; en el extremo alto, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo, salvo por mayor concurrencia.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes; también en equipos Apple Silicon mediante Metal, que el build de llama.cpp activa automáticamente.
- Opciones de despliegue: `llama-mtmd-cli` y `llama-server` de llama.cpp compilados con el parche `unlimited-ocr2.patch` sobre la versión b11913 (commit 7aca0d2); el autor distribuye un paquete precompilado para Windows x64 con `llama.dll` y `mtmd.dll` parcheados, compatible con los builds oficiales Vulkan o CUDA 13.4 de b11913. LM Studio y Ollama no pueden cargar estos archivos porque usan la rama principal de llama.cpp, que no soporta la arquitectura v2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-2-GGUF (esta ficha) | ~2,94 mil millones (MoE) | 32 768-65 536 tokens | OCR y parsing documental con atención DASH y page-2D RoPE | MIT | GGUF con parche propio de llama.cpp |
| Unlimited-OCR v1 / DeepSeek-OCR | no disponible | no disponible | OCR con decodificador DeepSeek-V2 MoE de 12 capas y atención estándar | no disponible | Soportado en la rama principal de llama.cpp |
| baidu/Unlimited-OCR-2 (original) | ~2,94 mil millones | no disponible | Mismo modelo sin cuantizar, en transformers | MIT | Pesos originales en Hugging Face |

La comparación con alternativas de la misma categoría (por ejemplo, otros OCR multimodales de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia crítica del parche: la rama principal de llama.cpp no reconoce la arquitectura `unlimited-ocr2`; sin el parche, los archivos no cargan. Si el proyecto upstream cambia, `git apply --check` puede fallar y hay que volver a la versión b11913.
- Riesgo de degradación silenciosa: convertir el modelo como si fuera v1 produce salidas incorrectas (5,6 % de similitud en página única y fallo desde la página 2 en documentos multipágina) sin errores evidentes en tiempo de ejecución.
- Formato de prompt estricto: es obligatorio usar `--jinja`, colocar un `<PAGE>` por página, separar imágenes con comas y terminar con `Multi page parsing.`; desviarse del formato de entrenamiento degrada la salida.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo aplicado a OCR, puede inventar texto en regiones ilegibles o con ruido.
- Sesgos conocidos: no documentados; la evaluación se limita a chino e inglés, por lo que el rendimiento en otras lenguas, incluido el español, no está verificado.
- Limitaciones de idioma: la etiqueta es «multilingual», pero no hay métricas publicadas fuera de chino e inglés.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo base `baidu/Unlimited-OCR-2` y de sus componentes (SAM, CLIP) antes de desplegar en producción.
- Precisión en cuantizaciones agresivas: Q4_K_M baja al 79,39 % en la peor página del conjunto de evaluación; para documentos críticos se recomienda Q8_0 (88,95 % en la peor página) o BF16.
- Diferencias de maquetación: parte del error medido corresponde a distinta granularidad de bloques o a coordenadas desplazadas ±1-2, no a caracteres mal reconocidos; los pipelines que dependan de coordenadas exactas deben tolerar ese margen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RX5950XT/Unlimited-OCR-2-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- llama.cpp (rama principal): https://github.com/ggml-org/llama.cpp
- Versión de llama.cpp probada (b11913, commit 7aca0d2): https://github.com/ggml-org/llama.cpp/tree/b11913
- Apoyo al autor de la cuantización: https://ko-fi.com/rx5950xt
