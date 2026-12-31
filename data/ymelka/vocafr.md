# ymelka/vocafr

## Resumen
VocaFR es un modelo de síntesis de voz (text-to-speech) en francés desarrollado por ymelka, diseñado para ejecutarse íntegramente en local: en el navegador (JavaScript/WebAssembly) o en CPU. Integra en un único fichero GGUF el fonemizador francés (`FrenchG2P`), el modelo acústico y un vocoder armónico, con salida de audio mono a 24 kHz. La edición Standard ocupa 4.92 MB (cuantización Q8_0 + F16) y ofrece seis voces; la edición Lite ocupa 3.14 MB y ofrece cuatro voces.

Su relevancia radica en la eficiencia: el modelo completo tiene 2.733.859 parámetros, no requiere servidor de inferencia ni API key y mantiene todo el texto en el dispositivo del usuario, lo que lo hace apto para aplicaciones web con requisitos de privacidad y para despliegues en hardware muy limitado. El autor reporta velocidades de aproximadamente 53× tiempo real con WASM SIMD128 y 23× en JavaScript puro en una CPU de escritorio (Apple M5 Pro, Node.js v26, un solo hilo).

La arquitectura declarada se apoya en el runtime `tiny-voca`, con un fonemizador G2P y un vocoder armónico; el modelo está orientado exclusivamente al francés y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico neural con vocoder armónico, empaquetado en el runtime TinyVoca; incluye fonemizador FrenchG2P (G2P-Flash en Lite) |
| Parametros totales | 2.733.859 (metadatos del Hub para los pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (configuración `max_tokens` del runtime; el ejemplo de la model card reserva `max_tokens - 12` para segmentar enunciados) |
| Tipos de cuantizacion | Q8_0 y F16 en los ficheros GGUF publicados |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado todo-en-uno) y checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento
VocaFR se distribuye como un paquete todo-en-uno en GGUF que contiene tres componentes: el fonemizador francés (`FrenchG2P`, o `G2P-Flash` en la edición Lite), el modelo acústico y un vocoder armónico. La inferencia en navegador o Node.js se realiza con el runtime `tiny-voca`, escrito en JavaScript sin dependencias y con un módulo opcional de 16 KB en WASM SIMD128 para aceleración; si el entorno no soporta SIMD128, se recurre a JavaScript puro. En Python se usan los checkpoints PyTorch incluidos en `pytorch/` junto con el paquete `tiny-voca` v1.0.0.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta la evaluación del fonemizador frente al "profesor" de fonemización francés auditado del proyecto sobre frases de validación de Common Voice FR: PER de 0.095% (Standard) y 0.094% (Lite) sobre 5.000 frases, y cumplimiento de enlaces (liaison) del 99.75% y 99.8% sobre 4.000 frases. La evaluación acústica reporta mel de test de 0.512 (Standard) y 0.539 (Lite), con PER IPA de 6.50% y 6.52% respectivamente. Estas métricas miden fidelidad texto-a-fonema y del modelo acústico, no naturalidad percibida del audio.

## Capacidades
- Síntesis de voz en francés a 24 kHz mono, con seis voces en Standard (Claire, Camille, Sophie, Thomas, David, Bruno) y cuatro en Lite (Camille, Sophie, David, Bruno).
- Fonemización francesa integrada (G2P) con soporte de reglas de liaison.
- Control de velocidad de habla mediante el parámetro `speed`.
- Segmentación automática de texto en enunciados (`utterancesOfFr`) para respetar los límites del modelo.
- Inferencia 100% local: navegador (ES modules + WASM SIMD128 opcional) o Node.js, sin servidor ni API.
- Inferencia en Python mediante checkpoints PyTorch y el paquete `tiny-voca`.
- Generación de ficheros WAV mediante el script `say_fr.mjs`.
- Salida en fragmentos `Float32Array` apta para reproducción en streaming dentro de un Web Worker.
- No dispone de clonación de voz, traducción, reconocimiento de voz ni capacidades multimodales según la información disponible.

## Casos de uso
- Lectura por voz en aplicaciones web: integrar el GGUF y el runtime JS en el cliente para leer artículos, notificaciones o formularios sin enviar texto a un servidor, con la ventaja de privacidad y de no requerir backend de TTS.
- Asistentes de accesibilidad: locución de contenido en navegador para usuarios con discapacidad visual, aprovechando la carga en frío de aproximadamente 15 ms (Standard) y 6 ms (Lite) medidas en memoria.
- Sistemas embebidos y dispositivos de bajo consumo: el fichero de 4.92 MB y la inferencia en CPU permiten desplegar TTS en Raspberry Pi o dispositivos con recursos restringidos sin GPU.
- Aprendizaje de idiomas: generación de audio francés para ejercicios de pronunciación y dictado, con seis voces y control de velocidad para adaptar el ritmo al nivel del estudiante.
- Automatización de avisos y anuncios en francés: síntesis en batch desde Node.js con el script `say_fr.mjs` para generar ficheros WAV de anuncios, recordatorios o mensajes de atención telefónica.
- Prototipado de interfaces conversacionales: uso en Web Workers con reproducción en streaming para construir agentes o chatbots que respondan por voz en el navegador sin infraestructura adicional.
- Aplicaciones de privacidad reforzada: sectores como salud o banca en los que el texto no puede salir del dispositivo del usuario, gracias a que el modelo no necesita conexión ni servicio externo.

