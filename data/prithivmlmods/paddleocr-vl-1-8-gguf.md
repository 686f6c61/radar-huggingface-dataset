# prithivMLmods/PaddleOCR-VL-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8 es un sistema abierto de parsing de documentos en dos etapas desarrollado por PaddlePaddle y publicado el 3 de diciembre de 2026. Combina el analizador de layout PP-DocLayoutV4 con el modelo vision-language de reconocimiento PaddleOCR-VL-1.8-0.9B (derivado de ERNIE4.5 / PaddleOCR-VL-1.6), mas un modulo ligero de posprocesado basado en reglas y arboles para fusionar tablas entre paginas y reconstruir la jerarquia de encabezados. El repositorio analizado aqui es la conversion a GGUF realizada por prithivMLmods, pensada para su uso con llama.cpp y llama-cli.

El modelo resuelve el problema del parsing de documentos en condiciones reales: paginas fotografiadas o deformadas, escrituras de cola larga y tablas complejas. PP-DocLayoutV4 predice fronteras cuadrilateras, estima rotacion, cizalladura y perspectiva mediante una cabeza de deformacion para rectificar la pagina, y resuelve el orden de lectura con D²RO. El reconocedor de 0,9B parametros maneja OCR, tablas, formulas, graficos, sellos y text spotting en mas de 17 idiomas.

