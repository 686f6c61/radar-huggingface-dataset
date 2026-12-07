# xav-ie/computah

## Resumen

Computah es un modelo de deteccion de palabra de activacion (wake word) desarrollado por el usuario xav-ie para la plataforma openWakeWord. No es un modelo de lenguaje: es un clasificador binario de audio que se activa cuando detecta la palabra "Computah" (pronunciacion de "computer" con la r final eliminada, al estilo de un acento no rotico). El modelo esta disenado para integrarse en asistentes de voz locales como Home Assistant, satelites Wyoming y cualquier sistema que consuma modelos openWakeWord.

El modelo se distribuye como un archivo TFLite de 208 KB que se alimenta de los modelos de mel-espectrograma y embedding integrados en openWakeWord. La version actual es la v5, la primera entrenada y validada con una voz real del acento objetivo. Su relevancia radica en que resuelve un problema concreto de personalizacion de wake words para acentos especificos, un caso que los modelos genericos de activacion no cubren bien. La licencia CC BY 4.0 permite uso comercial.

El modelo esta entrenado exclusivamente en ingles y su ambito de aplicacion es muy acotado: detectar una unica frase de activacion con alta especificidad. No dispone de capacidades de generacion, razonamiento ni comprension del lenguaje mas alla de la clasificacion acustica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera sobre caracteristicas de openWakeWord (mel-espectrograma + embedding); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de audio por ventana) |
| Tipos de cuantizacion | no disponible (se distribuye como TFLite) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TFLite (model/computah.tflite) + manifiesto JSON (model/computah.json) |

## Arquitectura y entrenamiento

El modelo se apoya en la infraestructura de openWakeWord: un pipeline que calcula un mel-espectrograma y un embedding acustico a partir del audio, y sobre esas caracteristicas opera un clasificador entrenado especificamente para la frase "Computah". El artefacto distribuido es un unico archivo TFLite de 208 KB, lo que indica una red de muy baja complejidad computacional, adecuada para ejecucion en dispositivos de borde.

El entrenamiento de la v5 se diferencia de versiones anteriores por el tratamiento de los datos positivos. En lugar de generar los positivos deletreando la palabra, se generaron 21.951 clips a partir de fonemas exactos en cuatro terminaciones aprobadas por un hablante del acento objetivo (kəmpjˈuːtɐ, kəmpjˈuːɾɐ, kəmpjˈuːɾʌ, kəmpjˈuːtɔ), usando los dos generadores Piper LibriTTS con 904 hablantes mezclados. Se anadieron 20 tomas reales del hablante, enlazadas 550 veces cada una para generar 11.000 clips con augmentacion de sala y fondo. Como negativos se usaron 24.800 clips de 40 cuasi-aciertos foneticos y 12.000 de 29 modelos de voz, ademas de 546 horas de caracteristicas openWakeWord de audio con licencia abierta (LibriSpeech train-clean-100 y 360, MUSAN). No se aplico RLHF ni DPO; es un clasificador supervisado.

## Capacidades

