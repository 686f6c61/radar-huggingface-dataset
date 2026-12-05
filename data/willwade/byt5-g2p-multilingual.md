# willwade/byt5-g2p-multilingual

## Resumen

Floravox ByT5 multilingual G2P (small, v8) es un modelo de conversión de grafemas a fonemas (G2P) desarrollado por willwade, investigador vinculado al proyecto AACTools y al ecosistema de lexicones abiertos voicegarden. El modelo transforma palabras escritas en su representación fonética en IPA (Alfabeto Fonético Internacional), una pieza esencial en cualquier pipeline de síntesis de voz (TTS) para lenguas cuya ortografía no es fonéticamente transparente. Se apoya en `google/byt5-small`, un transformer encoder-decoder byte-level, y lo afina sobre un corpus de 5,44 millones de pares palabra-pronunciación.

La relevancia de esta versión (v8, publicada el 2 de diciembre de 2026) radica en dos factores: la cobertura de 264 etiquetas de lengua y variedad (frente a las 142 de la versión anterior) y una mejora sustancial en precisión, que pasa del 66,3 % al 86,7 % de coincidencia exacta sobre el mismo conjunto de palabras de evaluación. Con 299,6 millones de parámetros, el modelo ocupa un punto intermedio: es lo bastante pequeño para ejecutarse en CPU mediante exportaciones ONNX (fp32 e int8), pero lo bastante capaz para manejar la variación ortográfica de más de dos centenares de lenguas y acentos.

