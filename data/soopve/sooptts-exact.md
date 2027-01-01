# SoopVE/SoopTTS-Exact

## Resumen

SoopTTS-Exact es una optimización de inferencia de FireRedTTS3-Base, el modelo de síntesis de voz de FireRedTeam, publicada por Vasyl Sup (SoopVE). No se trata de un reentrenamiento: el autor parte de los pesos originales de FireRedTTS3-Base y los reempaqueta para reducir el tamaño del bundle (6,79 GiB frente a los 11,46 GiB originales, un 40,74 % menos) y acelerar la síntesis en una NVIDIA GeForce RTX 3090 bajo Linux x86-64.

El proyecto incluye un cargador propio, kernels CUDA/Triton y dos voces en ucraniano (Tetiana y Mykyta, derivadas de perfiles de Yehor/opentts-uk). El objetivo declarado es síntesis de voz en ucraniano con coincidencia bit a bit respecto a la referencia en FP32 y PCM16 WAV, verificada sobre 64 enunciados de prueba. La relevancia actual reside en que demuestra que es posible reducir a la mitad el tamaño de los artefactos de un TTS de pesos abiertos y multiplicar por 5-7 la velocidad de síntesis sin degradar la salida numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FireRedTTS3-Base (modelo TTS con decoder RedAE y encoder CAM++; arquitectura interna detallada no disponible en la información proporcionada) |
| Parametros totales | no disponible (bundle de 6,79 GiB, sin desglose de parámetros) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (síntesis por enunciado; el modo Batch planifica hasta 6 enunciados independientes) |
| Tipos de cuantizacion | no disponible (se mantiene precisión FP32/PCM16 de la referencia; packing de pesos sin cuantización declarada) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (15 ficheros: `compact_core--`, `synth--`, `voices--` más `config.json`) |

## Arquitectura y entrenamiento

SoopTTS-Exact no entrena un modelo nuevo: es una reconstrucción de los pesos de FireRedTTS3-Base en la revisión `dcf1bdcd1b8b25b382fa84c3e34eb82e3054a610`. La optimización consiste en omitir parámetros no utilizados en inferencia, mover la tabla de embeddings de texto a memoria de host, empaquetar determinados pesos y separar las dos mitades de RedAE (core de síntesis y decoder) para poder cargarlas de forma independiente. Además, la adición de voces nuevas se ejecuta en un proceso efímero que transfiere las capas transformer a CUDA según demanda y libera las asignaciones al salir.

La validación reportada indica coincidencia bit a bit con la implementación de referencia PyTorch SDPA en FP32 y PCM16 WAV sobre 64 enunciados. En una RTX 3090, 38,24 segundos de voz ucraniana tardaron 29,167 s con la referencia, 5,194 s en modo Live y 3,770 s en modo Batch tras el warm-up (sin contar carga de modelo, compilación, warm-up ni exportación WAV). Los kernels propios están implementados en CUDA y Triton.

## Capacidades

- Síntesis de voz (text-to-speech) en ucraniano con dos voces incluidas: Tetiana y Mykyta.
- Modo Live: devuelve un enunciado completo cada vez.
- Modo Batch: planifica hasta seis enunciados independientes en paralelo con el mismo modelo.
- Verificación de integridad en el arranque: comprueba versión y SHA-256 de `config.json` y los 15 ficheros de pesos frente a un manifiesto fijado, y compara seis formas de onda de referencia por modo antes del uso normal.
- Ejecución offline una vez instalado (la primera instalación requiere internet para dependencias y código fuente de FireRedTTS3).
- Añadido de voces nuevas mediante proceso efímero con transferencia de capas a CUDA.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Locución de artículos y boletines en ucraniano: el modo Batch permite sintetizar un fichero de texto dividido en hasta seis enunciados en paralelo, reduciendo el tiempo total de generación de audio para podcast o lectura de noticias.
- Audiolibros y contenido largo en ucraniano: la coincidencia bit a bit con la referencia permite integrar el modelo en un pipeline existente basado en FireRedTTS3 sin cambiar la salida esperada por la cadena de postproducción.
- Atención al cliente en ucraniano: el modo Live devuelve enunciados completos uno a uno, adecuado para respuestas habladas en un bot telefónico o de mensajería con latencia baja en GPU dedicada.
- Accesibilidad y lectura de pantalla: síntesis offline en local para usuarios que necesitan leer documentos en ucraniano sin enviar texto a servicios en la nube.
- Doblaje y locución de vídeo: dos perfiles de voz reutilizables (Tetiana, Mykyta) con perfiles acústicos decodificables, útiles para prototipos de doblaje en producción audiovisual.
- Investigación en clonación de voz zero-shot: el proyecto conserva la funcionalidad de clonación de FireRedTTS3-Base, orientada exclusivamente a investigación académica según el disclaimer del autor original.
- Desarrollo de aplicaciones embebidas o de escritorio en Linux x86-64 con GPU NVIDIA: el bundle reducido (6,79 GiB) y la posibilidad de cargar por separado las mitades de RedAE facilitan despliegues con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se reportan mediciones de latencia de inferencia en una RTX 3090 con 38,24 segundos de voz ucraniana:

| Modo | Tiempo (s) | Notas |
|---|---:|---|
| Referencia PyTorch SDPA | 29,167 | Referencia FP32 |
| SoopTTS Live | 5,194 | Tras warm-up |
| SoopTTS Batch | 3,770 | Tras warm-up, hasta 6 enunciados paralelos |

Estas cifras excluyen carga de modelo, compilación, warm-up y exportación WAV, y solo están validadas en el entorno medido (RTX 3090, Linux x86-64).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bundle completo ocupa 6,79 GiB (5,67 GiB de síntesis más 1,12 GiB de voces) y las voces nuevas se cargan en un proceso efímero que libera memoria al salir, por lo que el pico de VRAM durante la síntesis es inferior a los 6,79 GiB.
- GPU medida y recomendada: NVIDIA GeForce RTX 3090. Otras GPU no han sido validadas según el autor.
- Cabe en GPU de consumo: la única configuración validada es la RTX 3090; no se documenta compatibilidad con otras tarjetas de consumo, ni con GPU de datacenter como A100 o H100.
- Opciones de despliegue: cargador y lanzador propios del repositorio GitHub (`run.sh`), con kernels CUDA y Triton; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,194 s en modo Live y 3,770 s en modo Batch para 38,24 s de audio (RTX 3090, tras warm-up).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoopTTS-Exact | no disponible (bundle 6,79 GiB) | no disponible | 3,770 s / 5,194 s para 38,24 s de audio en RTX 3090 | Apache-2.0 | Hugging Face + GitHub |
| FireRedTTS3-Base | no disponible (assets 11,46 GiB) | no disponible | 29,167 s para 38,24 s de audio en RTX 3090 (referencia) | Apache-2.0 | Hugging Face |
| Otras alternativas TTS en ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa disponible es frente al modelo base del que deriva: mismo resultado numérico (bit a bit) con un 40,74 % menos de tamaño de bundle y una reducción de latencia de 29,167 s a 3,770 s en modo Batch en el entorno medido.

## Limitaciones y advertencias

- Solo se ha validado en NVIDIA GeForce RTX 3090 con Linux x86-64; otros hardware, software o entradas no están validados según el autor.
- El idioma soportado es únicamente ucraniano; no hay datos de cobertura multilingüe.
- La clonación de voz zero-shot está restringida a investigación académica según el disclaimer de FireRedTeam; deben usarse solo voces autorizadas y divulgar que la voz es sintética.
- Las limitaciones de sesgo, riesgo de alucinación y calidad subjetiva del habla no están documentadas en la información proporcionada.
- La primera instalación requiere acceso a internet para dependencias y código fuente de FireRedTTS3; solo la síntesis posterior funciona offline.
- Las mediciones de latencia excluyen carga de modelo, compilación, warm-up y exportación WAV, por lo que no representan el tiempo extremo a extremo de un servicio en producción.
- El proyecto es una optimización independiente de terceros (Vasyl Sup), no una publicación oficial de FireRedTeam; conviene revisar `LICENSE`, `NOTICE` y `THIRD_PARTY.md` antes de uso comercial.
- Las voces de ejemplo provienen de Yehor/opentts-uk (Tetiana y Mykyta) y conservan características acústicas decodificables; las grabaciones WAV originales están excluidas.

## Enlaces

- Hugging Face: https://huggingface.co/SoopVE/SoopTTS-Exact
- Repositorio GitHub: https://github.com/soopve/SoopTTS
- Instrucciones en ucraniano: https://github.com/soopve/SoopTTS/blob/main/README.uk.md
- Mediciones: https://github.com/soopve/SoopTTS/tree/main/benchmarks
- Release v1.0.0 (ZIP): https://github.com/soopve/SoopTTS/releases/download/v1.0.0/SoopTTS-Exact-v1.0.0.zip
- Verificación de coincidencia exacta: https://github.com/soopve/SoopTTS#what-exact-means
- Modelo base FireRedTTS3-Base (pesos): https://huggingface.co/FireRedTeam/FireRedTTS3/tree/dcf1bdcd1b8b25b382fa84c3e34eb82e3054a610
- Repositorio FireRedTTS3: https://github.com/FireRedTeam/FireRedTTS3
- Disclaimer de uso de FireRedTeam: https://github.com/FireRedTeam/FireRedTTS3#usage-disclaimer
- Dataset de voces Yehor/opentts-uk: https://huggingface.co/datasets/Yehor/opentts-uk
