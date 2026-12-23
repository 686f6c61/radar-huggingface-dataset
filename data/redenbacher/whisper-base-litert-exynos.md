# redenbacher/whisper-base-litert-exynos

## Resumen

`redenbacher/whisper-base-litert-exynos` es una compilación ahead-of-time del modelo de reconocimiento automático del habla Whisper Base de OpenAI, empaquetada en formato LiteRT (`.tflite`) para ejecutarse íntegramente sobre las NPU de los SoC Samsung Exynos 2500 (E9955) y Exynos 2600 (E9965). El modelo parte del fichero `whisper_base_30s_f32.tflite` publicado por `litert-community`, mantiene sin cambios las firmas `encode` y `decode`, y coloca las 878 operaciones del grafo en la NPU mediante el plugin compilador de Samsung y Exynos AI LiteCore 1.3.0.

Su relevancia radica en que permite inferencia de speech-to-text de Whisper Base totalmente en el acelerador NPU de un smartphone, sin depender de la GPU ni de la CPU, con tiempos de ejecución del orden de decenas de milisegundos por bloque de 30 s en el caso medido. Es un artefacto muy experimental: solo se ha probado parcialmente el fichero de Exynos 2500, y el autor advierte explícitamente de que el compilador de Samsung puede producir resultados numéricamente incorrectos sin emitir error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base de OpenAI), compilado a LiteRT/TFLite con todas las operaciones en NPU |
| Parametros totales | ~74 M (Whisper Base; dato no indicado en la model card, derivado del modelo base `openai/whisper-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (entrada `whisper_base_30s_f32.tflite`) |
| Tipos de cuantizacion | Float32 (ficheros `_f32.tflite`); no se ofrecen variantes cuantizadas |
| Idiomas soportados | No disponible en la model card (Whisper Base multilingue en su version original) |
| Licencia | Apache 2.0 (conversion LiteRT); modelo original Whisper bajo MIT |
| Formato de pesos | TFLite / LiteRT (`whisper_base_30s_f32_Samsung_E9955.tflite`, `whisper_base_30s_f32_Samsung_E9965.tflite`); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un Whisper Base estándar (encoder-decoder transformer con atención, ~74 M de parámetros) entrenado originalmente por OpenAI sobre datos de audio etiquetado a gran escala, con la ventana característica de 30 s y tokenización multilingüe. No hay reentrenamiento ni ajuste fino: la model card indica explícitamente "No other changes" respecto al fichero `whisper_base_30s_f32.tflite` de `litert-community`.

La innovación técnica está en la compilación: se usó LiteRT 2.4.1 con el plugin compilador de Samsung y Exynos AI LiteCore 1.3.0 (`apply_plugin_main --soc_manufacturer=Samsung --soc_model=E9955 --samsung_soc_model=E9955`, o `E9965`), de modo que las 878 operaciones quedan asignadas a la NPU. El autor documenta un parche necesario en el plugin: este indexaba los tensores por índice, lo que provoca colisiones tras inline de operaciones compuestas (el compilador de Samsung falla con "Tensor's producer must be unique"); la corrección pasa a indexar por tensor. En tiempo de ejecución se usa `CompiledModel` de LiteRT sobre la NPU a través de la librería de dispatch de Samsung, que invoca el runtime nativo `libenn_public_api_cpp.so` del dispositivo.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre ventanas de audio de 30 s, con las firmas `encode` y `decode` intactas respecto al TFLite original.
- Ejecución íntegra en NPU de Exynos 2500 / Exynos 2600 (878 operaciones en NPU), sin fallback a CPU/GPU documentado.
- Compatibilidad binaria con el pipeline de LiteRT mediante `CompiledModel` y la librería de dispatch de Samsung.
- Capacidades multilingües heredadas de Whisper Base (no verificadas ni listadas en esta compilación).
- No se documentan tool calling, function calling, agentes, modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en dispositivo en smartphones Galaxy con Exynos 2500/2600: integrar el `.tflite` en una app Android usando `CompiledModel` de LiteRT para transcribir notas de voz de hasta 30 s por bloque sin enviar audio a la nube, con la ventaja de privacidad y de latencia de decenas de milisegundos por bloque (72-95 ms medidos en `encode`).
- Subtitulado offline de grabaciones cortas: procesar audio en segmentos de 30 s encadenando `encode`/`decode` para generar subtítulos en local en dispositivos sin conectividad.
- Dictado por voz en aplicaciones de productividad: alimentar un campo de texto con la salida del `decode` en un flujo de captura de voz de baja latencia aprovechando la NPU.
- Prototipado de ASR en el borde (edge AI): usar el modelo como referencia para validar pipelines LiteRT + NPU antes de escalar a variantes mayores o a otros SoC.
- Investigación sobre compilación AOT para NPU: el repositorio documenta el parche al plugin de Samsung y los comandos de compilación, por lo que sirve como caso reproducible para estudiar asignación de operaciones a NPU y verificación numérica.
- Clasificación y extracción de comandos de voz en asistentes locales: transcribir utterances cortos y pasarlos a un parser posterior en el propio dispositivo, sin salida a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento son los del autor para el fichero de Exynos 2500 en un Galaxy Z Flip7 con entrada pseudoaleatoria:

| Metrica | Valor |
|---|---|
| Tiempo de carga de `encode` | 1,2 s |
| Tiempo por ejecución de `encode` | 72-95 ms |
| Repetibilidad | 3 ejecuciones con salidas idénticas |
| Similitud con el original en PC | coseno 0,999996 |
| Cobertura de pruebas | Solo `encode` en Exynos 2500; `decode`, audio real y fichero de Exynos 2600 sin verificar |

## Requisitos de hardware

- Hardware objetivo: NPU de Samsung Exynos 2500 (E9955) y Exynos 2600 (E9965); no está pensado para GPU ni CPU genéricas.
- VRAM/RAM estimada: no disponible; el repo ocupa 0,4 GB y los pesos están en float32.
- GPU recomendadas: no aplica (modelo compilado para NPU). No cabe en GPU consumer en el sentido habitual porque el artefacto es un binario TFLite específico de SoC.
- Despliegue: LiteRT `CompiledModel` con la librería de dispatch de Samsung y el runtime `libenn_public_api_cpp.so` del dispositivo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 72-95 ms por ejecución de `encode` en Exynos 2500 (medición única con entrada pseudoaleatoria); sin datos de `decode` ni de throughput de transcripción completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `redenbacher/whisper-base-litert-exynos` | ~74 M | 30 s de audio | Sin benchmarks; `encode` 72-95 ms en Exynos 2500 | Apache 2.0 (MIT el original) | Hugging Face, 0 descargas, 0 likes |
| `litert-community/whisper-base` | ~74 M | 30 s de audio | No disponible en esta ficha | Apache 2.0 | Hugging Face (fuente del TFLite) |
| `redenbacher/whisper-tiny-litert-exynos2500` | ~39 M | 30 s de audio | Según el autor, mismo texto que la GPU en un Galaxy Z Flip7 | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | ~74 M | 30 s de audio | Benchmarks públicos de OpenAI (no reproducidos aquí) | MIT | Hugging Face / GitHub |

## Limitaciones y advertencias

- Verificación incompleta: solo se probó `encode` del fichero de Exynos 2500, una vez, con entrada pseudoaleatoria; `decode`, audio real y el fichero de Exynos 2600 no se comprobaron.
- Riesgo de corrección numérica: el propio autor advierte de que el compilador de Samsung puede producir números incorrectos sin emitir error; recomienda comparar las salidas con el fichero plano antes de confiar en ellas.
- Dependencia de hardware y runtime propietarios: requiere NPU Exynos 2500/2600, LiteRT con dispatch de Samsung y `libenn_public_api_cpp.so`; no es portable a otros SoC.
- Sin cuantización: solo hay variantes float32, lo que limita el ahorro de memoria y el rendimiento frente a alternativas int8.
- Ventana de 30 s: audio más largo exige segmentación y ensamblado manual de transcripciones.
- Idiomas no documentados en esta compilación; el soporte multilingüe se hereda de Whisper Base pero no está verificado aquí.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios o dominios no vistos; sin evaluación específica en esta build.
- Licencia: Apache 2.0 para la conversión LiteRT y MIT para Whisper original; el uso comercial está permitido, pero el runtime de Samsung y el compilador pueden tener sus propias condiciones.
- Madurez: 0 descargas y 0 likes en Hugging Face; no es un artefacto validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/redenbacher/whisper-base-litert-exynos
- Modelo fuente LiteRT: https://huggingface.co/litert-community/whisper-base
- Build relacionada (Whisper Tiny para Exynos 2500): https://huggingface.co/redenbacher/whisper-tiny-litert-exynos2500
- Whisper de OpenAI (codigo): https://github.com/openai/whisper
- Licencia MIT de Whisper: https://github.com/openai/whisper/blob/main/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