## Benchmarks y rendimiento
Los datos disponibles provienen de la model card y comparan las dos ediciones del propio modelo, no frente a terceros.

| Metrica | VocaFR Standard | VocaFR Lite |
|---|---|---|
| Tamano del fichero (Q8_0 + F16) | 4.92 MB | 3.14 MB |
| Voces a 24 kHz mono | 6 | 4 |
| Velocidad con WASM SIMD128 (1 hilo) | ~53× tiempo real | ~79× tiempo real |
| Velocidad en JavaScript puro (1 hilo) | ~23× tiempo real | ~34× tiempo real |
| Carga en frío (GGUF en memoria) | ~15 ms | ~6 ms |
| G2P PER (5.000 frases de validación) | 0.095% (270/272 E01) | 0.094% (270/272 E01) |
| Cumplimiento de liaison en frases reales (4.000) | 99.75% (38/38 E01) | 99.8% (38/38 E01) |
| Mel de test acústico / PER IPA | 0.512 / 6.50% | 0.539 / 6.52% |
| Dependencias en tiempo de ejecución | Ninguna (JS puro + WASM SIMD128 opcional de 16 KB) | Ninguna (JS puro + WASM SIMD128 opcional de 16 KB) |

Las mediciones de velocidad se realizaron en un solo hilo sobre CPU de escritorio (Apple M5 Pro, Node.js v26, extremo a extremo: G2P, modelo acústico y vocoder) y varían según hardware, navegador y longitud de la frase. El PER de G2P se midió frente al profesor de fonemización auditado del proyecto sobre frases reservadas de Common Voice FR, no frente a transcripción fonética humana.

No se han publicado resultados de benchmarks frente a modelos TTS de terceros en la información disponible.

## Requisitos de hardware
- VRAM: no requiere GPU. El modelo puede ejecutarse completamente en CPU, en navegador o en Node.js.
- Memoria: los dos GGUF pesan 4.92 MB (Standard) y 3.14 MB (Lite); la carga en frío en memoria fue de aproximadamente 15 ms y 6 ms respectivamente en el entorno de prueba.
- GPU recomendadas: ninguna; no se documenta soporte de aceleración por GPU en la información disponible.
- Compatibilidad con GPU de consumo: irrelevante, ya que no es necesario GPU.
- Opciones de despliegue: navegador mediante ES modules JavaScript con WASM SIMD128 opcional (16 KB) y fallback a JavaScript puro; Node.js con `say_fr.mjs`; Python con el paquete `tiny-voca` v1.0.0 y checkpoints PyTorch. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS de este tipo).
- Latencia y throughput: aproximadamente 53× tiempo real en WASM SIMD128 y 23× en JavaScript puro para Standard; 79× y 34× respectivamente para Lite, medidos en un hilo sobre Apple M5 Pro con Node.js v26. No hay cifras publicadas para otros hardware.

## Comparativa con modelos similares
No se dispone en la información proporcionada de benchmarks ni de comparaciones con modelos TTS alternativos como Piper, Kokoro, VITS o Coqui TTS. La model card solo compara las dos ediciones propias de VocaFR.

| Aspecto | VocaFR Standard | VocaFR Lite | Alternativas de terceros |
|---|---|---|---|
| Parametros | 2.733.859 | No disponible por separado (mismo empaquetado, 3.14 MB) | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Idiomas | Francés | Francés | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Disponibilidad | GGUF + PyTorch en Hugging Face | GGUF + PyTorch en Hugging Face | No disponible |

## Limitaciones y advertencias
- Cobertura lingüística limitada a francés: no hay soporte documentado para otros idiomas.
- Las métricas de PER y liaison se miden contra el profesor de fonemización del proyecto, no contra transcripción humana ni contra valoraciones de naturalidad percibida; no deben interpretarse como una medida directa de calidad subjetiva del audio.
- No se documentan datos sobre sesgos de las voces, acentos regionales cubiertos ni comportamiento ante texto fuera de dominio (números, siglas, extranjerismos).
- No se detalla el dataset de entrenamiento, por lo que no es posible evaluar riesgos de alucinación fonética o de pronunciación errónea en dominios específicos.
- La segmentación en enunciados depende del parámetro `max_tokens` del runtime; frases largas pueden requerir la división manual o automática (`utterancesOfFr`).
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los términos de las muestras de audio y de las voces publicadas en el repositorio.
- El repositorio figura con 0 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es muy limitada.
- El soporte WASM SIMD128 es opcional; en entornos sin él se recurre a JavaScript puro, con una velocidad aproximadamente la mitad que con SIMD (23× frente a 53× en Standard).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ymelka/vocafr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ymelka/vocafr
- Código de la demo (Space): https://huggingface.co/spaces/ymelka/vocafr/tree/main
- Repositorio del runtime `tiny-voca`: https://github.com/yoch/tiny-voca
- Muestras de audio Standard: https://huggingface.co/ymelka/vocafr/resolve/main/samples/standard/claire.wav (y equivalentes para camille, sophie, thomas, david y bruno)
- Muestras de audio Lite: https://huggingface.co/ymelka/vocafr/resolve/main/samples/lite/camille.wav (y equivalentes para sophie, david y bruno)
