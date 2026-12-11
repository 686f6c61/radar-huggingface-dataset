# rahools/bhasha-lid-indic-v2-onnx

## Resumen

bhasha-lid-indic-v2 (ONNX) es la exportación a formato ONNX Runtime del modelo `LatentAILabs/bhasha-lid-indic-v2`, un clasificador de tokens basado en XLM-RoBERTa-base (278 millones de parámetros) desarrollado por Arun Prabhakaran (Latent AI Labs). Su función es la identificación de idioma a nivel de palabra en texto code-mixed de lenguas indias, es decir, detectar qué idioma corresponde a cada palabra en frases donde se mezclan hindi, tamil, bengalí, inglés y otras lenguas, tanto en escritura nativa como romanizada.

El modelo resuelve un problema concreto en el procesamiento de lenguas indias: el code-switching y la romanización son omnipresentes en redes sociales y conversación informal, y los detectores de idioma a nivel de frase fallan en estos contextos. Esta versión ONNX está pensada para servir en CPU, con dos variantes: fp32 (1110 MB) e int8 (351 MB), esta última aproximadamente 1,6 veces más rápida en un núcleo de CPU con una pérdida de etiquetas del 0,74 % respecto al modelo original.

La relevancia actual del modelo reside en su orientación a producción en entornos sin GPU: la exportación preserva la precisión del modelo PyTorch (100 % de etiquetas idénticas en fp32) y ofrece una alternativa cuantizada que mantiene el 99,26 % de acuerdo con el original, lo que lo hace viable para pipelines de preprocesado lingüístico, normalización de texto y sistemas de atención al cliente multilingües en la India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de clasificación de tokens |
| Parametros totales | 278 millones (modelo base); el repo ONNX ocupa 1,5 GB en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia de entrada |
| Tipos de cuantizacion | fp32 (sin cuantizar) e int8 (pesos de embedding dinámicos int8 + MatMulNBits 8-bit simétrico, block size 32) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, en, multilingual (14 etiquetas: los 12 idiomas más `name` y `other`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`fp32/model.onnx`, `int8/model.onnx`), tokenizer.json, tokenizer_config.json, config.json |

## Arquitectura y entrenamiento

El modelo base es un `XLMRobertaForTokenClassification` construido sobre XLM-RoBERTa-base, un transformer encoder de 278 millones de parámetros preentrenado por Facebook AI. La cabeza de clasificación produce 14 etiquetas por token: hi, bn, ta, te, mr, gu, kn, ml, pa, ur, or, en, name y other. La exportación a ONNX se realizó con `torch.onnx.export` (exportador TorchScript, opset 18) con ejes dinámicos de batch y secuencia, y una diferencia máxima respecto a los logits de PyTorch de aproximadamente 1e-5.

Sobre el grafo exportado se aplicó el optimizador de transformers de ONNX Runtime (con `model_type=bert`), fusionando 12 bloques de atención, 12 BiasGelu y 24 SkipLayerNormalization, con una diferencia máxima de 1e-5 respecto al grafo sin fusionar. La variante int8 aplica cuantización dinámica int8 a la tabla de embeddings de palabras (Gather, 250k × 768, aproximadamente el 70 % de los pesos) y MatMulNBits de 8 bits simétrico con block size 32 y `accuracy_level=4` al resto de MatMul, manteniendo las proyecciones de atención fusionadas en fp32. No se reentrenaron ni ajustaron pesos. La revisión del modelo fuente es `3667eccdaffbe0cb9c3a255dcef5b61b26134856`, construida con torch 2.15.0+cpu y onnxruntime 1.31.1.

## Capacidades

- Identificación de idioma a nivel de palabra (word-level language identification) en texto code-mixed de lenguas indias.
- Detección de 12 idiomas: hindi, bengalí, tamil, telugu, marati, gujarati, kannada, malayu, punyabí, urdu, oriya e inglés, más las etiquetas `name` (nombres propios) y `other`.
- Manejo de escritura nativa y texto romanizado (scheme-romanised y romanizado por personas).
- Procesamiento de texto con emojis, caracteres ZWJ/ZWNJ y nukta.
- Clasificación de tokens con etiquetado por primer sub-token de cada palabra, siguiendo el wrapper `lid_wrapper.py` del modelo fuente.
- Inferencia en CPU mediante ONNX Runtime (CPUExecutionProvider), sin necesidad de GPU.
- Soporte de batch dinámico y longitud de secuencia dinámica hasta 512 tokens.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Preprocesado de texto para pipelines de PLN en lenguas indias: el modelo etiqueta cada palabra con su idioma, lo que permite separar segmentos por lengua antes de aplicar normalización, transliteración o traducción específica por idioma.
- Atención al cliente multilingüe en la India: en conversaciones donde el usuario mezcla hindi e inglés (Hinglish) o tamil e inglés, el modelo identifica qué palabras están en cada idioma para enrutar el contenido al motor de respuesta o traducción adecuado.
- Moderación de contenido en redes sociales: permite detectar el idioma de cada palabra en publicaciones code-mixed para aplicar filtros léxicos o clasificadores por idioma con precisión a nivel de token.
- Normalización de texto romanizado: dado que distingue texto romanizado por personas (81,9 % de precisión global), puede usarse para identificar y transliterar palabras romanizadas a su escritura nativa antes de tareas posteriores.
- Análisis lingüístico y sociolingüístico: cuantificación de la proporción de code-switching por idioma en corpus, útil para investigación sobre bilingüismo y variación lingüística en la India.
- Extracción de entidades y nombres propios: la etiqueta `name` permite separar nombres propios del resto de tokens, facilitando tareas de anonimización o extracción de entidades en textos multilingües.
- Servicio en CPU de bajo coste: al ser ONNX int8 de 351 MB, puede desplegarse en contenedores sin GPU para servir identificación de idioma en tiempo real con latencia reducida (aproximadamente 1,6 veces más rápido que fp32 en un núcleo de CPU).

