# twn39/PP-FormulaNet_plus-S-CoreML

## Resumen

PP-FormulaNet_plus-S-CoreML es una conversión a CoreML del modelo PaddlePaddle/PP-FormulaNet_plus-S, un sistema de reconocimiento de fórmulas matemáticas en imágenes que genera LaTeX. El modelo original forma parte del ecosistema PaddleOCR y está especializado en la tarea image-to-text aplicada a expresiones matemáticas. Esta versión, publicada por el usuario twn39, reempaqueta el checkpoint Paddle PIR de 263 MB en un conjunto de artefactos CoreML de 50,8 MB (un 80,7 % menos) optimizados para ejecución on-device en iOS 18+ y macOS 15+ sobre Apple Silicon.

La conversión mantiene una paridad exacta de tokens (198 de 198) frente a la implementación PyTorch en FP32 sobre la imagen de referencia del benchmark oficial de PaddleOCR (general_formula_rec_001.png). La arquitectura subyacente es un encoder PPHGNetV2_B4_Formula seguido de un decoder MBart de 2 capas con decodificación paralela (parallel_step=3), con atención cruzada entre encoder y decoder. El resultado es un modelo de inferencia puramente local, sin dependencia de red, pensado para integrarse en aplicaciones iOS o macOS que necesiten digitalizar fórmulas.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de conversión y cuantización (W8A16, INT4 block=32, embeddings externos INT8) que permite llevar un modelo OCR especializado a hardware de consumo con latencias de decenas de milisegundos; por otro, advierte de que el modelo no es un LLM generalista sino un reconocedor de fórmulas con un vocabulario y un pipeline de preprocesado muy específicos. No se dispone de información sobre idiomas soportados ni de benchmarks estándar de razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder PPHGNetV2_B4_Formula (Conv+BN fusionado) + decoder MBart de 2 capas con Parallel-3 (parallel_step=3) y atención cruzada; conversión CoreML |
| Parametros totales | No disponible (el checkpoint original Paddle PIR ocupa 263 MB; los artefactos CoreML suman 50,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencia de decoder MAX_SEQ = 513; entrada de imagen fija 384×384; embeddings posicionales para 1029 posiciones |
| Tipos de cuantizacion | W8A16 per-channel simétrico (encoder y Transformer del decoder); INT4 block=32 en el lm_head; embeddings de tokens INT8 por fila; embeddings posicionales FP16 |
| Idiomas soportados | No disponible (la tarea es reconocimiento de fórmulas LaTeX, no generación de lenguaje natural) |
| Licencia | Apache-2.0 (heredada de PaddlePaddle/PP-FormulaNet_plus-S) |
| Formato de pesos | CoreML: .mlmodelc compilados y .mlpackage sin compilar; embedding_q8.bin (formato FMEM v1 little-endian); vocab_pieces.json |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder típico de reconocimiento de texto en imágenes. El encoder es un PPHGNetV2_B4_Formula con capas convolucionales y BatchNorm fusionadas, que procesa una imagen en escala de grises de 384×384 y produce cuatro proyecciones K/V de atención cruzada con forma FP16 [1, 16, 144, 24]. El decoder es un MBart de 2 capas que emplea decodificación paralela con parallel_step=3, es decir, genera tres tokens por paso de inferencia. Incluye una KV-cache estática sin estado (past_kv + new_kv) que evita las limitaciones de MLState y slice_update en CoreML, y un lm_head troceado en cuatro ramas Conv2d 1×1 (384 → 12 500) para respetar el límite de 16 384 canales del ANE, con argmax fusionado en el grafo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original PaddlePaddle/PP-FormulaNet_plus-S y no se detallan en la información proporcionada. La innovación técnica destacable de esta conversión es la externalización de los embeddings de tokens a un fichero binario FMEM v1 con cuantización INT8 por fila (50 000 × 384, preescalados por √384) y embeddings posicionales aprendidos en FP16 (1029 × 384), lo que reduce el RSS residente del decoder a menos de 1 MB y recorta unos 75 MB de RAM. El pipeline de preprocesado replica UniMERNetImgDecode + UniMERNetTestTransform: escala de grises, estiramiento min-max a [0, 255], recorte de píxeles < 200, redimensionado con preservación de aspecto a 384×384, padding negro centrado y normalización (gris/255 − 0,7931)/0,1738.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a LaTeX, incluyendo fórmulas en línea y en bloque.
- Procesamiento de recortes de imagen en escala de grises con preprocesado específico (UniMERNet).
- Generación de secuencias de hasta 513 tokens de decoder con parada en EOS (token 2).
- Decodificación paralela de 3 tokens por paso, con KV-cache estática reutilizable entre pasos.
- Inferencia on-device en iOS 18+ y macOS 15+ sobre Apple Silicon, sin conexión de red.
- Ejecución determinista: paridad exacta de tokens entre CPU_ONLY, CPU_AND_NE, CPU_AND_GPU y ALL.
- No soporta tool calling, function calling, agentes, multi-step reasoning ni modo thinking.
- No es un modelo multimodal general: no procesa lenguaje natural, audio ni vídeo.
- Capacidades multilingües: no disponible (la salida es LaTeX, independiente del idioma del texto circundante).

## Casos de uso

- Digitalización de apuntes y libros de texto: una app iOS puede capturar una foto de una fórmula en papel y obtener el LaTeX correspondiente en menos de 100 ms en un iPhone 17 Pro, gracias a la latencia total en caliente de 53,2 ms con la configuración híbrida recomendada.
- Accesibilidad para estudiantes con discapacidad visual: integración en un lector de pantalla que convierta fórmulas impresas en texto LaTeX reproducible por síntesis de voz, ejecutándose localmente sin enviar imágenes a la nube.
- Edición de documentos científicos: un editor de Markdown o LaTeX en macOS puede ofrecer un botón de "importar fórmula desde captura" que llame al modelo CoreML embebido, manteniendo la privacidad del contenido.
- Extracción de fórmulas en pipelines de investigación: procesamiento por lotes de PDFs escaneados en un Mac con Apple Silicon, usando el .mlpackage con coremltools para evaluar o recompilar el modelo según las necesidades del pipeline.
- Aplicaciones educativas interactivas: un tutor de matemáticas puede reconocer la fórmula escrita a mano o impresa por el alumno y compararla con la solución esperada, todo on-device y con latencia inferior a 100 ms.
- Herramientas de accesibilidad en el aula: un dispositivo iOS puede transcribir en tiempo real fórmulas de una pizarra o proyector, aprovechando el encoder a 1,9 ms en caliente con CPU+ANE y el decoder a 1,77 ms por paso en CPU.
- Integración en apps de toma de notas científicas: el modelo cabe en el repo de 0,1 GB y el decoder usa menos de 1 MB de RSS para embeddings, por lo que es viable en apps con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un LLM generalista. La model card sí reporta métricas de conversión y latencia:

| Metrica | Valor |
|---|---|
| Paridad exacta de tokens vs. PyTorch FP32 | 198 / 198 tokens (100 %) |
| Tamano del checkpoint original | 263 MB |
| Tamano de artefactos CoreML | 50,8 MB (80,7 % menor) |
| Encoder (caliente, hibrido CPU+ANE) | 1,9 ms |
| Decoder (caliente, CPU_ONLY) | 51,4 ms totales / 1,77 ms por paso |
| Total en caliente (hibrido recomendado) | 53,2 ms |
| Total en caliente (CPU_ONLY) | 58,3 ms (carga en frio 185 ms) |
| Total en caliente (CPU+ANE) | 73,2 ms |
| Total en caliente (ALL) | 96,3 ms (+59,5 MB RAM) |
| Total en caliente (CPU+GPU) | 96,9 ms (+113,4 MB RAM) |

Medido en un iPhone 17 Pro físico con 29 pasos de decodificación Parallel-3 (~87 tokens).

## Requisitos de hardware

- VRAM/RAM estimada: los artefactos suman 50,8 MB; el decoder usa menos de 1 MB de RSS para embeddings; la configuración ALL añade 59,5 MB y CPU+GPU añade 113,4 MB respecto a la línea base.
- GPU recomendadas: no aplica en el sentido de GPUs de datacenter; el modelo está pensado para Apple Silicon (iPhone 17 Pro medido, macOS 15+).
- Cabe en hardware de consumo: sí, en cualquier dispositivo Apple con iOS 18+ o macOS 15+ sobre Apple Silicon; no se reportan requisitos para GPUs NVIDIA.
- Opciones de despliegue: CoreML de forma nativa (CPU_ONLY, CPU_AND_NE, CPU_AND_GPU, ALL); .mlpackage recompilable con coremltools; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,2 ms totales en caliente con la configuración híbrida recomendada; 1,77 ms por paso de decoder en CPU; 1,9 ms de encoder en CPU+ANE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-FormulaNet_plus-S-CoreML (este) | No disponible (50,8 MB en artefactos) | 513 tokens de decoder | Reconocimiento de fórmulas a LaTeX | Apache-2.0 | Hugging Face, CoreML on-device |
| PaddlePaddle/PP-FormulaNet_plus-S | No disponible (263 MB checkpoint) | No disponible | Reconocimiento de fórmulas a LaTeX | Apache-2.0 | Hugging Face, PaddlePaddle |
| UniMERNet | No disponible | No disponible | Reconocimiento de fórmulas a LaTeX | No disponible | Repositorio académico |
| Nougat | No disponible | No disponible | Conversión de PDF científico a Markdown/LaTeX | MIT (según versión) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a la tarea y a la licencia. El modelo de este ficha se distingue por ser una conversión CoreML lista para producción on-device, mientras que los alternativos requieren frameworks de servidor o GPU.

## Limitaciones y advertencias

- El modelo no es un LLM: no responde a prompts de texto, no razona y no genera lenguaje natural; solo produce LaTeX a partir de una imagen.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un OCR especializado, los sesgos se manifestarían como errores sistemáticos en ciertos estilos tipográficos o símbolos.
- Riesgo de alucinación: puede generar LaTeX sintácticamente válido pero incorrecto para fórmulas ambiguas, borrosas o fuera del dominio de entrenamiento; no se reportan métricas de error más allá de la paridad de tokens en una imagen de referencia.
- Limitaciones de contexto: la secuencia de decoder está limitada a 513 tokens y la imagen se fuerza a 384×384; fórmulas muy largas o con anidamiento profundo pueden truncarse o degradarse.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base PaddlePaddle/PP-FormulaNet_plus-S y de los datos de entrenamiento originales antes de un despliegue en producción.
- Caveat de producción: la paridad de tokens se ha verificado en una única imagen del benchmark; no hay garantía de paridad en dominios distintos (manuscrito, baja resolución, fórmulas químicas).
- Dependencia de plataforma: requiere iOS 18+ o macOS 15+ sobre Apple Silicon; no es portable a Android, Linux o GPUs NVIDIA sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/twn39/PP-FormulaNet_plus-S-CoreML
- Modelo base: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
- PaddleOCR (repositorio oficial): https://github.com/PaddlePaddle/PaddleOCR
- UniMERNet (preprocesado referenciado): https://github.com/opendatalab/UniMERNet
- coremltools: https://github.com/apple/coremltools
- Documentación de CoreML: https://developer.apple.com/documentation/coreml
