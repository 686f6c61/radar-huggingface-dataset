# OpenExplorer/Qwen3-TTS-1.7B

## Resumen

Qwen3-TTS-1.7B es una adaptación del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base de Alibaba (Qwen), cuantizada y optimizada por OpenExplorer para ejecutarse sobre el SoC Horizon Matrix6P (plataforma J6P, ARM `aarch64`). El repositorio no distribuye pesos en safetensors ni GGUF genéricos, sino binarios HBM compilados para el acelerador BPU del chip, junto con tablas de consulta y un puente HBRT4 en C++; el modelo sintetiza voz mono a 24 kHz a partir de texto y admite clonación de voz por contexto (ICL) a partir de una grabación de referencia.

Su relevancia actual es práctica: demuestra que un modelo TTS de 1.700 millones de parámetros con clonación de voz puede correr en tiempo real sobre hardware de borde sin GPU ni PyTorch, con un RTF medido de ~0,45–0,48 (es decir, ~9 s de audio generados en 4,3 s en el caso de demostración) y un consumo de 1,83 GB de HBM por variante cuantizada. Incluye servidor compatible con la OpenAI Speech API (`POST /v1/audio/speech`), interfaz web y scripts de despliegue por SSH.

El proyecto es de nicho: la licencia `openexplorer-llm` y la dependencia del BSP de Horizon limitan su uso fuera del Matrix6P. La información pública del repositorio no incluye detalles del entrenamiento original ni resultados de benchmarks académicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (modelo base Qwen3-TTS-12Hz-1.7B-Base; codec de audio a 12 Hz de tokens, con módulos Talker Decode, Code Predictor, `speech_decoder`, `speaker_encoder` y `speech_encoder`; inferencia en 9 grafos BPU) |
| Parámetros totales | 1,7 B (según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4 (`Q4_K_M`) y W8 (`Q8_0`), compilados a HBM para BPU |
| Idiomas soportados | zh, en, de, it, pt, es, ja, ko, fr, ru (más modo `auto`) |
| Licencia | `other` / `openexplorer-llm` (fichero LICENSE en el repo) |
| Formato de pesos | HBM para BPU (`Matrix6P/hbm/W4`, `W8`, 1,83 GB cada uno) + tablas NumPy (`text.npy`, `predictor.npy`, `decoder.npy`, `encoder.npy`, `codec.npy`) y `tokenizer.json` |
| Salida de audio | WAV, MP3, FLAC, PCM; 24 kHz mono |
| Tamaño del repositorio | 5,3 GB |
| Requisitos de ejecución | Horizon Matrix6P (J6P Linux `aarch64`, `/usr/hobot/lib/libbpu.so.2`), Python ≥ 3.10, NumPy ≥ 1.24; sin PyTorch ni GPU |

## Arquitectura y entrenamiento

El repositorio es una redistribución cuantizada del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base usando como origen de pesos cuantizados Serveurperso/Qwen3-TTS-GGUF. La nomenclatura "12Hz" indica un codec de audio que opera a 12 tokens por segundo; sobre esa representación, la tubería de inferencia se divide en Talker Decode, Code Predictor (14 iteraciones por ejecución según el desglose `0,86 + 14×1,02 ms`), un decodificador de códec (`speech_decoder`) y dos codificadores para el modo ICL de clonación de voz: `speaker_encoder` y `speech_encoder`. Todos estos componentes se empaquetan en 9 grafos BPU con pesos deduplicados y se ejecutan mediante `libtts.so` y la cadena de runtime HBRT4 4.15.2.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original aplicó RLHF o DPO. Tampoco se describen innovaciones del entrenamiento; la contribución técnica del repositorio es de despliegue: cuantización W4/W8, compilación de grafos a `nash-p` HBM, caché de la grabación de referencia por voz (el clip Seed-TTS de 6,08 s tarda ~0,15 s en codificarse la primera vez y 0 ms después) y un servidor HTTP con reproducción de audio vía `X-Audio-URL`.

## Capacidades

- Síntesis de voz a partir de texto con salida de 24 kHz mono en WAV, MP3, FLAC o PCM.
- Clonación de voz por few-shot (ICL) a partir de una grabación de referencia (`prepare_voice.py`), cacheada por nombre de voz.
- Diez idiomas explícitos (chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso) más modo `auto`.
- Voz integrada `alloy`, sintetizada artificialmente (6,08 s, sin referencia humana), para casos sin grabación.
- API compatible con OpenAI (`GET /v1/models`, `POST /v1/audio/speech`) con alias `Qwen3-TTS-12Hz-1.7B-Base`.
- Dos variantes servidas simultáneamente como modelos distintos: W4 y W8.
- Interfaz web para probar, escuchar, descargar y copiar URL de audio.
- Ejemplos de cliente Python, benchmark y verificación de API incluidos en `Matrix6P/examples/`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de texto a voz.

## Casos de uso

- Atención al cliente en dispositivos de borde: integración de la API OpenAI Speech en terminales o quioscos con SoC Horizon, con RTF ~0,45 que permite reproducir respuestas casi en tiempo real sin servidor en la nube.
- Clonación de voz para aplicaciones domésticas o industriales: usar una grabación de 6 s para fijar una voz concreta y reutilizarla en todas las peticiones, con coste de codificación cero tras el primer uso gracias a la caché por voz.
- Narración y avisos en español y otros nueve idiomas: el soporte explícito de `spanish` y `auto` permite anuncios de megafonía o accesibilidad con una sola instancia del modelo.
- Integración en tuberías existentes: cualquier aplicación que ya use el SDK de OpenAI para `audio.speech.create` puede apuntar a `TTS_BASE_URL` local sin cambiar código.
- Demostraciones y prototipos en investigación: comparar W4 frente a W8 sirviendo ambos modelos en el mismo proceso para medir diferencias de calidad y latencia (W8 consume 1,83 GB de HBM, igual que W4, por deduplicación de grafos).
- Generación de contenido de audio de forma local sin datos saliendo del dispositivo: útil en entornos con requisitos de privacidad donde no se permite enviar texto a servicios de terceros.
- Evaluación de despliegue BPU: el repositorio incluye `bench.py` y `benchmark.json` con trazas reales, útil para dimensionar aplicaciones sobre Matrix6P.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, Evalua, CER, MOS, etc.) en la información disponible. Los únicos datos son métricas de ejecución en borde:

| Métrica | W4 (`Q4_K_M`) | W8 (`Q8_0`) |
|---|---:|---:|
| Demostración API (ZH + EN, 8,96 s / 7,68 s de audio) | 4,284 s, RTF 0,478 | 3,685 s, RTF 0,480 |
| Clonación Seed-TTS (4 clips, ~20–21 s de audio) | 10,270 s, RTF 0,483 | 9,671 s, RTF 0,482 |
| Coste por trama de 80 ms (voz cacheada) | ~36,1 ms (RTF ≈ 0,45) | ~35,8 ms (RTF ≈ 0,45) |
| Talker Decode en BPU (por trama) | 10,67 ms (puro), 12,31 ms (pared) | 10,56 ms (puro), 12,23 ms (pared) |
| Code Predictor en BPU (por trama) | 15,14 ms (puro), 18,67 ms (pared) | 15,00 ms (puro), 18,61 ms (pared) |
| `speech_decoder` (64 tramas = 5,12 s de audio) | 11,96 ms (~0,19 ms/trama, >400× tiempo real) | 11,93 ms (~0,19 ms/trama, >400× tiempo real) |
| Carga inicial por proceso | ~7,5 s (bind de 9 grafos + HBM) | ~7,5 s |

No se incluye comparativa con otros modelos TTS en el material proporcionado.

## Requisitos de hardware

