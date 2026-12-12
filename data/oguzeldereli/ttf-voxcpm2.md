# oguzeldereli/ttf-VoxCPM2

## Resumen

ttf-VoxCPM2 es una versión con pesos ternarios del modelo de síntesis de voz VoxCPM2 (2B parámetros, 30 idiomas, audio a 48 kHz) desarrollado originalmente por OpenBMB. El autor de esta conversión, oguzeldereli, aplica cuantización ternaria de 1.58 bits (valores {-1, 0, +1} por peso con una escala por fila) a los modelos de lenguaje del sistema (el LM texto-semántico, el LM residual y el encoder local), mientras que el transformer de difusión (DiT) se mantiene a 8 bits. El resultado es un archivo de modelo de 827 MB que, junto al VAE de audio, ocupa entre 5,3 y 15 veces menos que la versión completa en bf16 (4,96 GB).

La relevancia de esta ficha es doble. Por un lado, demuestra que la cuantización extrema ternaria es viable en un sistema TTS completo sin degradar la naturalidad percibida: en pruebas de escucha ciegas, esta versión obtiene una puntuación media de 3,02 frente a 2,75 del modelo a precisión completa. Por otro, rompe la dependencia de Python y PyTorch: se ejecuta en un runtime propio en C++ (ttf-home) sobre GPU NVIDIA o CPU, lo que abre la puerta a despliegues embebidos y de bajos recursos.

La versión actual (17 de noviembre de 2026) corrige los problemas de sonido metálico y robótico de la primera entrega (13 de noviembre), que también cuantizaba el DiT a ternario; ahora el DiT se almacena en Q8_0 y los LM ternarios se reentrenaron 1500 pasos adicionales mediante destilación del modelo a precisión completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS híbrido: LM texto-semántico + LM residual + encoder local (ternarios) + transformer de difusión (DiT, 8 bits) + VAE de audio |
| Parámetros totales | 2B (modelo base VoxCPM2) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternario 1.58 bits (LM), Q8_0 (DiT), VAE en f32, bf16, Q8_0, Q4_K y Q4_0 |
| Idiomas soportados | 30: zh, en, ar, my, da, nl, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | .ttf (formato propio del runtime ttf-home); un solo archivo o dividido en modelo + VAE |

## Arquitectura y entrenamiento

El sistema parte de VoxCPM2, un modelo de síntesis de voz de 2B parámetros que genera audio a 48 kHz en 30 idiomas. La conversión ternaria afecta a tres componentes: el LM texto-semántico, el LM residual y el encoder local, cuyos pesos se restringen a {-1, 0, +1} con una escala por fila. El DiT, encargado de transformar la salida del LM en características de audio, se mantiene con pesos redondeados a 8 bits (Q8_0) porque en la primera versión ternaria se identificó como el origen del sonido metálico. Los LM ternarios se entrenaron 1500 pasos adicionales mediante destilación del modelo a precisión completa para adaptarse al DiT de 8 bits.

El VAE de audio se ofrece en varias precisiones (f32, bf16, Q8_0, Q4_K, Q4_0), con el Q8_0 de 100 MB como opción recomendada y el Q4_K de 54 MB como la más pequeña con calidad aceptable (similitud de hablante de 0,928 frente a 0,933). Desde el 17 de noviembre de 2026, los archivos VAE incluyen también el encoder, necesario para la clonación de voz con `--ref`. El runtime ttf-home está escrito en C++17 y usa CMake y, opcionalmente, el toolkit CUDA; no requiere Python ni PyTorch.

## Capacidades

- Síntesis de voz zero-shot: genera voz a partir de texto sin referencia de audio, con la voz determinada por el modelo.
- Clonación de voz: con `--ref clip.wav` clona la voz de un clip de 5 a 20 segundos, sin necesidad de transcripción.
- Multilingüe: 30 idiomas, incluidos chino, inglés, árabe, español, francés, alemán, hindi, japonés, coreano, portugués, ruso y tailandés, entre otros.
- Audio a 48 kHz.
- Generación por lotes: modo `--list jobs.tsv` para procesar múltiples textos con semilla opcional por línea.
- Control del muestreador de difusión: `--timesteps` y `--cfg` para ajustar el proceso de generación.
- Reintento de casos fallidos: `--retry-badcase N` regenera respuestas que se descontrolan, como el `retry_badcase` de VoxCPM2.
- Ejecución en CPU o GPU NVIDIA (`--device cpu|cuda`), con un hilo por núcleo físico en CPU salvo que se indique `--threads N`.
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz para aplicaciones de accesibilidad: lectura de textos largos en 30 idiomas con un modelo de 827 MB que cabe en dispositivos con recursos limitados y se ejecuta sin Python ni PyTorch.
- Clonación de voz para doblaje y localización: a partir de un clip de 5 a 20 segundos se genera audio en el idioma de destino con la voz del hablante original, con una similitud de hablante de 0,933 en las pruebas del autor.
- Generación por lotes de audiolibros o pódcast: el modo `--list jobs.tsv` permite procesar cientos de fragmentos de texto en una sola ejecución, con semilla fija para reproducibilidad.
- Asistentes de voz embebidos: al ejecutarse en CPU con un runtime C++ sin dependencias de Python, es adecuado para integrarse en sistemas con requisitos estrictos de despliegue.
- Prototipado rápido de voces para videojuegos: la clonación zero-shot y el control del muestreador de difusión permiten generar variantes de voz sin entrenamiento adicional.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de pesos ternarios en modelos generativos de audio, con métricas automáticas (UTMOS, WER, similitud de hablante) y pruebas de escucha publicadas.
- Generación de voces para contenidos multilingües: cobertura de 30 idiomas con un único modelo, útil para empresas que necesitan síntesis de voz en mercados diversos sin mantener un modelo por idioma.

