# Xylolabs/whisper-large-v3-DX-M1

## Resumen

whisper-large-v3-DX-M1 es una compilación en grafos DXNN con cuantización INT8 de openai/whisper-large-v3, preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1. El modelo no es un entrenamiento nuevo: parte de los pesos del checkpoint `06f233fe06e7` de Whisper large-v3 y los transforma en 237 grafos optimizados para el acelerador de borde, manteniendo la tarea de reconocimiento automático del habla (ASR) en inglés.

La relevancia de esta ficha radica en que documenta un caso de despliegue de un modelo ASR grande (Whisper large-v3, ~1.550 M de parámetros en su versión original) sobre hardware de borde con NPU dedicada, con métricas medidas en una tarjeta DX-M1 M.2. El repositorio ocupa 2,1 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base de OpenAI.

El reparto de cómputo es híbrido: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host (CPU) calcula el log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El runner de referencia es un binario C++20 que enlaza con la librería `dx-open-runtime`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) compilado a grafos DXNN |
| Parametros totales | No disponible en la información proporcionada (modelo base: Whisper large-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s por ventana (16 kHz mono); contexto textual del decoder no especificado |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Inglés (en); otros idiomas y traducción no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (237 grafos) para NPU DX-M1; tamaño del repo 2,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3, un transformer encoder-decoder orientado a ASR y traducción de voz. Esta versión concreta no añade entrenamiento: es una cuantización y compilación a INT8 sobre el checkpoint `06f233fe06e710322aca913c1bc4249a0d71fce1` de `openai/whisper-large-v3`. El proceso de conversión produce 237 grafos DXNN que se cargan en la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`.

La particularidad técnica es la división de trabajo entre NPU y host. La NPU asume el encoder completo, las proyecciones del decoder y la cabeza de vocabulario; el host ejecuta el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El prompt incluido en `pack/manifest.txt` configura transcripción en inglés sin timestamps. El runner de referencia está escrito en C++20 con OpenMP y requiere el driver `dxm1-open` cargado en un host Linux; existe un runner en Rust planificado pero no publicado.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz mono de hasta 30 s por ventana.
- Transcripción sin timestamps según el prompt por defecto del pack.
- Ejecución acelerada en NPU DEEPX DX-M1 con cuantización INT8 y runtime propio (`dx-open-runtime`).
- Salida en identificadores de token decodificables con el tokenizador de `openai/whisper-large-v3`.
- No se han evaluado otros idiomas ni la tarea de traducción de voz.
- No dispone de tool calling, capacidades de agente, visión ni audio de salida.

## Casos de uso

- Transcripción en tiempo casi real en dispositivos de borde: con un factor de tiempo real de 0,4070 medido en una tarjeta DX-M1 M.2, un clip de 11 s se transcribe en 4,5 s, lo que permite integrar ASR en equipos con NPU dedicada y host modesto.
- Procesado por lotes de grabaciones en inglés: el WER de 2,84 % sobre 100 clips de LibriSpeech test-clean lo hace adecuado para pipelines de transcripción offline donde la precisión prima sobre la latencia.
- Subtitulado y actas de reuniones en inglés: la ventana de 30 s por segmento y la decodificación greedy permiten trocear audio largo en bloques y concatenar resultados con el tokenizador de Whisper.
- Integración en sistemas embebidos con Linux: el runner C++20 con OpenMP y el driver `dxm1-open` facilitan el despliegue en hosts x86 con una tarjeta DX-M1 M.2 (PCIe Gen3 x4).
- Evaluación comparativa de aceleradores: las métricas publicadas (tiempo de encoder 2,682 s, memoria de dispositivo 1.920,2 MB) sirven como referencia para comparar la NPU DX-M1 frente a whisper.cpp u otras alternativas.
- Investigación en cuantización INT8 para ASR: el repositorio documenta el método y compara el WER cuantizado (2,84 %) con PyTorch FP32 (3,06 %), útil para estudiar el impacto de la cuantización en modelos de voz.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y WER sobre 100 clips adicionales (2.186 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion (clip de 11,065 s) | 4,504 s (factor de tiempo real 0,4070) |
| Tiempo de encoder | 2,682 s |
| Memoria de dispositivo | 1.920,2 MB (237 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER en 100 clips test-clean | 2,84 % (PyTorch FP32: 3,06 %) |

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open 3.2.2`.
- Memoria de dispositivo: 1.920,2 MB para los 237 grafos DXNN.
- Host Linux x86 con compilador C++20; el benchmark usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- Memoria de host: `WHISPER_MODE=fast` reserva aproximadamente 134 MiB para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- No cabe en GPU de consumo: el modelo está compilado exclusivamente para la NPU DX-M1 mediante grafos DXNN.
- Opciones de despliegue: runner C++20 incluido en `src/` enlazado con `dx-open-runtime`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,504 s por clip de 11,065 s (RTF 0,4070); no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-DX-M1 | No disponible (base Whisper large-v3) | 30 s por ventana | WER 2,84 % en 100 clips test-clean; RTF 0,4070 en DX-M1 | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-large-v3 (FP32) | No disponible en la información | 30 s por ventana | WER 3,06 % en los mismos 100 clips (referencia del autor) | Apache 2.0 | Hugging Face |
| whisper.cpp | No disponible en la información | 30 s por ventana | Comparativa referenciada en `BENCHMARKS.md`, sin cifras en la información proporcionada | No disponible | Repositorio público |

## Limitaciones y advertencias

- Solo se ha evaluado inglés; otros idiomas y la traducción de voz no están soportados en la configuración del pack.
- El prompt por defecto no incluye timestamps; la transcripción con marcas temporales no está verificada.
- Dependencia estricta de hardware: requiere NPU DEEPX DX-M1, firmware 2.7.6 y driver `dxm1-open 3.2.2`; no es ejecutable en GPU ni CPU convencionales.
- El runner de referencia es C++20 y el runner en Rust está planificado pero no disponible.
- `WHISPER_MODE=fast` necesita permisos de bloqueo de memoria (`ulimit -l`) superiores a 134 MiB.
- Riesgo de alucinación propio de Whisper en audio con ruido, silencios o dominios alejados de LibriSpeech; no se han publicado evaluaciones fuera de test-clean.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de `NOTICE` y la atribución a `openai/whisper-large-v3`.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Runtime `dx-open-runtime`: https://github.com/XylolabsInc/dx-open-runtime
- Driver `dxm1-open`: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio de assets y método (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
