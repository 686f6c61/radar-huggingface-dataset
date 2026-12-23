# sionic-ai/Wasabi-30B-GGUF

## Resumen

Wasabi-30B-GGUF es la colección de cuantizaciones GGUF oficiales de Wasabi-30B, un modelo multimodal japonés desarrollado por sionic-ai especializado en transcripción de imágenes de páginas de documentos a Markdown. El modelo convierte imágenes de páginas en texto en orden de lectura, tablas HTML, fórmulas LaTeX y furigana (ruby), lo que lo hace adecuado para digitalización de documentos japoneses.

El modelo base tiene 27.854.794.240 parámetros (aproximadamente 27,9 mil millones) y se distribuye como pesos GGUF para llama.cpp, con cuantizaciones desde Q3_K_S hasta BF16. Según la model card, Wasabi-30B ocupa el primer puesto en la clasificación MDPBench a fecha de 2026-11-26. La relevancia actual reside en que las cuantizaciones permiten ejecutar un modelo de casi 28 mil millones de parámetros con visión en GPUs de consumo de 16 GB o más, manteniendo entre el 95,6 % y el 100 % de la calidad del modelo en precisión completa.

La licencia es AGPL-3.0, el pipeline es image-text-to-text y el único idioma declarado es japonés. Cada archivo GGUF contiene solo el modelo de lenguaje y requiere un archivo de visión separado (mmproj-Wasabi-30B-BF16.gguf, 3,85 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de lenguaje y visión; arquitectura concreta no especificada en la información) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 36.864 tokens (configuración recomendada en los ejemplos de ejecución) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q3_K_S |
| Idiomas soportados | japonés (ja) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (llama.cpp); archivo de visión mmproj en BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención ni componentes de visión concretos). Se sabe que es un modelo image-text-to-text que procesa una imagen de página junto con un prompt de transcripción y genera Markdown, y que el pipeline GGUF separa el modelo de lenguaje (archivos Wasabi-30B-*.gguf) del codificador de visión (mmproj-Wasabi-30B-BF16.gguf).

En cuanto al proceso de cuantización, las variantes Q6_K, Q5_K_M, Q4_K_M, Q3_K_M y Q3_K_S se construyeron con una importance matrix (imatrix) calculada sobre 512 páginas de documentos japoneses y sus transcripciones, incluida en el repositorio como Wasabi-30B-imatrix.gguf (26 MiB). Ninguno de los documentos de calibración aparece en los conjuntos de evaluación. Las cuantizaciones se generaron con llama.cpp release b12500 (commit aaa807c5); la arquitectura es compatible desde la build b10353. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de imágenes de páginas de documentos japoneses a Markdown, respetando el orden de lectura.
- Extracción de texto corporal y encabezados sin omisiones.
- Representación de tablas como HTML válido con etiquetas `<table>...</table>`, sin usar entornos LaTeX para la estructura.
- Reconocimiento de fórmulas matemáticas: expresiones en línea con `$...$` y expresiones independientes con `$$...$$` en línea propia, incluso en documentos manuscritos o fotografados.
- Preservación de furigana mediante etiquetas `<ruby>親文字<rt>よみ</rt></ruby>`.
- Soporte de razonamiento con etiquetas think (el servidor se configura con `--reasoning-format deepseek`).
- API compatible con OpenAI a través de llama-server, con envío de imágenes como data URL.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- No se menciona soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Digitalización de archivos administrativos japoneses: el modelo transcribe páginas escaneadas a Markdown con tablas HTML y fórmulas LaTeX, lo que permite indexar el contenido en sistemas de búsqueda o gestores documentales sin transcripción manual.
- Procesamiento de documentación técnica y científica en japonés: las fórmulas independientes se emiten como LaTeX delimitado con `$$...$$`, de modo que el resultado puede renderizarse o convertirse a PDF/HTML con MathJax o KaTeX.
- Extracción de tablas de informes y balances: al forzar la salida de tablas como HTML válido, el resultado se puede parsear directamente con librerías como BeautifulSoup o pandas para poblar bases de datos.
- Preservación de furigana en materiales educativos o literarios: las etiquetas `<ruby>` mantienen la lectura de los kanji, algo crítico en textos infantiles, diccionarios y material didáctico japonés.
- Digitalización de manuscritos y fotografías de papel: el prompt exige representar las fórmulas con delimitadores LaTeX incluso en documentos manuscritos o fotografiados, lo que reduce la pérdida de notación matemática.
- Despliegue en estaciones de trabajo con GPU de consumo: con la cuantización Q3_K_M (13,68 GB) o Q4_K_M (16,94 GB) y el archivo de visión en CPU, el modelo cabe en GPUs de 16 GB o 24 GB, lo que permite transcripción local sin enviar documentos confidenciales a servicios en la nube.
- Servicio de transcripción por lotes vía API: llama-server expone un endpoint compatible con OpenAI (`/v1/chat/completions`) que acepta la imagen como data URL y el prompt de transcripción como texto, facilitando la integración en pipelines de procesamiento documental.

## Benchmarks y rendimiento

Los resultados publicados se refieren a la puntuación en JP160 (las 160 páginas japonesas del conjunto público de MDPBench), expresada como porcentaje de la puntuación del GGUF en precisión completa. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Archivo | Tamano | Vision en | % de precision completa | Nota |
|---|---|---|---|---|
| Q3_K_S | 12,51 GB | CPU | 95,6 % | archivo más pequeño, puntuación más baja |
| Q3_K_M | 13,68 GB | CPU | 97,6 % | aproximadamente 30 tokens/s |
| Q4_K_M | 16,94 GB | CPU | 99,9 % | mayor margen de memoria; 29-32 tokens/s |
| Q5_K_M | 19,81 GB | CPU | 99,7 % | más margen; aproximadamente 31 tokens/s |
| Q6_K | 22,87 GB | CPU | 100 % | ajustado; 26-72 tokens/s |
| Q6_K | 22,87 GB | GPU | 100 % | 63-65 tokens/s (GPU de 32 GB) |
| Q8_0 | 29,61 GB | GPU | 99,7 % | menor divergencia KL; 64-66 tokens/s |
| BF16 | 55,73 GB | - | 100 % | precisión completa |

