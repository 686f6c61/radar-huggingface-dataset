# soudislam/captionlagao-models

## Resumen

`captionlagao-models` es un repositorio de pesos convertidos de modelos de reconocimiento automatico del habla (ASR) basados en la familia Whisper de OpenAI, publicados por el usuario `soudislam` para su uso en la aplicacion CaptionLagao. El repositorio agrupa tres variantes en formato GGML cuantizado a `q5_1`: un modelo bengali "Special" derivado de `anuragshas/whisper-small-bn`, un modelo bengali "Special Pro" derivado de `bengaliAI/tugstugi_bengaliai-asr_whisper-medium` y un modelo de alta precision basado en Whisper small original de OpenAI.

El objetivo declarado es la inferencia en dispositivo ("on-device") mediante el proyecto whisper.cpp, lo que permite transcripcion de voz sin depender de servicios en la nube. El repositorio ocupa 2,1 GB y no cuenta con descargas registradas ni pipeline declarado en la plataforma.

Su relevancia es limitada pero concreta: ofrece checkpoints ASR ya convertidos a GGML cuantizado, un paso de ingenieria que suele ser tedioso para desarrolladores que quieren integrar Whisper en aplicaciones moviles o de escritorio con recursos limitados. No es un modelo entrenado desde cero, sino un paquete de distribucion de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | No disponible de forma explicita; las variantes derivan de Whisper small (~244 M) y Whisper medium (~769 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | GGML `q5_1` (5 bits con escala) |
| Idiomas soportados | Bengali (variantes Special y Special Pro); multilingue en la variante Whisper small de OpenAI (no detallado en el repositorio) |
| Licencia | No disponible a nivel de repositorio; los modelos base son Apache-2.0 (bengali) y MIT (Whisper small) |
| Formato de pesos | GGML (compatible con whisper.cpp) |

## Arquitectura y entrenamiento

Los tres modelos siguen la arquitectura Whisper: un transformer encoder-decoder entrenado para transcripcion de audio a texto sobre ventanas de 30 segundos, con tokenizacion BPE multilingue. La variante "High-accuracy" corresponde a Whisper small de OpenAI; las variantes bengali derivan de fine-tunings comunitarios de Whisper small y Whisper medium orientados a bengali.

No se ha realizado entrenamiento nuevo en este repositorio: el trabajo consiste en la conversion de los pesos originales a formato GGML con cuantizacion `q5_1` mediante el proyecto whisper.cpp. No se documentan detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que esa informacion pertenece a los modelos base y no se reproduce en la model card.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en bengali (variantes Special y Special Pro).
- Transcripcion multilingue en la variante basada en Whisper small de OpenAI, sujeta a las capacidades del modelo original.
- Inferencia local en dispositivo mediante whisper.cpp, sin conexion a red.
- Ejecucion con pesos cuantizados `q5_1`, que reduce el uso de memoria frente a los pesos en punto flotante.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de voz en aplicaciones moviles: la cuantizacion `q5_1` y el formato GGML permiten ejecutar Whisper small o medium en telefonos y portatiles sin GPU dedicada, integrándolo en la app CaptionLagao.
- Subtitulado de video en bengali: las variantes Special y Special Pro estan ajustadas a bengali, lo que mejora la precision frente a Whisper generico en contenido hablado en ese idioma.
- Notas de voz a texto en escritorio: whisper.cpp ofrece un binario ligero que puede envolverse en scripts para transcribir grabaciones locales sin enviar audio a servidores externos.
- Prototipado de pipelines ASR: el repositorio evita al desarrollador tener que convertir manualmente los pesos originales a GGML, acelerando la puesta en marcha de pruebas.
- Transcripcion offline en entornos con privacidad estricta: al ejecutarse en local, el audio no sale del dispositivo, lo que encaja en escenarios sanitarios, legales o industriales.
- Evaluacion comparativa de cuantizacion: al incluir variantes small y medium en `q5_1`, sirve para medir el compromiso entre tamano y calidad de transcripcion en un mismo formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Whisper small en `q5_1` ronda los 150-200 MB de pesos; Whisper medium en `q5_1` ronda los 500-600 MB. El repositorio completo ocupa 2,1 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Con GPU, cualquier tarjeta consumer moderna (RTX 3060 o superior) acelera la inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: whisper.cpp (formato nativo GGML); conversiones adicionales a otros runtimes no estan documentadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| captionlagao-models (Whisper small `q5_1`) | ~244 M | Ventanas de 30 s | GGML | MIT (base) | Hugging Face |
| captionlagao-models (Whisper medium `q5_1`, bengali) | ~769 M | Ventanas de 30 s | GGML | Apache-2.0 (base) | Hugging Face |
| openai/whisper-small | ~244 M | Ventanas de 30 s | Safetensors/PyTorch | MIT | Hugging Face |
| anuragshas/whisper-small-bn | ~244 M | Ventanas de 30 s | Safetensors/PyTorch | Apache-2.0 | Hugging Face |
| bengaliAI/tugstugi_bengaliai-asr_whisper-medium | ~769 M | Ventanas de 30 s | Safetensors/PyTorch | Apache-2.0 | Hugging Face |

La diferencia principal frente a los modelos base es el formato: este repositorio entrega pesos GGML `q5_1` listos para whisper.cpp, mientras que los originales requieren conversion previa.

## Limitaciones y advertencias

- El repositorio no declara licencia propia; el uso comercial depende de las licencias de los modelos base (MIT para Whisper small, Apache-2.0 para los fine-tunings bengali) y de la verificacion de sus terminos.
- La cuantizacion `q5_1` introduce perdida de precision respecto a los pesos originales en punto flotante; no se documenta la degradacion medida.
- Las variantes bengali estan especializadas en ese idioma y pueden rendir peor en otros.
- Whisper tiene ventanas de 30 segundos y puede alucinar texto en silencios o audio de baja calidad, especialmente en modelos pequenos.
- No hay informacion sobre sesgos, evaluaciones de robustez ni resultados de benchmarks en la model card.
- El repositorio tiene 0 descargas y 1 like, sin pipeline declarado; no hay evidencia publica de validacion en produccion.
- La fecha de creacion y actualizacion registradas (2026) no coinciden con el estado tipico de un repositorio consolidado, lo que sugiere que debe tratarse con cautela hasta verificar su contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soudislam/captionlagao-models
- Modelo base bengali small: https://huggingface.co/anuragshas/whisper-small-bn
- Modelo base bengali medium: https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium
- Whisper small de OpenAI: https://huggingface.co/openai/whisper-small
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp
