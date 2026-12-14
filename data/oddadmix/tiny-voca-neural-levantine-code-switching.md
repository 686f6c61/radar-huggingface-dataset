# oddadmix/tiny-voca-neural-levantine-code-switching

## Resumen

tiny-voca-neural-levantine-code-switching es un modelo de síntesis de voz (text-to-speech) de muy pequeño tamaño —5,73 millones de parámetros— desarrollado por oddadmix para árabe levantino (mezcla de sirio, libanés, jordano y palestino) con inserción de palabras en inglés o francés, el fenómeno conocido como code-switching. Resuelve un problema concreto y poco cubierto: la mayoría de los sistemas TTS para árabe asumen árabe estándar moderno y monolingüe, mientras que en el Levante real se habla con préstamos léxicos del inglés y el francés dentro de la misma frase. El modelo reproduce ese registro con dos voces, femenina (`lv_female`) y masculina (`lv_male`).

La arquitectura, denominada tiny-voca-neural, parte del modelo acústico tiny-voca de Muhammed Nazeem y sustituye el sintetizador fuente-filtro original por un pequeño generador neuronal de sonido. Se entrenó desde cero, sin pesos preentrenados, sobre 73 horas de voz sintética generada con modelos de código cerrado (dos voces sintéticas), y el conjunto de datos no está publicado por el momento. Su rasgo más llamativo en términos de ingeniería es la eficiencia: aproximadamente 88 veces tiempo real en un solo hilo de CPU, lo que lo hace viable en entornos sin GPU.

El modelo es relevante para quien necesite TTS dialectal árabe con code-switching en producción de bajo coste, aunque con las cautelas propias de un modelo entrenado sobre datos sintéticos y con un front-end fonético que depende de varias herramientas externas (CATT, dizione, eSpeak NG). La licencia Apache-2.0 y el formato ONNX facilitan su integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca-neural (modelo acústico tiny-voca + generador neuronal de sonido en lugar del sintetizador fuente-filtro) |
| Parametros totales | 5,73 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe levantino (ar/apc/ajp), inglés (en), francés (fr), con code-switching intra-frase |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch y ONNX (según tags y librería declarada) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca-neural: conserva el modelo acústico de tiny-voca y reemplaza el sintetizador fuente-filtro por un generador neuronal de sonido de pequeño tamaño. Se entrenó desde cero, sin reutilizar pesos de tiny-voca, sobre 73 horas de habla sintética correspondiente a dos voces sintéticas, tras verificaciones de alineación. Tanto el audio como los textos de entrenamiento se generaron con modelos de código cerrado y el dataset no se publica actualmente.

El front-end es una pieza central del diseño. Los tramos en levantino se vocalizan con CATT (Apache-2.0, ONNX) y luego se aplican reglas de pronunciación árabe con una capa levantina específica: ausencia de desinencias de caso, ق como oclusión glotal en palabras cotidianas (mantenida como q en registro formal), ج como ʒ, ث/ذ/ظ como s/z/zˤ, ة final como e (a tras guturales y enfáticas), los sufijos -o y -ak/-ik, y un léxico de unas 200 palabras levantinas frecuentes (شو، هيك، كتير، هلق، منيح، بدي). Los tramos en inglés usan dizione (Apache-2.0), el fonemizador inglés de tiny-voca; los tramos en francés usan eSpeak NG en francés (GPL-3.0) a través del wheel `espeakng-loader` con el directorio `espeak-ng-data/` incluido, más un `fr_lexicon.jsonl` con los fonemas exactos de cada tramo francés del corpus de entrenamiento. Todo el sistema comparte un inventario de 100 símbolos que cubre fonemas árabes (con e, o, zˤ) y los ingleses y franceses.

## Capacidades

