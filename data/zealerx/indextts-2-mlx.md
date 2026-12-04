# zealerx/IndexTTS-2-mlx

## Resumen

IndexTTS-2-mlx es una conversión a MLX del modelo de síntesis de voz IndexTTS 2 desarrollado por bilibili (IndexTeam), publicada por el usuario zealerx. Se trata de un sistema de text-to-speech zero-shot con clonación de voz y control de emoción, en el que todas las redes neuronales han sido convertidas al framework MLX de Apple para ejecutarse nativamente en Apple Silicon sin dependencia de PyTorch. El repositorio ocupa 6,0 GB y los pesos se distribuyen en float32, tal y como se publicaron originalmente.

El modelo base, IndexTTS 2, resuelve el problema de generar habla con una voz de referencia arbitraria (zero-shot voice cloning) permitiendo además modular la emoción mediante un vector de 8 dimensiones. Esta conversión mantiene la paridad numérica con el modelo original: los códigos de habla son idénticos a los del modelo PyTorch oficial sobre los mismos clips y, con el mismo ruido del decodificador, la forma de onda queda entre 78 y 87 dB por debajo de la señal.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de TTS de alta calidad en hardware Apple sin CUDA, algo poco habitual en el ecosistema de modelos de voz. La licencia es la bilibili Model Use License Agreement, que impone restricciones de uso que deben revisarse antes de cualquier explotación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS zero-shot con clonación de voz y control emocional; redes convertidas a MLX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponible (el ejemplo de uso emplea texto en chino) |
| Licencia | bilibili-model-license (bilibili Model Use License Agreement) |
| Formato de pesos | MLX (float32); tamano del repo 6,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base IndexTTS 2 ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de conversión: todas las redes del modelo original han sido portadas a MLX manteniendo los pesos en float32, y la inferencia se realiza a través de la librería speech-mlx, que no requiere PyTorch.

La innovación técnica destacable de esta conversión es la paridad funcional verificada con el modelo oficial: los códigos de habla generados coinciden con los del modelo PyTorch sobre los mismos clips, y la diferencia de forma de onda con el mismo ruido del decodificador se sitúa entre 78 y 87 dB por debajo de la señal, lo que indica una fidelidad muy alta. El control de emoción se ejerce mediante un vector de 8 componentes que se pasa en la llamada de inferencia, junto con una semilla para reproducibilidad.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Clonación de voz zero-shot: genera habla con la voz de un fichero de referencia (`speaker.wav`) sin entrenamiento adicional.
- Control de emoción mediante un vector de 8 dimensiones (`emo_vector`).
- Generación reproducible con semilla (`seed`) para el ruido del decodificador.
- Ejecución nativa en Apple Silicon mediante MLX, sin PyTorch.
- Soporte de texto en chino en los ejemplos documentados; el resto de idiomas no está confirmado.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Clonación de voz para doblaje y localización: el modelo permite generar habla con una voz de referencia concreta, lo que facilita producir versiones de un mismo contenido con distintas voces sin reentrenar.
- Audiolibros y narración: la síntesis zero-shot con control emocional permite ajustar el tono de la narración por secciones mediante el vector de emoción.
- Prototipado de asistentes de voz en Mac: al ejecutarse sobre MLX en Apple Silicon, permite integrar TTS en aplicaciones de escritorio para macOS sin GPU NVIDIA.
- Generación de voces para vídeos y podcasts: la reproducibilidad con semilla facilita regenerar exactamente el mismo audio en un pipeline de producción.
- Investigación en TTS y clonación de voz: la paridad documentada con el modelo PyTorch permite usar esta versión como referencia de implementación en MLX.
- Pruebas de accesibilidad: generación de audio con voces personalizadas para lectores de pantalla o interfaces habladas en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la velocidad de inferencia: 1,41x frente a 0,70x tiempo real sobre 17 líneas dirigidas en un chip M3 Max, es decir, aproximadamente el doble de velocidad que el modelo original en ese hardware.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (el rendimiento medido se obtuvo en un M3 Max).
- VRAM/memoria unificada: no disponible de forma explícita; el repositorio de pesos ocupa 6,0 GB en float32, por lo que se requiere memoria unificada suficiente para cargar los pesos y el estado de inferencia.
- GPU recomendadas: chips Apple Silicon (M3 Max medido); no se documenta soporte para CUDA, A100, H100 ni RTX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU discretas convencionales por el uso de MLX.
- Despliegue: librería speech-mlx (`pip install "speech-mlx[indextts,dots] @ git+https://github.com/xiaozealer/speech-mlx"`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,41x tiempo real en M3 Max sobre 17 líneas dirigidas.

## Comparativa con modelos similares

| Modelo | Framework | Clonación zero-shot | Control emocional | Licencia | Hardware |
|---|---|---|---|---|---|
| IndexTTS-2-mlx (esta ficha) | MLX | Sí | Sí (vector de 8 dims) | bilibili-model-license | Apple Silicon |
| IndexTTS 2 (IndexTeam/IndexTTS-2) | PyTorch | Sí | Sí | bilibili-model-license | GPU NVIDIA/CPU |
| Otros modelos TTS zero-shot | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre benchmarks comparativos con otros modelos TTS en la documentación proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- Licencia restrictiva: es una obra derivada bajo la bilibili Model Use License Agreement, con restricciones de uso que deben consultarse antes de cualquier uso comercial.
- El titular original de los derechos no respalda ni garantiza las modificaciones de esta obra derivada y declina toda responsabilidad sobre ella.
- Idiomas soportados no confirmados: los ejemplos usan chino; no hay documentación sobre calidad en castellano u otros idiomas.
- Solo Apple Silicon: al estar basado en MLX, no se ejecuta en GPU NVIDIA ni en entornos CUDA estándar.
- Pesos en float32: el repositorio de 6,0 GB implica un consumo de memoria considerable y no se ofrecen variantes cuantizadas.
- Riesgo de uso indebido en clonación de voz: la capacidad zero-shot permite suplantar voces; es responsabilidad del usuario cumplir la normativa de consentimiento y protección de datos.
- Sin datos de benchmarks de calidad (naturalidad, similitud de voz, WER) en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/IndexTTS-2-mlx
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
