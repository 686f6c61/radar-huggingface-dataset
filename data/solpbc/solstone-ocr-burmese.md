# solpbc/solstone-ocr-burmese

## Resumen

solstone-ocr-burmese es un modelo de reconocimiento óptico de caracteres (OCR) especializado en birmano (código de idioma `my`) y ASCII imprimible, desarrollado por solpbc. Se trata de un modelo de reconocimiento de líneas de texto (line recognizer) que se distribuye en formato ONNX y está pensado para integrarse en pipelines de OCR de dos etapas junto a un detector de texto como PP-OCRv6 tiny. El modelo parte de PP-OCRv6_tiny_rec de PaddlePaddle, al que se le sustituyó el clasificador y se redujo el stride de pooling horizontal para dar al decodificador más posiciones por línea.

El modelo resuelve un problema concreto: la digitalización de texto birmano impreso o renderizado, un idioma con baja cobertura en los sistemas OCR comerciales. Su relevancia radica en que combina una licencia permisiva (Apache 2.0) con un conjunto de entrenamiento documentado y reproducible (FineWeb-2, ALT de NICT y líneas sintéticas generadas internamente), además de incluir el código generador de datos para auditar el proceso. El tamaño del repositorio es de 0.0 GB y no se publican recuentos de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto tipo CRNN/CTC derivada de PP-OCRv6_tiny_rec (clasificador sustituido, stride de pooling horizontal reducido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR de líneas; entrada de 48 px de alto, ancho variable) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | birmano (`my`) y ASCII imprimible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`recognizer.onnx`) + diccionario (`dictionary.txt`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas basado en CTC (Connectionist Temporal Classification) derivado de PP-OCRv6_tiny_rec de PaddlePaddle. Respecto al modelo base, el autor sustituyó el clasificador final y redujo el stride de pooling horizontal para aumentar el número de posiciones temporales por línea, lo que ayuda a representar la densidad de marcas diacríticas del birmano. La decodificación es greedy: en cada paso temporal se toma la clase de mayor probabilidad, se colapsan repeticiones adyacentes y se elimina la clase 0 (blank de CTC). Las clases 1 a 185 siguen el orden de `dictionary.txt` y la clase 186 corresponde al espacio. La entrada es un recorte de una línea redimensionado a 48 píxeles de alto, con proporciones preservadas y los tres canales de color escalados de 0–255 a −1–1, en formato float32 con orden batch, canal, alto, ancho.

El entrenamiento se realizó en dos pasadas con datos de tres fuentes: texto birmano filtrado y normalizado del split `mya_Mymr` de FineWeb-2 (ODC-By 1.0, sujeto a los términos de Common Crawl), traducciones al birmano de frases de Wikinews extraídas de ALT de NICT (CC BY 4.0) y líneas sintéticas generadas internamente con identificadores, código y URLs. Las fuentes tipográficas empleadas fueron Noto Sans Myanmar, Noto Serif Myanmar, Padauk y Pyidaungsu para birmano, y Noto Sans, Noto Sans Mono, DejaVu Sans y DejaVu Sans Mono para latín; TharLon se reservó para evaluación. La segunda pasada añadió identificadores y URLs junto a texto birmano. El código generador de datos se publica bajo AGPL-3.0-only y permite reconstruir las imágenes de entrenamiento con verificación de hashes.

## Capacidades

- Reconocimiento de líneas de texto birmano impreso o renderizado, con soporte de ASCII imprimible en la misma línea.
- Reconocimiento de identificadores, fragmentos de código y URLs cuando aparecen junto a texto birmano (con riesgo documentado de errores).
- Conversión de trazos coloreados a escala de grises según la luminosidad del recorte.
- Decodificación CTC greedy con vocabulario de 186 clases más blank.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen de línea.
- No es un modelo generativo de texto: su salida es una transcripción de la línea de entrada.

## Casos de uso

- Digitalización de documentos administrativos en birmano: el modelo reconoce líneas recortadas por un detector previo (por ejemplo PP-OCRv6 tiny) y permite indexar formularios, actas o publicaciones oficiales en sistemas de gestión documental.
- Construcción de corpus OCR para investigación lingüística: al estar entrenado sobre texto de FineWeb-2 y ALT, puede usarse para extraer texto birmano de imágenes escaneadas y alimentar corpus anotados.
- Lectura de identificadores y URLs en capturas de pantalla: la segunda pasada de entrenamiento incluyó identificadores y URLs junto a texto birmano, lo que permite procesar pantallas mixtas, aunque el autor advierte de posibles sustituciones de caracteres.
- Integración en pipelines de OCR de dos etapas: el modelo está diseñado para combinarse con un detector de texto; en la evaluación con 66 pantallas sintéticas, el reconocedor junto con PP-OCRv6 tiny recuperó 1.014 de 1.521 bloques de texto completamente visibles de al menos ocho caracteres.
- Digitalización de prensa y Wikinews en birmano: al haberse entrenado con traducciones de ALT, es adecuado para líneas de texto de estilo periodístico renderizado.
- Prototipado de aplicaciones de accesibilidad: lectura de texto birmano en pantalla para sistemas de texto a voz, procesando recortes de línea en local con ONNX Runtime.
- Verificación de calidad de impresión: comparar la transcripción OCR con el texto fuente esperado para detectar defectos de renderizado o tipografía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de evaluación proporcionado es el siguiente:

| Prueba | Resultado |
|---|---|
| Recuperación de bloques de texto (66 pantallas sintéticas retenidas, bloques ≥ 8 caracteres completamente visibles, con detector PP-OCRv6 tiny) | 1.014 de 1.521 bloques |

El autor indica que un bloque tenía que aparecer en una única región detectada y que una línea partida puede fallar la prueba aunque sus palabras sean legibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y los pesos están en ONNX; por el nombre del modelo base (PP-OCRv6_tiny_rec) se trata de un modelo pequeño, pero no se publican cifras de parámetros ni de memoria.
- GPU recomendadas: no disponibles. Al ser un modelo ONNX de reconocimiento de líneas, es ejecutable en CPU y en GPU consumer; no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio y el modelo base "tiny", aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un reconocedor OCR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| solstone-ocr-burmese | OCR de líneas (CTC) | birmano + ASCII | Apache 2.0 | ONNX | Hugging Face (solpbc) |
| PP-OCRv6_tiny_rec (PaddlePaddle) | OCR de líneas (CTC) | multilingüe (según modelo base) | no disponible en la información | safetensors | Hugging Face (PaddlePaddle) |
| PP-OCRv6 tiny detector | Detector de texto | no aplica (detección) | no disponible en la información | no disponible | Hugging Face (PaddlePaddle) |

El modelo se compara principalmente con su base PP-OCRv6_tiny_rec, del que hereda la arquitectura y al que añade especialización en birmano mediante fine-tuning, sustitución del clasificador y reducción del stride de pooling horizontal. No se dispone de datos comparativos de rendimiento frente a otros OCR birmanos.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede perder marcas diacríticas o cambiar caracteres en código y URLs; recomienda verificar el original antes de confiar en una transcripción.
- Riesgo de alucinación en el sentido de sustituciones o omisiones de caracteres en texto denso en diacríticos, propio de los modelos CTC con vocabulario limitado.
- Limitación de contexto: solo procesa una línea recortada a la vez; no maneja documentos completos ni layout.
- Cobertura idiomática restringida a birmano y ASCII imprimible; no reconoce otros alfabetos.
- El uso de FineWeb-2 está sujeto a los términos de uso de Common Crawl, además de la licencia ODC-By 1.0 del dataset.
- El código generador de datos se distribuye bajo AGPL-3.0-only, distinta de la licencia Apache 2.0 de los pesos; conviene revisar las obligaciones si se redistribuye el generador.
- La evaluación se realizó sobre pantallas sintéticas, no sobre escaneos reales; el rendimiento en documentos fotografiados o con ruido no está documentado.
- No se publican recuentos de parámetros ni requisitos de hardware, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solpbc/solstone-ocr-burmese
- Modelo base PP-OCRv6_tiny_rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_safetensors/tree/6f2d2d51b4b4226d7a2329a02f416f4994106f3a
- Dataset FineWeb-2 (split mya_Mymr): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2/tree/af9c13333eb981300149d5ca60a8e9d659b276b9/data/mya_Mymr/train
- Dataset ALT (NICT): https://huggingface.co/datasets/mutiyama/alt/tree/afbd92e198bbcf17f660e03076fd2938f5a4bbb2/alt-my
- Licencia ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
- Términos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
