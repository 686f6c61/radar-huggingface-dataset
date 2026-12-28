# spizganed/doosha

## Resumen

Doosha es un motor de síntesis de voz neuronal (TTS) de 48 kHz desarrollado por el usuario spizganed, diseñado para ejecutarse íntegramente en C puro y WebAssembly sin dependencias externas. El modelo parte del motor Kyutai Pocket TTS y se ha entrenado sobre el corpus VCTK (concretamente la voz `p307`), con el objetivo de ofrecer una calidad de voz humana a 48 kHz en dispositivos muy limitados: teléfonos Android, Raspberry Pi, portátiles o una pestaña de navegador.

La propuesta diferencial frente a alternativas como Piper/VITS, Kokoro-82M o XTTS es el equilibrio entre calidad y peso: el paquete completo ocupa unos 79 MB (repositorio de 0,3 GB en Hugging Face) y el binario WASM compilado ocupa solo 84 KB, con una velocidad de 3 a 5 veces tiempo real en CPU de teléfono ARM64 y de 2,8 a 3,6 veces tiempo real en navegador con SIMD de una sola hebra. Incluye clonación de voz zero-shot sin reentrenamiento, mediante un script que genera un fichero de voz a partir de una muestra de referencia.

Es relevante ahora porque demuestra que un TTS neuronal de 48 kHz puede integrarse como un único fichero C en cualquier aplicación, sin Python, sin ONNX Runtime y sin GPU, algo que hasta hace poco requería un servidor en la nube o un portátil con tarjeta gráfica dedicada. La licencia de los pesos es CC-BY 4.0 y el código del motor es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Kyutai Pocket TTS; motor de inferencia en C puro) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 en la app Android ARM64 NEON; no se detallan cuantizaciones adicionales |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY 4.0 para los pesos (`model.bin`, `tokens.txt`); Apache 2.0 para el codigo del motor |
| Formato de pesos | Binario propietario `model.bin` + `tokens.txt`; artefacto WASM de 84 KB para navegador |

## Arquitectura y entrenamiento

Doosha se construye sobre el motor Kyutai Pocket TTS, un modelo de texto a voz neuronal que el autor ha reempaquetado para inferencia en C sin dependencias, además de compilarlo a WebAssembly con SIMD. La model card no detalla el número de capas, dimensiones ocultas ni el tipo exacto de bloques (transformer, VITS, flow-matching, etc.), por lo que la arquitectura interna concreta figura como no disponible.

El entrenamiento se realizó sobre el corpus VCTK (University of Edinburgh DataShare), usando la voz identificada como `p307` bajo licencia CC-BY 4.0. No se indica el número de pasos, tokens de audio ni la composición completa del dataset. La innovación técnica destacable no es tanto arquitectónica como de ingeniería: el modelo se ejecuta como un único fichero C con flags `-O3 -ffast-math`, ofrece un CLI (`doosha_cli.c`), un servidor compatible con la API `/v1/audio/speech` de OpenAI (`doosha_serve.c`) y una herramienta Python (`tools/make_voice.py`) para clonación de voz zero-shot a partir de una muestra WAV de referencia. El autor documenta el proceso de entrenamiento en `RECIPE.md` y las lecciones de ingeniería en `LESSONS.md`.

## Capacidades

- Síntesis de voz en inglés a 48 kHz con muestreo de alta fidelidad, orientada a prosodia natural y pronunciación de heterónimos (ejemplos en la model card: "read"/"read", "wind"/"wind").
- Clonación de voz zero-shot sin reentrenamiento: a partir de una muestra de audio de referencia se genera un fichero `my_voice.bin` que se usa como peso de voz.
- Ejecución en CPU sin dependencias: CLI en C, servidor HTTP local compatible con el endpoint `/v1/audio/speech`, y compilación a WebAssembly para navegador.
- Modo de locución con distintos estilos (dev, casual, narración) apreciables en las muestras publicadas.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de texto a voz.
- Capacidades multilingües: solo inglés.
- Punto de integración pensado para dispositivos móviles y sistemas embebidos (app Android nativa ARM64 NEON, Raspberry Pi, navegador).

## Casos de uso

