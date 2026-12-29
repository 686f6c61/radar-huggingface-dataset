# RX5950XT/Unlimited-OCR-2-GGUF

## Resumen

Unlimited-OCR-2-GGUF es la version cuantizada en formato GGUF de baidu/Unlimited-OCR-2, un modelo vision-language especializado en OCR y analisis de documentos (document parsing) que convierte imagenes de paginas en texto estructurado con etiquetas de bloque y coordenadas de layout. La publica el usuario RX5950XT con licencia MIT y una coleccion de ficheros que incluye BF16, Q8_0 y Q4_K_M, ademas del proyector visual mmproj que necesita cualquier inferencia multimodal.

El modelo base pesa unos 2.938 millones de parametros (2,94B) y mantiene la estructura de decodificador de tipo MoE en 12 capas heredada de DeepSeek-V2, pero introduce dos mecanismos de atencion nuevos que impiden usarlo con el llama.cpp de serie: una codificacion posicional 2D de pagina (page-2D RoPE) y un mecanismo de routing disperso denominado DASH (SR-SWA), que combina una ventana local de 128 tokens con 12 bloques de imagen seleccionados por router. Esta cuantizacion es relevante porque incluye un parche para el codigo fuente de llama.cpp (version b11913) y binarios precompilados para Windows, Linux y macOS, ademas de un imatrix multimodal calculado junto con las imagenes.