- Deteccion de la palabra de activacion "Computah" y de la frase "hey computah".
- Integracion nativa con openWakeWord, Home Assistant linux-voice-assistant y satelites Wyoming.
- Ejecucion en dispositivos de borde gracias al formato TFLite y al tamano reducido (208 KB).
- Discriminacion frente a palabras similares: no se activa con "computer" ni "compute a" en las pruebas realizadas.
- Funcionamiento con audio ruidoso y de microfono distante (evaluado en reuniones AMI y audio encontrado de People's Speech).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni capacidades multilingues.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Asistente de voz domestico en Home Assistant: el modelo se coloca en un directorio junto a su manifiesto y se apunta el satelite linux-voice-assistant al modelo con `--wake-word-dir ./model --wake-model computah`, permitiendo activar el asistente con una pronunciacion concreta del acento del usuario.
- Satelites Wyoming en entornos de hogar: cualquier satelite compatible con el protocolo Wyoming puede cargar el modelo para activacion por voz local sin enviar audio a la nube, lo que preserva la privacidad.
- Personalizacion por acento para hablantes no roticos: usuarios que pronuncian "computer" sin la r final pueden usar el modelo en lugar de los wake words genericos, que fallan con esa pronunciacion.
- Despliegue en dispositivos de bajos recursos: el tamano de 208 KB y el formato TFLite permiten ejecutarlo en Raspberry Pi, telefonos o microcontroladores con openWakeWord, sin GPU.
- Evaluacion de pipelines de wake word: el repositorio incluye `training/benchmark.py` y conjuntos de prueba (LibriSpeech test-clean, AMI SDM, People's Speech dirty) que sirven para comparar versiones y ajustar el umbral de probabilidad en produccion.
- Sustitucion de wake words en productos comerciales: la licencia CC BY 4.0 permite integrarlo en dispositivos comerciales, siempre que se mantenga la atribucion.
- Investigacion en deteccion de palabras clave: los scripts de generacion de positivos por fonemas y de negativos foneticos sirven como referencia metodologica para entrenar wake words en otros acentos o frases.

## Benchmarks y rendimiento

Resultados publicados en `results/benchmark.txt` (falsas activaciones por hora y tasas de deteccion):

| Modelo | Cutoff | LibriSpeech | Reuniones AMI | People's Speech | Voz real | Activa con otras palabras | Terminaciones aprobadas | En ruido |
|---|---|---|---|---|---|---|---|---|
| Computah v5 | 0.95 (distribuido) | 0.00/h | 0.00/h | 0.00/h | 14/16 | 0/23 | 171/240 | 46/720 |
| Computah v5 | 0.9 | 0.00/h | 0.22/h | 0.00/h | 15/16 | 1/23 | 193/240 | 74/720 |
| Computah v5 | 0.5 | 0.00/h | 0.90/h | 0.00/h | 15/16 | 6/23 | 212/240 | 120/720 |
| Computah v4 | 0.95 | 0.00/h | 0.22/h | 0.10/h | 1/16 | 0/23 | 114/240 | 29/720 |
| Computah v4 | 0.5 | 0.19/h | 1.12/h | 0.31/h | 4/16 | 0/23 | 141/240 | 59/720 |

En los conjuntos de la terminacion antigua (v3 y v4), la v5 detecta 95/106 clips y 55/564 en ruido, frente a los 178/564 de la v4 en ruido. Con las tres voces americanas held-out, la v5 se activa en 0 de 12 clips con la palabra "computer".

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un TFLite de 208 KB que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion grafica.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU (Raspberry Pi, telefonos, microcontroladores).
- Opciones de despliegue: openWakeWord (Python), Home Assistant linux-voice-assistant, satelites Wyoming. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que son motores de modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la ventana de audio configurada en openWakeWord.

## Comparativa con modelos similares

| Modelo | Tipo | Frase | Tamano | Licencia | Plataforma |
|---|---|---|---|---|---|
| Computah v5 | Wake word openWakeWord | "Computah" / "hey computah" | 208 KB | CC BY 4.0 | openWakeWord, Home Assistant, Wyoming |
| Modelos preentrenados de openWakeWord (p. ej. "hey jarvis", "alexa") | Wake word openWakeWord | Frases genericas en ingles | no disponible | no disponible | openWakeWord |
| Porcupine (Picovoice) | Wake word comercial | Frases personalizables | no disponible | Comercial | SDK multiplataforma |

No se dispone de datos de benchmarks comparativos con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de prueba de voz real es de un unico hablante y 20 de sus tomas estan en entrenamiento, por lo que el modelo puede ajustarse mejor a esa voz que a otras del mismo acento.
- Los positivos sinteticos provienen de voces Piper y estan en ingles unicamente; acentos distintos del americano y britanico no estan evaluados.
- En ruido, todas las versiones fallan la mayoria de las terminaciones aprobadas (46/720 en la v5 con cutoff 0.95); es la principal linea de mejora pendiente.
- Bajar el cutoff por debajo de 0.95 apenas mejora la deteccion de voz real y provoca activaciones con "computer" y "compute" del mismo hablante (puntuaciones de 0.50 a 0.90).
- El modelo no se activa con la palabra "computer" en las pruebas realizadas, pero la similitud fonetica implica riesgo de falsos negativos si el usuario pronuncia la r final.
- La licencia CC BY 4.0 permite uso comercial con atribucion; no hay restricciones adicionales indicadas.
- El manifiesto y el modelo deben tener el mismo nombre base (`computah.json` y `computah.tflite`); si difieren, el satelite descarta el modelo sin avisar y nunca se activa.
- No es un modelo de lenguaje: no genera texto, no razona y no debe evaluarse con benchmarks como MMLU o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xav-ie/computah
- Repositorio openWakeWord: https://github.com/dscripka/openWakeWord
- Home Assistant linux-voice-assistant: no disponible en la informacion proporcionada
- Protocolo Wyoming: no disponible en la informacion proporcionada
