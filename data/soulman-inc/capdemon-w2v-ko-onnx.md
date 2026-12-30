# soulman-inc/capdemon-w2v-ko-onnx

## Resumen

capdemon-w2v-ko-onnx es una conversión a ONNX del modelo de reconocimiento automático del habla (ASR) kresnik/wav2vec2-large-xlsr-korean, publicado por soulman-inc para su uso en CapDemon, la herramienta de la empresa SOULMAN, inc. destinada a la alineación forzada (forced alignment) de voz en coreano mediante CTC. El modelo resuelve el problema de transcribir y alinear segmentos de audio en coreano con marcas temporales a nivel de token o palabra, algo necesario para generar subtítulos, corpus anotados o datasets de voz sincronizados.

Técnicamente es un wav2vec2-large (arquitectura transformer con cabecera CTC) afinado sobre el corpus Zeroth-Korean a partir de facebook/wav2vec2-large-xlsr-53. La conversión mantiene la topología original y los pesos en float16 dentro del fichero ONNX (con conversión a float32 en tiempo de ejecución) para reducir el tamaño de descarga a unos 0,6 GB, con longitud de entrada dinámica y entrada normalizada a 16 kHz mono.

Su relevancia actual es práctica: ofrece un artefacto ONNX listo para desplegar en entornos de inferencia (ONNX Runtime, C++, navegador, servicios sin PyTorch) con licencia Apache 2.0, sin necesidad de conversión adicional ni de dependencias del ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer encoder sobre extractor convolucional de features) con cabecera CTC |
| Parametros totales | No disponible en la información proporcionada (modelo base wav2vec2-large; del orden de ~300 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta longitud de entrada dinámica (audio a 16 kHz mono) |
| Tipos de cuantizacion | Pesos almacenados en float16 en el fichero ONNX y convertidos a float32 en ejecución; no se indican otras cuantizaciones |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`w2v_ko.onnx`), con vocabulario en `vocab_ko.json` |

## Arquitectura y entrenamiento

Se trata de un wav2vec2-large-xlsr-53 (modelo preentrenado por Meta sobre 53 idiomas) afinado por kresnik sobre el corpus Zeroth-Korean, un dataset de voz en coreano de OpenSLR con licencia CC BY 4.0. La salida es una secuencia de logits CTC, lo que permite tanto transcripción directa como alineación forzada entre una transcripción conocida y el audio.

La versión publicada por soulman-inc no ha sido reentrenada: solo se ha convertido el checkpoint a formato ONNX y se han almacenado los pesos en float16 para reducir el tamaño de descarga a la mitad, casteándolos a float32 durante la inferencia. La entrada esperada es `input_values` (float32, 16 kHz mono, normalizada a media cero y varianza unitaria) y la salida es `logits`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en coreano con decodificación CTC.
- Alineación forzada (forced alignment) de transcripciones sobre audio, con marcas temporales derivadas de la matriz de emisiones CTC (uso principal declarado en CapDemon).
- Entrada de audio de longitud variable (input dinámico).
- Ejecución en ONNX Runtime y otros runners compatibles con ONNX, sin depender de PyTorch.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni razonamiento multi-paso.

## Casos de uso

- Alineación forzada de subtítulos en coreano: dada una transcripción y su audio, el modelo genera las emisiones CTC necesarias para calcular los instantes de inicio y fin de cada token o palabra, lo que permite generar SRT/VTT sincronizados. Es el caso de uso para el que fue empaquetado (CapDemon).
- Construcción de corpus de voz etiquetados temporalmente: investigadores que necesitan datasets con alineación a nivel de palabra o fonema pueden ejecutar el modelo sobre grabaciones con transcripción conocida y exportar las marcas temporales.
- Transcripción de audio en entornos sin PyTorch: al ser ONNX y ejecutarse en ONNX Runtime, encaja en servicios C++, aplicaciones de escritorio o pipelines con restricciones de dependencias donde instalar transformers no es viable.
- Evaluación de calidad de locuciones o doblajes: comparando la alineación obtenida con las marcas esperadas se pueden detectar desincronizaciones, omisiones o inserciones en grabaciones de voz.
- Preetiquetado para anotación humana: el modelo produce transcripciones iniciales que después se revisan manualmente, reduciendo el tiempo de anotación de nuevos corpus en coreano.
- Inferencia en el borde o en servidor ligero: el fichero de 0,6 GB con pesos float16 y entrada dinámica permite desplegar ASR en máquinas con recursos moderados usando ONNX Runtime, sin GPU obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño del fichero (0,6 GB en float16, convertido a float32 en ejecución) el modelo ocupa del orden de 1-1,2 GB de memoria en pesos; el consumo adicional depende de la longitud del audio procesado.
- GPU recomendadas: no se indica ninguna. Al ser un modelo de ~300 M de parámetros ejecutado en ONNX Runtime, puede correr en GPU consumer (por ejemplo, RTX 3060 o superiores) y también en CPU.
- Compatibilidad con GPU consumer: previsiblemente sí, dado el tamaño, aunque no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime (Python, C++, etc.) es la vía natural; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| soulman-inc/capdemon-w2v-ko-onnx | No disponible (~300 M, no confirmado) | Audio dinámico 16 kHz | Coreano | Apache 2.0 | ONNX (float16 en disco) | Hugging Face |
| kresnik/wav2vec2-large-xlsr-korean | No disponible | Audio dinámico 16 kHz | Coreano | Apache 2.0 | PyTorch/transformers | Hugging Face |
| facebook/wav2vec2-large-xlsr-53 | No disponible | Audio dinámico 16 kHz | 53 idiomas (multilingüe) | Apache 2.0 | PyTorch/transformers | Hugging Face |
| kresnik/zeroth_korean (dataset) | No aplica | No aplica | Coreano | CC BY 4.0 | Dataset | OpenSLR / Hugging Face |

La diferencia clave frente al checkpoint original de kresnik es el formato (ONNX frente a PyTorch) y el almacenamiento en float16; el modelo base de Meta es multilingüe y no está afinado específicamente para coreano.

## Limitaciones y advertencias

- El modelo solo soporta coreano; no está pensado para otros idiomas.
- Es una conversión sin reentrenamiento: hereda los sesgos y errores del checkpoint kresnik/wav2vec2-large-xlsr-korean.
- La alineación forzada CTC asume una transcripción correcta; transcripciones erróneas o audio con ruido degradan la calidad de las marcas temporales.
- La entrada debe estar normalizada a 16 kHz mono con media cero y varianza unitaria; no hacerlo degrada los resultados.
- Los pesos están en float16 en disco y se convierten a float32 al ejecutar, lo que añade memoria en tiempo de carga.
- No se documentan benchmarks ni métricas (WER, latencia) en la información disponible, por lo que no se puede verificar su rendimiento frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el corpus Zeroth-Korean tiene licencia CC BY 4.0, con posibles obligaciones de atribución si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soulman-inc/capdemon-w2v-ko-onnx
- Modelo base (kresnik): https://huggingface.co/kresnik/wav2vec2-large-xlsr-korean
- Modelo preentrenado original: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Dataset Zeroth-Korean (OpenSLR): https://www.openslr.org/40/
