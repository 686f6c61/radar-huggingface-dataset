# viswamaicoe/vachik-anu-hindi-105K-binary

## Resumen

Vachik Anu Hindi 105K-binary es un modelo de síntesis de voz (text-to-speech) para hindi desarrollado por el usuario viswamaicoe dentro de la serie Vachik. Su rasgo definitorio es el tamaño: la voz completa, compuesta por un modelo acústico con pesos binarios de 1 bit y un vocoder de 4 bits, ocupa 104.800 bytes en disco (unos 105 KB). El nombre "Anu" (अणु, átomo) hace referencia precisamente a esa miniaturización extrema. El modelo es un artefacto de investigación sobre el límite inferior de tamaño de una voz sintética, no una voz pensada para producción.

Técnicamente es un modelo acústico de pesos binarios (1-bit) con un vocoder de 4 bits, que genera audio a 16 kHz y se ejecuta aproximadamente 28 veces más rápido que el tiempo real en un solo hilo de CPU (factor de tiempo real de 0,035). La voz resultante es un locutor masculino sintético, diseñado a partir de una descripción textual con Indic Parler-TTS y locutado por IndicF5 leyendo frases SYSPIN; no corresponde a ninguna persona real.

Su relevancia actual es acotada pero clara: demuestra que una voz inteligible en hindi puede caber en un espacio menor que el de una imagen pequeña, lo que abre la puerta a despliegues en dispositivos con restricciones extremas de memoria. El coste de esa compacidad es una calidad de audio claramente sintética y zumbante, con un MOS predicho de 2,08 sobre 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico con pesos binarios (1-bit) y vocoder de 4 bits; familia Vachik Anu |
| Parametros totales | 594.270 (584.965 modelo acústico + 9.305 vocoder); el dato de safetensors reporta 103.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, sin contexto de texto) |
| Tipos de cuantizacion | Pesos binarios de 1 bit (4 bits en embeddings y capas de salida) con escalas fp16 por fila |
| Idiomas soportados | hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (un tensor uint8 `packed` con metadatos `anu`); tokenizer.json; config.json |
| Frecuencia de muestreo | 16 kHz |
| Tamano en disco | 104.800 bytes |
| Entrada de texto | Escritura hindi nativa con puntuacion normal; numeros, fechas e importes deben escribirse como palabras (se rechazan digitos y letras latinas) |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas empaquetadas en un único tensor `packed`: un modelo acústico de 584.965 parámetros con pesos binarios de 1 bit y un vocoder de 9.305 parámetros a 4 bits. Los embeddings y las capas de salida se almacenan a 4 bits, y cada fila lleva una escala fp16 asociada. El fichero safetensors incluye en sus metadatos `anu` el diseño completo: ajustes del modelo, anchos de bit, la voz y los fonemas pronunciados. El tokenizer.json contiene la tabla de fonemas con la que se entrenó y qué fonemas se pronuncian o se omiten.

La voz no procede de grabaciones de una persona real. Se diseñó a partir de una descripción textual con Indic Parler-TTS (AI4Bharat, Apache-2.0) y fue locutada por IndicF5 (AI4Bharat, MIT) leyendo frases SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). El resultado es un locutor masculino sintético de estilo anunciador. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura nativa, con salida de audio float32 a 16 kHz.
- Generación de voz masculina sintética de estilo anunciador, adecuada para lectura de frases cortas y locuciones de atención al cliente.
- Ejecución en CPU: aproximadamente 28 veces más rápida que el tiempo real en un solo hilo (RTF 0,035).
- Huella de memoria mínima: la voz completa cabe en 105 KB en disco.
- Lectura de números, fechas e importes siempre que se escriban como palabras; el modelo rechaza dígitos y letras latinas en lugar de adivinarlos.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Dispositivos embebidos con memoria ultrarrestringida: el modelo completo ocupa 105 KB y corre en un solo hilo de CPU, por lo que puede integrarse en microcontroladores o sistemas con pocos cientos de kilobytes de RAM para dar avisos hablados en hindi.
- Pruebas de concepto y prototipos de accesibilidad: permite añadir una capa de voz en hindi a un prototipo sin depender de servicios en la nube ni de GPU, gracias a su velocidad de 28× tiempo real en CPU.
- Investigación sobre cuantización extrema: sirve como referencia reproducible para estudiar el límite inferior de tamaño de un modelo de TTS con pesos binarios y evaluar el compromiso entre compacidad e inteligibilidad.
- Señalización y avisos en entornos con conectividad limitada: al ejecutarse íntegramente en local y en CPU, puede generar mensajes pregrabados o dinámicos en kioscos y terminales sin conexión.
- Docencia y demostraciones de TTS: su instalación ligera (`pip install "vachik[anu]"`) y su API de tres líneas lo hacen útil para mostrar el funcionamiento interno de un pipeline TTS en cursos y talleres.
- Generación de audio de relleno para pruebas de pipelines: permite probar sistemas de reconocimiento de voz en hindi o de atención al cliente con audio sintético inteligible antes de invertir en una voz de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 30 frases de atención al cliente en hindi no vistas durante el entrenamiento (mismas frases para todos los modelos, una voz femenina por modelo, ajustes según cada model card; medidos el 29 de noviembre de 2026). CER calculado sobre transcripciones de IndicConformer-600M; MOS predicho por UTMOS22 sobre audio normalizado a -23 LUFS; RTF medido en CPU NVIDIA GB10 (aarch64).