- Asistentes de voz en aplicaciones móviles offline: el modelo se integra como una librería C en una app Android ARM64 y sintetiza respuestas en 91–151 ms hasta el primer sonido, sin servidor ni conexión a internet, lo que permite asistentes que funcionan en modo avión.
- Lectura de notificaciones y mensajes en sistemas embebidos: con CLI en C y 79 MB de peso, cabe en una Raspberry Pi y puede leer alertas en tiempo real con el servidor local OpenAI-compatible.
- Demos en navegador sin backend: el artefacto WASM de 84 KB con SIMD ejecuta a 2,8–3,6 veces tiempo real, lo que permite incrustar TTS en una página estática para lectores web, cursos accesibles o juegos.
- Atención al cliente basada en plantillas: la clonación zero-shot permite generar una voz corporativa específica a partir de una muestra de referencia y desplegarla en un servidor C local detrás de un endpoint compatible con `/v1/audio/speech`, facilitando la migración desde OpenAI TTS.
- Audiolibros y narración de ficción en local: las muestras de "story" y "heteronyms" muestran la calidad a 48 kHz, adecuada para narrar textos con sustrato emocional sin cuotas de nube ni latencia de red.
- Sistemas de accesibilidad en entornos sin GPU: dispositivos de lectura para personas con discapacidad visual, cajeros, kioscos o paneles industriales pueden incorporar el binario C y producir voz de alta calidad sin tarjeta gráfica dedicada.
- Integración en pipelines de CI/CD o herramientas de línea de comandos: el CLI acepta texto y un fichero WAV de salida, por lo que puede usarse en scripts para generar mensajes de error, tutoriales de audio o pruebas automatizadas de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí incluye mediciones de velocidad y tamaño en lugar de métricas de calidad perceptual:

| Metrica | Valor |
|---|---|
| Frecuencia de muestreo | 48 kHz |
| Tamano del paquete de pesos | ~79 MB |
| Tamano del artefacto WASM | 84 KB |
| Latencia hasta primer sonido (Android ARM64 NEON, fp16) | 91–151 ms |
| Velocidad en Android nativo | ~5x tiempo real |
| Velocidad en CLI C (ARM64 NEON) | 3,8 s de audio en 1,79 s (incluyendo carga de 79 MB) |
| Velocidad en navegador (WASM SIMD, 1 hebra) | ~2,8–3,6x tiempo real; ~22 ms / 80 ms por marco |
| Latencia hasta primer sonido en navegador | ~50–150 ms |

La model card compara además el tamaño y la velocidad con Piper/VITS (22 kHz, ~60 MB, ONNX Runtime + espeak), Kokoro-82M (24 kHz, 85–330 MB, ONNX/PyTorch + espeak), Pocket TTS original (24 kHz, ~100 MB, Python/PyTorch) y XTTS/Chatterbox/Orpheus (24 kHz, 2–16 GB, PyTorch + CUDA). El propio autor reconoce que los modelos de varios gigabytes siguen siendo superiores en actuación dramática y más de 20 idiomas, y que Doosha prioriza calidad por megabyte en el rango embebido.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo se ejecuta en CPU; no requiere GPU.
- GPU recomendadas: no aplica; el diseño es explícitamente CPU-only ("no 6 GB desktop GPU").
- Cabe en GPU de consumo: no procede, no se usa GPU en los flujos documentados.
- Cabe en CPU de consumo: sí; medido en un único teléfono Android ARM64 con NEON y fp16 a 91–151 ms hasta el primer sonido, y en navegador con WASM SIMD de una sola hebra a ~2,8–3,6× tiempo real.
- Distribución de memoria: ~79 MB de pesos (`model.bin` y `tokens.txt`), lo que permite cargarlos en Raspberry Pi o portátiles modestos.
- Opciones de despliegue: binario C (`doosha`), servidor HTTP local compatible con `/v1/audio/speech` (`doosha-serve`), artefacto WebAssembly para navegador (demo en HF Space y GitHub Pages), y app Android nativa ARM64 NEON.
- Latencia y throughput: hasta el primer sonido, ~50–150 ms en navegador y 91–151 ms en Android nativo; throughput de ~5× tiempo real en teléfono y ~2,8–3,6× en navegador monohebra. La carga inicial de 79 MB añade latencia de arranque (por ejemplo, 1,79 s para generar 3,8 s de audio en un CLI ARM64).

## Comparativa con modelos similares

