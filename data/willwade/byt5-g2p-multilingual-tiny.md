# willwade/byt5-g2p-multilingual-tiny

## Resumen

Floravox ByT5 multilingual G2P (tiny, v8) es un modelo de conversión de grafemas a fonemas (G2P) desarrollado por willwade dentro del proyecto Floravox, orientado a síntesis de voz y accesibilidad. Su función es transformar una palabra escrita en su transcripción fonética en AFI (IPA), aceptando la etiqueta de idioma o variedad como prefijo de entrada (`<lang>: palabra`). Está construido sobre la arquitectura ByT5 de Google, en su variante tiny (256 de anchura, 12 capas de encoder y 4 de decoder), con 17,9 millones de parámetros totales.

La relevancia del modelo reside en su cobertura: 264 etiquetas de idioma y variedad, entrenadas desde cero sobre 5,44 millones de filas procedentes de Wiktionary, gruut y otros lexicones abiertos del repositorio floravox-lexicons. Con un peso de 72 MB en safetensors y una versión int8 de 19 MB, está pensado para ejecutarse en dispositivos móviles y entornos con recursos muy limitados, algo poco habitual en G2P multilingüe.

Esta es la versión v8, publicada el 2 de diciembre de 2026, que sustituye a la anterior conservada en la etiqueta `v3-published`. La model card reporta una mejora sustancial frente a la tiny previa en palabras idénticas: del 65,7 % al 82,0 % de coincidencia exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ByT5 (T5 sin tokenizador, operando sobre bytes) |
| Parametros totales | 17.934.080 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (ONNX) e int8 dinamica (ONNX); safetensors en el repositorio |
| Idiomas soportados | Multilingue: 264 etiquetas de idioma y variedad |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX fp32, ONNX int8 |

## Arquitectura y entrenamiento

El modelo es un ByT5 en forma tiny: encoder de 12 capas y decoder de 4, con anchura de 256. ByT5 elimina el tokenizador y trabaja directamente sobre bytes, de modo que la convención de consumo es token id = byte + 3, con EOS añadido a la entrada del encoder y una máscara causal explícita más un arranque de longitud 2 en el decoder, según se detalla en `onnx_reference.py`. La entrada sigue el formato `<lang>: palabra` y la salida es una secuencia de fonemas AFI separados por espacios.

El entrenamiento se realizó desde cero (no fine-tuning) sobre el corpus de floravox-lexicons: 5,44 millones de filas con semilla 7, manteniendo familias de palabras fuera del conjunto de entrenamiento. Se completaron tres épocas (254.823 pasos con batch de 64) y se conservó el checkpoint del paso 240.000, seleccionado por coincidencia exacta en una muestra de validación con representación de todos los idiomas. El coste fue de 8,9 horas en una única RTX 3090. No se menciona RLHF ni DPO; el objetivo es puramente supervisado sobre pronunciaciones de lexicones.

## Capacidades

- Conversión de grafemas a fonemas en AFI para 264 etiquetas de idioma y variedad, con el idioma indicado como prefijo.
- Manejo de alfabetos no latinos, incluidos devanagari, cirílico y otros, al operar sobre bytes.
- Diferenciación por acento en inglés (US y UK), con notación de acento primario propia.
- Salida con marcas de acento primario como token independiente y diptongos en dos tokens; los tonos del mandarín se representan con dígitos.
- Ejecución en CPU mediante ONNX e int8, apta para dispositivos móviles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de traducción secuencia a secuencia.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Síntesis de voz en el dispositivo: el modelo convierte texto a fonemas antes de un sintetizador como Piper, y su versión int8 de 19 MB permite integrarlo en aplicaciones móviles sin conexión.
- Lectores de pantalla y herramientas de accesibilidad: la transcripción fonética de palabras desconocidas mejora la pronunciación en sistemas TTS que de otro modo deletrearían o malinterpretarían términos.
- Preprocesado para pipelines TTS multilingües: con 264 etiquetas, un único modelo sustituye a varios lexicones o modelos G2P por idioma, simplificando el mantenimiento.
- Diccionarios de pronunciación automáticos: generación de entradas AFI para palabras ausentes en lexicones, útil en proyectos de documentación lingüística.
- Investigación fonética y lingüística computacional: obtención rápida de transcripciones aproximadas para corpus de idiomas con pocos recursos, con la tabla por idioma de `eval/` como referencia de fiabilidad.
- Aplicaciones educativas de aprendizaje de idiomas: mostrar la pronunciación AFI de vocabulario nuevo en tiempo real en un dispositivo de bajo coste.
- Prototipado en CPU sin GPU: la exportación ONNX fp32 o int8 permite desplegar el modelo en servidores sin acelerador, con una pérdida mínima reportada (79,2 % y 79,4 % frente al 81,1 % del modelo completo en las mismas filas).