El proyecto destaca por documentar con detalle la perdida de calidad de cada configuracion: la version BF16 reproduce casi exactamente el original de Hugging Face (100 % en modo gundam, 99,85 % en documentos de 3 paginas) y la Q4_K_M de 2,01 GiB retiene el 99,18 % de similitud de texto media frente a BF16, con medianas del 100 %. Es una pieza practica para desplegar OCR local en GPU de consumo, aunque con la restriccion importante de que el llama.cpp principal aun no soporta la arquitectura `unlimited-ocr2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con decodificador Mixture-of-Experts de 12 capas (tipo DeepSeek-V2 MoE) mas page-2D RoPE y atencion dispersa DASH (SR-SWA); encoder visual SAM + CLIP |
| Parametros totales | 2.938.670.848 (2,94B, segun metadatos del Hub) |
| Parametros activos | no disponible (mas del 90 % de los parametros corresponden a expertos MoE segun la model card, pero no se detalla cuantos se activan por token) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de la model card usa `-c 32768` con salida de hasta 8000 tokens |
| Tipos de cuantizacion | BF16 (sin perdida), Q8_0 y Q4_K_M (receta propia con imatrix multimodal y capas clave en Q8_0); mmproj en F16 |
| Idiomas soportados | multilingue (la model card menciona documentos en chino e ingles en el conjunto de calibracion) |
| Licencia | MIT |
| Formato de pesos | GGUF para llama.cpp, mas mmproj GGUF para el proyector visual, imatrix GGUF y parche `.patch` de llama.cpp |

Tamanos de fichero: BF16 5,48 GiB, Q8_0 2,92 GiB, Q4_K_M 2,01 GiB, mmproj F16 787 MiB, imatrix 20 MiB. El repositorio completo ocupa 12,0 GB.

## Arquitectura y entrenamiento

El decodificador conserva el esqueleto MoE de DeepSeek-V2 con 12 capas y expertos compartidos, pero la atencion es radicalmente distinta a la de la version v1. Por un lado, la posicion de cada token ya no es un indice plano: se codifica como un par formado por la posicion dentro de la pagina y la paridad del numero de pagina, repartiendo 63 pares de frecuencias para la posicion interna y 1 par para el indice de pagina. Por otro, la atencion DASH (SR-SWA) hace que cada token atienda unicamente a una ventana local de los 128 tokens mas recientes y a 12 bloques de 32 tokens seleccionados por un router a partir del contenido de la pagina; la seleccion se realiza con probabilidades entmax-1.5 convertidas en sesgos logaritmicos que se suman a las puntuaciones de atencion. El router y sus pesos se mantienen en BF16 sin cuantizar en todas las variantes para no alterar la decision de enrutamiento.

El patch incluido en el repositorio implementa en llama.cpp esos dos mecanismos completos (router, sumario de bloques, entmax, candidatos de imagen de la misma pagina y ventana local). La model card advierte de que convertir v2 como si fuera v1 produce salidas incorrectas: con atencion completa y RoPE estandar la similitud cae al 5,6 % en una sola pagina, y con atencion completa pero conservando el page-2D RoPE se mantiene un 99,5-99,9 % en una pagina pero se hunde al 25,4 % a partir de la segunda pagina de un documento de tres.

El detalle de entrenamiento del modelo base (numero de tokens, composicion del dataset, presencia de RLHF o DPO) no aparece en la informacion proporcionada. Si se documenta el proceso de calibracion de la cuantizacion: el imatrix se calculo con 48 paginas de OmniDocBench (articulos, libros de texto, periodicos, notas, presentaciones, examenes y estados financieros, en chino e ingles) incluyendo las imagenes, con unas 123.000 tokens objetivo generadas por el modelo BF16 como teacher forcing.

## Capacidades

- Reconocimiento optico de caracteres a nivel de pagina completa (OCR de documento entero, no solo de lineas sueltas).
- Analisis de layout y document parsing: devuelve el texto con etiquetas estructurales (`BLOCK`, `FORK`) y coordenadas de caja delimitadora.
- Procesamiento multipagina: el modelo maneja documentos de varias paginas coordinando la posicion de cada pagina con la paridad del indice.
- Modos de inferencia distintos: modo base (un unico vistazo global de 1024x1024 por pagina, predeterminado para multipagina) y modo gundam (recortes por bloque, predeterminado para pagina individual).
- Entrada multimodal de imagen mas texto (pipeline `image-text-to-text`), con etiqueta `<PAGE>` y marcador `<__media__>` en el prompt.
- Capacidad multilingue segun los metadatos del modelo, con calibracion verificada en chino e ingles.
- Compatibilidad con `llama-mtmd-cli` y `llama-server` de llama.cpp una vez aplicado el parche, y con el modo conversacional con plantilla Jinja (`--jinja`).
- No se documentan soporte de tool calling, function calling, agentes o modo de razonamiento en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos historicos y administrativos: se pasan lotes de escaneos multipagina al modelo para extraer texto con coordenadas de bloque, lo que permite reconstruir tablas, encabezados y orden de lectura sin un motor OCR comercial. La ventaja frente a OCR clasico es que agrupa por bloques en lugar de emitir lineas aisladas.
- Extraccion de datos de estados financieros y facturas: el modelo devuelve etiquetas de bloque por celda o parrafo, faciles de mapear a campos de una base de datos o a un JSON posterior; la calibracion con documentos financieros del conjunto OmniDocBench reduce el riesgo de errores en ese tipo de layout.
- Indexacion y busqueda semantica de corpus documentales: el texto con estructura generado sirve como entrada para un pipeline RAG de PDFs, libros tecnicos o manuales, permitiendo chunking por bloque y no por parrafo arbitrario.
- Lectura de documentos academicos y libros de texto: la combinacion de vision global y recortes en modo gundam ayuda a procesar figuras, formulas y notas al pie que suelen romper los OCR tradicionales; el modo base multipagina cubre volumen alto con dos vistazos por pagina.
- Ejecucion 100 % local en estaciones de trabajo con GPU de consumo: al ocupar apenas 2,01 GiB en Q4_K_M mas 787 MiB de mmproj, encaja en tarjetas de 8 GB o menos y permite procesar documentos confidenciales sin enviar imagenes a la nube.
- Automatizacion de entrada de formularios en sectores regulados (legal, sanitario, seguros): los binarios precompilados y el binario `llama-server` permiten montar un servicio HTTP interno sin dependencias del stack de Python ni de `transformers`.
- Evaluacion comparativa de cuantizaciones en proyectos de vision-language: el repositorio publica el imatrix y las mediciones por pagina frente a BF16, lo que lo convierte en un caso de estudio replicable para calibrar otros modelos OCR cuantizados.

## Benchmarks y rendimiento

Se han publicado resultados de comparacion entre el GGUF y la version original de Hugging Face, y entre cuantizaciones, sobre documentos de OmniDocBench. Todas las puntuaciones son similitud de caracteres, no metricas tipo MMLU o HumanEval, que no se aportan.

BF16 GGUF frente a la version original en `transformers` (bf16):

| Prueba | Similitud de caracteres | Observaciones |
|---|---|---|
| Pagina unica, modo gundam | 100 % (identico caracter a caracter) | 3948 caracteres |
| Pagina unica, modo base | 99,86 % | 3 diferencias, todas coordenadas de caja tambien +/-1 |
| Documento de 3 paginas, modo base | 99,85 % | 11 diferencias, todas coordenadas de caja tambien +/-1 o +/-2 |

Impacto de saltarse los mecanismos de atencion de v2 (HF original, 100 % en ambos casos):

| Modo de inferencia | Pagina unica | Documento de 3 paginas |
|---|---|---|
| Original (DASH + page-2D RoPE) | 100 % | 100 % |
| Atencion completa + page-2D RoPE | 99,5-99,9 % | 25,4 % (desde la pagina 2) |
| Atencion completa + RoPE estandar (equivalente al v1 en llama.cpp) | 5,6 % | no disponible |

Cuantizaciones frente a BF16 sobre 64 paginas de OmniDocBench (conjunto de evaluacion no usado en la calibracion):

| Variante | Tamano | Texto completo (media / mediana) | Solo texto (media / mediana) | Peor pagina (solo texto) | Paginas identicas a BF16 |
|---|---|---|---|---|---|
| Q8_0 | 2,92 GiB | 99,08 % / 99,84 % | 99,46 % / 100 % | 88,95 % | 10/64 |
| Q4_K_M propio (imatrix + capas clave Q8_0) | 2,01 GiB | 97,81 % / 99,48 % | 99,18 % / 100 % | 79,39 % | 5/64 |

Comparativa de recetas Q4 sobre el mismo conjunto:

| Variante | Tamano | Texto completo (media) | Solo texto (media) | Peor pagina (solo texto) |
|---|---|---|---|---|
| Q4_K_M generico | 1,82 GiB | 96,82 % | 98,40 % | 70,28 % |
| Q4_K_M + imatrix | 1,82 GiB | 96,18 % | 97,83 % | 67,12 % |
| Q4_K_M + capas clave Q8_0 | 2,01 GiB | 97,81 % | 98,88 % | 70,71 % |
| Q4_K_M + imatrix + capas clave Q8_0 (elegida) | 2,01 GiB | 97,81 % | 99,18 % | 79,39 % |

Segun la model card, la mediana del 100 % en solo texto indica que en mas de la mitad de las paginas la cuantizacion produce exactamente el mismo texto que BF16, y que las diferencias residuales son sobre todo granularidad de segmentacion o desplazamientos de coordenadas.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 2,01 GiB + mmproj F16 787 MiB, mas KV cache y activaciones; el contexto de ejemplo de 32 768 tokens anade varios GB, por lo que con contexto largo conviene contar 6-8 GB totales. Q8_0 exige 2,92 GiB mas los 787 MiB del proyector; BF16, 5,48 GiB mas 787 MiB.
- GPUs recomendadas: cualquiera con 8 GB o mas para Q4_K_M y contexto moderado (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). A100 y H100 funcionan sin problema pero son sobredimensionadas salvo por volumen de peticiones.
- Cabe en GPU de consumo: si, en Q4_K_M y Q8_0 practicamente cualquier tarjeta moderna con 8 GB o mas; BF16 pide en torno a 8 GB solo con contexto corto.
- Opciones de despliegue: `llama-mtmd-cli` y `llama-server` de llama.cpp, compilados tras aplicar `llama.cpp-patch/unlimited-ocr2.patch` sobre la version b11913 (commit 7aca0d2). El repositorio publica paquetes superpuestos para Windows x64, Linux x64, Linux arm64, macOS arm64 y macOS x64 que contienen solo `llama.dll` y `mtmd.dll` o equivalentes. Backends: CUDA 13.4, Vulkan y Metal. LM Studio, Ollama y cualquier herramienta que use el llama.cpp principal no cargan la arquitectura `unlimited-ocr2`.
- Latencia y throughput: no disponible. La model card no publica tiempos de ejecucion ni tokens por segundo.

## Comparativa con modelos similares

No hay tabla comparativa con otros modelos en la informacion proporcionada. Los dos modelos que se pueden relacionar con este son la version original baidu/Unlimited-OCR-2 en `transformers` y la v1 heredada (DeepSeek-OCR / Unlimited-OCR v1), que ya funcionaba con llama.cpp sin parche; pero no se aportan metricas conjuntas de v1 ni de otros OCR como PaddleOCR o Qwen2.5-VL.

| Modelo | Formato | Parametros | Requiere parche llama.cpp | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-OCR-2-GGUF (este) | GGUF | 2,94B | Si (b11913 o master de 27/10/2026) | MIT | Cuantizaciones BF16, Q8_0 y Q4_K_M, binarios precompilados |
| baidu/Unlimited-OCR-2 (original) | safetensors (transformers) | no disponible | No aplica | no disponible en esta informacion | Referencia de calidad: 100 % en modo gundam |
| Unlimited-OCR v1 / DeepSeek-OCR | GGUF en llama.cpp principal | no disponible | No | no disponible en esta informacion | Arquitectura distinta, sin DASH ni page-2D RoPE |

## Limitaciones y advertencias

- Dependencia de un parche fuera de la version principal: el llama.cpp de serie, LM Studio u Ollama no cargan estos GGUF porque el identificador de arquitectura es `unlimited-ocr2`. La model card avisa de que, si la rama principal de llama.cpp cambia y `git apply --check` falla, hay que volver al commit b11913.
- Riesgo alto de uso incorrecto: convertir v2 como si fuera v1 degrada la similitud hasta el 5,6 % en una pagina y descompone el documento multipagina a partir de la pagina 2 (25,4 %). Cualquier usuario debe confirmar que el binario lleva el parche.
- Riesgo de alucinacion y de segmentacion: las diferencias de salida documentadas se concentran en la granularidad de los bloques y en el desplazamiento de coordenadas; no son errores de letras, pero pueden afectar a pipelines que dependan de cajas exactas. En la peor pagina evaluada, Q4_K_M baja al 79,39 % de similitud de texto y Q8_0 al 88,95 %.
- Idioma: el conjunto de calibracion se construyo con documentos chinos e ingleses; el rendimiento en castellano u otros idiomas no esta cuantificado. La etiqueta `multilingual` proviene del modelo base y no se respalda con metricas por idioma en la informacion disponible.
- Contexto: la model card no declara una longitud de contexto oficial para el GGUF; el ejemplo usa 32 768. Los documentos muy largos pueden requerir particionado manual por paginas.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. Los binarios superpuestos y el parche tambien se publican en el mismo repositorio, pero no se detalla en la model card la licencia de los binarios por separado.
- Trazabilidad: el GGUF lo mantiene un desarrollador individual (RX5950XT), no Baidu; conviene fijar la revision de descarga y verificar el numero de descargas y la fecha de actualizacion al integrarlo en produccion.
- Contexto de mantenimiento: v2 es reciente (repo creado el 27 de octubre de 2026 y actualizado el 28 de diciembre de 2026), por lo que la compatibilidad con versiones futuras de llama.cpp no esta garantizada.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/RX5950XT/Unlimited-OCR-2-GGUF
- Modelo base baidu/Unlimited-OCR-2: https://huggingface.co/baidu/Unlimited-OCR-2
- Codigo fuente de llama.cpp: https://github.com/ggml-org/llama.cpp
- Apoyo al mantenedor (Ko-fi): https://ko-fi.com/rx5950xt
- Ficheros del repositorio (incluye `llama.cpp-patch/unlimited-ocr2.patch`, `Unlimited-OCR-2.imatrix.gguf` y binarios `llama-b11913-unlimited-ocr2-*`): https://huggingface.co/RX5950XT/Unlimited-OCR-2-GGUF/tree/main
