# rahools/bhasha-lid-indic-v2-onnx

## Resumen

bhasha-lid-indic-v2-onnx es la exportación a ONNX Runtime del modelo LatentAILabs/bhasha-lid-indic-v2, un clasificador de tokens basado en XLM-RoBERTa-base (278 millones de parámetros) desarrollado por Arun Prabhakaran (Latent AI Labs) para la identificación de idioma a nivel de palabra en texto code-mixed de lenguas indias. El modelo resuelve un problema muy concreto: determinar qué idioma corresponde a cada palabra individual dentro de una frase que mezcla inglés, hindi, tamil, bengalí y otras lenguas índicas, incluyendo texto romanizado (escrito con alfabeto latino).

Esta variante ONNX, publicada por el usuario rahools, no reentrena ni ajusta los pesos: únicamente exporta el modelo original a formato ONNX (opset 18), aplica fusiones de grafos del optimizador de ONNX Runtime y ofrece una versión cuantizada a 8 bits pensada para servir en CPU. El repositorio incluye dos variantes: fp32 (1.110 MB) e int8 (351 MB), esta última aproximadamente 1,6 veces más rápida en un solo núcleo de CPU.

La relevancia actual reside en que permite desplegar identificación de idioma a nivel de palabra en entornos sin GPU, con una fidelidad del 99,26% respecto al modelo PyTorch original en la variante int8, y con licencia Apache-2.0 que facilita el uso comercial. El contexto máximo de entrada es de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) para token classification |
| Parametros totales | 278 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 (sin cuantizar) e int8 (pesos de 8 bits) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, en (y multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx); tokenizer.json, tokenizer_config.json, config.json |
| Etiquetas de salida | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, en, name, other (14 clases) |
| Entradas | input_ids, attention_mask (int64, [batch, sequence], secuencia <= 512) |
| Salida | logits (float32, [batch, sequence, 14]) |
| Version de opset | 18 (exportador TorchScript) |
| Herramientas de construccion | torch 2.15.0+cpu, onnxruntime 1.31.1 |
| Revision del modelo fuente | 3667eccdaffbe0cb9c3a255dcef5b61b26134856 |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un XLM-RoBERTa-base configurado como XLMRobertaForTokenClassification, con 278 millones de parámetros y una cabeza de clasificación sobre 14 etiquetas. Se trata de un transformer encoder estándar; la tarea es etiquetado a nivel de palabra, no de sub-token: cada palabra se etiqueta con la predicción de su primer sub-token, siguiendo el procedimiento del lid_wrapper.py del modelo fuente.

Esta exportación ONNX no introduce cambios en los pesos ni reentrena el modelo. Las modificaciones respecto al original, documentadas por el autor de la exportación, son tres: (1) exportación con torch.onnx.export con ejes dinámicos de batch y secuencia, con una diferencia máxima frente a los logits de PyTorch de aproximadamente 1e-5; (2) fusión de grafos mediante el optimizador de transformers de ONNX Runtime (model_type=bert), fusionando 12 operaciones de atención, 12 BiasGelu y 24 SkipLayerNormalization, también con diferencia máxima de aproximadamente 1e-5; y (3) cuantización a 8 bits solo en la variante int8, donde la tabla de embeddings de palabras (Gather, 250k × 768, aproximadamente el 70% de los pesos) usa int8 dinámico, las MatMul restantes usan MatMulNBits con 8 bits simétrico y tamaño de bloque 32 (accuracy_level=4), y las proyecciones de atención fusionadas se mantienen en fp32. El autor señala que aplicar quantize_dynamic a todas las MatMul era unas 3 veces más rápido pero alteraba aproximadamente el 9% de las etiquetas de palabra, por lo que se descartó.

No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF o DPO) en la documentación proporcionada; esos detalles corresponderían a la model card del modelo fuente LatentAILabs/bhasha-lid-indic-v2.

## Capacidades

- Identificación de idioma a nivel de palabra en texto code-mixed: asigna a cada palabra una de 14 etiquetas (11 lenguas índicas, inglés, name y other).
- Manejo de texto en escritura nativa de cada lengua (devanagari, bengalí, tamil, telugu, etc.).
- Manejo de texto romanizado: palabras índicas escritas con alfabeto latino, con una precisión del 96,0% en el conjunto scheme-romanised.
- Procesamiento de texto mixto con emojis, caracteres ZWJ/ZWNJ, nukta y secuencias de más de 512 tokens (según el conjunto de pruebas del autor).
- Clasificación de entidades tipo name como categoría propia.
- No es un modelo generativo: no produce texto, no razona, no escribe código ni hace matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de visión ni audio.
- No dispone de modo de pensamiento (thinking mode).

## Casos de uso

