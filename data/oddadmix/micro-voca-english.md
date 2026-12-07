# oddadmix/micro-voca-english

## Resumen

micro-voca-english es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por oddadmix, entrenado desde cero y con solo 2.289.163 parámetros. Genera audio a 24 kHz a partir de texto y ofrece ocho voces en cuatro estilos de locución (assistant, news, story y promo, con una voz femenina y una masculina por estilo). Es la variante intermedia de una familia de tres tamaños (nano, micro y full) construida sobre la arquitectura y el código de entrenamiento de tiny-voca, de Muhammed Nazeem, ambos bajo licencia Apache-2.0.

El modelo resuelve un problema muy concreto: síntesis de voz de calidad razonable en CPU, sin GPU y sin vocoder neuronal independiente. Según la model card, alcanza unas 370 veces el tiempo real en cuatro hilos de CPU con el runtime ONNX, lo que lo hace apto para dispositivos de bajos recursos, aplicaciones de escritorio y entornos embebidos donde no cabe un modelo TTS de cientos de millones de parámetros.

Su relevancia actual radica en la relación calidad/tamaño: con menos de 2,3 millones de parámetros reporta un UTMOS de 4,53 y un WER medio de 0,70% en los conjuntos de evaluación del Open TTS Leaderboard (voz a000), cifras próximas a las de su hermano mayor de 4,54 millones. El repositorio pesa prácticamente nada (0,0 GB declarados) y distribuye pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de predicción de duraciones, pausas, tono, sonoridad y energía con sintetizador fuente-filtro (sin vocoder neuronal); basada en la arquitectura tiny-voca con capas más estrechas |
| Parametros totales | 2.289.163 (9 MB en PyTorch, 12,4 MB en ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (runtime onnxruntime) |

Anchuras de la red: 128 canales, 512 en la capa feed-forward y 96 en el predictor. Frecuencia de muestreo de salida: 24 kHz.

## Arquitectura y entrenamiento

El pipeline replica el de tiny-voca. El texto pasa primero por dizione, un fonemizador que combina un léxico derivado de CMUdict, un pequeño modelo neuronal G2P para palabras desconocidas, un modelo de homógrafos y reglas para números, fechas, importes monetarios y abreviaturas. Después, la red predice duraciones, pausas, tono (pitch), sonoridad (voicing) y energía, y un sintetizador fuente-filtro genera la forma de onda. No hay vocoder neuronal separado, lo que explica en buena medida el reducido tamaño del modelo y su velocidad en CPU.

El modelo se entrenó desde cero sobre voces nuevas: no se reutilizaron pesos de tiny-voca, solo su arquitectura, su código de entrenamiento y su fonemizador (todos Apache-2.0). La model card no detalla el número de tokens de audio, la composición del corpus ni si hubo ajuste por RLHF o DPO; esos datos figuran como no disponibles. La innovación destacable es precisamente la eficiencia: con anchuras de 128/512/96 logra métricas de inteligibilidad y naturalidad muy cercanas a las de la variante de 4,54 millones de parámetros.

## Capacidades

- Síntesis de voz en inglés a 24 kHz a partir de texto plano.
- Ocho voces predefinidas: a000 (assistant, femenina), am6 (assistant, masculina), nf2 (news, femenina), nm2 (news, masculina), sf1 (story, femenina), sm3 (story, masculina), pf4 (promo, femenina) y pm2 (promo, masculina).
- Cuatro estilos de locución diferenciados por voz, no seleccionables de forma independiente del hablante.
- Normalización lingüística integrada: números, fechas, moneda, abreviaturas y homógrafos mediante el fonemizador dizione.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Inferencia muy rápida: aproximadamente 370 veces el tiempo real en cuatro hilos de CPU.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo TTS.
- Sin capacidades de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones de escritorio: el modelo cabe en 12,4 MB en ONNX y sintetiza frases cortas en milisegundos en CPU, por lo que puede generar avisos en tiempo real sin cargar un servicio externo.
- Asistentes de voz locales y offline: con 370 veces el tiempo real en cuatro hilos, permite conversación por turnos con latencia baja en portátiles y mini-PC sin GPU, usando la voz assistant (a000 o am6).
- Accesibilidad y lectores de pantalla: la ventana de contexto no aplica, pero el modelo procesa texto arbitrariamente largo por fragmentos y ofrece estilos neutros adecuados para lectura prolongada.
- Síntesis de boletines y resúmenes de noticias: las voces news (nf2, nm2) están entrenadas para ese registro, lo que encaja en podcasts automáticos o resúmenes diarios generados por un LLM y locutados por el modelo.
- Audiolibros y contenido narrativo ligero: las voces story (sf1, sm3) permiten narrar cuentos y textos infantiles con un tono adecuado, integrables en pipelines de generación de contenido.
- Anuncios y promociones: las voces promo (pf4, pm2) sirven para cuñas publicitarias o mensajes comerciales generados dinámicamente en comercio electrónico.
- Pruebas y prototipado de interfaces de voz: al ser un modelo entrenado desde cero, pequeño y con licencia permisiva, es útil para validar productos de voz antes de invertir en modelos mayores.
- Despliegue en dispositivos embebidos y edge: el tamaño reducido y la dependencia exclusiva de ONNX Runtime facilitan su integración en Raspberry Pi y equipos similares.

## Benchmarks y rendimiento

Resultados reportados en la model card. La comparación con tiny-voca-english y nano-voca-english usa los mismos conjuntos y procedimiento.

| Metrica | micro-voca-english | tiny-voca-english | nano-voca-english |
|---|---|---|---|
| Parametros | 2.289.163 | 4.539.595 | 1.157.803 |
| Velocidad en CPU, 4 hilos (ONNX) | ~370x tiempo real | ~322x tiempo real | ~407x tiempo real |
| CER validacion / test / frases nuevas | 1,9% / 1,4% / 0,7% | 1,9% / 1,5% / 0,4% | 1,9% / 1,5% / 0,2% |
| WER medio en conjuntos del Open TTS Leaderboard (voz a000) | 0,70% | 0,66% | 0,82% |
| UTMOS (voz a000) | 4,53 | 4,55 | 4,53 |
| DNSMOS P.808 (40 muestras) | 3,88 | 3,88 | 3,89 |

CER por voz en frases retenidas (validación, test, frases nuevas), con el CER de las grabaciones originales entre paréntesis:

| Voz | Validacion | Test | Frases nuevas |
|---|---|---|---|
| a000 assistant F | 2,7% (2,7%) | 4,5% (4,5%) | 1,5% |
| am6 assistant M | 3,2% (3,2%) | 1,9% (1,9%) | 0,8% |
| nf2 news F | 3,6% (3,5%) | 0,9% (0,9%) | 0,8% |
| nm2 news M | 1,9% (2,0%) | 0,7% (0,7%) | 0,6% |
| sf1 story F | 1,3% (1,2%) | 1,0% (1,0%) | 0,0% |
| sm3 story M | 1,5% (1,6%) | 0,8% (0,8%) | 0,8% |
| pf4 promo F | 0,0% (0,1%) | 0,9% (1,1%) | 0,8% |
| pm2 promo M | 0,2% (0,1%) | 1,7% (1,7%) | 0,8% |

Las evaluaciones del Open TTS Leaderboard se ejecutaron localmente con el código oficial del leaderboard, transcripciones de Qwen3-ASR-1.7B y UTMOS22; el autor indica que no constituyen una entrada oficial en el leaderboard.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo está pensado para CPU y ocupa 12,4 MB en ONNX y 9 MB en PyTorch.
- GPU recomendadas: no se especifican; cualquier GPU moderna puede ejecutarlo, pero el diseño apunta a CPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en dispositivos sin GPU.
- Despliegue: ONNX Runtime (librería declarada) y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: aproximadamente 370 veces el tiempo real en cuatro hilos de CPU con ONNX, es decir, unos 2,7 ms de cómputo por segundo de audio generado.
- Memoria RAM: no se documenta un requisito explícito; por el tamaño de los pesos, el consumo será de decenas de megabytes.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Velocidad CPU (4 hilos) | UTMOS (a000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| micro-voca-english | 2.289.163 | en | ~370x tiempo real | 4,53 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tiny-voca-english (oddadmix) | 4.539.595 | en | ~322x tiempo real | 4,55 | Apache-2.0 | Hugging Face |
| nano-voca-english (oddadmix) | 1.157.803 | en | ~407x tiempo real | 4,53 | Apache-2.0 | Hugging Face |
| tiny-voca (n4ze3m) | No disponible | en | No disponible | No disponible | Apache-2.0 | Hugging Face, arquitectura original |

Frente a tiny-voca-english, micro-voca-english reduce a la mitad los parámetros con una calidad prácticamente idéntica (UTMOS 4,53 frente a 4,55) y algo más de velocidad. Frente a nano-voca-english, gana en WER medio del leaderboard (0,70% frente a 0,82%) a costa de un tamaño doble y algo menos de velocidad. No se dispone de datos de benchmarks de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El conjunto de voces es fijo: ocho hablantes en cuatro estilos; no se documenta clonación de voz ni control fino de prosodia más allá de la elección de voz.
- Riesgo de errores en la fonemización de palabras poco frecuentes, nombres propios o siglas, aunque el fonemizador incluye un modelo G2P neuronal y reglas específicas.
- El CER en frases de test de algunas voces (a000) llega al 4,5%, superior al de las grabaciones originales; parte del error procede del propio sistema de puntuación, según el autor.
- Las cifras del Open TTS Leaderboard son evaluaciones locales no oficiales; conviene tratarlas como indicativas.
- No se documentan sesgos demográficos o acústicos de las voces; al ser un modelo entrenado desde cero con un corpus no descrito, la representatividad de los hablantes es desconocida.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; el modelo deriva de la arquitectura y el código de tiny-voca, también Apache-2.0, por lo que conviene conservar los avisos de atribución.
- No apto para tareas de razonamiento, código, matemáticas, visión ni agentes; es exclusivamente un modelo de síntesis de voz.
- No se documentan requisitos de memoria ni comportamiento en producción a gran escala (concurrencia, streaming).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/micro-voca-english
- Demo (Space): https://huggingface.co/spaces/oddadmix/micro-voca-english
- Variante full (tiny-voca-english): https://huggingface.co/oddadmix/tiny-voca-english
- Variante cuarto de tamano (nano-voca-english): https://huggingface.co/oddadmix/nano-voca-english
- Modelo base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Codigo de entrenamiento tiny-voca: https://github.com/n4ze3m/tiny-voca
- Fonemizador dizione: https://github.com/n4ze3m/dizione
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Codigo del Open TTS Leaderboard: https://github.com/huggingface/open-tts-leaderboard