## Benchmarks y rendimiento

Conjunto de test retenido: 127.392 palabras nunca vistas, en familias de palabras excluidas del entrenamiento, 264 idiomas.

| Metrica | Resultado |
|---|---|
| Coincidencia exacta global (tiny v8) | 81,1 % |
| Media por idioma | 65,8 % |
| Coincidencia exacta (small v8, referencia) | 86,1 % |
| ONNX fp32 (1.000 filas) | 79,2 % |
| ONNX int8 (1.000 filas) | 79,4 % |

Resultados por idioma seleccionados:

| Idioma | Exacto |
|---|---|
| Swahili | 99,9 % |
| Espanol | 98,1 % |
| Hindi | 93,6 % |
| Frances | 86,1 % |
| Aleman | 81,4 % |
| Ruso | 66,4 % |
| Ingles (US) | 55,7 % |
| Ingles (UK) | 54,5 % |

Comparación con la tiny publicada anteriormente sobre 46.763 palabras idénticas con la misma pronunciación:

| Metrica | Anterior | v8 |
|---|---|---|
| Exacto global | 65,7 % | 82,0 % |
| Idiomas con 200-1.000 palabras | 51,0 % | 75,3 % |
| 9 idiomas mayores | 71,7 % | 86,9 % |
| Ingles americano (2.767 palabras) | 61,4 % | 60,4 % |
| Ingles britanico (606 palabras) | 48,3 % | 51,3 % |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para inferencia; el modelo pesa 72 MB en safetensors y 73 MB en ONNX fp32.
- Versión int8: 19 MB, ejecutable en CPU y en dispositivos móviles sin GPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en una RTX 3090, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor, con `onnx_reference.py`), transformers con `AutoTokenizer.from_pretrained` (probado en versiones 4.51 a 4.57 y 5.23), y text-generation-inference según las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Exacto en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willwade/byt5-g2p-multilingual-tiny (v8) | 17,9 M | 264 etiquetas | 81,1 % | CC BY-SA 4.0 | Hugging Face, 187 descargas |
| Floravox ByT5 small v8 (mismo autor) | No disponible | No disponible | 86,1 % | No disponible | Referenciado en la model card |
| Tiny G2P previa (v3-published) | No disponible | 142 etiquetas segun su card | 65,7 % en palabras comunes | No disponible | Etiqueta del mismo repositorio |

No se dispone de datos de otros modelos G2P comparables (por ejemplo, eSpeak o modelos G2P de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada por el tamaño: el propio autor advierte que el modelo adivina más de lo que lee; incluso palabras comunes fallan, como *colour*, con vocal incorrecta en ambos acentos.
- El inglés es el punto débil: 55,7 % (US) y 54,5 % (UK) de coincidencia exacta, frente a más del 98 % en español o el 99,9 % en suajili.
- Muchos idiomas minoritarios rinden algo por debajo de la tiny anterior, aunque los idiomas medianos y grandes mejoran notablemente.
- La coincidencia exacta exige igualdad de palabra completa, por lo que un solo fonema erróneo invalida el resultado; la métrica es estricta.
- Cambio de notación respecto a versiones previas: el acento es un token propio situado antes de la vocal, solo se marca el acento primario, los diptongos son dos tokens y los tonos del mandarín son dígitos. Los consumidores que dividan por espacios y traten `ˈx` como un símbolo necesitan adaptación.
- Licencia CC BY-SA 4.0 con share-alike heredado de Wiktionary y WikiPron: el uso comercial exige cumplir las condiciones de atribución y compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinación fonética en palabras fuera de distribución o en idiomas con pocos datos.
- Longitud de contexto no documentada; no es un modelo para textos largos ni generación libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willwade/byt5-g2p-multilingual-tiny
- Repositorio de lexicones y código de entrenamiento: https://github.com/AACTools/voicegarden-lexicons
- Script de referencia ONNX: https://github.com/AACTools/voicegarden-lexicons/blob/main/scripts/train_byt5/onnx_reference.py
- Código de entrenamiento: https://github.com/AACTools/voicegarden-lexicons/tree/main/scripts/train_byt5
- Repositorio de entrenamiento y comparativas: https://github.com/AACTools/floravox-training
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset WikiPron: https://huggingface.co/datasets/CUNY-CL/wikipron
- Dataset gruut: https://huggingface.co/datasets/rhasspy/gruut
- Dataset de lexicones Floravox: https://huggingface.co/datasets/willwade/floravox-lexicons
