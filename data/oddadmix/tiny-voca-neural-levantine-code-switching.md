# oddadmix/tiny-voca-neural-levantine-code-switching

## Resumen

tiny-voca-neural-levantine-code-switching es un modelo de síntesis de voz (text-to-speech) de muy bajo coste computacional, con tan solo 5,73 millones de parámetros, desarrollado por el usuario oddadmix. Está especializado en árabe levantino (mezcla de sirio, libanés, jordano y palestino) con inserción natural de palabras en inglés y francés, el fenómeno conocido como code-switching, tal y como se habla en contextos laborales, tecnológicos y cotidianos de la región. El modelo ofrece dos voces, una femenina (`lv_female`) y otra masculina (`lv_male`), y está entrenado desde cero sin pesos preentrenados.

La arquitectura tiny-voca-neural parte del modelo acústico tiny-voca de Muhammed Nazeem, sustituyendo el sintetizador de fuente-filtro original por un pequeño generador neuronal de sonido. El modelo se entrenó sobre 73 horas de voz sintética generada con modelos de código cerrado, tras comprobaciones de alineamiento, y destaca por su eficiencia extrema: aproximadamente 88 veces más rápido que el tiempo real en un solo hilo de CPU, lo que lo hace apto para despliegue en entornos sin GPU.

Su relevancia radica en cubrir un nicho poco atendido: TTS de alta eficiencia para dialectos árabes con code-switching realista hacia inglés y francés, con una licencia permisiva Apache-2.0 y un front-end fonético específicamente adaptado a las reglas de pronunciación levantinas. La ausencia de pesos preentrenados y la publicación pendiente del dataset de entrenamiento son factores a considerar en su evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca-neural (modelo acústico tiny-voca + generador neuronal de sonido en lugar del sintetizador de fuente-filtro) |
| Parámetros totales | 5,73 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ar (árabe levantino: apc, ajp y variantes siria, libanesa, jordana y palestina), en, fr |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (librería pytorch); no se detalla safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura tiny-voca-neural, que combina el modelo acústico de tiny-voca con un pequeño generador neuronal de sonido que reemplaza al sintetizador de fuente-filtro original. El modelo acústico y el código de entrenamiento proceden de tiny-voca (Apache-2.0, de Muhammed Nazeem), aunque no se reutilizaron pesos de tiny-voca: el entrenamiento se realizó desde cero. El modelo cuenta con dos voces diferenciadas y un inventario fonético unificado de 100 símbolos que cubre fonemas árabes (incluyendo e, o y zˤ) junto con los fonemas ingleses y franceses.

El entrenamiento se llevó a cabo sobre 73 horas de voz sintética (dos voces sintéticas) generada con modelos de código cerrado, tras verificaciones de alineamiento. No se especifica el número de tokens ni la composición detallada del dataset, y los datos de entrenamiento no están publicados por el momento. No se menciona el uso de RLHF ni DPO. El front-end incluye un pipeline fonético sofisticado: para el árabe levantino se usa CATT (Apache-2.0, ONNX) para la vocalización y reglas de pronunciación con capa levantina (sin terminaciones de caso, ق como oclusión glotal en palabras cotidianas, ج como ʒ, ث/ذ/ظ como s/z/zˤ, ة final como e, sufijos -o y -ak/-ik, y un léxico de unas 200 palabras levantinas frecuentes); para el inglés se usa dizione (Apache-2.0); y para el francés, eSpeak NG (GPL-3.0) junto con `fr_lexicon.jsonl` con los fonemas exactos de cada fragmento francés del entrenamiento. La detección de francés se basa en acentos, elisiones o palabras funcionales francesas.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe levantino con dos voces: femenina (`lv_female`) y masculina (`lv_male`).
- Code-switching integrado: lectura natural de palabras en inglés y francés insertadas en frases levantinas.
- Detección automática de francés frente a inglés en los tramos latinos según acentos, elisiones y palabras funcionales.
- Lectura de números en árabe, excepto dentro de nombres latinos (por ejemplo, `iPhone 15`).
- Procesamiento de texto árabe con o sin signos diacríticos (vocalización vía CATT).
- Manejo del artículo árabe en palabras latinas (`الـ meeting`, `بالـ email`).
- Inferencia en CPU: aproximadamente 88 veces más rápido que el tiempo real en un solo hilo.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni visión o audio de entrada; es exclusivamente un modelo de síntesis de voz.

## Casos de uso

- Atención al cliente automatizada en la región levantina: el modelo puede leer respuestas generadas por un LLM en árabe levantino con términos técnicos en inglés (por ejemplo, "tracking number", "order") de forma natural, integrándose en sistemas IVR o chatbots de voz sin necesidad de GPU.
- Anuncios y notificaciones transaccionales: lectura de confirmaciones de pedido, avisos de entrega o recordatorios de cita con mezcla de árabe y términos en inglés o francés, aprovechando la velocidad de inferencia en CPU para volúmenes altos.
- Asistentes de voz para entornos laborales: síntesis de reuniones, recordatorios y resúmenes que incluyen palabras como "meeting", "team", "slides" o "Zoom", tal y como aparecen en los ejemplos del modelo.
- Localización de contenidos educativos y técnicos: generación de audio para materiales que combinan árabe levantino con terminología inglesa o francesa, útil en formación profesional y tutoriales.
- Accesibilidad y lectura de pantalla: integración en lectores de pantalla o aplicaciones de accesibilidad que necesiten voces levantinas con pronunciación correcta de extranjerismos, ejecutándose en dispositivos sin GPU.
- Prototipado rápido y demos: al ser un modelo de 5,73 M de parámetros y con inferencia en CPU, permite iterar en prototipos de aplicaciones de voz sin infraestructura dedicada.
- Generación de audio para pruebas de sistemas ASR: útil para crear datasets sintéticos de validación en árabe levantino con code-switching, dado su bajo coste de generación.

