# webdpro/Vokusa-STTS

## Resumen

Vokusa-STTS es un paquete de síntesis de voz (TTS) y reconocimiento automático de voz (ASR) en un único kit orientado a la ejecución íntegra dentro del navegador. Lo desarrolla el usuario webdpro y se distribuye como repositorio ONNX de aproximadamente 0,2 GB con licencia Apache 2.0. El problema que resuelve es el de habilitar interfaces de voz conversacionales en webs y agentes sin servidor intermedio, sin cuentas y sin coste por usuario: la detección de fin de turno, la transcripción y la respuesta hablada ocurren en el dispositivo mediante WebGPU o WASM.

Técnicamente combina dos modelos: un reconocedor de voz que se ejecuta siempre en CPU y un sintetizador con dos variantes de peso, una "light" de 8 MB y una "full" de 81 MB, que se descarga bajo demanda cuando hay GPU. Ofrece 36 voces repartidas en inglés estadounidense, inglés británico, hindi, francés y español, con un SDK JavaScript que gestiona el micrófono, la interrupción por voz del usuario y la síntesis en streaming frase a frase. El modelo se entrenó sobre el corpus espnet/yodas3.

Su relevancia ahora radica en que traslada toda la pila de voz a la frontera del cliente con una penalización de rendimiento medida y documentada: en un hilo de CPU alcanza 0,9× tiempo real en modo completo y 20× en modo ligero, con una tasa de errores de palabra del 3,3 % en inglés y 2,2 % en español según la medición del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se distribuye como grafo ONNX; no se detalla si es transformer, conformer u otra) |
| Parametros totales | No disponible (el autor solo publica tamaños de archivo: 39 MB de escucha, 14 MB de voz ligera, 81 MB de voz completa) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible (el reconocedor procesa audio por ventanas de fin de turno; `maxPause` configurable, por defecto 1400 ms) |
| Tipos de cuantizacion | Almacenamiento en 8 bits con cálculo en coma flotante en la voz completa; no se listan otros formatos |
| Idiomas soportados | en, hi, fr, es, de, it, pt, ru, uk, mr, ur (voces reales solo en inglés estadounidense, inglés británico, hindi, francés y español) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 0,2 GB; carga verificada contra `manifest.json`) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del sintetizador ni del reconocedor: el repositorio es un paquete ONNX con dos variantes de peso (ligera y completa) y una capa de tiempo de ejecución con WebGPU y WASM. Lo que sí está documentado es el esquema operativo: la voz completa se almacena en 8 bits y se calcula en coma flotante, lo que reduce el original sin comprimir 4,4 veces y añade 0,0 puntos porcentuales de errores de palabra sobre 8 voces, según la medición del autor.

El dataset citado es `espnet/yodas3`. No consta el número de tokens, la composición exacta del corpus, ni si hubo fases de RLHF o DPO. Tampoco se detalla el mecanismo de detección de fin de turno más allá del parámetro `maxPause`, ni la técnica de decodificación.

## Capacidades

- Síntesis de voz con 36 voces en inglés estadounidense, inglés británico, hindi, francés y español.
- Reconocimiento automático de voz en el dispositivo, siempre en CPU, con marcas de tiempo por palabra (`transcribe`).
- Detección de fin de turno: emite el evento `transcript` cuando el usuario termina de hablar.
- Barge-in: detiene la locución cuando el usuario empieza a hablar, con el evento `interrupted` y el texto que llegó a escucharse.
- Síntesis en streaming frase a frase (`speakStream`) para hablar mientras la respuesta del LLM se está escribiendo.
- Control de velocidad de habla entre 0,5 y 2.
- Cambio de voz en caliente mediante `setVoice` y listado con `listVoices`.
- Integración directa con proveedores de LLM: OpenAI, Anthropic, Gemini, Groq, OpenRouter, Ollama, personalizado y webhook.
- Protocolo WebSocket JSON para conectar con agentes propios: mensajes `transcript`, `speak`, `delta`, `end`, `stop` y `voice`.
- Ejecución íntegra en navegador mediante WebGPU (voz completa) o en procesador con WASM, con auto-selección de calidad según dispositivo.
- Capacidades multilingües parciales: las voces en hindi también leen palabras en inglés y texto mixto hindi-inglés.

## Casos de uso

- Atención al cliente en web: el SDK abre el micrófono, detecta el fin de turno con `maxPause` y envía la transcripción a un backend; la respuesta se devuelve por streaming y se locuta frase a frase, de modo que la latencia percibida es la del primer fragmento y no la de la respuesta completa.
- Agentes conversacionales con LLM sin infraestructura propia: la llamada `connectLLM` enlaza el SDK con OpenAI, Anthropic, Gemini, Ollama o un webhook, lo que permite montar un asistente de voz funcional sin servidor de voz ni coste por usuario.
- Accesibilidad web: lectura en voz alta de contenido en páginas con poco presupuesto de recursos, usando la voz ligera de 8 MB que cabe en cualquier dispositivo y funciona sin GPU.
- Integración en agentes propios por WebSocket: el agente recibe `{"type":"transcript","text":"…"}` y responde con `delta` y `end`, lo que permite interrumpir con `stop` y cambiar de voz a mitad de conversación con `{"type":"voice","id":"emma"}`.
- Transcripción en cliente de grabaciones cortas: `transcribe(blob)` devuelve texto y tiempos por palabra sin subir el audio a un servidor, útil para formularios de voz o notas de reunión en aplicaciones sensibles a la privacidad.
- Demostraciones y prototipos sin paso de compilación: el embed de una línea con atributos `data-voice` y `data-button` permite publicar un botón de conversación en una página estática.
- Lectura de contenidos en español, francés e hindi en aplicaciones multilingües: las voces `dora`, `alex` y `mateo` en español, `claire` en francés y `asha`, `kavya`, `arjun` y `rohan` en hindi cubren los mercados documentados con errores de palabra del 2,1 % al 5,9 %.

## Benchmarks y rendimiento

| Idioma | Errores de palabra, modelo completo | Errores de palabra, modelo ligero |
|---|---|---|
| Inglés estadounidense | 3,3 % (20 voces) | 3,3 % (2 voces) |
| Inglés británico | 3,3 % (8 voces) | 3,3 % (2 voces) |
| Hindi | 5,9 % (4 voces) | 2,9 % (2 voces) |
| Francés | 2,1 % (1 voz) | 2,1 % (1 voz) |
| Español | 2,2 % (3 voces) | 2,2 % (1 voz) |

Estas cifras las produce el propio reconocedor del paquete sobre 6 frases cortas de prueba por voz, tal como indica el autor; miden inteligibilidad e incluyen los errores del reconocedor (por ejemplo, escribir "9:30" en lugar de "nine thirty"). No son una prueba de escucha subjetiva. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks TTS estándar (MOS, WER con ASR externo) en la información disponible.

## Requisitos de hardware

- Voz ligera: 8 MB de pesos; 14 MB en total incluyendo diccionarios y runtime de CPU. Pensada para teléfonos, tabletas y equipos sin GPU.
- Voz completa: 81 MB adicionales, se descarga solo cuando hay WebGPU disponible.
- Reconocedor de voz: 39 MB por grupo de idioma, siempre en el procesador.
- GPU recomendadas: el autor no publica lista de GPU; el requisito documentado es el soporte de WebGPU del navegador. No se indica compatibilidad con A100, H100 ni RTX 4090 para este paquete.
- Encaja en GPU de consumo cuando el navegador expone WebGPU; la voz completa se añade tras la descarga de la voz ligera.
- Opciones de despliegue: SDK JavaScript servido desde un CDN o autoalojado copiando `sdk/dist/`; los pesos se pueden alojar en un dominio propio con `modelUrl`. No se documenta uso con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: en un hilo de CPU de servidor, fuera del navegador, el modelo completo sintetiza a 0,9× tiempo real y el ligero a 20×. Latencia y throughput dentro del navegador no están disponibles.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la información disponible. Las alternativas habituales de la misma categoría (TTS ejecutado en navegador con ONNX o WebGPU, y kits combinados de ASR y TTS en cliente) no aparecen referenciadas en la documentación del repositorio, por lo que no se ofrecen datos de comparación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vokusa-STTS | no disponible | no disponible | 0,9× tiempo real en CPU (completo), 20× (ligero); 3,3 % de errores de palabra en inglés | Apache 2.0 | Hugging Face, ONNX, demo en Spaces |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura lingüística real menor que la lista de idiomas de la ficha: las voces solo hablan inglés, hindi, francés y español, aunque el reconocimiento declare soporte para once idiomas.
- No se documentan sesgos demográficos, acento o dominio del reconocedor, ni la composición de `espnet/yodas3`, lo que impide evaluar la representatividad del entrenamiento.
- Riesgo de alucinación en la transcripción: el modelo puede insertar texto o normalizar cifras y formatos (el propio autor cita el ejemplo de transcribir "nine thirty" como "9:30"). Los equivalentes a alucinación en TTS (pronunciaciones erróneas o prosodia defectuosa) no se miden con pruebas de escucha.
- Las métricas de calidad son autoinformadas con el reconocedor del propio paquete sobre 6 frases por voz; no hay evaluación independiente con ASR externo ni puntuaciones MOS.
- El aviso de seguridad del autor sobre claves de API: si se usa `connectLLM` en el navegador, la clave puede ser leída por cualquier usuario de ese navegador; en un producto público hay que mantener la clave en el servidor.
- La voz completa en dispositivos sin GPU puede ser más lenta que el tiempo real, según el propio autor; hay que forzar `quality: 'lite'` en esos entornos.
- El parámetro `maxPause` de 1400 ms puede cortar a usuarios que dudan al hablar o penalizar turnos de reconocimiento lento; es ajustable, pero conviene validarlo por caso de uso.
- No se documentan límites de duración del audio de entrada para `transcribe(blob)` ni gestión de memoria en sesiones largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha: no existe evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webdpro/Vokusa-STTS
- Demo interactiva: https://huggingface.co/spaces/webdpro/Vokusa-stts
- Script de incrustación: https://webdpro-vokusa-stts.static.hf.space/embed.js
- SDK JavaScript: https://webdpro-vokusa-stts.static.hf.space/sdk/vokusa-stts.js
- Dataset de entrenamiento: espnet/yodas3