- Síntesis de voz en árabe levantino (sirio, libanés, jordano, palestino) con dos voces: `lv_female` y `lv_male`.
- Code-switching intra-frase árabe-inglés y árabe-francés: acepta palabras en alfabeto latino dentro de texto árabe, con el artículo árabe escrito como `الـ` (por ejemplo, `الـ meeting`, `بالـ email`).
- Detección automática de francés: una frase se lee en francés si alguno de sus términos latinos es reconociblemente francés (acento, elisión como `l'` o `d'`, o palabra funcional como `la`, `le`, `les`, `de`, `pour`); en caso contrario, los términos latinos se leen como inglés.
- Lectura de números en árabe, salvo dentro de nombres latinos (por ejemplo, `iPhone 15`).
- Entrada en árabe con o sin signos vocálicos (harakat).
- Inferencia en CPU: aproximadamente 88 veces tiempo real en un solo hilo.
- Exportación a ONNX además de PyTorch.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo TTS, no un LLM.

## Casos de uso

- Atención al cliente automatizada en el Levante: el modelo puede sintetizar respuestas que mezclan árabe levantino con términos técnicos en inglés (`order`, `tracking number`, `WhatsApp`) tal como aparecen en las muestras del autor, encajando en el registro real del cliente sin sonar a árabe estándar.
- Anuncios y notificaciones transaccionales: avisos de pedido, recordatorios de reunión o alertas con vocabulario laboral en inglés (`الـ meeting تبع الـ team بكرا على Zoom`) se pueden generar por lotes en CPU a bajo coste gracias al rendimiento de 88× tiempo real.
- Asistentes de voz embebidos en dispositivos sin GPU: al ejecutarse en un solo hilo de CPU con pesos ligeros (repo de 0,1 GB), es apto para cajas, routers o hardware de bajo consumo con soporte ONNX.
- Localización de contenidos para el Levante: doblaje de material formativo o corporativo que en el original mezcla francés e inglés, aprovechando la detección automática de tramos franceses y el léxico `fr_lexicon.jsonl`.
- Accesibilidad y lectura en voz alta: conversión de texto levantino con préstamos latinos a voz para personas con discapacidad visual o para consumo en movilidad, con dos voces seleccionables.
- Investigación en TTS dialectal y code-switching: al ser entrenado desde cero y con arquitectura y código base públicos (tiny-voca), sirve como referencia reproducible para experimentos con otros dialectos, como los modelos hermanos saudí y marroquí del mismo autor.
- Pruebas de concepto y demos interactivas: el tamaño reducido y la licencia Apache-2.0 permiten desplegarlo en un Space de Hugging Face o en un contenedor modesto sin coste de GPU.

## Benchmarks y rendimiento

El autor evalúa transcribiendo la salida con Jais-ASR (ajuste de dialecto sirio, modo code-switching) y comparando con el texto; los textos de test no se vieron en entrenamiento. Se compara con la variante fuente-filtro (mismo modelo acústico con el sintetizador original de tiny-voca) y con grabaciones de las voces de entrenamiento.

| Conjunto | Voz | Error de palabra | Fuente-filtro | Grabaciones | Error de fonema | Fuente-filtro | Grabaciones | Palabras latinas oídas | Fuente-filtro | Grabaciones |
|---|---|---|---|---|---|---|---|---|---|---|
| test (50 por voz) | masculina | 17,9% | 15,3% | 14,7% | 0,112 | 0,101 | 0,097 | 63,3% | 68,2% | 68,6% |
| test (50 por voz) | femenina | 14,4% | 14,5% | 13,5% | 0,084 | 0,086 | 0,089 | 69,7% | 67,8% | 69,5% |
| validation (50 por voz) | masculina | 19,0% | 18,7% | 17,9% | 0,107 | 0,110 | 0,105 | 58,0% | 59,0% | 58,7% |
| validation (50 por voz) | femenina | 14,7% | 14,3% | 16,7% | 0,083 | 0,081 | 0,085 | 57,1% | 59,0% | 52,5% |