Al tratarse de un modelo byte-level, no depende de un vocabulario cerrado ni de tokenización subword, lo que le permite procesar cualquier cadena Unicode sin tokens fuera de vocabulario. Esto lo convierte en una herramienta práctica para desarrolladores que construyen sistemas TTS multilingües con voces Piper, entre otros consumidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5) |
| Parametros totales | 299.637.760 (≈300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX), int8 dinámica (ONNX); pesos safetensors en precisión original |
| Idiomas soportados | 264 etiquetas de lengua y variedad (multilingüe) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (raíz), ONNX fp32 (`onnx/`), ONNX int8 (`onnx-int8/`) |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-small`, un T5 adaptado para operar directamente sobre bytes UTF-8 en lugar de tokens subword. La entrada sigue el formato `<lang>: word` (por ejemplo, `<eng-US>: floravox`) y la salida es una secuencia de fonemas IPA separados por espacios. Al ser byte-level, el modelo no requiere un vocabulario específico por lengua y puede representar cualquier carácter, lo que simplifica el soporte de alfabetos diversos. La convención de consumo es concreta: el id de token equivale al byte más 3, se añade EOS a la entrada del encoder y el decoder necesita una máscara causal explícita y un arranque de longitud 2.

El entrenamiento se realizó sobre el corpus de floravox-lexicons (5,44 millones de filas, semilla 7), construido a partir de Wiktionary, WikiPron (CUNY-CL), gruut (rhasspy, cuyas filas de inglés estadounidense provienen de CMUdict) y otros lexicones abiertos. Las familias de palabras se dividieron aleatoriamente en train, validation y test, manteniendo cada palabra fuera de todas las etiquetas de su lengua. Se ejecutaron 245.000 pasos con batch de 64 sobre una única RTX 3090 durante 15,4 horas, conservando el checkpoint del paso 215.000 seleccionado por coincidencia exacta en una muestra de validación con cuota por lengua. El muestreo de lenguas usa la raíz cuadrada de su número de filas, con un límite de 4 pasadas por época y el doble de cuota para los dos lexicones grandes de inglés. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre pares palabra-pronunciación.

## Capacidades

- Conversión de grafemas a fonemas en IPA para 264 etiquetas de lengua y variedad, incluyendo inglés estadounidense, británico, australiano, neozelandés, canadiense, escocés, indio, irlandés, singapurense y sudafricano, además de español de España, portugués de Brasil, mandarín, cantonés, francés, alemán, hindi, ruso, suajili, entre otros.
- Diferenciación de acentos dentro de una misma lengua mediante la etiqueta de variedad (por ejemplo, `eng-US` frente a `eng-UK`).
- Representación de tonos en lenguas tonales: el mandarín usa dígitos para los tonos (por ejemplo, `ʈ͡ʂ ʊ ŋ 1 k u̯ ɔ 2` para 中国).
- Marcado de acento prosódico: en inglés, la marca de acento es un token propio que precede a la vocal acentuada y solo se marca el acento primario; los diptongos son dos tokens.
- Procesamiento byte-level sin tokens fuera de vocabulario, apto para cualquier cadena Unicode.
- Exportación a ONNX (fp32 e int8) para inferencia en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de seq2seq, no un modelo conversacional.

## Casos de uso

- Síntesis de voz multilingüe: el modelo convierte el texto de entrada en fonemas IPA que alimentan voces Piper u otros motores TTS. Su cobertura de 264 etiquetas permite reutilizar un único modelo para decenas de idiomas en lugar de mantener un G2P por lengua.
- Localización de asistentes de voz: al distinguir variantes como `eng-US`, `eng-UK` o `spa-ES`, un mismo producto puede generar pronunciaciones coherentes con el acento del usuario sin cambiar de modelo.
- Accesibilidad y lectores de pantalla: para lenguas con ortografía opaca, la transcripción fonética intermedia mejora la naturalidad de la voz sintetizada y la corrección de pronunciación de nombres propios y términos técnicos.
- Generación de lexicones de pronunciación: el modelo puede producir entradas IPA para palabras nuevas o dominios específicos (nombres de fármacos, topónimos, marcas) que luego se revisan y se incorporan a un lexicón curado.
- Investigación lingüística y fonética computacional: la evaluación por lengua incluida en `eval/` permite comparar la regularidad ortográfica entre lenguas y detectar variedades con datos escasos.
- Despliegue en entornos sin GPU: las exportaciones ONNX fp32 e int8 (esta última con un cuarto del tamaño y solo 0,8 puntos de pérdida en coincidencia exacta) permiten ejecutar el modelo en CPU dentro de servicios de TTS de baja latencia.
- Preprocesamiento en pipelines de datos de voz: normalización de pronunciaciones para alinear transcripciones y audio en la creación de corpus de entrenamiento.

## Benchmarks y rendimiento

Conjunto de test retenido: 127.392 palabras nunca vistas, en familias de palabras excluidas del entrenamiento, sobre 264 lenguas.

| Metrica | Resultado |
|---|---|
| Coincidencia exacta global | 86,1 % |
| Coincidencia exacta excluyendo palabras con vecino cercano en train | 85,2 % |
| Media por lengua | 71,0 % |

Resultados por lengua seleccionada (coincidencia exacta):

| Lengua | Exacto |
|---|---|
| Suajili | 100 % |
| Español | 98,4 % |
| Hindi | 93,8 % |
| Francés | 88,0 % |
| Alemán | 87,7 % |
| Ruso | 76,6 % |
| Portugués | 76,4 % |
| Mandarín | 76,0 % |
| Inglés (UK) | 65,6 % |
| Inglés (US) | 65,3 % |

Comparación con la versión publicada anterior sobre las mismas 46.763 palabras de test con idéntica pronunciación:

| Metrica | Anterior | v8 |
|---|---|---|
| Exacto global | 66,3 % | 86,7 % |
| 27 lenguas con 200-1.000 palabras | 52,3 % | 81,4 % |
| Inglés estadounidense (2.767 palabras) | 64,7 % | 70,1 % |
| Inglés británico (606 palabras, fonos) | 52,1 % | 60,2 % |

En la comparación por lengua, 89 lenguas mejoran y 33 empeoran; 42 superan a la versión anterior más allá de dos errores estándar. Las exportaciones ONNX se comprobaron sobre mil filas de test: el ONNX fp32 obtiene 84,4 % y el int8 dinámico 83,6 %, frente al 86,1 % del modelo completo.

## Requisitos de hardware

- Inferencia en fp32 con safetensors: aproximadamente 1,2 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) y en CPU.
- Exportación ONNX int8: un cuarto del tamaño del ONNX fp32, apta para servidores CPU y dispositivos con memoria limitada.
- Entrenamiento: una única RTX 3090 durante 15,4 horas para 245.000 pasos con batch de 64; no requiere hardware de gama alta.
- Despliegue: transformers (probado en versiones 4.51 a 4.57 y 5.23), onnxruntime para las exportaciones ONNX, y compatible con text-generation-inference y endpoints según los tags del repositorio. No se documenta soporte específico de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura | Licencia | Formato |
|---|---|---|---|---|---|
| willwade/byt5-g2p-multilingual (v8) | ≈300M | no disponible | 264 etiquetas de lengua/variedad | CC BY-SA 4.0 | safetensors, ONNX fp32/int8 |
| Versión anterior (tag `v3-published`, mismo repo) | ≈300M | no disponible | 142 etiquetas según su model card | CC BY-SA 4.0 | safetensors |
| google/byt5-small (modelo base) | ≈300M | no disponible | multilingüe general, sin G2P | Apache 2.0 | safetensors |

No se dispone en la información proporcionada de datos de benchmarks de otros modelos G2P comparables (por ejemplo, modelos especializados de WikiPron o de gruut) que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- La métrica de coincidencia exacta exige igualdad de palabra completa: un solo fonema erróneo cuenta como fallo, por lo que las cifras subestiman la cercanía habitual de la salida.
- Las lenguas con solo unos cientos de filas de entrenamiento obtienen resultados muy inferiores a las que tienen miles; el desglose por lengua está en `eval/`.
- El bengalí (Daca) y otras variedades pequeñas rinden peor que en datos intermedios no publicados.
- El inglés estadounidense y el británico son los puntos débiles relativos (65,3 % y 65,6 % de coincidencia exacta), pese a disponer de muchos datos, por la irregularidad ortográfica del inglés.
- La notación fonética cambió respecto a la versión anterior: en inglés la marca de acento es un token propio que precede a la vocal, solo se marca el acento primario y los diptongos son dos tokens. Los consumidores que separaban por espacios y trataban `ˈx` como un símbolo único deben adaptar su código.
- El mandarín usa dígitos para los tonos en lugar de superíndices, otro cambio de formato respecto a versiones previas.
- Licencia CC BY-SA 4.0: el uso comercial está permitido, pero impone obligaciones de atribución (Wiktionary, WikiPron/CUNY-CL, gruut/rhasspy y Google byt5-small) y de compartir bajo la misma licencia las obras derivadas.
- No es un modelo conversacional: no soporta tool calling, agentes ni razonamiento multi-paso; usarlo fuera de la tarea G2P producirá resultados sin garantías.
- No se documentan sesgos sociales específicos, pero al derivar de lexicones comunitarios puede heredar sesgos de cobertura y de representación entre lenguas y variedades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willwade/byt5-g2p-multilingual
- Repositorio de lexicones: https://github.com/AACTools/voicegarden-lexicons
- Script de referencia ONNX: https://github.com/AACTools/voicegarden-lexicons/blob/main/scripts/train_byt5/onnx_reference.py
- Código y comparativas de entrenamiento: https://github.com/AACTools/floravox-training
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset WikiPron: https://huggingface.co/datasets/CUNY-CL/wikipron
- Dataset gruut: https://huggingface.co/datasets/rhasspy/gruut
- Dataset floravox-lexicons: https://huggingface.co/datasets/willwade/floravox-lexicons
