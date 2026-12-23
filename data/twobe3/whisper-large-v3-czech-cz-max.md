# twobe3/whisper-large-v3-czech-cz-max

## Resumen

Whisper Large v3 CZ MAX es un ajuste fino en checo del modelo Whisper Large v3 de OpenAI, desarrollado por Libor Kovář (usuario twobe3) y publicado en diciembre de 2026. El modelo realiza transcripción de voz a texto en checo (cs) con diacríticos, sin marcas temporales, y está pensado para ejecutarse localmente, en un equipo personal o en un servidor corporativo, sin conexión a internet.

Se trata del Whisper Large v3 completo: 1.543.490.560 parámetros, 32 capas de encoder y 32 de decoder, con ventana de audio de hasta 30 segundos a 16 kHz mono. El ajuste se realizó sobre 343 horas de checo procedentes de PARCzech4Speech, FLEURS, YODAS Granary y VoxPopuli, en el supercomputador LUMI con GPU AMD Instinct MI250X. Sobre la muestra de desarrollo de 4.409 grabaciones, el WER bajó del 16,71 % del Whisper original al 8,98 %, lo que supone un 46,3 % menos de errores léxicos.

Su relevancia radica en que cubre un hueco habitual: el reconocimiento de voz en checo de calidad con un modelo abierto, desplegable en local y con licencia que permite uso interno gratuito, incluido el despliegue en toda una empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 (transformer encoder-decoder), 32 capas de encoder y 32 de decoder |
| Parametros totales | 1.543.490.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; en audio, segmentos de hasta 30 segundos a 16 kHz mono |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se distribuyen en FP32 (Safetensors, 6,17 GB) |
| Idiomas soportados | Checo (cs) |
| Licencia | whisper-cz-max-1.0 (license: other) |
| Formato de pesos | Safetensors (FP32), con procesador y tokenizador para Transformers |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |
| Entrada de audio | Mono, 16 kHz, maximo 30 segundos por segmento |
| Modelo base | openai/whisper-large-v3 |

## Arquitectura y entrenamiento

El modelo es un Whisper Large v3 estándar (encoder-decoder transformer) ajustado para transcripción en checo. No se introducen cambios arquitectónicos: se conservan las 32 capas de encoder y 32 de decoder y los 1.543 millones de parámetros del original. La salida es texto en checo con diacríticos y sin marcas temporales (`return_timestamps=False` en el ejemplo de uso).

El ajuste se hizo sobre 343 horas de audio en checo, combinando los datasets ufal/parczech4speech-segmented (discurso parlamentario), google/fleurs, espnet/yodas-granary y facebook/voxpopuli. El entrenamiento se ejecutó en el supercomputador LUMI con GPU AMD Instinct MI250X. La model card no detalla hiperparámetros, número de épocas ni si hubo fases de RLHF o DPO; esos datos no están disponibles. El autor recomienda una configuración de decodificación concreta (`beam4_safe.json`) con `num_beams=4`, `repetition_penalty=1.08`, `no_repeat_ngram_size=5` y `max_new_tokens=444`, que mejora los resultados frente a la decodificación por defecto.

## Capacidades

- Transcripción de voz a texto en checo con diacríticos.
- Procesamiento de audio mono a 16 kHz en segmentos de hasta 30 segundos.
- Ejecución local sin conexión a internet (con `HF_HUB_OFFLINE=1` y caché previa).
- Compatibilidad con Transformers (`WhisperForConditionalGeneration` y `WhisperProcessor`).
- Decodificación por haz (beam search) configurable para reducir errores.
- No soporta marcas temporales en la configuración recomendada.
- No se documentan capacidades de traducción, tool calling, agentes ni multimodalidad adicional.

## Casos de uso

- Transcripción de reuniones internas: el modelo puede procesar grabaciones de voz en checo segmentadas en bloques de hasta 30 segundos y generar actas en texto con diacríticos, ejecutándose en un servidor corporativo sin enviar audio a servicios externos.
- Subtitulado de contenido en checo: dividiendo el audio en pausas y transcribiendo cada segmento, se obtienen transcripciones limpias para vídeos o pódcast, con la ventaja de que el modelo funciona offline.
- Archivo y búsqueda de discurso parlamentario: dado que PARCzech4Speech forma parte del entrenamiento y el WER en la muestra de reserva (mayoritariamente parlamentaria) es del 3,65 %, es adecuado para digitalizar y hacer buscable el corpus parlamentario checo.
- Atención al cliente con grabaciones telefónicas: aunque el WER es mayor en conversaciones telefónicas (el autor lo señala explícitamente), el modelo sirve para transcribir llamadas y alimentar sistemas de análisis de calidad, siempre que se acepte una tasa de error superior a la de otros dominios.
- Investigación en ASR checo: como punto de partida ajustable o como línea base para comparar sistemas de reconocimiento de voz en checo, con métricas WER y CER publicadas.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local con pesos Safetensors y sin conexión, encaja en organizaciones que no pueden enviar audio a la nube, como administraciones públicas o sanidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Conjunto | Clips | Palabras | Referencia | WER (%) | WER con equivalencias numericas (%) | CER (%) |
|---|---:|---:|---|---:|---:|---:|
| Seleccion (5 fuentes) | 4.229 | 42.922 | Version checa B anterior | 6,04 | 5,93 | 2,13 |
| Reserva (mayoritariamente parlamentario) | 4.326 | 67.220 | Version checa B anterior | 3,66 | 3,63 | 1,29 |

