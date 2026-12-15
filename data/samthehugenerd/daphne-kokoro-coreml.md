# samthehugenerd/daphne-kokoro-coreml

## Resumen

Daphne Kokoro CoreML es una cadena de siete etapas CoreML que convierte el modelo de texto a voz Kokoro-82M en una voz concreta ("Daphne", una asistente doméstica) ejecutable en el Apple Neural Engine (ANE) de iPhone, iPad, Apple Watch y Mac sin conexión de red. El modelo base es hexgrad/Kokoro-82M (Apache-2.0), sobre el que se aplicó un fine-tune alemán de 51 hablantes (corpus HUI) que el autor lee a través de un frontend G2P británico para obtener el acento en inglés.

El interés técnico está en que no es un modelo nuevo sino una receta de conversión y despliegue: solo se convirtieron las etapas `decoder` y `text_encoder` del fine-tune, mientras que `bert`, `bert_encoder` y `predictor` se reutilizan sin modificar de los bundles oficiales de FluidInference. La síntesis alcanza aproximadamente 8-20× tiempo real en un M4 Pro, con un TTFA de 0,12 s mediante troceado por cláusulas.

Es relevante para desarrolladores que necesitan TTS local de baja latencia en el ecosistema Apple: el modelo pesa 0,1 GB en el repositorio, no es autorregresivo y se integra como backend `KokoroAne` de FluidAudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (TTS no autorregresivo; cadena de 7 etapas CoreML: Albert, Alignment, Prosody, Noise, Tail, PostAlbert, Vocoder) |
| Parametros totales | 82M (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS; entrada por cadena de fonemas, no ventana de contexto) |
| Tipos de cuantizacion | no disponible; el paquete incluye grafos fp32 y fp16 (Prosody_v2 en fp32) |
| Idiomas soportados | inglés (etiqueta `en`); el checkpoint subyacente es un fine-tune alemán leído con G2P británico |
| Licencia | Apache-2.0 (la licencia del fine-tune alemán subyacente no pudo confirmarse en el momento de la subida) |
| Formato de pesos | CoreML (`.mlmodelc`), más vector de estilo `bf_alice.bin` en fp32 con layout `[510, 256]` |

## Arquitectura y entrenamiento

