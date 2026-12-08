# onnx-community/whisper-small-arabic-dialectal-v2-ONNX

## Resumen

whisper-small-arabic-dialectal-v2-ONNX es la version en formato ONNX del modelo oddadmix/whisper-small-arabic-dialectal-v2, un ajuste fino de openai/whisper-small (244 millones de parametros) especializado en reconocimiento automatico del habla (ASR) para arabe dialectal. Lo desarrolla el usuario oddadmix y la conversion a ONNX la realiza automaticamente el equipo onnx-community mediante un Space de conversion de Hugging Face. El modelo resuelve el problema de la baja precision de Whisper original sobre variedades dialectales del arabe (golfo, levantino, egipcio, magrebi, etc.), un escenario donde el modelo base comete errores frecuentes de vocabulario y morfologia.

La relevancia de esta version concreta reside en su formato ONNX, pensado para ejecucion en navegador y entornos JavaScript mediante Transformers.js, lo que permite desplegar ASR dialectal sin infraestructura de GPU dedicada. El modelo base se entreno sobre el dataset dialectalmente equilibrado oddadmix/lahgtna-v3-small (52.000 clips de entrenamiento y 2.600 de test, semilla 42, salida sin diacriticos) y reporta un WER global de 0,403 y un CER de 0,153 en el split de test equilibrado.

Se trata de un modelo pequeno y ligero (244M de parametros) que, pese a no igualar a whisper-large-v3 en precision absoluta, ofrece una relacion calidad/tamano competitiva para inferencia en el borde y aplicaciones web. El repo ONNX ocupa 7,8 GB e incluye los pesos convertidos, aunque no se detallan las variantes de cuantizacion disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX |
| Parametros totales | 244M (heredados de openai/whisper-small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small usa ventanas de audio de 30 s; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (el repo ONNX puede contener variantes, pero no se detallan) |
| Idiomas soportados | arabe (dialectal, multi-dialecto: golfo, levantino, egipcio, magrebi, etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 7,8 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-small, un transformer encoder-decoder con atencion completa disenado originalmente para ASR multilingue. La version ajustada conserva la arquitectura y el tamano (244M de parametros) y modifica unicamente los pesos mediante fine-tuning supervisado sobre el dataset oddadmix/lahgtna-v3-small, compuesto por 52.000 clips de entrenamiento y 2.600 de test, con un split dialectalmente equilibrado (200 clips de test por dialecto) y semilla 42. La salida se normaliza sin diacriticos (clean_text), lo que simplifica la evaluacion y la salida del modelo.

No se especifica en la informacion disponible el numero total de tokens de audio procesados, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). La innovacion principal respecto al modelo base es el entrenamiento sobre datos dialectalmente balanceados y con reduccion de fuga de datos (leakage-reduced), lo que mejora la cobertura de dialectos minoritarios frente a la version v1, entrenada sobre un conjunto expandido por aumento de datos. La conversion a ONNX se realiza de forma automatica mediante un Space de Hugging Face, sin cambios arquitectonicos adicionales conocidos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en arabe dialectal, con soporte para multiples dialectos: saudi/golfo, iraqui, egipcio, sirio, bahreiní, yemeni, palestino, libanes, libio, marroqui, sudanes, argelino y tunecino.
- Salida de texto sin diacriticos (undiacritized), alineada con la normalizacion clean_text empleada en la evaluacion.
- Ejecucion en navegador y entornos JavaScript mediante Transformers.js, gracias al formato ONNX.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio adicional, thinking mode); el modelo es exclusivamente ASR.
- Capacidad multilingue limitada al arabe (etiqueta de idioma ar); no se reporta soporte para otros idiomas.

## Casos de uso

- Transcripcion de audio en aplicaciones web sin backend: al estar en ONNX y ser compatible con Transformers.js, el modelo puede ejecutarse directamente en el navegador del usuario para transcribir grabaciones en dialectos arabes, reduciendo costes de servidor y mejorando la privacidad.
- Subtitulado automatico de contenido audiovisual dialectal: util para plataformas que emiten series, podcasts o videos en dialectos arabes (egipcio, golfo, levantino), donde Whisper original falla con frecuencia y este ajuste reduce el WER a 0,403 global.
- Atencion al cliente por voz en centros de llamadas: el modelo puede transcribir conversaciones de clientes que hablan en dialectos locales, permitiendo su posterior analisis o enrutamiento, aunque su tamano limita la precision frente a modelos grandes.
- Investigacion linguistica y dialectologia: permite generar transcripciones masivas de corpus orales dialectales con una precision conocida por dialecto (mejor en golfo, peor en tunecino), facilitando estudios comparativos.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de conversaciones o medios en dialectos arabes en aplicaciones moviles o web, aprovechando el bajo requisito de recursos del modelo.
- Prototipado rapido de pipelines ASR: al ser un modelo pequeno y en ONNX, sirve para validar flujos de transcripcion en entornos de desarrollo antes de escalar a modelos mayores como whisper-large-v3.
- Educacion y aprendizaje de idiomas: transcripcion de grabaciones de estudiantes de arabe dialectal para comparar con la referencia y detectar errores de pronunciacion o vocabulario.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test equilibrado (~2.600 clips, clean_text, semilla 42):