## Benchmarks y rendimiento

Prueba de escucha ciega del autor (16 clips por modelo, mismas 8 frases con dos semillas, puntuación de 1 a 4):

| Modelo | Puntuación media | Metálico/robótico | Muy bueno o perfecto |
|---|---|---|---|
| VoxCPM2 (precisión completa) | 2,75 | 1/16 | 6/16 |
| ttf-VoxCPM2 (esta versión) | 3,02 | 1/16 | 7/16 |
| ttf-VoxCPM2 (primera versión) | 1,66 | 8/16 | 0/16 |

Métricas automáticas (100 ítems en inglés y 20 en chino, emparejados con el modelo a precisión completa; UTMOS para naturalidad, Whisper-large-v3 para transcripción, WavLM para similitud de hablante):

| Modelo | UTMOS en | WER en | Similitud de hablante | CER zh |
|---|---|---|---|---|
| VoxCPM2 (precisión completa) | 4,25 | 2,70% | 0,960 | 0,91% |
| ttf-VoxCPM2 (esta versión) | 4,31 | 2,61% | 0,956 | 1,48% |

Clonación de voz en 20 hablantes de LibriTTS-R test-clean (texto de un clip, referencia de otro clip del mismo hablante): similitud de hablante de 0,933 frente a 0,926 del VoxCPM2 a precisión completa en el mismo modo y 0,936 entre dos clips reales del hablante; en zero-shot, 0,670. WER del 1,9%, igual que a precisión completa. CER en chino: 30 frases de FLEURS, 2098 caracteres por modelo, dos semillas, zero-shot.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 827 MB y el VAE entre 54 y 375 MB; en total, aproximadamente 0,9 a 1,2 GB para inferencia.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, con menos de 1,2 GB de pesos, cualquier GPU con al menos 2 GB de VRAM es suficiente; también se ejecuta en CPU.
- Opciones de despliegue: runtime propio ttf-home (C++17, CMake, CUDA opcional); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el runtime ofrece la opción `-v` para medir tiempos.
- En CPU usa un hilo por núcleo físico salvo que se indique `--threads N`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|---|
| ttf-VoxCPM2 | 2B | no disponible | 30 | Apache 2.0 | .ttf (runtime propio) | 827 MB + VAE 54-375 MB |
| VoxCPM2 (precisión completa) | 2B | no disponible | 30 | Apache 2.0 | PyTorch | 4,96 GB (bf16) + VAE |
| ttf-VoxCPM2 (primera versión) | 2B | no disponible | 30 | Apache 2.0 | .ttf | no disponible |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El CER en chino es peor que el del modelo a precisión completa (1,48% frente a 0,91%).
- La clonación de voz requiere el VAE con encoder; los archivos VAE anteriores al 17 de noviembre de 2026 no lo incluyen y `--ref` falla con un mensaje de error.
- El VAE Q4_0, aunque ocupa lo mismo que el Q4_K, ofrece peor calidad; se recomienda Q4_K.
- El runtime ttf-home es necesario; no es compatible con PyTorch, vLLM, llama.cpp ni otras herramientas estándar.
- La compilación con CUDA puede fallar si la versión de gcc es más reciente que la soportada por el toolkit CUDA; se indica usar `-DCMAKE_CUDA_HOST_COMPILER` o actualizar CUDA.
- La prueba de escucha es de un solo oyente y 16 clips, por lo que los resultados subjetivos tienen un tamaño de muestra reducido.
- No se han publicado datos sobre sesgos, riesgo de alucinación en la síntesis ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre el uso de voces clonadas.
- El repositorio tiene 0 descargas y 3 likes, lo que indica una adopción muy temprana y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzeldereli/ttf-VoxCPM2
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Runtime ttf-home: https://github.com/oguzeldereli/ttf-home
- Revisión de la primera versión: `b493f92`
- Revisión con DiT en bf16: `6391b4c`