| Modelo | Frecuencia | Tamano | Runtime / dependencias | Clonacion de voz | Licencia (pesos) | Disponibilidad |
|---|---|---|---|---|---|---|
| Doosha | 48 kHz | ~79 MB (WASM 84 KB) | C puro sin dependencias; WASM | Si (zero-shot) | CC-BY 4.0 | Peso publico en HF, codigo Apache 2.0 en GitHub |
| Piper / VITS | 22 kHz | ~60 MB | ONNX Runtime + espeak | No | MIT (Piper) / varía VITS | Ampliamente utilizado en local |
| Kokoro-82M | 24 kHz | 85–330 MB | ONNX / PyTorch + espeak (GPL) | No | Apache 2.0 (modelo); dependencias GPL | Muy popular en el ecosistema local |
| Pocket TTS (original) | 24 kHz | ~100 MB | Python + PyTorch | Si | No disponible | Repositorio Kyutai |
| XTTS / Chatterbox / Orpheus | 24 kHz | 2–16 GB | PyTorch + CUDA GPU | Si | No disponible | Requiere GPU de escritorio o nube |

La comparativa de tamaños, frecuencias y disponibilidad de clonación está tomada de la propia model card. Doosha es el único de la lista que ofrece 48 kHz en un binario C/WASM autocontenido ejecutable en teléfono o navegador sin dependencias de Python.

## Limitaciones y advertencias

- Idioma: solo inglés; no se contempla soporte multilingüe ni otros idiomas, a diferencia de modelos de varios gigabytes que manejan más de 20 idiomas.
- Actuación dramática y risas: el autor advierte que los modelos de gran GPU siguen siendo mejores en expresividad dramática; la calidad de Doosha se optimiza para el segmento embebido.
- Voz entrenada sobre una única voz (`p307`) del corpus VCTK: la calidad por defecto está condicionada a esa voz; otras voces dependen de clonación zero-shot, cuya fidelidad no se documenta con métricas.
- Sesgos: no se documentan análisis de sesgos del corpus VCTK ni del modelo; al ser un modelo de una sola voz inglesa, la variedad acentual y demográfica es reducida.
- Riesgo de alucinación de audio: la model card no reporta tasas de fallos de pronunciación, artefactos o saltos de texto, aunque el ejemplo de heterónimos sugiere que se aborda solo en parte.
- Licencia: pesos bajo CC-BY 4.0 (permite uso comercial con atribución), código del motor bajo Apache 2.0; el usuario debe cumplir la atribución a VCTK y a Kyutai Pocket TTS. El código de terceros (espeak, ONNX) de modelos competidores tiene implicaciones distintas (GPL en Kokoro) y no afecta a Doosha, que no los usa.
- Producción: el proyecto es muy reciente (repo creado el 25 de diciembre de 2026) y con un único like y cero descargas en Hugging Face; no hay evidencia pública de estabilidad a largo plazo, cobertura de tests ni mantenimiento continuado.
- Formato propietario: `model.bin` y `tokens.txt` no son safetensors ni GGUF, por lo que no se pueden cargar directamente en vLLM, llama.cpp, Ollama ni TGI; el despliegue está atado al código C del proyecto.
- Sin métricas de calidad: al no haber benchmarks publicados (MOS, CER/WER), la evaluación de calidad debe hacerse mediante escucha de las muestras disponibles.
- Rendimiento en CPU no ARM: no se documentan números para x86-64 ni para Raspberry Pi reales; las cifras se basan en un teléfono Android ARM64 y en navegador.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/spizganed/doosha
- Demo en HF Space: https://huggingface.co/spaces/spizganed/doosha
- Demo en GitHub Pages: https://spizganed.github.io/doosha/
- Reproductor y código fuente (Apache 2.0): https://github.com/spizganed/doosha
- Receta de entrenamiento: https://github.com/spizganed/doosha/blob/main/RECIPE.md
- Bitácora de ingeniería y lecciones: https://huggingface.co/spizganed/doosha/blob/main/LESSONS.md
- Motor base Kyutai Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Corpus VCTK (University of Edinburgh): https://datashare.ed.ac.uk/handle/10283/3443
- Muestras de audio: https://huggingface.co/spizganed/doosha/resolve/main/samples/dev.mp3, https://huggingface.co/spizganed/doosha/resolve/main/samples/casual.mp3, https://huggingface.co/spizganed/doosha/resolve/main/samples/heteronyms.mp3, https://huggingface.co/spizganed/doosha/resolve/main/samples/story.mp3