| Modelo | Parametros | WER | CER |
|---|---|---|---|
| whisper-large-v3-v2 | 1,54B | 0,320 | 0,120 |
| whisper-large-v3-turbo-v2 | 809M | 0,332 | 0,125 |
| whisper-medium-v2 | 769M | 0,342 | 0,128 |
| whisper-small-v2 (este modelo) | 244M | 0,403 | 0,153 |
| nemotron-3.5-asr-v2 (streaming) | 638M | 0,423 | 0,148 |
| qwen3-asr-1.7b-v2 | 1,7B | 0,478 | 0,182 |
| cohere-transcribe-arabic-07-2026-dialectal-v2 | 2,07B | 0,514 | 0,294 |
| qwen3-asr-0.6b-v2 | 0,6B | 0,551 | 0,215 |

Precision por dialecto (test equilibrado v3, clean_text, 200 clips por dialecto):

| Dialecto | WER | CER | n |
|---|---|---|---|
| Saudi/Gulf (sa) | 0,227 | 0,064 | 200 |
| Iraqui (iq) | 0,311 | 0,091 | 200 |
| Egipcio (eg) | 0,340 | 0,159 | 200 |
| Sirio (sy) | 0,356 | 0,130 | 200 |
| Bahreiní (bh) | 0,397 | 0,152 | 200 |
| Yemeni (ye) | 0,410 | 0,152 | 200 |
| Palestino (ps) | 0,411 | 0,173 | 200 |
| Libanes (lb) | 0,416 | 0,156 | 200 |
| Libio (ly) | 0,416 | 0,162 | 200 |
| Marroqui (ma) | 0,431 | 0,139 | 200 |
| Sudanes (sd) | 0,462 | 0,186 | 200 |
| Argelino (dz) | 0,486 | 0,187 | 200 |
| Tunecino (tn) | 0,606 | 0,253 | 200 |
| Global | 0,403 | 0,153 | 2600 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 244M de parametros en ONNX, la huella de memoria es reducida; en fp32 rondaria 1 GB y en cuantizaciones de 8 o 4 bits podria situarse por debajo de 500 MB, aunque no se detallan las variantes de cuantizacion en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU y en navegador via Transformers.js, que es el caso de uso principal de esta version ONNX.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Transformers.js (principal), ONNX Runtime, y potencialmente llama.cpp u Ollama si se dispone de conversion adicional (no confirmado). vLLM y TGI no estan orientados a Whisper ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | WER (test equilibrado) | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-small-arabic-dialectal-v2 (este) | 244M | 0,403 | apache-2.0 | ONNX en HF |
| whisper-medium-v2 | 769M | 0,342 | apache-2.0 (heredada de Whisper) | HF |
| whisper-large-v3-turbo-v2 | 809M | 0,332 | apache-2.0 (heredada de Whisper) | HF |
| nemotron-3.5-asr-v2 (streaming) | 638M | 0,423 | no disponible | HF |

El modelo ofrece un WER peor que whisper-medium y whisper-large-v3-turbo, pero con un tercio del tamano, lo que lo hace adecuado para entornos con recursos limitados o ejecucion en navegador. Frente a nemotron-3.5-asr-v2 (streaming), obtiene mejor WER con menos parametros, aunque este ultimo esta orientado a streaming. No se dispone de datos de licencia ni de disponibilidad para nemotron en la informacion proporcionada.

## Limitaciones y advertencias

- Precision desigual por dialecto: el WER varia desde 0,227 en golfo hasta 0,606 en tunecino, por lo que su uso en dialectos magrebies (especialmente tunecino y argelino) puede ser poco fiable.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede generar texto plausible pero incorrecto, especialmente en audio con ruido, solapamiento de hablantes o vocabulario tecnico.
- Limitacion idiomatica: solo soporta arabe (etiqueta ar); no esta entrenado para otros idiomas ni para mezcla de codigos (code-switching) con otros idiomas.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar las condiciones heredadas del modelo base openai/whisper-small y del dataset de entrenamiento.
- Al ser una conversion automatica a ONNX, puede haber diferencias numericas menores respecto al modelo original en PyTorch; no se documenta una validacion exhaustiva de la equivalencia.
- No se detallan las variantes de cuantizacion incluidas en el repo, lo que puede afectar a la eleccion de despliegue.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/onnx-community/whisper-small-arabic-dialectal-v2-ONNX
- Modelo base (PyTorch): https://huggingface.co/oddadmix/whisper-small-arabic-dialectal-v2
- Version v1: https://huggingface.co/oddadmix/whisper-small-arabic-dialectal
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/lahgtna-v3-small
- Modelo original Whisper-small: https://huggingface.co/openai/whisper-small
- Documentacion de Transformers.js para ASR: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.AutomaticSpeechRecognitionPipeline
- Space de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