- Preprocesado de pipelines de PLN multilingüe en India: antes de aplicar un modelo de traducción, análisis de sentimiento o etiquetado morfosintáctico, este modelo identifica qué palabras de una frase mixta pertenecen a cada lengua, permitiendo enrutar cada segmento al modelo especializado adecuado.
- Normalización de texto de redes sociales: los usuarios indios mezclan habitualmente inglés, hindi romanizado y otras lenguas en un mismo mensaje; el modelo etiqueta cada palabra para que un sistema posterior pueda transliterar, traducir o filtrar por idioma.
- Atención al cliente en centros de contacto multilingües: clasificar cada palabra de una consulta permite detectar el idioma dominante del cliente y derivar la conversación al agente o al modelo de respuesta en la lengua correcta, con soporte para frases mezcladas.
- Análisis de opiniones y moderación de contenido: separar palabras en inglés de palabras en lenguas índicas dentro de reseñas y comentarios para aplicar léxicos de sentimiento o listas de bloqueo específicas por idioma.
- Indexación y búsqueda en corpus code-mixed: generar metadatos de idioma por palabra para construir índices que permitan búsquedas restringidas a un idioma dentro de documentos que mezclan varios.
- Investigación lingüística sobre code-switching: cuantificar la proporción de cada lengua y los patrones de alternancia en corpus de habla real, con etiquetado a nivel de palabra reproducible en CPU.
- Despliegue en entornos sin GPU: al ser ONNX con variante int8 de 351 MB y ejecución en CPUExecutionProvider, encaja en servidores modestos, contenedores sin acelerador o dispositivos de borde donde no hay GPU disponible.

## Benchmarks y rendimiento

Los datos publicados por el autor de la exportación miden la concordancia con el modelo PyTorch original y la precisión por palabra en conjuntos de evaluación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de clasificación de tokens.

| Evaluacion | Resultado |
|---|---|
| Concordancia de etiquetas con PyTorch, fp32 (257 textos, 4.836 palabras) | 100% |
| Concordancia de etiquetas con PyTorch, int8 (mismo conjunto) | 99,26% |
| Precisión por palabra, texto en escritura propia (FLORES-200 devtest, 100 frases por lengua) | 96,6% |
| Precisión por palabra, romanizado por esquema (Bhasha-Abhijnaanam, 500 por lengua) | 96,0% |
| Precisión por palabra, romanizado escrito por personas (11 lenguas) | 81,9% (87-94% por lengua; urdu 27,6%, mayoritariamente etiquetado como hindi) |
| Precisión por palabra, texto en otra escritura índica (p. ej. tamil en devanagari) | 0% (el modelo etiqueta por escritura) |
| Velocidad relativa int8 frente a fp32 en un núcleo de CPU | aproximadamente 1,6 veces más rápido |

## Requisitos de hardware

- VRAM estimada: no aplica en despliegue CPU; en GPU, la variante fp32 ocupa aproximadamente 1,1 GB de pesos y la int8 aproximadamente 351 MB, más memoria de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: no se especifican; el modelo está pensado para CPUExecutionProvider. Cualquier GPU con al menos 2 GB de memoria podría ejecutar la variante fp32 mediante el proveedor CUDA de ONNX Runtime, aunque no es el objetivo declarado.
- Cabe en GPU de consumo: sí, incluso en tarjetas con 4 GB o menos, dado el tamaño reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), con tokenizador cargado mediante la librería tokenizers a partir de tokenizer.json. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor indica que la variante int8 es aproximadamente 1,6 veces más rápida que fp32 en un solo núcleo de CPU; no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| rahools/bhasha-lid-indic-v2-onnx (este) | 278 M | 512 tokens | Language ID a nivel de palabra, code-mixed indico | Apache-2.0 | ONNX (fp32, int8) |
| LatentAILabs/bhasha-lid-indic-v2 | 278 M | 512 tokens | Language ID a nivel de palabra, code-mixed indico | Apache-2.0 | PyTorch (safetensors/bin) |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (no especializado en LID) | MIT | safetensors |
| fastText lid.176 | no disponible | no aplica | Language ID a nivel de frase | MIT | bin |

La comparación con xlm-roberta-base es relevante porque es el modelo del que se parte: la versión de Latent AI Labs está ajustada específicamente para identificación de idioma a nivel de palabra, mientras que el modelo base no ofrece esa tarea de forma directa. fastText lid.176 opera a nivel de frase y no distingue palabras individuales dentro de texto code-mixed, por lo que no es un sustituto directo.

## Limitaciones y advertencias

- El modelo etiqueta por escritura: texto en una escritura índica distinta de la de la lengua (por ejemplo, tamil escrito en devanagari) obtiene 0% de precisión por palabra.
- El rendimiento en romanizado escrito por personas cae al 81,9% global, con un caso especialmente problemático: urdu romanizado se etiqueta como hindi en la mayoría de los casos (27,6% de precisión).
- La evaluación por palabra cuenta las palabras en inglés del conjunto escrito por personas como errores, por lo que esa cifra es un límite inferior.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de etiquetado incorrecto en palabras ambiguas, préstamos léxicos y nombres propios.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el desequilibrio por lengua (urdu) es el sesgo empírico más evidente.
- Límite de contexto de 512 tokens: textos más largos deben dividirse en fragmentos, lo que puede romper palabras o frases a mitad.
- La variante int8 altera aproximadamente el 0,74% de las etiquetas de palabra respecto a PyTorch; en aplicaciones sensibles a la etiqueta exacta conviene usar fp32.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE del modelo fuente (copyright 2026 Arun Prabhakaran; ajustado desde FacebookAI/xlm-roberta-base, MIT).
- El modelo no es generativo: no debe emplearse para tareas de generación, razonamiento, código o matemáticas.
- El repositorio tiene pocas descargas (28) y ningún like en el momento de la consulta; conviene validar el comportamiento en el dominio propio antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rahools/bhasha-lid-indic-v2-onnx
- Modelo fuente: https://huggingface.co/LatentAILabs/bhasha-lid-indic-v2
- Modelo base original de XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- ONNX Runtime: https://onnxruntime.ai/
- Librería tokenizers: https://github.com/huggingface/tokenizers
