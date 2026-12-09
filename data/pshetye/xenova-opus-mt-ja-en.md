# pshetye/Xenova-opus-mt-ja-en

## Resumen

`pshetye/Xenova-opus-mt-ja-en` es una copia espejo, byte a byte, del modelo `Xenova/opus-mt-ja-en` en su revision `1a906cfaaf7c8f4193f67f5885c082aa6dbd9d16`. No se trata de un modelo entrenado por el autor del repositorio: es una réplica de los ficheros originales publicada para que la herramienta TinyBench.Tools pueda descargarlos de forma fiable, verificando cada fichero mediante SHA-256. Todo el mérito corresponde a los autores originales.

El modelo subyacente es una traducción automática japonés-inglés de la familia OPUS-MT de Helsinki-NLP, exportada a formato ONNX y cuantizada por Xenova para su uso con Transformers.js. La arquitectura es MarianMT, un transformer encoder-decoder seq2seq clásico, con un tamaño de repositorio de 0,1 GB y pesos ONNX cuantizados (encoder de ~50,7 MB y decoder merged de ~58 MB).

Su relevancia práctica es acotada pero clara: ofrece traducción ja→en ejecutable en el navegador o en CPU sin GPU, con licencia Apache-2.0 y un footprint mínimo. No es un modelo generativo de propósito general ni compite con los LLM actuales; es una pieza de infraestructura de traducción ligera y determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible (el repo solo publica pesos ONNX cuantizados; el tamaño combinado ronda los 109 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos ONNX cuantizados (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`); el tipo exacto (int8, etc.) no se especifica en la model card |
| Idiomas soportados | japonés → inglés (dirección única) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder y decoder merged cuantizados) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una instancia de MarianMT, la arquitectura seq2seq de traducción automática neuronal desarrollada en el marco del proyecto OPUS y empaquetada por Helsinki-NLP. Consta de un encoder y un decoder transformer con atención multi-cabeza estándar; el repositorio distribuye ambos como grafos ONNX separados (`encoder_model_quantized.onnx` y `decoder_model_merged_quantized.onnx`), lo que permite ejecución con ONNX Runtime y con Transformers.js.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus paralelo japonés-inglés, ni sobre si hubo etapas de ajuste fino adicionales. La model card del espejo no aporta detalles de entrenamiento: únicamente documenta que los ficheros son copia literal del original y proporciona sus hashes SHA-256. La innovación técnica relevante aquí no es de entrenamiento, sino de empaquetado: exportación a ONNX y cuantización para inferencia ligera en entornos sin GPU.

## Capacidades

- Traducción automática de japonés a inglés, en una sola dirección.
- Ejecución en navegador o en CPU mediante ONNX Runtime y Transformers.js, sin necesidad de GPU.
- Tokenización incluida en el repositorio (`tokenizer.json`, ~6 MB), lista para pipelines de traducción.
- Verificación de integridad por SHA-256 de cada fichero, pensada para descargas reproducibles.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par ja→en; no traduce otros idiomas.

## Casos de uso

- Traducción de documentación técnica japonesa a inglés en pipelines de CI: el modelo puede invocarse sobre ficheros Markdown o texto plano para generar versiones en inglés, con un footprint de ~109 MB que encaja en contenedores pequeños.
- Traducción en el navegador con Transformers.js: al estar exportado a ONNX, permite ofrecer traducción ja→en del lado del cliente sin enviar texto a un servidor, útil por privacidad.
- Preprocesado de corpus para investigación en PLN: traducción masiva de textos japoneses a inglés como paso previo a análisis, indexación o entrenamiento de otros sistemas.
- Localización de interfaces y cadenas de producto: traducción de textos cortos de UI del japonés al inglés en un servicio de backend ligero, sin dependencia de APIs externas.
- Moderación y análisis de contenido: traducción de comentarios o mensajes en japonés a inglés para que clasificadores entrenados en inglés puedan procesarlos.
- Prototipado y evaluación de pipelines de traducción: al ser determinista y de tamaño reducido, sirve como baseline reproducible en experimentos de traducción automática, con verificación de integridad por hash.
- Traducción por lotes en entornos con CPU únicamente: adecuado para servidores sin GPU donde un LLM multilingüe sería inviable por coste o latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo está pensado para CPU. Con pesos ONNX cuantizados de ~109 MB en total, la memoria necesaria es del orden de unos cientos de MB incluyendo tokenizador y buffers de activación.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 3090/4090, A100, H100) puede ejecutarlo, pero sería sobredimensionada para esta carga.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; también es viable en navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), Transformers.js en navegador, y servidores de inferencia compatibles con ONNX. No se distribuyen pesos en safetensors ni GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| pshetye/Xenova-opus-mt-ja-en | MarianMT (ONNX cuantizado) | ja→en | no disponible | Apache-2.0 | ONNX | Hugging Face |
| Xenova/opus-mt-ja-en (original) | MarianMT (ONNX cuantizado) | ja→en | no disponible | Apache-2.0 | ONNX | Hugging Face |
| Helsinki-NLP/opus-mt-ja-en | MarianMT (PyTorch) | ja→en | no disponible | Apache-2.0 | safetensors/PyTorch | Hugging Face |
| Modelos LLM multilingües (p. ej. familia Qwen, Mistral) | Transformer decoder | multilingüe | miles de tokens | variable | safetensors/GGUF | Hugging Face |

La diferencia clave frente a los LLM multilingües es el propósito: este modelo es un traductor especializado, pequeño y determinista, mientras que un LLM ofrece traducción como una capacidad más, con mayor coste computacional y riesgo de alucinación. Frente al original de Xenova, este repositorio solo añade la garantía de integridad por hash y la disponibilidad para TinyBench.Tools.

## Limitaciones y advertencias

- Es una copia espejo, no un modelo propio: cualquier problema de calidad o sesgo proviene del modelo original de Helsinki-NLP/Xenova.
- Traducción en una única dirección (ja→en); no admite en→ja ni otros pares.
- No se documentan sesgos específicos, pero los sistemas de traducción entrenados en corpus OPUS pueden reflejar sesgos de dominio y de género presentes en los datos.
- Riesgo de traducciones literales o pérdida de matices en textos muy especializados, coloquiales o con jerga técnica.
- Longitud de contexto no documentada; textos largos deben dividirse en segmentos.
- No apto para tareas generativas, razonamiento, código o agentes.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de la licencia original incluidos en la carpeta `original/`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento no está garantizado más allá del propósito de TinyBench.Tools.

## Enlaces

- Repositorio del espejo: https://huggingface.co/pshetye/Xenova-opus-mt-ja-en
- Modelo original (Xenova): https://huggingface.co/Xenova/opus-mt-ja-en/tree/1a906cfaaf7c8f4193f67f5885c082aa6dbd9d16
- Modelo base Helsinki-NLP: https://huggingface.co/Helsinki-NLP/opus-mt-ja-en
- TinyBench.Tools: https://tinybench.tools
- Proyecto OPUS (corpus y modelos): https://opus.nlpl.eu
