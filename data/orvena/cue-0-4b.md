# Orvena/Cue-0.4B

## Resumen

Cue-0.4B es un modelo de clasificación de texto desarrollado por Orvena, diseñado específicamente para gestionar el turno de palabra (turn-taking) y las interrupciones (barge-in) en asistentes de voz. No es un modelo generativo: su función es decidir, en tiempo real, si el asistente debe seguir hablando, detenerse o tratar la intervención del usuario como una nueva petición, además de identificar el punto exacto donde comienza esa petición y clasificar la intención en una de nueve categorías rápidas o derivarla al modelo principal.

El modelo se construye a partir de las primeras 14 de las 28 capas de Qwen3-0.6B-Base, con un adaptador LoRA de rango 16 fusionado en los pesos y tres cabezas de clasificación añadidas sobre el último token: una cabeza de acción (seguir, parar, petición), una cabeza de puntero sobre los inicios de palabra del usuario y una cabeza de intención. Con 376 millones de parámetros totales, está empaquetado en Core ML para ejecutarse en el Neural Engine del iPhone en aproximadamente 8-10 ms, liberando la GPU para el modelo de lenguaje principal del asistente.

Su relevancia radica en que resuelve un problema concreto de los asistentes de voz conversacionales: la latencia y el coste de decidir si una interrupción requiere el modelo grande o puede resolverse con una respuesta instantánea. Soporta 30 idiomas y se distribuye bajo licencia Apache 2.0, con los datos de entrenamiento y los conjuntos de test publicados de forma abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) truncado a 14 capas + LoRA rango 16 fusionado + 3 cabezas de clasificación |
| Parametros totales | 376.354.317 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de prompt (máximo) |
| Tipos de cuantizacion | Int8 en el embedding; empaquetado Core ML (no se detallan otras cuantizaciones) |
| Idiomas soportados | 30: bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML y safetensors |

## Arquitectura y entrenamiento

Cue-0.4B reutiliza la mitad inicial (14 de 28 capas) de Qwen3-0.6B-Base. Sobre cada capa lineal se aplicó un adaptador LoRA de rango 16 que se fusionó en los pesos finales. Sobre el último token se añaden tres cabezas: una de acción con tres clases (seguir, parar, petición), una de puntero que localiza el inicio de la petición entre los inicios de palabra del usuario, y una de intención que decide entre el modelo principal y nueve intenciones rápidas (comprobar que se oye, saludo, agradecimiento, confirmación simple, da igual, espera, repetir, despedida y cómo estás). La idea de combinar una cabeza de acción con un puntero sobre un modelo de lenguaje pequeño procede del proyecto Kev de Jared Palmer; la cabeza de nuevo turno, los idiomas y el empaquetado para Neural Engine son aportaciones propias de Orvena.

El entrenamiento se realizó sobre aproximadamente 63.000 ejemplos compuestos a partir de bancos de frases escritos para cada idioma: lo que dice el asistente, backchannels, paradas, peticiones, conversación lateral, las intenciones rápidas y más de 4.000 ejemplos "parecidos" que comparten palabras pero requieren el modelo principal (por ejemplo, "cancel my 3 pm meeting" o "thanks, now add milk"). Se simuló ruido de reconocimiento de voz eliminando puntuación y mayúsculas y repitiendo palabras. Los bancos de frases, los ejemplos compuestos y ambos conjuntos de test están publicados en el dataset Orvena/Cue-0.4B-data. No se menciona el uso de RLHF ni DPO; el entrenamiento es supervisado sobre las tres cabezas.

## Capacidades