Kokoro es un modelo de texto a voz de 82M de parámetros que predice duraciones para toda la cadena de fonemas y genera todas las tramas de una vez, por lo que no es autorregresivo. La cadena CoreML descompone el modelo en siete etapas: `KokoroAlbert`, `KokoroAlignment`, `KokoroProsody_v2`, `KokoroNoise_v2`, `KokoroTail_v2`, `KokoroPostAlbert` y `KokoroVocoder`. Solo `KokoroPostAlbert` y `KokoroVocoder` provienen del fine-tune; el resto se reutiliza sin modificar de FluidInference/kokoro-82m-coreml. `KokoroProsody_v2` es una reexportación en fp32 del módulo `predictor` (FluidAudio #963, obligatoria desde 0.17.5) porque el grafo fp16 corrompe F0 y energía al inicio de utterances largas.

El fine-tune alemán se entrenó sobre el corpus HUI con 51 hablantes, pero la model card no detalla número de tokens, composición del dataset ni si hubo RLHF o DPO. La voz Daphne no surge solo del checkpoint: requiere tres ajustes simultáneos. Primero, un G2P británico instalado como léxico personalizado (misaki `gb_gold` + `gb_silver`), consultado antes del frontend americano de FluidAudio. Segundo, `speed = 1 / 1.1` en la síntesis. Tercero, reproducir el buffer de 24 kHz a 26400 Hz, lo que equivale a `resample_poly(y, 10, 11)` y aplica +10 % de pitch al tempo original sin filtro ni estado entre chunks. El vector de estilo se carga bajo el nombre de archivo `bf_alice.bin`, aunque su contenido es el de Daphne.

## Capacidades

- Síntesis de voz en inglés con acento británico mediante léxico G2P personalizado.
- Ejecución local en Apple Neural Engine (ANE) en iPhone, iPad, Apple Watch y Mac, sin red.
- Streaming por troceado en fronteras de cláusula: la primera cláusula empieza a reproducirse mientras el resto se sintetiza.
- Control de velocidad mediante el parámetro `speed` de la API de FluidAudio.
- Control de pitch indirecto: reajustando `speed / pitch` y reinterpretando la frecuencia de muestreo (24 kHz → 26400 Hz).
- Integración como backend `KokoroAne` de FluidAudio con API Swift (`KokoroAneManager`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente TTS.
- No dispone de control nativo de pitch en el modelo; el pitch se obtiene por resampling.

## Casos de uso

- Asistente doméstica en dispositivos Apple: Daphne se diseñó como voz de house-assistant; el modelo se carga en el ANE y sintetiza respuestas en local con TTFA de 0,12 s en M4 Pro, evitando enviar texto a un servicio en la nube.
- Lectura de notificaciones y respuestas cortas en Apple Watch: el paquete de 0,1 GB y la ejecución en ANE permiten sintetizar frases breves sin conexión y con bajo consumo.
- Síntesis por streaming en interfaces conversacionales: dividiendo la respuesta en cláusulas, la primera se reproduce en 0,08-0,15 s mientras las siguientes se generan en paralelo, con un presupuesto de 2,4 s por chunk.
- Audiolibros o narración de textos largos en Mac: la cadena no autorregresiva genera cada utterance completa de una vez; el troceado por cláusulas evita esperas largas al inicio.
- Integración en apps Swift con FluidAudio: el modelo se instala como directorio y se invoca con `KokoroAneManager(defaultVoice:directory:)`, `setEnglishCustomLexicon` y `synthesize(text:voice:speed:)`.
- Personalización de voz en producto: el vector de estilo es un pack plano `[510, 256]` fp32 (`style_timbre` en `[0..<128]`, `style_s` en `[128..<256]`) que puede sustituirse bajo el nombre `bf_alice.bin` para cambiar de hablante sin recompilar la cadena.
- Evaluación de TTS en el borde para investigación: permite medir latencia, throughput y calidad de una voz fine-tuneada en hardware Apple sin depender de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Velocidad de síntesis (M4 Pro) | 8-20× tiempo real |
| Tiempo por chunk (5 cláusulas) | 0,08-0,15 s para 1,5-3 s de audio |
| TTFA | 0,12 s (presupuesto por chunk: 2,4 s) |
| Frecuencia de salida | 24 kHz (reproducido a 26400 Hz para +10 % de pitch) |

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el modelo base tiene 82M de parámetros, por lo que la huella es pequeña.
- Hardware objetivo: Apple Neural Engine en iPhone, iPad, Apple Watch y Mac (requiere chip Apple con ANE).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; los grafos son CoreML para ANE, no CUDA.
- Consumer GPU: no procede en el ecosistema Apple; en Mac se ejecuta en ANE, no en GPU discreta.
- Despliegue: backend `KokoroAne` de FluidAudio (Swift), con `KokoroAneManager`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8-20× tiempo real en M4 Pro; TTFA de 0,12 s con troceado por cláusulas.
- Compatibilidad de versiones: `KokoroProsody_v2` es obligatoria desde FluidAudio 0.17.5; `KokoroProsody` se conserva para 0.17.4 y anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daphne Kokoro CoreML (este) | 82M | no disponible (TTS) | 8-20× RT en M4 Pro; TTFA 0,12 s | Apache-2.0 (fine-tune alemán sin confirmar) | Hugging Face, 0 descargas, 0 likes |
| hexgrad/Kokoro-82M | 82M | no disponible (TTS) | no disponible en la informacion | Apache-2.0 | Hugging Face (modelo base) |
| FluidInference/kokoro-82m-coreml | 82M | no disponible (TTS) | no disponible en la informacion | no disponible en la informacion | Hugging Face (bundles CoreML oficiales) |
| junkstage/kokoro-deutsch-hui-base | 82M (fine-tune) | no disponible (TTS) | no disponible en la informacion | no confirmada | Retirado del Hub |

## Limitaciones y advertencias

- La licencia del fine-tune alemán subyacente (`junkstage/kokoro-deutsch-hui-base`) no pudo confirmarse en el momento de la subida; antes de uso comercial conviene verificar la cadena de licencias más allá del Apache-2.0 del modelo base.
- El modelo no tiene control nativo de pitch: el +10 % de pitch se logra reinterpretando la frecuencia de muestreo, lo que cambia también el timbre de forma no trivial.
- La voz depende de tres ajustes simultáneos (léxico G2P británico, `speed = 1 / 1.1` y reproducción a 26400 Hz); omitir cualquiera produce un hablante reconociblemente distinto.
- El frontend inglés de FluidAudio es americano; sin instalar el léxico `gb_gold` + `gb_silver` de misaki, las palabras fuera de vocabulario caen al fallback americano.
- El checkpoint subyacente es alemán y se lee con G2P británico: la pronunciación de inglés puede presentar artefactos en palabras poco frecuentes.
- El vector de estilo se carga bajo el nombre `bf_alice.bin` aunque corresponde a Daphne; confiar en el nombre de archivo puede llevar a errores de identificación de voz.
- La cadena no es autorregresiva: no hay audio parcial dentro de una utterance, por lo que el streaming exige trocear por cláusulas.
- `KokoroProsody_v2` en fp32 es obligatoria desde FluidAudio 0.17.5; usar la versión fp16 corrompe F0 y energía al inicio de utterances largas (onset tenue).
- El repositorio no incluye `metadata.json`; CoreML no lo necesita para cargar, pero algunas herramientas de inspección pueden echarlo en falta.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede haber errores de pronunciación o prosodia en entradas fuera de distribución.
- El modelo solo cubre inglés; no hay soporte multilingüe declarado pese al origen alemán del fine-tune.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samthehugenerd/daphne-kokoro-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Bundles CoreML oficiales: https://huggingface.co/FluidInference/kokoro-82m-coreml
- FluidAudio (GitHub): https://github.com/FluidInference/FluidAudio
- Misaki (G2P): https://github.com/hexgrad/misaki
- Conversión CoreML de referencia: https://github.com/laishere/kokoro-coreml
