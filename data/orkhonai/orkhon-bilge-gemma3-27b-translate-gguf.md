# OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-GGUF

## Resumen

Orkhon-Bilge-gemma3-27b-translate-GGUF es una conversion a formato GGUF del modelo Bilge-gemma3-27b-translate, desarrollado originalmente por TÜBİTAK BİLGEM a partir de Gemma 3 27B mediante preentrenamiento continuado y ajuste fino. La conversion y cuantizacion la ha realizado el usuario OrkhonAI, que no ha reentrenado los pesos: se trata de una conversion de terceros de los pesos sin modificar de la revision `e9e6fcf` del modelo base. El resultado es un modelo especializado en traduccion bidireccional turco-ingles que puede ejecutarse en llama.cpp.

El modelo conserva la arquitectura transformer de Gemma 3 con 27.009.346.304 parametros (aproximadamente 27B), pero los ficheros publicados son exclusivamente de texto: la capacidad de entrada de imagen del modelo original no se incluye en esta conversion. El repositorio ocupa 45,3 GB y ofrece dos cuantizaciones, Q4_K_M (16,6 GB) y Q8_0 (28,7 GB).

Su relevancia practica reside en que permite desplegar un modelo de traduccion de 27B en hardware de consumo o en servidores modestos mediante llama.cpp, con una velocidad medida de 24,5 tokens/s en Q4_K_M sobre un Mac Studio M2 Ultra. La licencia Gemma y los terminos adicionales de TÜBİTAK Bilge condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 27B, ajustado para traduccion) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use + terminos adicionales de TÜBİTAK Bilge |
| Formato de pesos | GGUF |
| Tamano del repo | 45,3 GB |
| Modelo base | BILGEM-AI/Bilge-gemma3-27b-translate (revision e9e6fcf) |
| Pipeline | translation |
| Modalidad | solo texto (sin entrada de imagen) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 27B, un transformer denso de aproximadamente 27.000 millones de parametros. TÜBİTAK BİLGEM lo modifico mediante preentrenamiento continuado y ajuste fino para especializarlo en traduccion turco-ingles. OrkhonAI no ha reentrenado nada: unicamente ha convertido los pesos sin modificar a GGUF y los ha cuantizado a Q4_K_M y Q8_0. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion incluye una verificacion del tokenizador: se tokenizaron 2.240 lineas (articulos de Wikipedia turca, texto de licencia, codigo, URLs, numeros largos, finales de linea CRLF y escrituras mixtas; 187.038 tokens) con el tokenizador original de Hugging Face y con el fichero Q4_K_M en dos builds de llama.cpp, obteniendo los mismos ids de token en todas las lineas. `llama-server` reproduce la misma plantilla de chat que el modelo original y anade el `<bos>` inicial. Los ficheros cargan en llama.cpp estandar (probado con build Homebrew 0.9.0, commit `cd959bae9`, y build desde fuente en `3a4d304`); no se probaron Ollama ni LM Studio.

## Capacidades

- Traduccion bidireccional turco-ingles, con la instruccion de indicar el idioma destino como `Turkish` o `English`.
- Generacion de texto conversacional (tag `conversational` en Hugging Face).
- Traduccion de frases tecnicas, texto administrativo, titulares y expresiones cotidianas, segun los ejemplos de la model card.
- Traduccion de numeros, fechas y porcentajes dentro de contexto (ejemplo: "yüzde 12'ye" a "12%").
- Traduccion de refranes y expresiones idiomaticas, aunque con riesgo de traduccion literal (ver limitaciones).
- Compatibilidad con la API de chat de `llama-server` (`/v1/chat/completions`), lo que facilita su integracion en pipelines existentes.
- No incluye capacidad de vision: la entrada de imagen del modelo original no esta en estos ficheros.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles: el modelo acepta instrucciones de idioma destino y puede procesar parrafos completos con terminologia tecnica, lo que lo hace util para localizar manuales y guias de producto entre ambos idiomas.
- Localizacion de interfaces y textos de producto: con prompts del tipo "Translate the following segment into Turkish, without additional explanation", se puede integrar en un pipeline que traduzca cadenas de texto de aplicaciones, manteniendo el formato de salida limpio.
- Traduccion de contenido editorial y noticias: los ejemplos de la model card muestran frases completas bien construidas en turco, adecuadas para articulos, notas de prensa y boletines.
- Atencion al cliente bilingue turco-ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, aunque la longitud de contexto efectiva no esta documentada y conviene limitar el historial.
- Traduccion de correspondencia administrativa y legal: el ejemplo con "The committee postponed its decision until the audit report is published next month" sugiere utilidad para correos y comunicaciones formales, siempre con revision humana.
- Procesamiento por lotes en servidores modestos: con Q4_K_M (16,6 GB) y llama.cpp se puede desplegar en una unica GPU de consumo o en un Mac con memoria unificada, traduciendo grandes volumenes de texto sin depender de APIs externas.
- Traduccion de subtitulos y transcripciones: la velocidad medida (24,5 tokens/s en Q4_K_M) permite procesar frases cortas en tiempo casi interactivo para subtitulado asistido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion para estos ficheros GGUF en la informacion disponible. La model card indica explicitamente que no se midio la calidad de traduccion de las cuantizaciones y que las puntuaciones del modelo original corresponden a la version de precision completa.