Por tipo de texto (validation + test juntos):

| Texto | Voz | Clips | Error de palabra | Fuente-filtro | Grabaciones |
|---|---|---|---|---|---|
| Levantino + inglés | masculina | 54 | 17,0% | 15,8% | 14,7% |
| Levantino + inglés | femenina | 56 | 13,9% | 13,5% | 14,1% |
| Levantino + francés | masculina | 24 | 30,0% | 27,7% | 28,3% |
| Levantino + francés | femenina | 22 | 22,3% | 23,4% | 25,4% |

Los datos por tipo de texto se cortan en la información disponible; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo está diseñado para CPU (repo de 0,1 GB) y puede ejecutarse en un solo hilo.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna sirve si se desea acelerar, pero no es el objetivo del diseño.
- Cabe en cualquier GPU de consumo, incluida la gama integrada; también en CPU de un solo núcleo.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, y el Space de demostración del autor en Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un TTS de este tipo).
- Latencia y throughput: aproximadamente 88× tiempo real en un solo hilo de CPU, según el autor.
- Dependencias del front-end: CATT (ONNX), dizione y eSpeak NG con `espeakng-loader` y `espeak-ng-data/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Code-switching | Licencia | Despliegue CPU |
|---|---|---|---|---|---|
| tiny-voca-neural-levantine-code-switching | 5,73 M | levantino, inglés, francés | Sí (intra-frase) | Apache-2.0 | Sí (88× tiempo real) |
| tiny-voca (n4ze3m) | no disponible | no disponible | no disponible | Apache-2.0 | Sí |
| tiny-voca-neural-saudi-code-switching (oddadmix) | no disponible | saudí, inglés/francés | Sí | Apache-2.0 | Sí |
| tiny-voca-neural-moroccan-code-switching (oddadmix) | no disponible | marroquí, inglés/francés | Sí | Apache-2.0 | Sí |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, idiomas, licencia y modo de despliegue.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre 73 horas de habla sintética de dos voces generadas con modelos de código cerrado: la naturalidad y la cobertura fonética quedan acotadas a ese material, y el dataset no se publica.
- El error de palabra es sensiblemente mayor en textos con francés (30,0% en voz masculina, 22,3% en femenina) que en textos con inglés (17,0% y 13,9%), lo que indica un rendimiento desigual según el idioma incrustado.
- La proporción de palabras latinas correctamente oídas ronda el 57-70%, de modo que la fidelidad del code-switching es parcial y puede degradar nombres propios o términos técnicos.
- La detección de francés es heurística (acentos, elisiones, palabras funcionales): frases ambiguas pueden leerse en el idioma equivocado.
- Dependencia de eSpeak NG (GPL-3.0) para el francés y de CATT y dizione (Apache-2.0) para el front-end; conviene revisar la compatibilidad de licencias en la distribución final.
- No hay información publicada sobre sesgos de género, edad o registro más allá de las dos voces disponibles; la cobertura dialectal se limita al levantino y no cubre árabe estándar formal.
- Riesgo de alucinación fonética en palabras fuera del léxico levantino de 200 entradas o en números y siglas no contemplados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no documenta garantías ni evaluación en producción; se recomienda validación propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-neural-levantine-code-switching
- Demo (Space): https://huggingface.co/spaces/oddadmix/tiny-voca-neural-levantine-code-switching
- Modelo hermano saudí: https://huggingface.co/oddadmix/tiny-voca-neural-saudi-code-switching
- Modelo hermano marroquí: https://huggingface.co/oddadmix/tiny-voca-neural-moroccan-code-switching
- tiny-voca original: https://huggingface.co/n4ze3m/tiny-voca
- Código de tiny-voca: https://github.com/n4ze3m/tiny-voca
- CATT: https://github.com/abjadai/catt
- dizione: https://github.com/n4ze3m/dizione
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- Jais-ASR: https://huggingface.co/IFM/Jais-ASR