## Benchmarks y rendimiento

Acuerdo con el modelo PyTorch original sobre 257 textos de prueba (4.836 palabras: escritura nativa, romanizado, mixto, emoji, ZWJ/ZWNJ, nukta, >512 tokens y filtros `langs`):

| Variante | Etiquetas de palabra idénticas a PyTorch |
|---|---|
| `fp32/model.onnx` | 100 % |
| `int8/model.onnx` | 99,26 % |

Precisión a nivel de palabra en FLORES-200 devtest (100 frases por idioma) y en frases romanizadas por personas (Bhasha-Abhijnaanam, 500 por idioma); fp32 e int8 difieren en menos de 0,1 puntos:

| Texto escrito en | Precisión a nivel de palabra |
|---|---|
| Escritura propia del idioma | 96,6 % |
| Romanización por esquema | 96,0 % |
| Romanizado por personas (11 idiomas) | 81,9 % (87–94 % por idioma; urdu 27,6 %, mayoritariamente etiquetado como hindi) |
| Otra escritura india (p. ej., tamil en devanagari) | 0 % (el modelo etiqueta por escritura) |

La fila de romanizado por personas cuenta las palabras en inglés como errores, por lo que es una cota inferior. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en despliegue CPU; en GPU, fp32 requiere aproximadamente 1,1 GB de pesos y int8 aproximadamente 351 MB, más activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: no es el objetivo del modelo; cualquier GPU con al menos 2 GB de memoria podría ejecutar la variante fp32 vía ONNX Runtime con CUDAExecutionProvider.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), servicio de referencia `OrationAI/bhasha-lid-v2-api` (Bun + ONNX Runtime); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de tokens).
- Latencia y throughput: la variante int8 es aproximadamente 1,6 veces más rápida que fp32 en un núcleo de CPU; no se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bhasha-lid-indic-v2 (ONNX, este) | 278 M | 512 tokens | Identificación de idioma a nivel de palabra, code-mixed indio | Apache-2.0 | Hugging Face (ONNX) |
| LatentAILabs/bhasha-lid-indic-v2 (fuente) | 278 M | 512 tokens | Idéntica | Apache-2.0 | Hugging Face (PyTorch) |
| XLM-RoBERTa-base (FacebookAI) | 278 M | 512 tokens | Modelo base preentrenado, sin cabeza de LID | MIT | Hugging Face |
| fastText lid.176 | no disponible | no disponible | Identificación de idioma a nivel de frase | MIT | fastText |

La comparativa se limita al modelo fuente y al modelo base, ya que no se dispone de datos de benchmarks frente a otros detectores de idioma indios en la información proporcionada. La diferencia principal frente a fastText es la granularidad: fastText opera a nivel de frase, mientras que este modelo etiqueta palabra a palabra, lo que es necesario para texto code-mixed.

## Limitaciones y advertencias

- El modelo etiqueta por escritura: texto en otra escritura india (por ejemplo, tamil escrito en devanagari) obtiene 0 % de precisión, según la model card.
- El rendimiento en texto romanizado por personas cae al 81,9 % global, con urdu especialmente bajo (27,6 %, mayoritariamente etiquetado como hindi).
- Las palabras en inglés dentro de conjuntos romanizados por personas se cuentan como errores en la métrica reportada, por lo que la cifra es una cota inferior.
- La cuantización int8 introduce un 0,74 % de discrepancias en etiquetas de palabra respecto a PyTorch; para aplicaciones sensibles a la precisión exacta, usar la variante fp32.
- Longitud máxima de secuencia de 512 tokens; textos más largos deben segmentarse.
- Es un clasificador de tokens, no un modelo generativo: no soporta generación de texto, razonamiento, tool calling ni agentes.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir etiquetas erróneas en palabras ambiguas o fuera de distribución.
- Licencia Apache-2.0 permite uso comercial; se debe conservar `LICENSE` y `NOTICE` con la atribución a Arun Prabhakaran y el aviso de modificaciones (exportación, fusión de grafo y cuantización).
- El modelo deriva de `FacebookAI/xlm-roberta-base` (MIT); los sesgos del modelo base pueden propagarse a las etiquetas.
- No se han publicado evaluaciones de sesgo específicas para este modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rahools/bhasha-lid-indic-v2-onnx
- Modelo fuente: https://huggingface.co/LatentAILabs/bhasha-lid-indic-v2
- Servicio de referencia: https://github.com/OrationAI/bhasha-lid-v2-api
- Resultados de precisión: https://github.com/OrationAI/bhasha-lid-v2-api/tree/main/bench/accuracy/results
- Modelo base de XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