Rendimiento medido (Mac Studio, M2 Ultra, 128 GB, Metal, todas las capas en GPU, temperatura 0, siete traducciones cortas por fichero):

| Fichero | Velocidad de generacion |
|---|---|
| Q4_K_M | 24,5 tokens/s |
| Q8_0 | 19,7 tokens/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,6 GB para Q4_K_M y 28,7 GB para Q8_0, mas el espacio para el contexto KV cache.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o superior; para Q8_0, A100 40 GB, H100 o RTX 6000 Ada. En Apple Silicon, un Mac con memoria unificada de 32 GB o mas para Q4_K_M y 48 GB o mas para Q8_0.
- Cabe en GPU de consumo: si, Q4_K_M en RTX 4090, RTX 3090 (24 GB) y graficas con 16-24 GB; Q8_0 requiere 32 GB o mas de VRAM y queda fuera de la mayoria de GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte probado en build Homebrew 0.9.0 y build desde fuente en `3a4d304`. Ollama y LM Studio no fueron probados por el autor. No se documenta soporte de vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput: 24,5 tokens/s (Q4_K_M) y 19,7 tokens/s (Q8_0) en M2 Ultra con Metal; no hay mediciones en GPU NVIDIA en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Orkhon-Bilge-gemma3-27b-translate-GGUF | 27B | no disponible | tr, en | Gemma + terminos Bilge | GGUF |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | 27B | no disponible | tr, en | Gemma + terminos Bilge | safetensors (precision completa) |
| Gemma 3 27B (original de Google) | 27B | no disponible | multilingue | Gemma Terms of Use | safetensors, GGUF de terceros |

La comparativa se limita al modelo base y al Gemma 3 27B original, ya que no se dispone de datos de otros modelos de traduccion turco-ingles en la informacion proporcionada. La diferencia principal frente al base es el formato (GGUF cuantizado) y la ausencia de vision; frente a Gemma 3 27B, el ajuste especifico para traduccion turco-ingles.

## Limitaciones y advertencias

- Riesgo de traduccion literal de expresiones idiomaticas: el ejemplo "He let the cat out of the bag" se tradujo palabra por palabra ("kediyi torbadan çıkardı"), una expresion que el turco no usa. El autor recomienda revisar los modismos a mano.
- No se ha medido la calidad de traduccion de las cuantizaciones; solo se dispone de las puntuaciones del modelo de precision completa, que pueden no trasladarse exactamente a Q4_K_M o Q8_0.
- La cuantizacion Q4_K_M puede degradar matices en textos largos o especializados; para produccion con requisitos altos se recomienda Q8_0 o el modelo base en precision completa.
- Solo admite turco e ingles; no hay soporte documentado de otros idiomas.
- No incluye la entrada de imagen del modelo original: es exclusivamente de texto.
- La longitud de contexto no esta documentada en la informacion disponible; el ejemplo de uso fija `-c 4096`, por lo que conviene validar el comportamiento con contextos largos.
- Restricciones de licencia: sujeta a Gemma Terms of Use, Gemma Prohibited Use Policy y los terminos adicionales de TÜBİTAK Bilge para modelos basados en Gemma. Es imprescindible revisar `LICENSE`, `prohibited_use_policy.md` y `BILGE_ADDITIONAL_TERMS.txt` antes de un uso comercial.
- El modelo no esta creado, respaldado ni patrocinado por Google ni por TÜBİTAK BİLGEM; es una conversion de terceros no probada ni endorsada por el desarrollador original.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en terminologia muy especializada o en frases ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Orkhon-Bilge-gemma3-27b-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
