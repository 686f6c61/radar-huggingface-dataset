# pshetye/Xenova-opus-mt-de-en

## Resumen

Xenova-opus-mt-de-en es una copia espejo sin modificaciones del modelo de traduccion automatica OPUS-MT aleman-ingles, originalmente desarrollado por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP) y convertido a formato ONNX por Xenova para su uso con Transformers.js. El repositorio lo mantiene pshetye como copia de fidelidad byte a byte para que la plataforma TinyBench.Tools pueda descargar los artefactos de forma fiable, verificando cada fichero con SHA-256.

Se trata de un modelo de traduccion neuronal basado en la arquitectura Marian (transformer encoder-decoder), especializado exclusivamente en el par de idiomas aleman-ingles. Es relevante por su reducido tamano (el repositorio completo ocupa aproximadamente 0,1 GB) y su disponibilidad en ONNX cuantizado, lo que permite ejecutar traduccion de calidad en entornos con recursos limitados, incluido el navegador mediante Transformers.js.

No se dispone de informacion sobre el numero exacto de parametros ni la longitud de contexto en la documentacion proporcionada; los datos disponibles se limitan a los tamanos de los ficheros ONNX cuantizados y la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |
| Idiomas soportados | aleman e ingles (par de traduccion de a en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX cuantizado, tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, desarrollado por el grupo Helsinki-NLP. La version distribuida en este repositorio es la conversion a ONNX realizada por Xenova, con el encoder y el decoder fusionado exportados en formato cuantizado (49,4 MB y 56,7 MB respectivamente). El tokenizer ocupa 5,5 MB y el config.json 1,4 KB.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo original OPUS-MT se entrena sobre corpus paralelos recopilados en el proyecto OPUS, pero estos detalles no aparecen en la model card de esta copia.

## Capacidades

- Traduccion automatica de aleman a ingles.
- Generacion de texto condicionada a la secuencia de entrada (seq2seq).
- Ejecucion en navegador y entornos JavaScript mediante Transformers.js (formato ONNX).
- Inferencia ligera gracias a los pesos cuantizados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla del par aleman-ingles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Traduccion de documentacion tecnica del aleman al ingles: el modelo puede procesar parrafos completos y devolver traducciones coherentes, adecuado por su especializacion en el par de idiomas y su bajo coste computacional.
- Localizacion de interfaces web en tiempo real: al ejecutarse en ONNX y ser compatible con Transformers.js, puede integrarse en el navegador para traducir cadenas de interfaz sin enviar datos a un servidor.
- Preprocesamiento de corpus para pipelines de NLP: traduccion de grandes volumenes de texto aleman a ingles antes de tareas posteriores como analisis de sentimiento o indexacion de busqueda.
- Traduccion en dispositivos con recursos limitados: los pesos cuantizados permiten ejecucion en CPU o en hardware modesto, util para aplicaciones de escritorio o moviles.
- Atencion al cliente en entornos bilingues: traduccion de consultas de usuarios germanoparlantes a ingles para su procesamiento por sistemas de soporte que operan en ingles.
- Generacion de subtitulos o transcripciones bilingues: traduccion de transcripciones en aleman a ingles en pipelines de video, con la ventaja de un modelo pequeno que puede desplegarse en servidores de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos ONNX cuantizados (encoder 49,4 MB, decoder 56,7 MB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: Transformers.js (navegador/Node.js), ONNX Runtime, llama.cpp no aplica (no es formato GGUF), vLLM no soportado de forma nativa para Marian ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en CPU y muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xenova-opus-mt-de-en (este) | no disponible | no disponible | Apache-2.0 | ONNX cuantizado | Hugging Face |
| Helsinki-NLP/opus-mt-de-en | no disponible | no disponible | Apache-2.0 | PyTorch (safetensors/bin) | Hugging Face |
| Xenova/opus-mt-de-en | no disponible | no disponible | Apache-2.0 | ONNX cuantizado | Hugging Face |

La comparativa se limita a las variantes del mismo modelo original, ya que no se dispone de datos de benchmarks ni de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en aleman-ingles; no soporta otros pares de idiomas.
- Riesgo de alucinacion y de traducciones inexactas en textos tecnicos, literarios o con terminologia especializada.
- Posibles sesgos heredados de los corpus paralelos OPUS utilizados en el entrenamiento original.
- No se documentan limitaciones de longitud de contexto en la informacion disponible; el rendimiento puede degradarse en secuencias muy largas.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y los ficheros originales incluidos en la carpeta `original/`.
- Es una copia espejo sin modificaciones; cualquier problema de calidad debe atribuirse al modelo original Helsinki-NLP/opus-mt-de-en.
- No apto para tareas generativas generales, razonamiento, codigo ni vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/Xenova-opus-mt-de-en
- Modelo original convertido: https://huggingface.co/Xenova/opus-mt-de-en/tree/399dfd68706739fffd503f876093e455ae268a06
- Modelo base Helsinki-NLP: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- Plataforma TinyBench.Tools: https://tinybench.tools