Según la model card, entre Q8_0 y Q4_K_M ningún archivo muestra una diferencia significativa respecto a la precisión completa (la banda de referencia es de ±1 punto JP160, el 1,2 % de la puntuación). El GGUF en precisión completa obtiene el 99,7 % de la puntuación del modelo BF16 servido con vLLM (diferencia de -0,3 %, intervalo de confianza del 95 % de -1,6 % a +1,0 %). La divergencia KL media respecto a la precisión completa es menor en Q8_0 y crece a medida que disminuye el tamaño del archivo.

## Requisitos de hardware

- VRAM estimada para inferencia (medida en pico sobre NVIDIA B300 y RTX PRO 6000, una petición a la vez, contexto de 36.864 tokens y página de tamaño máximo):
  - 16 GB: Q3_K_M (13,68 GB) con visión en CPU; si no cabe, Q3_K_S (12,51 GB).
  - 24 GB: Q6_K (22,87 GB) con visión en CPU (ajuste justo); alternativas con más margen: Q5_K_M (19,81 GB) y Q4_K_M (16,94 GB). Con visión en GPU, Q3_K_M (13,68 GB) ofrece el primer token más rápido (8-24 s) y 71-72 tokens/s.
  - 32 GB: Q6_K con visión en GPU, 63-65 tokens/s.
  - 48 GB: Q8_0 con visión en GPU, 64-66 tokens/s.
  - 64 GB: BF16 (55,73 GB).
- Archivo de visión obligatorio: mmproj-Wasabi-30B-BF16.gguf (3,85 GB). Mantenerlo en CPU ahorra memoria de GPU, pero el tiempo hasta el primer token sube de 8-24 s a 39-123 s por página.
- GPUs recomendadas: el autor no ha probado los archivos en tarjetas de 16, 24, 32 o 48 GB; las medidas de ajuste de memoria proceden de NVIDIA B300 y RTX PRO 6000.
- Opciones de despliegue: llama.cpp (llama-server; release b12500 o posterior, commit aaa807c5) y descarga con `hf download` o directamente con `llama-server -hf`. El modelo base también puede servirse con vLLM (así se midió la referencia BF16), aunque la model card no detalla esa configuración.
- Rendimiento estimado: entre 26 y 72 tokens/s según cuantización y ubicación del archivo de visión; primer token entre 8 y 24 s con visión en GPU y entre 39 y 123 s con visión en CPU.
- Parámetros de ejecución recomendados: `--temp 0`, `--repeat-penalty 1.10`, `--image-max-tokens 8192`, `-c 36864`, `-np 1`, `-n 24576`, `--jinja`, `--reasoning-format deepseek`, `--seed 42`. Los archivos llevan los valores de muestreo por defecto del modelo base (temperatura 1.0, top-k 64, top-p 0.95), que llama-server aplica si no se especifican otros.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia comparativa es el propio modelo base sionic-ai/Wasabi-30B en BF16 servido con vLLM, frente al cual el GGUF en precisión completa obtiene el 99,7 % de la puntuación. Tampoco se dispone de la clasificación completa de MDPBench más allá de que Wasabi-30B ocupa el primer puesto a fecha de 2026-11-26.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de código abierto en caso de distribución o de ofrecer el software como servicio en red; conviene revisar su compatibilidad antes de un uso comercial propietario.
- Idioma: el modelo está declarado únicamente para japonés; no hay evidencia de buen rendimiento en otros idiomas.
- Riesgo de alucinación: el prompt advierte explícitamente contra repetir contenido transcrito para rellenar la longitud de salida, lo que sugiere que el modelo puede incurrir en ese comportamiento si no se le instruye.
- El prompt de transcripción debe enviarse tal cual (incluido en `prompt.txt`); sin él, el comportamiento de transcripción no está garantizado.
- Decodificación: se recomienda decodificación greedy con penalización de repetición de 1,10; los valores de muestreo por defecto del modelo base (temperatura 1.0) son inadecuados para transcripción fiel.
- Límite de tamaño de petición: llama-server rechaza peticiones mayores de 100 MiB, por lo que las imágenes de página muy grandes deben reducirse antes de enviarlas.
- El archivo de visión debe descargarse por separado; sin él, los GGUF no procesan imágenes.
- Los archivos de 3 bits (Q3_K_M, Q3_K_S) pierden calidad de forma medible (97,6 % y 95,6 % de la puntuación en JP160).
- Los requisitos de memoria son estimaciones medidas en GPUs de gama alta; el autor no ha verificado el funcionamiento en tarjetas de 16, 24, 32 o 48 GB.
- El repositorio ocupa 175,0 GB, lo que exige espacio en disco considerable si se descargan varias cuantizaciones.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto más allá de la ventana de 36.864 tokens configurada en los ejemplos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sionic-ai/Wasabi-30B-GGUF
- Modelo base: https://huggingface.co/sionic-ai/Wasabi-30B
- Colección Wasabi-30B: https://huggingface.co/collections/sionic-ai/wasabi-30b-6b12176e03c40ababb36943c
- Clasificación MDPBench: https://huggingface.co/spaces/Delores-Lin/MDPBench-leaderboard