- Clasificación de acciones durante una interrupción: decidir si el asistente debe seguir hablando, detenerse o tratar la intervención como una nueva petición.
- Localización del inicio de la petición mediante una cabeza de puntero sobre los inicios de palabra del usuario, permitiendo recortar el enunciado ("hold on, remind me to call the vet at 10" pasa a "remind me to call the vet at 10").
- Clasificación de nuevo turno cuando el asistente está inactivo: derivar al modelo principal o resolver una de nueve intenciones rápidas de forma instantánea.
- Desambiguación contextual: utiliza la última frase del asistente, de modo que un "yes" o un "thanks" que responde a una pregunta del asistente se envía al modelo principal.
- Soporte multilingüe en 30 idiomas, incluidos español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, ruso, turco, árabe no incluido, hindi, japonés, coreano y vietnamita.
- Ejecución en dispositivo (on-device) en el Neural Engine del iPhone, sin llamadas a servidor.
- No soporta tool calling ni function calling: es un clasificador, no un generador.
- No dispone de modo de razonamiento extendido ni capacidades de visión o audio; procesa texto.

## Casos de uso

- Asistentes de voz con interrupciones naturales: Cue decide en unos 10 ms si una frase del usuario mientras el asistente habla debe cortar la respuesta ("wait, stop") o ignorarse como backchannel ("mm-hm"), manteniendo la conversación fluida sin latencia perceptible.
- Extracción del enunciado efectivo en peticiones con preámbulo: la cabeza de puntero recorta "hold on, remind me to call the vet at 10" a "remind me to call the vet at 10", de modo que el modelo principal recibe una instrucción limpia y se reduce el riesgo de malinterpretación.
- Enrutado de bajo coste en asistentes conversacionales: cuando el asistente está inactivo, Cue resuelve localmente saludos, agradecimientos, confirmaciones, despedidas o peticiones de repetición, evitando invocar el modelo grande para el 90% de los turnos triviales y reduciendo coste y latencia.
- Respuesta instantánea a preguntas de control: "¿me oyes?", "¿cómo estás?" o "repítelo" se contestan de inmediato en el dispositivo sin pasar por el modelo principal, lo que mejora la percepción de reactividad del asistente.
- Desambiguación contextual de respuestas cortas: al recibir la última frase del asistente, Cue distingue un "yes" que responde a "¿lo añado al calendario?" (va al modelo principal) de un "yes" genérico (intención rápida), evitando respuestas erróneas en diálogos multi-turno.
- Asistentes de voz multilingües en producción: al cubrir 30 idiomas con un único modelo de 376 M de parámetros y 380 MB en Core ML, permite desplegar un mismo binario para usuarios de distintos mercados sin modelos separados por idioma.
- Integración en apps iOS con recursos limitados: el empaquetado Core ML y la ejecución en Neural Engine liberan la GPU para el modelo de lenguaje principal, lo que hace viable un asistente duplex completo en un iPhone sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los conjuntos de test (Core ML, con los umbrales de config.json):

| Interrupciones (900 ejemplos) | Resultado |
|---|---|
| Decisión correcta | 90,4% |
| Se detuvo cuando el usuario solo confirmaba | 11,0% |
| Siguió hablando ante una parada | 10,8% |
| Petición no detectada | 4,4% |
| Inicio de petición en la palabra etiquetada (sobre peticiones acertadas) | 92,6% |

| Nuevos turnos (1.800 ejemplos) | Resultado |
|---|---|
| Decisión correcta | 95,2% |
| Peticiones al modelo principal respondidas como intención rápida | 0,1% (1 de 990) |
| Intenciones rápidas enviadas al modelo principal | 10,4% |
| Intención rápida respondida con la equivocada | 0,25% |

| Latencia en iPhone 17 Pro Max | Neural Engine | GPU | CPU |
|---|---|---|---|
| Una pasada (inactivo) | 8,2 ms | 42 ms | 104 ms |
| Una pasada (GPU decodificando) | 10,5 ms | 890 ms | 523 ms |

