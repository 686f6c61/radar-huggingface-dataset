# oddadmix/tiny-voca-neural-egyptian-code-switching

## Resumen

tiny-voca-neural-egyptian-code-switching es un modelo de síntesis de voz (text-to-speech) de 5,73 millones de parámetros desarrollado por oddadmix para árabe egipcio con mezcla de palabras en inglés, el fenómeno conocido como code-switching que refleja el habla cotidiana en Egipto. El modelo parte de la arquitectura tiny-voca de Muhammed Nazeem, sustituyendo el sintetizador fuente-filtro original por un generador neuronal de audio basado en ConvNeXt, lo que reduce el timbre metálico y robótico característico del enfoque previo. Se entrenó desde cero, sin pesos preentrenados, sobre un corpus sintético de 121 horas tras los controles de alineamiento.

El modelo ofrece dos voces, `arzcs_female` y `arzcs_male`, y está diseñado para ejecutarse en CPU con una velocidad de aproximadamente 92 veces tiempo real en un solo hilo, lo que lo hace adecuado para despliegues ligeros sin GPU. Su relevancia radica en cubrir un caso poco atendido en TTS: el habla bilingüe árabe-inglés en registro coloquial egipcio, con un front-end específico que gestiona la normalización, el léxico egipcio y la fonemización del inglés mediante dizione.