## Benchmarks y rendimiento

Los datos de evaluación provienen de la model card. La transcripción se realizó con Jais-ASR (configuración de dialecto sirio, modo code-switching). Se compara el modelo con el sintetizador de fuente-filtro original ("source-filter") y con las grabaciones de las voces de entrenamiento ("recordings").

| Conjunto | Voz | Word error | Source-filter | Recordings | Phone error | Source-filter | Recordings | Latin words heard | Source-filter | Recordings |
|---|---|---|---|---|---|---|---|---|---|---|
| test (50 por voz) | male | 17,9% | 15,3% | 14,7% | 0,112 | 0,101 | 0,097 | 63,3% | 68,2% | 68,6% |
| test (50 por voz) | female | 14,4% | 14,5% | 13,5% | 0,084 | 0,086 | 0,089 | 69,7% | 67,8% | 69,5% |
| validation (50 por voz) | male | 19,0% | 18,7% | 17,9% | 0,107 | 0,110 | 0,105 | 58,0% | 59,0% | 58,7% |
| validation (50 por voz) | female | 14,7% | 14,3% | 16,7% | 0,083 | 0,081 | 0,085 | 57,1% | 59,0% | 52,5% |

Por tipo de texto (validation y test combinados):

| Texto | Voz | Clips | Word error | Source-filter | Recordings |
|---|---|---|---|---|---|
| Levantine + English | male | 54 | 17,0% | 15,8% | 14,7% |
| Levantine + English | female | 56 | 13,9% | 13,5% | 14,1% |
| Levantine + French | male | 24 | 30,0% | 27,7% | 28,3% |
| Levantine + French | female | 22 | 22,3% | 23,4% | 25,4% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,73 M de parámetros el modelo es extremadamente ligero y cabe holgadamente en cualquier GPU consumer e incluso en memoria de CPU.
- GPU recomendadas: no requiere GPU; el modelo está diseñado para inferencia en CPU (aproximadamente 88 veces más rápido que el tiempo real en un solo hilo).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en dispositivos de gama baja; también funciona sin GPU.
- Opciones de despliegue: PyTorch (librería declarada); no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo TTS de este tipo. Existe una demo en Hugging Face Spaces.
- Latencia y throughput: aproximadamente 88× tiempo real en un solo hilo de CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-neural-levantine-code-switching | 5,73 M | ar levantino, en, fr | no disponible | Apache-2.0 | Hugging Face |
| tiny-voca-neural-saudi-code-switching | no disponible | árabe saudí, en, fr (code-switching) | no disponible | no disponible | Hugging Face |
| tiny-voca-neural-moroccan-code-switching | no disponible | árabe marroquí, en, fr (code-switching) | no disponible | no disponible | Hugging Face |
| tiny-voca (original) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos TTS de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con voz sintética generada por modelos de código cerrado; los datos de entrenamiento no están publicados, lo que limita la reproducibilidad y la auditoría.
- El rendimiento en francés es notablemente peor que en inglés: el error de palabra en textos levantino-francés alcanza el 30,0% en voz masculina y el 22,3% en femenina, frente a cifras cercanas al 14-17% en levantino-inglés.
- La proporción de palabras latinas reconocidas en la transcripción es moderada (entre el 57,1% y el 69,7% según conjunto y voz), lo que indica que parte de los extranjerismos no se pronuncian con suficiente claridad.
- El modelo solo cubre árabe levantino con inglés y francés; no soporta otros dialectos árabes ni otros idiomas.
- No dispone de tool calling, agentes ni razonamiento; es exclusivamente un modelo de síntesis de voz.
- La licencia Apache-2.0 permite uso comercial, pero el front-end de francés usa eSpeak NG bajo GPL-3.0, lo que debe tenerse en cuenta en la distribución del software combinado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- Riesgo de alucinación no aplicable en el sentido habitual de los LLM, pero sí de pronunciación incorrecta o inteligibilidad reducida en textos fuera del dominio de entrenamiento (especialmente francés y nombres propios).
- No se detallan sesgos de género, dialectales ni de otro tipo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-neural-levantine-code-switching
- Demo: https://huggingface.co/spaces/oddadmix/tiny-voca-neural-levantine-code-switching
- Modelo hermano (árabe saudí): https://huggingface.co/oddadmix/tiny-voca-neural-saudi-code-switching
- Modelo hermano (árabe marroquí): https://huggingface.co/oddadmix/tiny-voca-neural-moroccan-code-switching
- tiny-voca original: https://huggingface.co/n4ze3m/tiny-voca
- Código de tiny-voca: https://github.com/n4ze3m/tiny-voca
- CATT (vocalización árabe): https://github.com/abjadai/catt
- dizione (fonemizador inglés): https://github.com/n4ze3m/dizione
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- Jais-ASR: https://huggingface.co/IFM/Jais-ASR