El modelo completo de 28 capas entrenado de la misma forma obtiene aproximadamente un punto más en los mismos tests. Los conjuntos de test tienen 30 ejemplos por idioma para interrupciones y 60 para nuevos turnos, por lo que la puntuación de un idioma concreto varía varios puntos con un solo ejemplo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el paquete Core ML ocupa aproximadamente 380 MB en disco y se ejecuta en el Neural Engine del iPhone.
- GPU recomendadas: no se especifican para el despliegue previsto (on-device). En el iPhone 17 Pro Max la latencia en GPU es de 42 ms en reposo y 890 ms mientras el modelo principal decodifica, por lo que la GPU no es la vía recomendada.
- Cabe en hardware de consumo: sí, en iPhone con Neural Engine (probado en iPhone 17 Pro Max). No se documentan requisitos para Mac, Android o GPUs de escritorio.
- Opciones de despliegue: Core ML (formato principal, librería declarada). Los pesos safetensors están disponibles en el repositorio, pero no se documenta un pipeline de despliegue alternativo (vLLM, llama.cpp, Ollama, TGI) para este clasificador.
- Latencia y throughput: 8,2 ms por pasada en Neural Engine en reposo y 10,5 ms con la GPU ocupada; en CPU 104 ms y 523 ms respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cue-0.4B | 376 M | 128 tokens | Clasificación de turn-taking, barge-in e intención | Apache 2.0 | Hugging Face, Core ML |
| Qwen3-0.6B-Base (modelo base) | 596 M (28 capas) | 32.768 tokens | Generación de texto general | Apache 2.0 | Hugging Face |
| Qwen3-0.6B completo con las mismas cabezas (28 capas) | ~596 M | 128 tokens | Clasificación de turn-taking | Apache 2.0 | Uso interno del autor; no publicado como modelo separado |

No se dispone de información sobre otros clasificadores de turn-taking comparables publicados. El autor indica que la arquitectura de cabeza de acción con puntero sobre un modelo pequeño se inspira en el proyecto Kev de Jared Palmer, pero no se aportan métricas de ese proyecto para comparar.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto libre, no soporta tool calling ni razonamiento multi-paso. Cualquier uso que requiera generación debe delegarse en otro modelo.
- Ventana de contexto muy limitada: 128 tokens de prompt. En interrupciones solo considera hasta 16 palabras antes y 12 después del punto en que iba el asistente (40 y 24 caracteres en japonés); en nuevos turnos, las últimas 16 palabras del asistente. Prompts más largos descartan las palabras del asistente más alejadas del usuario.
- Tasa de error no despreciable en interrupciones: el 11,0% de las confirmaciones provocan parada indebida y el 10,8% de las paradas no se detectan. En producción esto puede traducirse en cortes no deseados o en respuestas que continúan cuando el usuario quería detenerlas.
- El 10,4% de las intenciones rápidas se envían al modelo principal, lo que reduce el ahorro de coste y latencia esperado en esos casos.
- Los conjuntos de test son pequeños por idioma (30 y 60 ejemplos), por lo que las métricas por lengua individual tienen alta varianza; las cifras globales son más fiables que las desagregadas.
- Entrenado con bancos de frases sintéticos y ruido simulado (pérdida de puntuación y mayúsculas, repetición de palabras); el rendimiento con ruido real de ASR, acentos o solapamientos de habla puede diferir del reportado.
- Solo se ha validado el despliegue en Core ML sobre Neural Engine de iPhone; no hay datos de latencia ni precisión en otras plataformas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene evaluar los umbrales de calibración (temperaturas en config.json) sobre datos propios antes de desplegar.
- Riesgo de sesgo derivado de los bancos de frases redactados por el autor; no se documenta una auditoría de sesgos por idioma o registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Orvena/Cue-0.4B
- Dataset de entrenamiento y test: https://huggingface.co/datasets/Orvena/Cue-0.4B-data
- Informe técnico (PDF): Cue-0.4B-technical-report.pdf (enlazado desde la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Proyecto Kev (inspiración arquitectónica): https://github.com/jaredpalmer/kev
- Sitio del desarrollador: https://orvena.app
