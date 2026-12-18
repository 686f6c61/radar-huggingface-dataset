# redenbacher/whisper-tiny-litert-exynos2600

## Resumen

`redenbacher/whisper-tiny-litert-exynos2600` es una compilacion anticipada (AOT) del modelo de reconocimiento automatico del habla Whisper Tiny de OpenAI, empaquetado en formato LiteRT/TFLite para ejecutarse sobre la NPU del SoC Samsung Exynos 2600 (codenamed E9965). El modelo deriva de `litert-community/whisper-tiny`, que a su vez convierte el checkpoint original `openai/whisper-tiny` (aproximadamente 39 millones de parametros) a LiteRT. La compilacion se ha realizado con el plugin compilador de Samsung incluido en LiteRT 2.4.1 y Samsung Exynos AI LiteCore 1.3.0, manteniendo intactas las firmas `encode` y `decode` y sus tensores de entrada y salida.

El objetivo es habilitar inferencia de ASR en el acelerador neuronal integrado del telefono, evitando el coste energetico y de latencia de ejecutar el modelo en CPU o GPU. El repositorio ocupa unos 0.1 GB y se distribuye bajo licencia Apache 2.0. Es relevante porque demuestra el flujo de compilacion AOT para NPUs de Samsung mediante LiteRT, aunque el propio autor advierte que esta build concreta para Exynos 2600 no se ha probado en un dispositivo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) compilado a LiteRT para NPU Exynos 2600 |
| Parametros totales | ~39 millones (heredados de openai/whisper-tiny) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos (entrada fija de Whisper) |
| Tipos de cuantizacion | float32 (fichero `whisper_tiny_30s_f32.tflite`) |
| Idiomas soportados | no disponible (Whisper Tiny original es multilingue, pero la model card no lo detalla) |
| Licencia | Apache 2.0 (modelo base Whisper bajo MIT) |
| Formato de pesos | TFLite/LiteRT compilado para NPU (`.tflite`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Tiny, un transformer encoder-decoder de OpenAI disenado para transcripcion y traduccion de voz. El encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La build de LiteRT expone dos firmas, `encode` y `decode`, cada una compilada como un unico bloque de NPU para el SoC Exynos 2600.

No se ha realizado ningun reentrenamiento: la model card indica explicitamente "No other changes" respecto al fichero `whisper_tiny_30s_f32.tflite` de `litert-community/whisper-tiny` (revision `9d0bc311c487b282cd37dc846a0a75624e0bcd74`). La unica modificacion tecnica relevante es un parche en el plugin compilador de Samsung: el plugin indexaba tensores por indice y los indices colisionaban tras el inlining de operaciones compuestas (error "Tensor's producer must be unique"); el parche pasa a indexar tensores por identidad de tensor. Los datos de entrenamiento originales de Whisper (680.000 horas de audio etiquetado, segun OpenAI) no se detallan en esta ficha.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ventanas de audio de hasta 30 segundos.
- Transcripcion de voz a texto mediante las firmas `encode` y `decode`.
- Ejecucion sobre la NPU del Exynos 2600 mediante LiteRT `CompiledModel` y la libreria de despacho de Samsung (`libenn_public_api_cpp.so`).
- Capacidad multilingue heredada de Whisper Tiny (el modelo original soporta multiples idiomas, aunque la model card no lista cuales).
- Traduccion de voz a ingles heredada de Whisper (no confirmada en esta build).
- No soporta tool calling, agentes, vision ni audio fuera de la ventana de 30 s.

## Casos de uso

- Transcripcion en el dispositivo de notas de voz: el modelo procesa clips de hasta 30 segundos directamente en la NPU del telefono, sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Subtitulado en tiempo real de grabaciones cortas: integrado en una app movil, el encoder-decoder de Whisper Tiny genera transcripciones de fragmentos de audio segmentados en ventanas de 30 s.
- Dictado por voz en aplicaciones Android para Exynos 2600: la ejecucion en NPU libera CPU y GPU y reduce el consumo energetico frente a inferencia en CPU.
- Asistentes de voz sin conexion: al no requerir red, el modelo permite comandos de voz y busqueda por voz en modo avion.
- Procesamiento por lotes de audio en servidores con aceleradores Samsung: el formato LiteRT con bloque NPU permite desplegar la transcripcion en dispositivos con SoC Exynos 2600.
- Validacion de pipelines de compilacion AOT para NPU: investigadores y desarrolladores pueden usar esta build como referencia para compilar otros modelos LiteRT para Exynos 2600.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU del Samsung Exynos 2600 (E9965), con runtime Samsung NPU (`libenn_public_api_cpp.so`) y LiteRT con libreria de despacho Samsung.
- No se especifica VRAM ni memoria; el modelo opera en un telefono con NPU Exynos 2600.
- No cabe en GPU consumer generica: la build esta compilada especificamente para la NPU del Exynos 2600 y no es portable a otras plataformas.
- Despliegue mediante LiteRT `CompiledModel` (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `redenbacher/whisper-tiny-litert-exynos2600` | ~39 M | 30 s de audio | LiteRT NPU Exynos 2600 | Apache 2.0 | Hugging Face |
| `litert-community/whisper-tiny` | ~39 M | 30 s de audio | LiteRT (`.tflite` f32) | Apache 2.0 | Hugging Face |
| `redenbacher/whisper-tiny-litert-exynos2500` | ~39 M | 30 s de audio | LiteRT NPU Exynos 2500 | Apache 2.0 | Hugging Face |
| `openai/whisper-tiny` | ~39 M | 30 s de audio | PyTorch/safetensors | MIT | Hugging Face |

## Limitaciones y advertencias

- **No probado en dispositivo real**: el autor indica explicitamente "Untested: compiled the same way as the Exynos 2500 build, but not run on an Exynos 2600 phone". Se recomienda comparar la salida con el fichero plano antes de confiar en ella.
- **Especificidad de hardware**: la build solo funciona en la NPU del Exynos 2600; no es portable a otros SoC ni a GPU.
- **Ventana de audio fija**: Whisper Tiny procesa ventanas de 30 segundos; audios mas largos requieren segmentacion previa.
- **Riesgo de alucinacion**: Whisper puede generar texto plausible en silencios o audio de baja calidad; no se documenta mitigacion en esta build.
- **Licencia**: Apache 2.0 para la conversion LiteRT; el modelo base Whisper es MIT. No se documentan restricciones adicionales para uso comercial.
- **Idiomas**: no se detalla la lista de idiomas soportados en esta build, aunque el modelo base es multilingue.
- **Sin benchmarks**: no hay datos de precision (WER) ni latencia publicados para esta compilacion.

## Enlaces

- Hugging Face: https://huggingface.co/redenbacher/whisper-tiny-litert-exynos2600
- Modelo LiteRT base: https://huggingface.co/litert-community/whisper-tiny
- Build para Exynos 2500: https://huggingface.co/redenbacher/whisper-tiny-litert-exynos2500
- Repositorio Whisper de OpenAI: https://github.com/openai/whisper
- Licencia Whisper (MIT): https://github.com/openai/whisper/blob/main/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
