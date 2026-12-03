# oddadmix/tiny-voca-english

## Resumen

tiny-voca-english es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario oddadmix, construido desde cero sobre la arquitectura del proyecto tiny-voca de Muhammed Nazeem. Con tan solo 4,54 millones de parámetros, es un modelo extremadamente compacto que convierte texto en audio a 24 kHz y que, según su model card, alcanza aproximadamente 322 veces el tiempo real sobre cuatro hilos de CPU. Su relevancia radica en que demuestra que es posible obtener síntesis de voz inteligible y con calidad razonable en hardware muy limitado, sin GPU y sin vocoder neuronal independiente.

El modelo ofrece ocho voces en cuatro estilos de habla (asistente, noticias, relato y promoción), con una voz femenina y una masculina por estilo. El pipeline completo incluye un fonemizador (dizione) que transforma el texto en fonemas mediante un léxico derivado de CMUdict, un modelo neuronal G2P para palabras desconocidas y reglas para números, fechas, importes y abreviaturas; después, la red predice duraciones, pausas, tono, sonoridad y energía, y un sintetizador de fuente-filtro genera la forma de onda.

Se distribuye en formatos PyTorch (safetensors) y ONNX, con un tamaño de repositorio de 0,1 GB y licencia Apache 2.0, lo que facilita su integración en aplicaciones locales, dispositivos embebidos y escenarios de despliegue sin conectividad. Existen variantes reducidas del mismo autor (micro-voca-english de 2,29 M de parámetros y nano-voca-english de 1,16 M) que sacrifican algo de calidad a cambio de mayor velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de predicción acústica (duración, pausas, tono, sonoridad y energía) con sintetizador de fuente-filtro; sin vocoder neuronal independiente; pipeline con fonemizador dizione |
| Parametros totales | 4.539.595 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, 18 MB) y ONNX (21,4 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura original de tiny-voca: un front-end lingüístico basado en dizione convierte el texto en fonemas usando un léxico derivado de CMUdict, un pequeño modelo neuronal de grafema a fonema para palabras desconocidas, un modelo de homógrafos y reglas para números, fechas, dinero y abreviaturas. A continuación, la red neuronal predice duraciones, pausas, tono (pitch), sonoridad (voicing) y energía, y un sintetizador de fuente-filtro construye la forma de onda a 24 kHz. No hay un vocoder neuronal separado, lo que explica en gran medida el reducido tamaño y la velocidad del sistema.

La anchura de la red es de 192 canales, con 640 en la capa feed-forward y 128 en el predictor. El modelo fue entrenado desde cero con voces nuevas: no se reutilizaron pesos de tiny-voca, aunque sí su arquitectura, su código de entrenamiento y su fonemizador, todos bajo licencia Apache 2.0. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La evaluación se realizó con transcripciones de Whisper small.en y con los conjuntos de test en inglés del Open TTS Leaderboard, puntuados con el código oficial de dicho leaderboard.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio a 24 kHz.
- Ocho voces predefinidas en cuatro estilos (asistente, noticias, relato y promoción), con una voz femenina y una masculina por estilo.
- Generación de forma de onda incluida en el propio modelo, sin vocoder externo.
- Normalización lingüística integrada: manejo de números, fechas, importes monetarios y abreviaturas mediante reglas, además de un modelo de homógrafos.
- Conversión de grafema a fonema para palabras fuera del léxico mediante un pequeño modelo neuronal.
- Inferencia exclusivamente en CPU, con un rendimiento declarado de aproximadamente 322 veces el tiempo real sobre cuatro hilos.
- Exportación a ONNX para despliegue con onnxruntime; también se ofrecen pesos PyTorch en safetensors.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es un modelo estrictamente de texto a voz.

## Casos de uso

- Lectura por voz de notificaciones y alertas en aplicaciones de escritorio o móviles: el modelo cabe en 18 MB en PyTorch y 21,4 MB en ONNX, por lo que puede empaquetarse dentro de la propia aplicación y generar avisos sin conexión ni coste por petición.
- Asistentes de voz locales para domótica: los estilos de asistente (a000 y am6) permiten respuestas cortas y naturales en dispositivos con CPU modesta, como una Raspberry Pi o un mini-PC, sin depender de servicios en la nube.
- Accesibilidad y lectores de pantalla: la velocidad de aproximadamente 322 veces el tiempo real sobre cuatro hilos permite narrar textos largos de forma casi instantánea, y los estilos de relato (sf1 y sm3) resultan adecuados para lectura de artículos o documentos.
- Generación de audio para boletines y resúmenes de noticias: los estilos de noticias (nf2 y nm2) están pensados para locuciones informativas, y el modelo puede integrarse en un pipeline que convierta titulares o resúmenes en audio de forma automatizada.
- Producción de cuñas y avisos promocionales: los estilos de promoción (pf4 y pm2) permiten generar mensajes comerciales breves para aplicaciones de comercio electrónico, paneles informativos o anuncios internos sin contratar grabaciones.
- Prototipado rápido de interfaces conversacionales: al ser un modelo pequeño y con licencia Apache 2.0, es útil para validar flujos de voz en productos antes de invertir en modelos mayores, y para pruebas automatizadas de sistemas de reconocimiento de voz, ya que genera audio controlado y reproducible.
- Sistemas embebidos y sin conectividad: el despliegue con onnxruntime sobre CPU permite incorporar síntesis de voz en entornos aislados, como quioscos, dispositivos médicos o equipos industriales, donde no se puede depender de APIs externas.

## Benchmarks y rendimiento

Los datos de la model card incluyen métricas de inteligibilidad (CER con transcripciones de Whisper small.en), WER medio en los conjuntos del Open TTS Leaderboard, UTMOS y DNSMOS P.808. La evaluación del leaderboard fue ejecutada localmente por el autor y no constituye una entrada oficial.

| Metrica | tiny-voca-english | micro-voca-english | nano-voca-english |
|---|---|---|---|
| Parametros | 4.539.595 | 2.289.163 | 1.157.803 |
| Tamaño PyTorch | 18 MB | 9 MB | 5 MB |
| Tamaño ONNX | 21,4 MB | 12,4 MB | 7,9 MB |
| Velocidad CPU, 4 hilos (ONNX) | ~322× tiempo real | ~370× tiempo real | ~407× tiempo real |
| CER validacion / test / frases nuevas | 1,9% / 1,5% / 0,4% | 1,9% / 1,4% / 0,7% | 1,9% / 1,5% / 0,2% |
| WER medio en Open TTS Leaderboard (voz a000) | 0,66% | 0,70% | 0,82% |
| UTMOS (voz a000) | 4,55 | 4,53 | 4,53 |
| DNSMOS P.808 | 3,88 | 3,88 | 3,89 |

CER por voz en frases retenidas (validación, test y frases nuevas; entre paréntesis, el CER de las grabaciones originales):

| Voz | Estilo y genero | Validacion | Test | Frases nuevas |
|---|---|---|---|---|
| a000 | Asistente, femenina | 2,7% (2,7%) | 4,5% (4,5%) | 0,0% |
| am6 | Asistente, masculina | 3,2% (3,2%) | 1,9% (1,9%) | 0,8% |
| nf2 | Noticias, femenina | 3,6% (3,5%) | 1,0% (0,9%) | 0,8% |
| nm2 | Noticias, masculina | 2,0% (2,0%) | 0,7% (0,7%) | 0,0% |
| sf1 | Relato, femenina | 1,3% (1,2%) | 0,9% (1,0%) | 0,0% |
| sm3 | Relato, masculina | 1,3% (1,6%) | 1,1% (0,8%) | 0,8% |
| pf4 | Promocion, femenina | 0,1% (0,1%) | 1,0% (1,1%) | 0,8% |
| pm2 | Promocion, masculina | 0,1% (0,1%) | 1,6% (1,7%) | 0,0% |

Según la model card, la mayor parte del error restante proviene del propio sistema de puntuación (números y variantes ortográficas), ya que las grabaciones originales obtienen puntuaciones equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU y no requiere GPU.
- GPU recomendadas: no necesarias; puede ejecutarse en cualquier CPU moderna. No se documentan requisitos de GPU.
- Cabe en GPU de consumo: sí, por tamaño (18 MB en PyTorch, 21,4 MB en ONNX), aunque el despliegue previsto es en CPU.
- Opciones de despliegue: onnxruntime (formato principal, según la librería declarada) y PyTorch con pesos safetensors; el pipeline requiere el fonemizador dizione del proyecto tiny-voca.
- Latencia y throughput: aproximadamente 322 veces el tiempo real sobre cuatro hilos de CPU en ONNX; las variantes micro y nano alcanzan aproximadamente 370 y 407 veces el tiempo real respectivamente.
- Memoria: el reducido tamaño de los pesos permite ejecución en dispositivos con recursos muy limitados, como sistemas embebidos o Raspberry Pi.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-english | 4,54 M | No disponible | CER 1,9% / 1,5% / 0,4%; UTMOS 4,55; ~322× tiempo real en CPU | Apache 2.0 | Hugging Face (oddadmix) |
| micro-voca-english | 2,29 M | No disponible | CER 1,9% / 1,4% / 0,7%; UTMOS 4,53; ~370× tiempo real en CPU | Apache 2.0 | Hugging Face (oddadmix) |
| nano-voca-english | 1,16 M | No disponible | CER 1,9% / 1,5% / 0,2%; UTMOS 4,53; ~407× tiempo real en CPU | Apache 2.0 | Hugging Face (oddadmix) |
| tiny-voca (original) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (n4ze3m) |

La model card menciona que los números de otros modelos del Open TTS Leaderboard se recalcularon con el mismo código a partir de sus ejecuciones publicadas, pero el fragmento disponible no incluye esa tabla completa, por lo que no se reproducen aquí. No se dispone de comparaciones con modelos TTS de mayor tamaño en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Es un modelo entrenado desde cero con un conjunto de voces limitado (ocho voces en cuatro estilos); no permite clonación de voz ni voces arbitrarias.
- La calidad es la propia de un modelo de 4,54 M de parámetros: la model card reporta UTMOS de 4,55 y DNSMOS P.808 de 3,88, valores razonables pero por debajo de sistemas TTS de mayor escala.
- El CER varía según la voz y el conjunto: por ejemplo, la voz a000 alcanza un 4,5% en el conjunto de test, frente al 0,7% de nm2.
- La evaluación del Open TTS Leaderboard fue ejecutada localmente por el autor y no es una entrada oficial del leaderboard; los resultados deben interpretarse con cautela.
- No se documentan sesgos específicos del dataset de entrenamiento, la composición de los datos ni el número de tokens utilizados, lo que dificulta evaluar riesgos de sesgo acústico o lingüístico.
- Riesgo de alucinación en el sentido de errores de pronunciación o entonación en palabras fuera del léxico, aunque el modelo de G2P mitiga parcialmente este problema.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de las dependencias (dizione y el código de tiny-voca), también Apache 2.0 según la model card.
- El pipeline depende del fonemizador dizione; un despliegue que solo cargue los pesos ONNX sin ese front-end no producirá audio correcto.
- No se documentan limitaciones de longitud de contexto ni de longitud máxima de texto de entrada; conviene probar con fragmentos largos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-english
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/oddadmix/tiny-voca-english
- Variante micro: https://huggingface.co/oddadmix/micro-voca-english
- Variante nano: https://huggingface.co/oddadmix/nano-voca-english
- Modelo original tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio de código de tiny-voca: https://github.com/n4ze3m/tiny-voca
- Fonemizador dizione: https://github.com/n4ze3m/dizione
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Código del Open TTS Leaderboard: https://github.com/huggingface/open-tts-leaderboard