| Modelo | En disco | CER hindi % | MOS hindi (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| **Vachik Anu Hindi 105K binary** | 104,8 KB | 0,73 | 2,08 | 0,035 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo ocupa 104,8 KB en disco y se ejecuta en CPU. No requiere GPU.
- GPU recomendadas: ninguna necesaria. Funciona en cualquier CPU x86 o ARM con numpy y torch.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; también en dispositivos con memoria muy limitada.
- Opciones de despliegue: librería Python `vachik` (instalación con `pip install "vachik[anu]"`, dependencias numpy, torch y safetensors). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: factor de tiempo real de 0,035 en un solo hilo de CPU (unas 28 veces más rápido que el tiempo real), lo que equivale a generar un segundo de audio en unos 35 milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER hindi % | MOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Anu Hindi 105K binary | 594.270 | no aplica | 0,73 | 2,08 | CC-BY-4.0 | Hugging Face |
| Vachik Bhava Indic 82M | 82M (aprox.) | no aplica | 1,37 | 3,66 | CC-BY-SA-4.0 | Hugging Face |
| indic-tiny-tts | no disponible | no aplica | 1,10 | 3,47 | CC-BY-4.0 | Hugging Face |
| Kokoro-82M (stock, hindi) | 82M | no aplica | 0,64 | 4,35 | Apache-2.0 | Hugging Face |

La comparación relevante es de compromiso entre tamaño y calidad: Anu ofrece la mejor inteligibilidad medida en CER de la tabla (0,73 %) con un tamaño tres órdenes de magnitud menor que sus competidores, pero su naturalidad (MOS 2,08) queda muy por debajo de Bhava Indic 82M (3,66), indic-tiny-tts (3,47) y Kokoro-82M (4,35). Para producción conviene usar cualquiera de esas alternativas; Anu solo tiene sentido cuando el espacio es el factor limitante.

## Limitaciones y advertencias

- Tono zumbante y robótico: MOS predicho de 2,1 sobre 5; la inteligibilidad es el objetivo, no la naturalidad. La model card lo describe explícitamente como un artefacto de investigación, no una voz de producción.
- Riesgo de alucinación en la pronunciación: el modelo rechaza dígitos y letras latinas en lugar de adivinarlos, por lo que es obligatorio escribir números, fechas e importes como palabras.
- Limitación de idioma: solo hindi; no hay soporte multilingüe.
- El MOS es una predicción de UTMOS22, un modelo entrenado en inglés y solo orientativo para lenguas indias; no sustituye a una prueba de escucha humana.
- El CER se midió con transcripciones de IndicConformer-600M, no con transcripción humana, y sobre un conjunto reducido de 30 frases.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo incorpora componentes con licencias propias (PiVo Apache-2.0, frases SYSPIN CC-BY-4.0), cuyos textos se incluyen en `LICENSES/`; conviene revisarlos antes de redistribuir.
- Voz sintética sin correspondencia con ninguna persona real; aun así, debe informarse al oyente de que el audio es generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay validación independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-anu-hindi-105K-binary
- Resultados completos y frases de prueba: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Voz de producción recomendada (call centre): https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Voz de mayor calidad de la familia: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Otras voces Anu: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K, https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K, https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary, https://huggingface.co/viswamaicoe/vachik-anu-hindi-53K, https://huggingface.co/viswamaicoe/vachik-anu-telugu-53K
- Librería Python vachik: https://pypi.org/project/vachik/