La relevancia actual radica en sus resultados estado del arte en OmniDocBench v1.6 (97,44), Real5-OmniDocBench (94,67), MDPBench (91,02) y Wild-OmniDocBench (91,18), con un throughput de 4,34 paginas por segundo en una sola GPU A100. Se distribuye bajo licencia Apache 2.0 y es desplegable mediante PaddleOCR, vLLM y Transformers. La version GGUF que nos ocupa pesa entre 218 MB (IQ3_XXS) y 936 MB (BF16), lo que la hace viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language en dos etapas: PP-DocLayoutV4 (layout) + PaddleOCR-VL-1.8-0.9B (reconocimiento), derivado de ERNIE4.5 |
| Parametros totales | 466.654.208 (aproximadamente 0,47B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, multilingual (17+ idiomas segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La primera etapa, PP-DocLayoutV4, es un analizador de layout que predice fronteras cuadrilateras de cada region del documento, estima parametros de deformacion (rotacion, cizalladura, perspectiva) mediante una cabeza de deformacion dedicada y rectifica la pagina antes del reconocimiento. El orden de lectura se resuelve con el algoritmo D²RO. La segunda etapa es el reconocedor PaddleOCR-VL-1.8-0.9B, un modelo vision-language derivado de ERNIE4.5 y de PaddleOCR-VL-1.6, que procesa cada region recortada y produce texto, estructuras de tabla, formulas, graficos y sellos. Un tercer modulo ligero, basado en reglas y arboles, fusiona tablas entre paginas y reconstruye la jerarquia de encabezados.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el reconocedor esta especializado en escrituras de cola larga, con una mejora en la precision de caracteres chinos raros (1−CER) de 47,92 a 98,91 y un promedio macro de 0,868 en ocho lenguas etnicas minoritarias chinas en CMLOCRBench. La innovacion tecnica principal es la cabeza de deformacion para rectificacion de paginas y el algoritmo D²RO para orden de lectura.

## Capacidades

- OCR de texto impreso y manuscrito en mas de 17 idiomas, con enfasis en chino, ingles y lenguas minoritarias.
- Parsing de layout de documentos: deteccion de regiones, rectificacion de paginas deformadas o fotografiadas, y orden de lectura.
- Reconocimiento y reconstruccion de tablas, incluyendo fusion entre paginas.
- Reconocimiento de formulas matematicas y graficos.
- Deteccion y reconocimiento de sellos.
- Text spotting (localizacion y reconocimiento conjunto de texto).
- Reconstruccion de jerarquia de encabezados y estructura del documento.
- Procesamiento de imagenes como entrada (pipeline image-text-to-text).
- Capacidad conversacional segun los tags del repositorio.
- Soporte multilingue con cobertura de escrituras de cola larga.

## Casos de uso

- Digitalizacion masiva de archivos en papel: el sistema rectifica paginas fotografiadas o deformadas mediante la cabeza de deformacion de PP-DocLayoutV4, lo que permite procesar escaneos de baja calidad sin preprocesado manual.
- Extraccion de datos de facturas y albaranes: el reconocedor identifica tablas y las fusiona entre paginas, adecuado para pipelines contables que necesitan extraer lineas de detalle y totales de documentos multi-pagina.
- Procesamiento de documentacion cientifica: reconoce formulas matematicas y graficos, lo que facilita la conversion de papers a formatos estructurados o la indexacion de contenido tecnico.
- Atencion al cliente con documentos adjuntos: el modelo puede procesar imagenes de documentos enviadas por usuarios y extraer texto estructurado para su clasificacion o enrutamiento.
- Digitalizacion de documentos historicos o en lenguas minoritarias: su precision en caracteres chinos raros (1−CER de 98,91) y su cobertura de ocho lenguas etnicas lo hacen adecuado para archivos con escrituras de cola larga.
- Verificacion de sellos y firmas en documentos oficiales: la capacidad de deteccion y reconocimiento de sellos permite automatizar la validacion de documentos administrativos.
- Extraccion de datos de formularios e informes financieros: la reconstruccion de jerarquia de encabezados y la fusion de tablas facilitan la conversion de informes multi-pagina a JSON o CSV estructurado.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3 e IQ4 (218-293 MB) permiten ejecutar el modelo en portatiles o dispositivos edge mediante llama.cpp.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OmniDocBench v1.6 | 97,44 |
| Real5-OmniDocBench | 94,67 |
| MDPBench | 91,02 |
| Wild-OmniDocBench | 91,18 |
| CMLOCRBench (macro promedio 8 lenguas minoritarias) | 0,868 |
| Precision de caracteres chinos raros (1−CER) | 98,91 (antes 47,92) |
| Throughput en A100 | 4,34 paginas/segundo |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval o GSM8K, ya que el modelo esta especializado en parsing de documentos y no en tareas de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 218 MB (IQ3_XXS) y 936 MB (BF16) solo para los pesos del reconocedor; hay que anadir el consumo del analizador de layout y del modulo de posprocesado.
- GPU recomendadas: A100 para el throughput reportado de 4,34 paginas/segundo; H100 para mayor paralelismo; RTX 4090 y RTX 3090 son suficientes para inferencia en tiempo real con cuantizaciones Q4-Q8.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp con cuantizaciones IQ3/IQ4.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM (para el modelo base en safetensors), Transformers, PaddleOCR.
- Latencia y throughput estimados: 4,34 paginas/segundo en A100 con el pipeline completo; en GPU de consumo se espera un throughput menor, no cuantificado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 (este) | 0,47B | no disponible | Parsing de documentos en dos etapas con rectificacion de pagina | Apache 2.0 | GGUF, safetensors |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Version anterior del reconocedor | Apache 2.0 | PaddlePaddle |
| Docling (IBM) | no disponible | no disponible | Parsing de documentos con modelos especializados | MIT | Python |
| Marker | no disponible | no disponible | Conversion de PDF a Markdown | GPL | Python |

La comparativa con Docling y Marker es cualitativa: no se dispone de datos de benchmarks cruzados en la informacion proporcionada. La ventaja principal de PaddleOCR-VL-1.8 es su capacidad de rectificacion de paginas deformadas y su cobertura de lenguas minoritarias, junto con un tamano muy reducido (0,47B) que permite despliegue en hardware modesto.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente que las cuantizaciones de baja precision pueden provocar alucinaciones si se usa una longitud de contexto alta; se recomienda Q6_K o superior y contextos cortos con cuantizaciones inferiores.
- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado principalmente con datos en chino e ingles, el rendimiento en otras lenguas puede ser inferior.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; la cobertura de 17+ idiomas no implica calidad uniforme en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes del pipeline (PP-DocLayoutV4, PaddleOCR-VL-1.8-0.9B) por si alguna tuviera terminos adicionales.
- Caveat para produccion: el repositorio GGUF solo contiene los pesos del reconocedor; el analizador de layout y el modulo de posprocesado deben obtenerse por separado del proyecto PaddleOCR original.
- El modelo esta especializado en parsing de documentos, no en generacion de texto general ni en razonamiento abstracto; no debe usarse como sustituto de un LLM de proposito general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/PaddleOCR-VL-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Proyecto PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- PaddlePaddle: https://www.paddlepaddle.org.cn/
- llama.cpp: https://github.com/ggerganov/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