Comparaciones adicionales publicadas en la model card:

| Sada | Clips | Referencia | WER antes | WER MAX | Cambio relativo |
|---|---:|---|---:|---:|---:|
| Desarrollo (ajuste) | 4.409 | Whisper Large v3 original | 16,71 % | 8,98 % | -46,3 % |
| Seleccion (5 fuentes) | 4.229 | Version checa B | 6,84 % | 5,93 % | -13,3 % |
| Reserva | 4.326 | Version checa B | 4,15 % | 3,63 % | -12,4 % |

El autor indica que la diferencia de WER frente a la versión B es de 0,91 puntos porcentuales (IC 95 %: 0,69-1,13) en la muestra de selección y de 0,51 puntos (IC 95 %: 0,37-0,65) en la de reserva. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- Los pesos se distribuyen en FP32 (6,17 GB), por lo que la inferencia en FP32 requiere aproximadamente 7-8 GB de VRAM si se carga completo en GPU.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP32 (RTX 3070/4060 Ti en adelante); A100, H100 o MI250X para despliegues de mayor volumen. El entrenamiento se realizó en AMD Instinct MI250X.
- Cabe en GPU de consumo (por ejemplo, RTX 4090, RTX 3090, RTX 4070) si se dispone de 8 GB o más de VRAM; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: Transformers (ejemplo oficial de la model card), vLLM, llama.cpp, Ollama y TGI no se mencionan en la información proporcionada; el ejemplo oficial usa `WhisperForConditionalGeneration` de Transformers con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Rendimiento checo | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-large-v3-czech-cz-max | 1.543 M | 30 s por segmento | Checo | whisper-cz-max-1.0 (other) | WER 8,98 % en desarrollo; 5,93 % en seleccion | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | WER 16,71 % en desarrollo (segun el autor) | Hugging Face |
| Version checa B (referencia del autor) | No disponible | No disponible | Checo | No disponible | WER 6,84 % en seleccion; 4,15 % en reserva | No disponible |

No se dispone de datos de otros modelos ASR checos (por ejemplo, ajustes de Wav2Vec2 o de Whisper medium) en la información proporcionada, por lo que la comparativa se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- El WER es notablemente peor en conversaciones telefónicas que en otros dominios, según señala el autor; no es un modelo uniforme entre tipos de habla.
- La licencia whisper-cz-max-1.0 permite uso gratuito, incluido el despliegue interno en una empresa, pero exige un acuerdo separado para productos o servicios de pago en los que el modelo o la transcripción sea componente principal de la oferta.
- No se documentan sesgos específicos; al estar ajustado sobre corpus checos (parlamentario, FLEURS, VoxPopuli, YODAS), puede heredar sesgos de esos datasets.
- Riesgo de alucinación en audio ruidoso o fuera de dominio, habitual en modelos Whisper; no se han publicado análisis específicos.
- Solo soporta checo; no se ha validado para otros idiomas.
- Los pesos en FP32 ocupan 6,2 GB y el repo pesa 6,2 GB; no se ofrecen versiones cuantizadas en la información disponible.
- No genera marcas temporales en la configuración recomendada.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El ejemplo de uso requiere `transformers==5.17.0` y PyTorch; versiones anteriores pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twobe3/whisper-large-v3-czech-cz-max
- Licencia: https://huggingface.co/twobe3/whisper-large-v3-czech-cz-max/blob/main/LICENSE
- Discusiones para solicitar acuerdo comercial: https://huggingface.co/twobe3/whisper-large-v3-czech-cz-max/discussions
- Configuracion de decodificacion recomendada: https://huggingface.co/twobe3/whisper-large-v3-czech-cz-max/blob/main/beam4_safe.json
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Perfil del autor: https://huggingface.co/twobe3
- Supercomputador LUMI: https://www.lumi-supercomputer.eu/
- Dataset PARCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS Granary: https://huggingface.co/datasets/espnet/yodas-granary
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