El repositorio ocupa 0,1 GB, la licencia es Apache-2.0 y la librería es PyTorch. El modelo se publicó el 6 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca-neural: encoder, duraciones, prosodia y decoder acústico (4.512.965 parámetros) + mel head de 80 bandas (15.440) + generador neuronal ConvNeXt (1.202.754) |
| Parámetros totales | 5.731.159 (23 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe egipcio (arz) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (librería PyTorch; el repo contiene pesos en formato nativo de PyTorch, no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

tiny-voca-neural es una arquitectura de TTS en cascada. El texto pasa por un front-end que combina `arz_frontend` (normalización, léxico egipcio, homógrafos y tratamiento masculino/femenino) sobre un fork de espeak-ng con voz cairiense `arz`, y dizione para los tramos en inglés. La salida fonémica alimenta un encoder que predice duraciones y parámetros de prosodia (pitch, sonoridad y energía) y un decoder acústico. La diferencia respecto a tiny-voca original está en la etapa final: en lugar de un sintetizador fuente-filtro de 26k parámetros, se usa un mel head de 80 bandas seguido de cuatro bloques ConvNeXt que predicen magnitud y fase, y una STFT inversa que genera la onda. El generador neuronal aporta el 21,0% de los parámetros totales y el modelo acústico el 78,7%.

El entrenamiento se realizó desde cero sobre el dataset oddadmix/tiny-voca-egyptian-code-switching-dataset, con 121 horas tras los controles de alineamiento y aproximadamente el 80% de los textos con mezcla de inglés. El modelo acústico se entrenó durante 200k pasos con calibración de duraciones sobre el conjunto de validación. El generador partió del generador inglés de tiny-voca-neural y se entrenó en dos fases: 100k pasos sobre espectrogramas mel reales de los datos egipcios con discriminadores multi-periodo y multi-resolución, y 50k pasos adicionales sobre la salida del mel head del propio modelo acústico, con duraciones y prosodia grabadas para alinear con el audio real. No se reutilizaron pesos de tiny-voca. El inventario fonémico es único de 84 símbolos, compartiendo los símbolos IPA entre ambos idiomas.

## Capacidades

- Síntesis de voz en árabe egipcio con inserción de palabras en inglés dentro de la misma frase, en registro coloquial.
- Dos voces seleccionables: femenina (`arzcs_female`) y masculina (`arzcs_male`).
- Pronunciación del artículo árabe sobre palabras inglesas con tatweel (`الـ meeting`, `بالـ email`, `للـ team`), incluyendo asimilación ante sonidos solares ingleses (`الـ team` → it-team).
- Lectura de números en árabe egipcio, salvo cuando siguen a una palabra inglesa (`iPhone 15`, `GPT 4`), que se leen en inglés.
- Gestión de homógrafos y de tratamiento masculino/femenino mediante `arz_frontend`.
- Inferencia en CPU con un solo hilo a aproximadamente 92 veces tiempo real.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento; el modelo es exclusivamente de síntesis de voz.

## Casos de uso

- Atención al cliente automatizada en Egipto: el modelo genera respuestas habladas que mezclan árabe egipcio e inglés tal como lo hace el cliente, adecuado para confirmaciones de pedidos y avisos de envío con términos como "order", "tracking number" o "WhatsApp".
- Anuncios y notificaciones de aplicaciones: lectura de mensajes transaccionales (seguimiento de pedidos, recordatorios de reunión) con pronunciación natural de marcas y términos técnicos en inglés.
- Asistentes de voz para entornos laborales bilingües: recordatorios de reuniones con plataformas y términos como "meeting", "team", "Zoom" o "slides", que el modelo pronuncia de forma integrada en la frase árabe.
- Locución de contenido formativo o técnico: narración de material que combina explicaciones en árabe egipcio con terminología inglesa de tecnología o negocios, con dos voces disponibles para alternar narrador.
- Síntesis en dispositivos sin GPU: al ejecutarse a unas 92 veces tiempo real en un hilo de CPU, es viable en servidores modestos, dispositivos embebidos o entornos de borde donde no hay acelerador.
- Prototipado de interfaces de voz para el mercado egipcio: permite generar muestras de audio para pruebas de usabilidad, demos de producto o validación de guiones antes de contratar locución humana.
- Generación de audio para aplicaciones de accesibilidad: lectura en voz alta de contenido mixto árabe-inglés para usuarios con discapacidad visual en Egipto.

## Benchmarks y rendimiento

La model card incluye una evaluación con transcripción automática mediante Jais-ASR en modo dialecto egipcio y code-switching, comparando el texto sintetizado con el texto de entrada. La tabla de resultados describe métricas de error de palabra, error fonémico y proporción de palabras inglesas reconocidas, comparando el modelo neural con el sintetizador fuente-filtro y con grabaciones reales de las voces de entrenamiento. Sin embargo, los valores numéricos de esa tabla no están disponibles en la información proporcionada, por lo que no se reproducen.

| Métrica | Resultado |
|---|---|
| Error de palabra (voz femenina) | no disponible |
| Error de palabra (voz masculina) | no disponible |
| Error fonémico | no disponible |
| Palabras inglesas reconocidas | no disponible |
| Comparación con fuente-filtro y grabaciones | no disponible (la model card describe la metodología pero no los valores en el extracto disponible) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal; el modelo está diseñado para CPU. Los pesos ocupan 23 MB, por lo que en GPU la huella sería mínima (por debajo de 1 GB incluyendo activaciones).
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch podría ejecutarlo, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el caso de uso declarado es un solo hilo de CPU.
- Opciones de despliegue: PyTorch nativo; la model card no menciona integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS de este tipo. Existe un Space de demostración en Hugging Face.
- Latencia y throughput: aproximadamente 92 veces tiempo real en un hilo de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-neural-egyptian-code-switching | 5,73 M | arz, en | no disponible | Apache-2.0 | Hugging Face |
| tiny-voca-egyptian-code-switching (mismo autor, sintetizador fuente-filtro) | no disponible (modelo acústico idéntico, generador de 26k) | arz, en | no disponible | Apache-2.0 | Hugging Face |
| tiny-voca-neural-english (misma arquitectura, inglés) | no disponible | en | no disponible | Apache-2.0 | Hugging Face |
| tiny-voca original (n4ze3m) | no disponible | en | no disponible | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos de la misma familia y arquitectura citados en la model card; no se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento es voz sintética, no grabaciones humanas, lo que puede introducir artefactos o limitar la naturalidad frente a modelos entrenados con audio real.
- Solo cubre dos voces (femenina y masculina) y un registro coloquial egipcio; no hay variedad de acentos dentro del árabe ni control de estilo.
- El front-end exige una convención de escritura concreta para el artículo árabe sobre palabras inglesas (tatweel en `الـ`); textos que no sigan esa convención pueden pronunciarse de forma incorrecta.
- El modelo solo acepta texto sin vocales en árabe y texto en latín para el inglés; no se documenta soporte para otros formatos de entrada.
- No se han publicado datos sobre sesgos demográficos, de género o dialectales más allá de las dos voces disponibles.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o inteligible de palabras fuera del vocabulario del front-end, especialmente términos ingleses poco frecuentes.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de tiny-voca (también Apache-2.0) y de un fork de espeak-ng; conviene revisar las licencias de esas dependencias antes de un despliegue comercial.
- No se documentan límites de longitud de texto de entrada ni comportamiento con entradas muy largas.
- El modelo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-neural-egyptian-code-switching
- Demo (Space): https://huggingface.co/spaces/oddadmix/tiny-voca-neural-egyptian-code-switching
- Modelo con sintetizador fuente-filtro: https://huggingface.co/oddadmix/tiny-voca-egyptian-code-switching
- Modelo inglés de la misma arquitectura: https://huggingface.co/oddadmix/tiny-voca-neural-english
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/tiny-voca-egyptian-code-switching-dataset
- tiny-voca original (n4ze3m): https://huggingface.co/n4ze3m/tiny-voca
- Código de entrenamiento: https://github.com/n4ze3m/tiny-voca
- Fonemizador inglés dizione: https://github.com/n4ze3m/dizione
- Jais-ASR (evaluación): https://huggingface.co/IFM/Jais-ASR
