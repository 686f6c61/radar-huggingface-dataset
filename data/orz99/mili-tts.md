# orz99/mili-tts

## Resumen

mili-tts es un modelo de síntesis de voz (text-to-speech) en mandarín diseñado para ejecución en dispositivo (*on-device*). Lo publica el usuario orz99 en Hugging Face, tomando como base el trabajo de kevinzhow/mili-tts y la arquitectura chibi-tts/chibi-runtime de simulacra-inc, derivada a su vez de tiny-voca. El modelo convierte texto en chino en audio a 24 kHz con un peso acústico de apenas 4,5 millones de parámetros, lo que lo sitúa en la categoría de TTS ultraligero.

El paquete incluye tres voces dedicadas (dos femeninas, `suqing` y `linxi`, y una masculina, `luchuan`), cada una con el total de la red acústica asignada a un único hablante, además de un frontend neuronal aparte (`mili-yomi-zh` v2) que resuelve polifonía y prosodia, un problema recurrente en el mandarín escrito. Los pesos acústicos se entrenaron a partir de una base de 165 hablantes de AISHELL-3 y se ofrecen en GGUF (Q8_0, Q4_1 y F16) para inferencia en CPU, WebAssembly y entornos embebidos.

Su relevancia actual es práctica: consigue una tasa de error de caracteres (CER) de entre el 1,49 % y el 1,70 % en el conjunto oficial `test-zh` de Seed-TTS-eval con menos de 5 MiB de pesos, una licencia Apache-2.0 limpia para uso comercial y un rendimiento de 28,8 a 30,5 veces tiempo real en un único núcleo de CPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red acústica neuronal compacta tipo chibi-tts (derivada de tiny-voca), más frontend neuronal separado `mili-yomi-zh` v2 para polifonía y prosodia |
| Parametros totales | 4.537.099 (red acústica; el frontend yomi se distribuye como archivo aparte sin recuento publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | GGUF: Q8_0, Q4_1 y F16; también pesos en safetensors para el checkpoint base |
| Idiomas soportados | Chino mandarín (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos acústicos y frontend yomi), safetensors y config.json en `base/model/`, y `last.pt` en `base/` |
| Frecuencia de muestreo | 24 kHz (forma de onda de salida/entrada; la referencia de entrenamiento de AISHELL-3 son clips PCM16 mono a 24 kHz) |
| Voces incluidas | `suqing` (femenina, pn=0.4), `linxi` (femenina, pn=0.6), `luchuan` (masculina, pn=0.6) y el paquete heredado `duo` (v1, suqing + luchuan) |
| Compatibilidad de runtime | `simulacra-inc/chibi-runtime` y `kevinzhow/mili-tts` |

## Arquitectura y entrenamiento

La red acústica sigue la línea de chibi-tts, una arquitectura TTS ultraligera derivada de tiny-voca de Muhammed Nazeem. Cada variante de voz individual (arm A v2) asigna los 4,5 millones de parámetros completos a un solo hablante y parte de un estado base entrenado con 165 hablantes de AISHELL-3 (OpenSLR SLR93, licencia Apache-2.0). El ajuste posterior aplica un pulido espectral/GAN en dos etapas (Stage A y Stage B) con `dropout=0.0` y un valor de `phase_noise` calibrado por voz (0,4 en `suqing`, 0,6 en `linxi` y `luchuan`).

Las voces dedicadas se sintetizaron previamente mediante `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` y `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (ambos Apache-2.0), un detalle relevante para trazabilidad de licencia. El frontend `mili-yomi-zh` v2 es una red neuronal separada que resuelve la lectura de caracteres polifónicos chinos y la prosodia; los experimentos muestran hasta un 98,55 % de acierto en `test.sent` (10.254 frases) y un 93,00 % en `AISHELL-3/test`, con paridad total entre implementaciones Python y Rust.

El repositorio también incluye un kit de *replay* en `base/replay/` con 1.155 clips de 165 hablantes (70,40 minutos, PCM16 mono a 24 kHz) sin solapamiento con los conjuntos de evaluación, pensado para que el comando `mili-tts-zh add-voice` añada nuevas voces sin olvido catastrófico.

## Capacidades

- Síntesis de voz en chino mandarín a 24 kHz para texto plano.
- Tres voces dedicadas con timbres diferenciados (dos femeninas, una masculina) y un paquete heredado con dos voces combinadas.
- Resolución neuronal de polifonía de hanzi (pronunciación contextual de caracteres con lecturas múltiples), no basada en reglas.
- Modelado de prosodia neuronal, con recalibración de `phase_noise` por voz.
- Higiene numérica verificada: 0 errores, 0 NaN/Inf, 0 clipping y 0 tokens `<unk>` sobre 7.522 enunciados sintetizados en Rust real.
- Ejecución en CPU con un solo núcleo y en WebAssembly (`wasm32` con `relaxed-simd`), además de escritorio y móvil.
- No soporta clonación de voz por *prompt* de audio, tool calling ni agentes; es un modelo puramente TTS.

## Casos de uso

- **Lectores de pantalla y accesibilidad en dispositivos**: con 4,82 MiB de pesos Q8_0 y 78,4 MiB de RSS máximo, el modelo puede integrarse en un lector de pantalla para que lea texto en mandarín sin conexión y con latencia imperceptible, gracias a sus 28,8-30,5 veces tiempo real en un solo núcleo.
- **Asistentes y aplicaciones móviles sin conexión**: un paquete Q4_1 de 2,96 MiB cabe en el presupuesto de tamaño de una app móvil y funciona en CPU sin GPU, lo que permite ofrecer respuestas habladas en modo avión o en entornos con conectividad intermitente.
- **Traducción de subtítulos a voz en tiempo real**: la ventaja de velocidad (RTF de 0,033 a 0,036 en un núcleo) permite convertir texto traducido a mandarín en flujos de vídeo o videollamadas manteniendo sincronía con el subtítulo.
- **Sistemas embebidos e IoT doméstico**: con menos de 5 MiB de memoria de pesos y compatibilidad WebAssembly, cabe en paneles de control, electrodomésticos conectados o puntos de información pública que emiten avisos locutados sin depender de la nube.
- **Aplicaciones de aprendizaje de chino**: el frontend `mili-yomi-zh` con un 98,55 % de acierto en lectura de polifonía sirve para que una app de idiomas pronuncie correctamente homógrafos y frases largas, al ser un punto donde los TTS más pequeños fallan con frecuencia.
- **Narración de documentos o artículos en escritorio**: la voz `linxi` ("narradora expresiva", pn=0,6) está pensada para narración, y con licencia Apache-2.0 se puede empotrar en un editor o lector de documentos sin obligaciones de licencia propietaria.
- **Añadir una voz propia en producción**: el kit `base/` (last.pt, model/ y replay/ con 1.155 clips) permite a un equipo entrenar una voz corporativa nueva sin colapsar las otras, mediante `mili-tts-zh add-voice`.

## Benchmarks y rendimiento

El autor publica resultados de `Seed-TTS-eval` (mandarín) con el runtime Rust `chibi-runtime`, el frontend `zh_frontend` y `mili-yomi-zh` v2. No hay comparaciones directas con otros modelos en la información disponible.

| Voz (v2 arm A) | Cuantización | Tamaño | CER micro (`test-zh`, 2.020) | PER de pinyin (con tono / sin tono) | CER micro (`hardcase`, 400) | Similitud ECAPA (`test-zh` 200) | RTF mediano a 1 núcleo (síntesis / E2E) |
|---|---|---|---:|---:|---:|---:|---:|
| `linxi` (femenina) | Q8_0 | 4,82 MiB | 1,493 % | 0,722 % / 0,381 % | 6,578 % | 0,9910 (100 % sep) | 0,0348 (28,8x RT) / 0,0359 (27,9x RT) |
| `suqing` (femenina) | Q8_0 | 4,82 MiB | 1,533 % | 0,738 % / 0,381 % | 6,222 % | 0,9903 (100 % sep) | 0,0345 (29,0x RT) / 0,0356 (28,1x RT) |
| `luchuan` (masculina) | Q8_0 | 4,82 MiB | 1,704 % | 0,873 % / 0,457 % | 6,554 % | 0,9879 (100 % sep) | 0,0328 (30,5x RT) / 0,0339 (29,5x RT) |

Frontend neuronal `mili-yomi-zh` v2:

| Variante | Tamaño | `test.sent` CPP (10.254) | `AISHELL-3/test` | Paridad Python-Rust |
|---|---:|---:|---:|---:|
| `mili-yomi-zh-q8_0.gguf` | 2,86 MiB | 98,55 % | 93,00 % | 100 % |
| `mili-yomi-zh-q4_1.gguf` | 1,88 MiB | 98,53 % | 93,00 % | 100 % |

## Requisitos de hardware

- **VRAM**: no requiere GPU. En CPU, el paquete Q8_0 carga en 0,7-0,9 ms y alcanza un pico de RSS de 78,3-78,5 MiB; el Q4_1 es aún menor (pesos de 2,96 MiB acústicos y 1,88 MiB del frontend, sin dato de RSS publicado).
- **GPU recomendadas**: no aplica; está optimizado para CPU. Si se dispusiera de GPU no se documenta ruta de aceleración.
- **Cabe en GPU consumer**: sí, en cualquier tarjeta actual, pero no es su escenario objetivo; el modelo está pensado para CPU de escritorio, servidor, móvil y WebAssembly.

- **Rendimiento en CPU**: 28,8-30,5 veces tiempo real en síntesis y 27,9-29,5 veces en extremo a extremo con `RAYON_NUM_THREADS=1` (mediana de 5 pasadas).
- **Opciones de despliegue**: `simulacra-inc/chibi-runtime` (Rust) y la CLI `kevinzhow/mili-tts` (`mili-tts-zh add-voice`). Compatible con WebAssembly `wasm32` `relaxed-simd`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (es un modelo TTS, no un LLM).
- **Latencia**: el RTF inferior a 0,036 implica que una frase de 10 segundos se sintetiza en menos de 0,36 segundos en un núcleo.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos TTS en la información disponible. Para dar contexto de categoría, la ficha incluye los datos del propio modelo y los de los dos componentes de referencia que el autor cita como origen:

| Modelo | Parametros | Tamaño de pesos | Licencia | Notas |
|---|---|---|---|---|
| mili-tts (este modelo) | 4,54 M | 2,96-8,81 MiB (GGUF acústico) + 1,88-2,86 MiB (frontend) | Apache-2.0 | TTS en mandarín en dispositivo, CPU única, 3 voces |
| Qwen3-TTS-12Hz-1.7B | 1.700 M | no disponible en la información | Apache-2.0 | Usado por el autor como fuente para sintetizar las voces; mucho mayor |
| tiny-voca | no disponible | no disponible | Apache-2.0 | Arquitectura original de la red acústica |

## Limitaciones y advertencias

- **Cobertura lingüística**: solo chino mandarín. No hay soporte documentado de otros idiomas ni de mezcla de lenguas.
- **Voces fijas**: las voces vienen predefinidas; no se documenta clonación por *prompt* ni control de estilo/emoción, salvo añadiendo voces con el comando `add-voice`.
- **Muestras de evaluación**: los CER publicados proceden de un modelo de 4,5 M de parámetros; el conjunto `hardcase` sube a 6,2-6,6 %, por encima del 1,5-1,7 % de `test-zh`. En entradas atípicas el error se incrementa de forma notable.
- **Similitud de hablante**: ECAPA de 0,9879-0,9910 mide similitud interna de la red, no calidad perceptual subjetiva; no se han publicado pruebas de MOS o PESQ.
- **Licencia**: Apache-2.0 permite uso comercial y no comercial, pero las voces se sintetizaron con Qwen3-TTS (Apache-2.0). Cualquier red produce aplicaciones derivadas de esas voces debería conservar la atribución al proyecto.
- **Producción**: el autor reporta 0 errores numéricos sobre 7.522 enunciados, pero no hay información de latencia en móvil ni de comportamiento del frontend yomi con texto fuera de dominio (por ejemplo, inglés, URLs, números, código).
- **Un solo runtime verificado**: la evaluación se hizo sobre `chibi-runtime` (Rust); no se documentan puertos a otros runtimes de GGUF.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orz99/mili-tts
- Repositorio original y CLI: https://github.com/kevinzhow/mili-tts
- Runtime Rust: https://github.com/simulacra-inc/chibi-runtime
- Arquitectura chibi-tts: https://github.com/simulacra-inc/chibi-tts
- Arquitectura upstream tiny-voca: https://github.com/n4ze3m/tiny-voca
- Corpus AISHELL-3 (OpenSLR SLR93): https://www.openslr.org/93/
- Voces de referencia Qwen3-TTS VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Voces de referencia Qwen3-TTS Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
