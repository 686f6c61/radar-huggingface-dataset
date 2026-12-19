# rahul-0405/indic-asr-language-id

## Resumen

Indic ASR Language ID es un clasificador de identificación de idioma diseñado específicamente para transcripciones de ASR (reconocimiento automático del habla) en el contexto de tráfico de voz y llamadas en la India. Lo desarrolla el usuario rahul-0405 y aborda un problema concreto: los motores de speech-to-text pueden transcribir cualquier idioma en cualquier alfabeto (hindi en letras latinas, inglés en devanagari, tamil mezclado con inglés), lo que complica el enrutamiento posterior del texto. El modelo devuelve la etiqueta del idioma hablado junto con el alfabeto en que está escrito.

Técnicamente no es una red neuronal profunda: son once modelos ONNX pequeños (fragmentos de 1 a 4 caracteres, TF-IDF y regresión logística), uno por alfabeto, detrás de un enrutamiento basado en reglas. El coste es de aproximadamente 0,1 ms por texto en un núcleo de CPU, sin necesidad de GPU. El repositorio ocupa 0,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TF-IDF con hashing (MurmurHash3) + regresión logística, enrutamiento por reglas por alfabeto; 11 modelos ONNX independientes |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (diseñado para una línea de transcripción; se recomienda unir las intervenciones de un mismo hablante) |
| Tipos de cuantización | no aplica (modelos ONNX de regresión logística; no se documentan cuantizaciones) |
| Idiomas soportados | 26 idiomas en su alfabeto habitual (en, hi, bn, mr, gu, pa, ta, te, kn, ml, or, as, ur, ne, ar, fa, es, fr, de, pt, ru, zh, ja, ko, id, tr), 11 idiomas indios en alfabeto latino (hi-Latn, bn-Latn, mr-Latn, gu-Latn, pa-Latn, ta-Latn, te-Latn, kn-Latn, ml-Latn, or-Latn, as-Latn) y 9 variantes de inglés en alfabeto índico (en-Deva, en-Beng, en-Guru, en-Gujr, en-Orya, en-Taml, en-Telu, en-Knda, en-Mlym) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (opset 18, IR version 9; requiere ONNX Runtime 1.16 o superior) |

## Arquitectura y entrenamiento

El sistema combina reglas deterministas y clasificadores lineales. El pipeline tiene cinco pasos: limpieza del texto (minúsculas, eliminación de URLs, dígitos, puntuación, emojis y muletillas como "uh" o "hmm"); selección de alfabeto (el latino pierde frente a cualquier otro alfabeto que represente al menos el 25 % de las palabras, porque los préstamos ingleses dentro de hindi o tamil son frecuentes y no al revés); reglas para textos compuestos solo por palabras compartidas entre idiomas indios; clasificación con un modelo ONNX por alfabeto (latino con 18 etiquetas más `other`, devanagari con hindi, marathi, nepalí e inglés, bengalí con bengalí, asamés e inglés, árabe con urdú, árabe y persa, y un modelo por cada alfabeto índico restante); y decisión final con umbral de confianza de 0,8, devolviendo `und` cuando no hay evidencia suficiente.

La vectorización se hace fuera del grafo ONNX: fragmentos `char_wb` de 1 a 4 caracteres sobre palabras con un espacio a cada lado, hashing MurmurHash3 (x86, 32 bits, semilla 0) con 1 048 576 slots, y entradas `indices` (int64) y `counts` (float32) por lote. Los datasets citados en la model card son wikimedia/wikipedia, ai4bharat/IndicVoices, ai4bharat/Aksharantar, WillHeld/hinglish_top, findnitai/english-to-hinglish, festvox/cmu_hinglish_dog y AmazonScience/massive. No se documenta el número de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO (no aplica a un clasificador lineal).

## Capacidades

- Identificación del idioma hablado en transcripciones de ASR, incluyendo la distinción entre idioma y alfabeto de escritura.
- Detección de romanización: distingue hindi, urdú y otros idiomas indios escritos en letras latinas (`hi-Latn`, `ta-Latn`, etc.).
- Detección de inglés escrito en alfabeto índico (`en-Deva`, `en-Beng`, `en-Taml`, etc.).
- Detección de code-mixing: devuelve `code_mixed` y `mixed_with` cuando el texto mezcla inglés con un idioma indio romanizado.
- Clasificación por lotes mediante `classify_batch` y salida detallada con `classify_details` (etiqueta, confianza, alfabeto ISO 15924, método de decisión, tres mejores candidatos).
- Abstención controlada: devuelve `und` en textos demasiado cortos o con poca confianza, y `other` para idiomas fuera de la lista.
- Inferencia en CPU sin GPU, con latencia de aproximadamente 0,1 ms por texto en un núcleo.
- No soporta generación de texto, razonamiento, tool calling ni visión; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de llamadas en centros de atención al cliente en la India: tras el ASR, el clasificador identifica el idioma y el alfabeto de cada intervención para dirigir la conversación al agente o al flujo automatizado adecuado, incluso cuando el motor transcribe hindi en letras latinas.
- Normalización de transcripciones multilingües: detectar etiquetas como `hi-Latn` o `en-Deva` permite aplicar la transliteración o el modelo de lenguaje correcto en la siguiente etapa del pipeline.
- Análisis de calidad de ASR: comparar el idioma detectado con el idioma esperado por el sistema para señalar fallos de transcripción o confusiones de alfabeto.
- Agrupación de conversaciones por idioma en corpus de voz: clasificar por lotes miles de transcripciones de IndicVoices o de tráfico propio para construir subconjuntos por idioma y alfabeto.
- Detección de code-mixing en habla espontánea: la salida `code_mixed` y `mixed_with` permite medir la proporción de mezcla inglés-hindi o inglés-tamil en un corpus, útil para estudios sociolingüísticos o para ajustar modelos posteriores.
- Filtrado previo en pipelines de moderación o búsqueda: descartar o etiquetar textos en idiomas no soportados (`other`) y abstenerse (`und`) en fragmentos ambiguos antes de invocar modelos más costosos.
- Clasificación por hablante: unir todas las intervenciones de un mismo hablante separadas por espacios mejora la precisión frente a clasificar líneas cortas aisladas, según recomienda la propia model card.

## Benchmarks y rendimiento

| Prueba | Precisión | Porcentaje respondido |
|---|---|---|
| FLORES-200, frases completas, 27 etiquetas | 99,98 % o más | 99,2 % o más |
| Habla espontánea, 13 idiomas indios (hablantes reservados de IndicVoices, 51 293 enunciados) | 99,4-100 % | 90-100 % |

La model card indica que las métricas se calculan solo sobre datos reservados nunca usados en entrenamiento. La precisión mide la proporción de respuestas correctas entre las emitidas, y "respondido" la proporción que no se devuelve como `und`. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es exclusivamente en CPU con ONNX Runtime.
- GPU recomendadas: ninguna; no se requiere GPU.
- Cabe en cualquier CPU consumer; el coste es de aproximadamente 0,1 ms por texto en un núcleo.
- Opciones de despliegue: ONNX Runtime (versión 1.16 o superior, opset 18, IR version 9) a través de `language_classifier.py` con `backend="onnx"`; también se puede portar la vectorización (fragmentos `char_wb` y hashing MurmurHash3) a otro lenguaje y ejecutar los ficheros `models/