- Hardware objetivo: SoC Horizon Matrix6P / J6P (`aarch64` Linux) con el BSP que proporciona `/usr/hobot/lib/libbpu.so.2`; no se documenta ejecución en GPUs x86 ni en Apple Silicon.
- Memoria: 1,83 GB de HBM por variante cuantizada (W4 y W8 ocupan lo mismo por la deduplicación de pesos entre las 9 grafos) más 832 MiB de tablas de consulta por variante; despliegue conjunto de W4 y W8 requiere ~5,3 GB de almacenamiento.
- El repositorio incluye `libhbrt4.so` (runtime 4.15.2) y `libtts.so` (~3,4 MiB en total) para `aarch64`; no se requieren PyTorch ni CUDA.
- Dependencias de Python del servidor: `aiohttp`, `numpy`, `soundfile`, `tokenizers`; Python ≥ 3.10 y NumPy ≥ 1.24.
- Despliegue: ejecución local en placa (`sh run.sh -s 8088 --variant W4`), servidor en máquina de desarrollo orquestando una placa por SSH (`--board-ip`, `--board-dir`) o subida temporal con limpieza automática tras 90 s de inactividad (`--stage`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,45–0,48 en placa; ~36 ms por trama de 80 ms de audio; primera carga ~7,5 s; codificación inicial de voz de referencia ~0,15 s para un clip de 6,08 s. El tiempo de espera recomendado del SDK cliente es de 420 s con `max_retries=0`.
- No cabe en GPUs de consumo (RTX 4090, etc.) mediante este repositorio: los artefactos son binarios BPU para `aarch64` y no se ofrecen pesos GGUF/safetensors ejecutables en x86.

## Comparativa con modelos similares

No se dispone de comparativas oficiales en la información proporcionada. A modo de referencia estructural, el modelo base es Qwen/Qwen3-TTS-12Hz-1.7B-Base (mismo tamaño, licencia y disponibilidad de pesos originales en Hugging Face) y los pesos cuantizados provienen de Serveurperso/Qwen3-TTS-GGUF (formato GGUF ejecutable con llama.cpp y, por tanto, sobre CPU/GPU). Frente a esas dos alternativas, la versión de OpenExplorer no mejora calidad ni precisión, solo el despliegue en silicio Horizon Matrix6P; para cualquier otro hardware conviene usar el modelo base o los GGUF de origen. El rendimiento comparado (MOS, CER, latencia) frente a otros TTS no está documentado.

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| OpenExplorer/Qwen3-TTS-1.7B | 1,7 B | no disponible | `openexplorer-llm` | Horizon Matrix6P (BPU) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B | no disponible | licencia original de Qwen (no disponible en detalle) | GPU/CPU genéricos |
| Serveurperso/Qwen3-TTS-GGUF | 1,7 B (cuantizado) | no disponible | derivada (no disponible en detalle) | llama.cpp (CPU/GPU) |

## Limitaciones y advertencias

- Dependencia total del hardware: no funciona sin el runtime BPU y el BSP de Horizon Matrix6P; no es portable a GPU de consumo ni a servidores estándar con este repositorio.
- La licencia `openexplorer-llm` (etiqueta `license: other`) debe revisarse antes de cualquier uso comercial; no se especifican en la información disponible las condiciones de redistribución ni de uso en producción.
- Audios de ejemplo son sintéticos y se declaran generados por IA; no se publican métricas de calidad objetivas (MOS, WER, CER) ni comparación con el modelo base sin cuantizar, por lo que no se puede cuantificar la degradación introducida por W4/W8.
- Los modelos TTS con clonación de voz permiten reproducir la voz de personas a partir de unos pocos segundos de audio; se deben aplicar controles de consentimiento, marca de agua o verificación del hablante en producción.
- Riesgo de alucinación o errores de prosodia en textos largos, números o entidades poco frecuentes; el modo `auto` de idioma puede equivocarse en textos mixtos o cortos.
- No queda documentada la longitud máxima de texto procesable ni el contexto efectivo del modelo; conviene trocear las entradas largas.
- El modelo está optimizado para placa: 7,5 s de carga inicial por proceso y procesamiento secuencial de las 9 grafos; la concurrencia simultánea no está documentada.
- El modelo base está oficialmente entrenado en diez idiomas; la calidad del español y de otros idiomas no declarados no se ha medido en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/OpenExplorer/Qwen3-TTS-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Pesos cuantizados de origen: https://huggingface.co/Serveurperso/Qwen3-TTS-GGUF
- Fichero de licencia en el repositorio: `LICENSE` (https://huggingface.co/OpenExplorer/Qwen3-TTS-1.7B/blob/main/LICENSE)
- Ejemplos de audio en placa: `Matrix6P/examples/w4_zh.wav`, `w4_en.wav`, `w8_zh.wav`, `w8_en.wav`
- Scripts de servidor y cliente: `Matrix6P/web/server.py`, `Matrix6P/web/index.html`, `Matrix6P/examples/client.py`, `Matrix6P/examples/bench.py`, `Matrix6P/examples/verify_api.py`
- No se han encontrado enlaces a papers, blogs o repositorios adicionales en la información disponible.
