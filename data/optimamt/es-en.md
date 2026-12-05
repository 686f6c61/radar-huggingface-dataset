# OptimaMT/es-en

## Resumen

OptimaMT/es-en es una conversión a ONNX del modelo de traducción automática Xenova/opus-mt-es-en, que a su vez deriva del modelo OPUS-MT de la Universidad de Helsinki. Lo desarrolla el proyecto OptimaMT, que publica 51 pares de idiomas con el mismo enfoque: copias ligeras de los modelos OPUS-MT en formato ONNX optimizadas para inferencia en CPU a través de ONNX Runtime. El modelo resuelve traducción directa español a inglés en el navegador o en local, sin necesidad de GPU.

La relevancia de esta versión concreta está en la optimización del decoder: se ha reconstruido únicamente el fichero `decoder_model_merged_quantized.onnx` moviendo la proyección de salida fuera de sus dos ramas (cambio solo de grafo, sin tocar pesos), lo que con el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`) reduce el consumo de memoria entre un 47 % y un 49 % y acelera la inferencia entre 2,3 y 2,5 veces respecto al original, generando exactamente los mismos tokens.

Arquitectura Marian (transformer encoder-decoder), vocabulario de 65.001 tokens, licencia CC BY 4.0 y formato ONNX cuantizado. Está pensado para despliegue ligero: traducción de pantalla en escritorio, extensiones de navegador y pipelines de traducción por lotes en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8 recomendado en el ejemplo de uso); el fichero del decoder es `decoder_model_merged_quantized.onnx` |
| Idiomas soportados | es, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js); repo de 0,1 GB |
| Vocabulario | 65.001 tokens |
| Modelo base | Xenova/opus-mt-es-en (revision `eadfd7c658a9`) |
| Modelo original | Helsinki-NLP/opus-mt-es-en |

## Arquitectura y entrenamiento

El modelo es un Marian seq2seq estándar: encoder y decoder transformer con atención, entrenado originalmente por la Universidad de Helsinki dentro del proyecto OPUS-MT sobre corpus paralelos de OPUS. OptimaMT no reentrena ni modifica pesos: parte de la exportación ONNX de Xenova y solo altera el grafo del decoder fusionado, extrayendo la proyección de salida de las dos ramas (decoder con y sin caché) para que ONNX Runtime pueda aplicar su modo rápido de cuantización. Todos los demás ficheros del repositorio son idénticos byte a byte al original.

No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset, ni si hubo fases de RLHF o DPO; al ser un modelo de traducción Marian clásico, no se aplican técnicas de alineación por preferencias. La innovación técnica destacable es exclusivamente la optimización de inferencia: reducción de memoria del 47–49 % en Linux y Windows y aceleración de 2,3–2,5× con `disable_quant_qdq = 1`, manteniendo salidas idénticas token a token.

## Capacidades

- Traducción de texto directa español a inglés, frase a frase.
- Generación de texto seq2seq con decodificación greedy (los resultados publicados usan greedy).
- Ejecución en navegador mediante transformers.js y en Python mediante onnxruntime + sentencepiece + numpy.
- Cuantización q8 con opciones de sesión específicas de ONNX Runtime para modo rápido.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión, audio ni modo thinking.
- Capacidad multilingüe limitada al par es-en; no traduce otros idiomas.
- Salidas deterministas respecto al modelo original: mismos tokens, misma traducción.

## Casos de uso

- Traducción de pantalla en escritorio: el modelo se usa en producción en OpenCircle, un traductor de pantalla para Windows y Linux desde la versión 0.1.4; su bajo consumo (263–290 MiB tras carga) permite mantenerlo residente mientras se capturan y traducen regiones de pantalla en tiempo real.
- Extensiones de navegador y aplicaciones web: al estar en formato ONNX para transformers.js, se ejecuta del lado del cliente sin enviar texto a un servidor, lo que es adecuado para traducción de páginas o selecciones con requisitos de privacidad.
- Traducción por lotes en servidores sin GPU: con ONNX Runtime en CPU y 4 hilos rinde de forma predecible; sirve para procesar corpus, documentación o tickets en pipelines ETL donde no hay acelerador disponible.
- Preprocesado para pipelines de NLP en inglés: traducir texto en español a inglés antes de pasarlo a modelos de análisis de sentimiento, clasificación o búsqueda que solo funcionan bien en inglés.
- Traducción en dispositivos de recursos limitados: la reducción de memoria a ~263 MiB en Windows y ~290 MiB en Linux permite desplegarlo en equipos de oficina, mini-PC o contenedores con poca RAM.
- Traducción de subtítulos y contenido audiovisual: la velocidad de 2,3–2,5× sobre el original y la salida determinista facilitan el procesado de transcripciones largas divididas en frases.
- Herramientas de soporte y atención al cliente bilingüe: traducción de mensajes entrantes en español a inglés para agentes o sistemas que operan en inglés, con latencia baja en CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases), BLEU | 27,64 |
| FLORES-200 devtest (1.012 frases), chrF | 58,08 |
| Decodificacion | greedy |
| Aceleracion vs. original (`disable_quant_qdq = 1`) | 2,3–2,5× |
| Memoria tras carga, Linux (modo rapido) | 544 → 290 MiB (-47 %) |
| Memoria tras carga, Windows (modo rapido) | 519 → 263 MiB (-49 %) |
| Memoria tras carga, Linux (defaults ORT) | 290 → 227 MiB (-22 %) |
| Memoria tras carga, Windows (defaults ORT) | 202 → 170 MiB (-15 %) |
| Tokens de salida | idénticos al modelo original |

Entorno de medida: ONNX Runtime 1.31.1, CPU, 4 hilos (Linux; Windows en máquina virtual). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un modelo exclusivamente de traducción.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. Consumo de RAM tras carga de 263–290 MiB en modo rápido y 170–227 MiB con los valores por defecto de ONNX Runtime.
- GPU recomendadas: no disponibles ni necesarias; no se documenta soporte GPU específico.
- Cabe en cualquier equipo consumer: portátiles, mini-PC y contenedores con menos de 512 MiB de RAM libre para el modelo.
- Opciones de despliegue: transformers.js (`@huggingface/transformers`) en JavaScript, onnxruntime + sentencepiece + numpy en Python, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; solo la mejora relativa de 2,3–2,5× frente al modelo original en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/es-en | no disponible | no disponible | es, en | CC BY 4.0 | ONNX cuantizado | Optimizado para CPU; BLEU 27,64 en FLORES-200 |
| Xenova/opus-mt-es-en | no disponible | no disponible | es, en | CC BY 4.0 | ONNX | Modelo base directo; mayor memoria y más lento (2,3–2,5×) |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | es, en | CC BY 4.0 | PyTorch (safetensors/bin) | Modelo original de la Universidad de Helsinki; requiere framework completo |
| Otros pares OptimaMT | no disponible | no disponible | varios pares | CC BY 4.0 | ONNX cuantizado | Misma metodología para 51 pares de idiomas |

No se dispone de datos de benchmarks comparativos con modelos de traducción de mayor tamaño (NLLB, M2M-100) en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce español a inglés; no cubre la dirección inversa ni otros idiomas.
- Al ser una copia del modelo OPUS-MT, hereda sus sesgos y errores: puede fallar en jerga, nombres propios, dominios técnicos especializados y expresiones culturales.
- Riesgo de alucinación bajo pero presente en frases ambiguas o mal segmentadas; la decodificación greedy no permite explorar alternativas.
- Longitud de contexto no documentada; para textos largos conviene dividir en frases, como hace el propio proyecto.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar a los autores originales (Universidad de Helsinki, exportación de Xenova y modificación de OptimaMT).
- El rendimiento publicado se midió en CPU con 4 hilos; en otros entornos las cifras de memoria y velocidad pueden variar.
- La optimización depende de la opción `disable_quant_qdq = 1` de ONNX Runtime; sin ella la mejora es menor (22 % y 15 % de reducción de memoria).
- No es adecuado para tareas generativas, razonamiento, código ni agentes; su único propósito es la traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/es-en
- Colección de los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Repositorio del proyecto: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodológico: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Aplicación OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
- Modelo base ONNX: https://huggingface.co/Xenova/opus-mt-es-en
- Modelo original OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
