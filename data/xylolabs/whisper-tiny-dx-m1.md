# Xylolabs/whisper-tiny-DX-M1

## Resumen

`Xylolabs/whisper-tiny-DX-M1` es una version cuantizada a INT8 del modelo de reconocimiento automatico del habla `openai/whisper-tiny`, empaquetada en grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime `dx-open-runtime`. Lo publica Xylolabs (repositorio con 0 descargas y 0 likes en el momento de la consulta) y su proposito es llevar la inferencia de Whisper a hardware de borde con aceleracion NPU en lugar de GPU o CPU.

El reparto de computo es hibrido: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host calcula el log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El modelo base es `openai/whisper-tiny` (commit `169d4a4341b3`), con licencia Apache 2.0 y soporte declarado unicamente para ingles.

Su relevancia es practica: demuestra una transcripcion en tiempo real (factor de tiempo real de 0,0175 sobre un clip de 11,065 s) con 119,7 MB de memoria de dispositivo y una calidad casi identica a la referencia en FP32 (WER del 9,61 % frente al 9,65 %). No es un modelo nuevo, sino un artefacto de despliegue especifico de plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (base `openai/whisper-tiny`), cuantizado a INT8 y compilado en grafos DXNN |
| Parametros totales | No disponible en la informacion proporcionada (corresponde a los de `openai/whisper-tiny`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s a 16 kHz mono (ventana estandar de Whisper) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (`en`); otros idiomas y traduccion no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (37 grafos, 119,7 MB en dispositivo); libreria `dxrt` |
| Tamano del repositorio | 0,1 GB |
| Modelo base | `openai/whisper-tiny` (commit `169d4a4341b3`) |
| Pipeline | `automatic-speech-recognition` |
| Hardware objetivo | NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper en su variante `tiny`, con entrada de espectrograma log-mel de 80 canales y ventana de 30 segundos. La contribucion de este repositorio no es el entrenamiento, sino la particion del grafo: el encoder completo, las proyecciones del decoder y la cabeza de vocabulario se compilan en 37 grafos DXNN ejecutables en la NPU DX-M1, y el host asume el preprocesado log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. La cuantizacion es INT8 y el modelo base se referencia como relacion `quantized`.

No se proporcionan datos sobre el proceso de cuantizacion (calibracion, metodo exacto, perdida de precision por capa) ni sobre el entrenamiento original de Whisper, que es el de OpenAI. El prompt incluido en `pack/manifest.txt` configura transcripcion en ingles sin marcas de tiempo; no se evaluaron otros idiomas ni tareas de traduccion. El repositorio incluye un runner en C++20 (`src/whisper_dx.cpp`) que se compila contra `dx-open-runtime`, con soporte de DMA fijado en memoria del host (`WHISPER_MODE=fast`, unos 24 MiB) y un runner en Rust anunciado como trabajo futuro.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono de 16 kHz y hasta 30 segundos por segmento.
- Transcripcion sin marcas de tiempo segun el prompt por defecto del paquete.
- Ejecucion en NPU de borde DEEPX DX-M1 con cuantizacion INT8.
- Salida de IDs de tokens (`out/ids.txt`) y fichero de tiempos (`out/timing.json`) para postprocesado con el tokenizer de `openai/whisper-tiny`.
- No soporta, segun la informacion disponible: vision, audio generativo, tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Multilingue: no; solo ingles. Traduccion no evaluada.

## Casos de uso

- Transcripcion en tiempo real en dispositivos de borde: con un factor de tiempo real de 0,0175 sobre un clip de 11,065 s, el modelo transcribe audio en vivo con margen amplio en una NPU DX-M1 de bajo consumo, sin depender de GPU ni de la nube.
- Subtitulado y actas de reuniones en ingles: el runner procesa segmentos de hasta 30 s y devuelve IDs de tokens que se decodifican con el tokenizer de Whisper, lo que permite generar transcripciones y subtitulos en un pipeline local.
- Asistentes de voz embebidos en kioscos o electrodomesticos: al ejecutarse en una tarjeta M.2 con 119,7 MB de memoria de dispositivo, cabe en equipos con restricciones termicas y de espacio donde una GPU no es viable.
- Procesado por lotes de grabaciones cortas en ingles: el WER del 9,61 % en 100 clips de LibriSpeech test-clean (2.186 palabras) lo hace adecuado para indexar o clasificar audio de forma masiva en local.
- Pipelines de accesibilidad (transcripcion de clases o entrevistas): el modelo puede integrarse en un servicio Linux con driver `dxm1-open` para generar texto a partir de audio mono de 16 kHz.
- Prototipado de aplicaciones de voz con requisitos de privacidad: al ejecutarse integramente en hardware local, el audio no sale del dispositivo, lo que encaja en escenarios con datos sensibles.
- Evaluacion de hardware DEEPX: sirve como referencia de rendimiento (0,089 s de encoder, 0,193 s totales) para comparar la NPU DX-M1 con alternativas como whisper.cpp en CPU.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y WER sobre 100 clips adicionales (2.186 palabras):

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion, clip de 11,065 s | 0,193 s (factor de tiempo real 0,0175) |
| Tiempo del encoder | 0,089 s |
| Memoria de dispositivo | 119,7 MB (37 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER, 100 clips de test-clean | 9,61 % (PyTorch FP32: 9,65 %) |

El autor remite a `BENCHMARKS.md` para la comparacion con whisper.cpp y con las cifras publicadas por DEEPX; esos datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- NPU DEEPX DX-M1 en tarjeta M.2 (PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open` (probado con 3.2.2) sobre host Linux.
- Memoria de dispositivo: 119,7 MB para los 37 grafos DXNN.
- Host: se probo con un Ryzen 5 9600X y `OMP_NUM_THREADS=6`; el modo `WHISPER_MODE=fast` fija unos 24 MiB de memoria del host para DMA, por lo que `ulimit -l` debe permitir mas de esa cantidad.
- No cabe en GPU de consumo ni en CPU como destino principal: el artefacto esta compilado para la NPU DX-M1 y no se distribuyen pesos en safetensors ni GGUF.
- Despliegue: runtime `dx-open-runtime` con runner C++20 incluido en `src/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,193 s por clip de 11,065 s (factor de tiempo real 0,0175) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/whisper-tiny-DX-M1` | Los de `whisper-tiny` (no disponible) | Audio de hasta 30 s, 16 kHz mono | WER 9,61 % en 100 clips test-clean; RTF 0,0175 en DX-M1 | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| `openai/whisper-tiny` (FP32) | Los de `whisper-tiny` (no disponible) | Audio de hasta 30 s | WER 9,65 % en los mismos 100 clips | Apache 2.0 | Hugging Face, GPU/CPU |
| `whisper.cpp` (whisper-tiny) | Los de `whisper-tiny` | Audio de hasta 30 s | No disponible en la informacion proporcionada (el autor remite a `BENCHMARKS.md`) | MIT (proyecto whisper.cpp) | GitHub, CPU |

La comparativa se limita a las variantes de `whisper-tiny`; no se aportan datos de modelos de otro tamano ni de otras familias ASR.

## Limitaciones y advertencias

- Solo ingles: el prompt del paquete configura transcripcion en ingles sin marcas de tiempo; otros idiomas y la traduccion no se evaluaron.
- Dependencia fuerte de hardware: el artefacto solo funciona en NPU DEEPX DX-M1 con el driver `dxm1-open` y el runtime `dx-open-runtime`; no es portable a GPU o CPU sin reconvertir.
- La cuantizacion INT8 introduce una degradacion minima en el benchmark (9,61 % frente a 9,65 % de WER), pero no se documenta el impacto en dominios distintos de LibriSpeech (ruido, acentos, audio telefónico).
- Al ser `whisper-tiny`, la precision en audio dificil, nombres propios y terminologia tecnica es limitada en comparacion con variantes mayores de Whisper.
- Riesgo de alucinacion inherente a Whisper en segmentos silenciosos o con ruido; no se documentan mitigaciones en este paquete.
- El runner C++20 es una copia del runtime con el que se midio; el runner en Rust esta anunciado pero no disponible.
- Restricciones de licencia: Apache 2.0 heredada de `openai/whisper-tiny`; se debe consultar el fichero `NOTICE` del repositorio.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-tiny-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-tiny/tree/169d4a4341b33bc18d8881c4b69c2e104e1cc0af
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio de referencia del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Licencia: `LICENSE` y `NOTICE` en el repositorio del modelo
