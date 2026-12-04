# P363/EuroLLM-1.7B-Slovak-English-Translator-GGUF

## Resumen

EuroLLM-1.7B-Slovak-English-Translator-GGUF es un modelo de traduccion bidireccional eslovaco-ingles (SK a EN y EN a SK) publicado por el usuario P363 en Hugging Face. Se trata de un ajuste fino supervisado del modelo instructivo utter-project/EuroLLM-1.7B-Instruct, desarrollado en el marco del proyecto europeo UTTER, y distribuido exclusivamente en formato GGUF (cuantizacion Q6_K) para su uso con llama.cpp, Ollama y aplicaciones moviles de inferencia local.

El modelo resuelve un problema concreto: ofrecer traduccion offline de baja latencia entre eslovaco e ingles sin dependencia de la nube ni de API externas, preservando la privacidad de los datos. Su tamano compacto (1.656.850.432 parametros, unos 1,36 GB en Q6_K) permite ejecutarlo en telefonos moviles y portatiles sin GPU, con velocidades declaradas de 20 a 25 tokens por segundo en CPU.

Es relevante por su enfoque de especializacion estrecha: en lugar de un modelo generalista multilingue, se ha entrenado con 200.000 pares de traduccion bidireccionales procedentes de seis corpus paralelos, con la particularidad de que la perdida se calcula solo sobre el texto traducido (train_on_responses_only) y de que el modelo no anade frases de cortesia, devolviendo directamente el texto traducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de EuroLLM-1.7B-Instruct) |
| Parametros totales | 1.656.850.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con segmentos de hasta ~320 caracteres) |
| Tipos de cuantizacion | Q6_K (unico archivo publicado) |
| Idiomas soportados | eslovaco (sk), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo parte de utter-project/EuroLLM-1.7B-Instruct, un transformer decoder-only de 1.700 millones de parametros orientado a lenguas europeas. Sobre esa base se aplico un ajuste fino con LoRA de Unsloth (r = 32, lora_alpha = 64) y la tecnica train_on_responses_only, de modo que la funcion de perdida se calculo exclusivamente sobre el texto de la traduccion generada por el asistente, no sobre el prompt del usuario.

El conjunto de entrenamiento consta de 200.000 pares de traduccion bidireccionales (SK a EN y EN a SK) de hasta 320 caracteres, compuestos por 75.000 frases sueltas y 25.000 bloques de dos frases en cada direccion. Las fuentes son seis corpus paralelos: sentence-transformers/parallel-sentences-talks (TED Talks), europarl (registro formal), ccmatrix (texto web general), wikimatrix (oraciones enciclopedicas), tatoeba (frases cotidianas verificadas) y Helsinki-NLP/opus-100 (dialogos comunes). Se aplico un filtro estricto contra caracteres extranos y subtitulos desalineados. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Traduccion bidireccional directa eslovaco-ingles e ingles-eslovaco sin frases introductorias.
- Traduccion por instruccion explicita (por ejemplo, "Preloz do anglictiny: ..." o "Translate into Slovak: ..."), aunque el autor indica que el modo mas rapido es la insercion directa del texto.
- Procesamiento de segmentos de hasta aproximadamente 320 caracteres por peticion.
- Ejecucion offline en dispositivos moviles y CPU, sin conexion a internet.
- Integracion con plantilla de chat ChatML (etiquetas im_start e im_end).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas estrictamente a los dos idiomas de entrenamiento.

## Casos de uso

- Traduccion offline en aplicaciones moviles: con 1,36 GB en Q6_K, el modelo cabe en PocketPal AI, ChatterUI o Layla y traduce en el propio telefono sin roaming de datos, util para viajeros en el extranjero.
- Traduccion de correos y mensajes personales: al no requerir conexion, los textos confidenciales no salen del dispositivo, lo que lo hace apto para entornos con requisitos de privacidad.
- Traduccion de rotulos y avisos en tiempo real: con temperatura baja (0,10-0,20) y salida directa sin preambulos, encaja en interfaces de traduccion instantanea de frases cortas.
- Procesamiento por lotes en portatiles sin GPU: en CPU alcanza de 20 a 25 tokens por segundo, suficiente para traducir volumenes moderados de frases en scripts locales.
- Preprocesamiento de datos para pipelines de NLP: puede generar versiones en ingles de textos eslovacos antes de pasarlos a modelos de analisis o recuperacion, dividiendo el texto en segmentos de 1 a 3 frases.
- Integracion en servidores locales con llama-server: mediante la API compatible con OpenAI de llama.cpp se puede desplegar como servicio de traduccion interno en una red corporativa aislada.
- Traduccion de subtitulos y dialogos: entrenado con corpus de TED Talks y OPUS, se ajusta a registro conversacional y presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara una velocidad aproximada de 20 a 25 tokens por segundo en CPU para la cuantizacion Q6_K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 a 2 GB para el archivo Q6_K de 1,36 GB, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en GTX 1060 6 GB, RTX 3050, RTX 4060 y modelos superiores, aunque el caso de uso principal es CPU.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run hf.co/P363/...:Q6_K), PocketPal AI, ChatterUI y Layla en movil.
- Latencia y throughput: 20 a 25 tokens por segundo en CPU segun el autor; con -ngl 99 en GPU la velocidad aumenta, aunque no se publican cifras concretas.
- Parametros de inferencia recomendados: temperatura 0,10-0,20, top-p 0,90, repeat penalty 1,05-1,08.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| P363/EuroLLM-1.7B-SK-EN-Translator-GGUF | 1,66 B | no disponible | sk, en | Apache 2.0 | GGUF Q6_K |
| utter-project/EuroLLM-1.7B-Instruct (base) | 1,7 B | no disponible | multilingue europeo | Apache 2.0 | safetensors |
| Helsinki-NLP opus-mt-sk-en (Marian) | ~77 M | no disponible | sk, en | no disponible en la informacion | safetensors, convertibles a GGUF |
| NLLB-200-distilled-600M (Meta) | 600 M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 (no comercial) | safetensors |

La comparativa con modelos dedicados de traduccion como los de Helsinki-NLP o NLLB es cualitativa: no se dispone de metricas BLEU o COMET publicadas para este ajuste, por lo que no es posible afirmar superioridad en calidad de traduccion.

## Limitaciones y advertencias

- Modelo estrechamente especializado: no es apto para programacion, matematicas complejas ni conversacion enciclopedica.
- Entrenado para segmentos de hasta ~320 caracteres; con parrafos o articulos largos tiende a resumir o truncar, por lo que hay que dividir el texto en bloques de 1 a 3 frases.
- Riesgo de alucinacion y de desviacion del orden de palabras si se usan temperaturas altas; el autor recomienda valores de 0,10 a 0,20.
- Solo cubre eslovaco e ingles; no hay soporte para castellano ni otras lenguas.
- No se documentan evaluaciones de sesgo; al derivar de un corpus europeo (europarl, TED, web) puede heredar sesgos de esos dominios.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base utter-project/EuroLLM-1.7B-Instruct y de los corpus de entrenamiento.
- El repo solo contiene el archivo GGUF Q6_K; no se ofrecen otras cuantizaciones ni pesos en safetensors.
- Fecha de creacion del repositorio en Hugging Face: 27 de noviembre de 2026, segun los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/P363/EuroLLM-1.7B-Slovak-English-Translator-GGUF
- Modelo base: https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- Corpus OPUS / Helsinki-NLP: https://huggingface.co/Helsinki-NLP/opus-100
- Corpus paralelos Sentence-Transformers: https://huggingface.co/sentence-transformers/parallel-sentences-talks
