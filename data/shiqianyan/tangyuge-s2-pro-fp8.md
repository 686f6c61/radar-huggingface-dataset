# shiqianyan/TangYuGe-S2-Pro-FP8

## Resumen

TangYuGe-S2-Pro-FP8 es un modelo de síntesis de voz (text-to-speech) en chino mandarín especializado en clonación de voz few-shot, publicado por el usuario shiqianyan en Hugging Face. Se trata de la versión cuantizada en FP8 nativo del modelo TangYuGe-S2-Pro, que a su vez es un ajuste fino con LoRA del modelo FishAudio S2 Pro de Fish Audio. El modelo reproduce la voz del personaje Tang Yuge (唐语歌) y está orientado a doblaje de personajes, mods de videojuegos, bots conversacionales y creación de contenido de fansub.

La relevancia de esta variante reside en su eficiencia: empaqueta los pesos del LLM en formato FP8 nativo (e4m3, mediante `torchao` `Float8WeightOnlyConfig`), reduciendo el fichero `model.pth` a 4,73 GiB frente a los 16,06 GiB de la versión de precisión completa, mientras conserva una similitud de voz del 100,2 % respecto a la versión completa en su benchmark interno de 38 clips. Es la variante recomendada por el autor para despliegue diario en entornos con recursos limitados.

El modelo emplea la arquitectura dual-AR de Fish Speech (LLM autorregresivo más códec DAC), acepta texto en chino y genera audio WAV mono a 44,1 kHz. Su licencia es la Fish Audio Research License, restringida a investigación y uso no comercial, lo que limita su adopción en producción comercial sin autorización expresa de Fish Audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fish Speech dual-AR (LLM autorregresivo + códec DAC) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 nativo (e4m3, `torchao` Float8WeightOnlyConfig, escalado por tensor); existe variante INT4 en otro repositorio |
| Idiomas soportados | chino mandarín (zh) |
| Licencia | Fish Audio Research License (investigación y uso no comercial) |
| Formato de pesos | `model.pth` (FP8 empaquetado, 4,73 GiB) + `codec.pth` (DAC, precisión completa, 1,74 GiB); repositorio total de 6,50 GiB |

## Arquitectura y entrenamiento

El modelo parte de FishAudio S2 Pro, un sistema TTS de clonación de voz few-shot con arquitectura dual-AR: un modelo de lenguaje autorregresivo que genera tokens de audio y un códec neuronal DAC que los convierte en forma de onda a 44,1 kHz. Sobre esa base, el autor aplicó un ajuste fino con LoRA (rank 32, 275 pasos) y fusionó los pesos con `scale 0.8` para obtener el modelo de precisión completa TangYuGe-S2-Pro.

La variante FP8 se obtiene aplicando `torchao` `Float8WeightOnlyConfig` (e4m3, un coeficiente de escala por tensor) directamente sobre los pesos fusionados del LLM, sin contenedor bf16 intermedio. El códec `codec.pth` se mantiene en precisión completa. En inferencia, los pesos FP8 se desquantizan a bf16 antes de la multiplicación de matrices, lo que explica la caída de velocidad frente a la versión completa. El entrenamiento LoRA se realizó sobre un conjunto de datos propietario del personaje, con 87 clips de risa validados automáticamente, según indica la model card.

## Capacidades

- Síntesis de voz (TTS) en chino mandarín a partir de texto, con salida WAV mono a 44,1 kHz.
- Clonación de voz few-shot: acepta una referencia de audio de 10 a 30 segundos junto con su transcripción exacta.
- Control de expresividad mediante etiquetas textuales, como `[laughing]` para provocar una risa.
- Gestión automática de pausas: por defecto comprime los silencios superiores a 0,8 segundos hasta 0,3 segundos (desactivable con `--no-trim`).
- Reproducción de un timbre de personaje concreto (Tang Yuge) con alta similitud de voz medida (0,7945 en ECAPA-TDNN).
- No soporta tool calling, function calling, agentes, visión ni audio de entrada.
- No soporta otros idiomas distintos del chino mandarín; el texto mixto chino-inglés no está validado.

## Casos de uso

- Doblaje de personajes en mods de videojuegos: el modelo permite generar líneas de diálogo con el timbre de Tang Yuge a partir de texto, integrándose en pipelines de modding que sustituyen archivos de audio existentes.
- Bots conversacionales de rol: con una referencia de 25 segundos y su transcripción, se puede generar respuesta hablada en tiempo casi real (8,3 tokens/s en G4) para personajes de ficción interactivos.
- Creación de contenido de fansub: generación de voces en off para vídeos de fansub o resúmenes de anime, con control de pausas para ajustar la duración al montaje.
- Prototipado de voces para novela visual o galgame: el modelo permite iterar rápidamente sobre guiones y escuchar las líneas con el timbre final antes de contratar grabaciones profesionales.
- Investigación en clonación de voz: sirve como banco de pruebas para estudiar el impacto de la cuantización FP8 en la calidad de la voz (CER, DNSMOS, similitud de hablante) con métricas publicadas y reproducibles.
- Demostraciones educativas de TTS: al caber en una GPU de consumo con unos 11,4 GB de VRAM en FP8, es apto para talleres y entornos de aprendizaje con Google Colab o estaciones locales.
- Generación de audiolibros o pódcasts de fans: para contenido no comercial, permite narrar textos largos en chino con una voz consistente y marcar expresiones puntuales.

## Benchmarks y rendimiento

Evaluación sobre 19 frases fijas con 2 semillas aleatorias (38 clips), con similitud de voz medida mediante SpeechBrain ECAPA-TDNN, CER con Paraformer-large-zh y calidad con pDNSMOS overall:

| Versión | Similitud de voz | Retención | Calidad (pDNSMOS) | CER | Descontrol (cola >3 s) | Silencios ≥1 s intra-frase |
|---|---|---|---|---|---|---|
| FP8 (este repositorio) | 0,7945 | 100,2 % | 3,6938 | 0,0500 | 0/38 | 3 |
| Precisión completa | 0,7932 | — | 3,7190 | 0,0403 | 0/38 | 4 |

Datos de rendimiento declarados por el autor: velocidad de generación de aproximadamente 8,3 tokens/s en una GPU G4 (RTX PRO 6000 Blackwell de 96 GB), frente a unos 26 tokens/s de la versión de precisión completa. El consumo de VRAM en generación de una frase es de aproximadamente 11,4 GB, frente a 15,4 GB de la versión completa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,4 GB en FP8 para generación de una frase (medido en G4); la versión de precisión completa requiere unos 15,4 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (entorno de validación), A100, H100 y GPUs con al menos 12 GB de VRAM. Cabe en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090, siempre que se disponga de suficiente memoria para el modelo y el códec.
- Despliegue: Fish Speech con `scripts/inference.py` incluido en el repositorio; requiere `torchao==0.17.0`, PyTorch 2.8.0 con CUDA 12.8, Transformers 4.57.3 y Python 3.12. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 8,3 tokens/s en G4; la velocidad es inferior a la de la versión completa debido a la desquantización FP8 a bf16 antes de cada multiplicación de matrices.
- Almacenamiento: 6,50 GiB para el repositorio completo (4,73 GiB de `model.pth` + 1,74 GiB de `codec.pth`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| TangYuGe-S2-Pro-FP8 | no disponible | no disponible | zh | Fish Audio Research License (no comercial) | FP8 nativo (`model.pth`) | Hugging Face |
| TangYuGe-S2-Pro (precisión completa) | no disponible | no disponible | zh | Fish Audio Research License | Precisión completa (`model.pth` 16,06 GiB) | Hugging Face |
| TangYuGe-S2-Pro-Int4 | no disponible | no disponible | zh | Fish Audio Research License | INT4 nativo (`model.pth` 2,96 GiB) | Hugging Face |
| FishAudio S2 Pro (base) | no disponible | no disponible | multilingüe (según modelo base) | Fish Audio Research License | Precisión completa | Fish Audio / Hugging Face |

La comparativa se limita a las variantes del mismo linaje, ya que no se dispone de datos de benchmarks frente a otros modelos TTS de clonación como XTTS, OpenVoice o F5-TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo admite chino mandarín; el texto mixto chino-inglés no está validado y el rendimiento en otros idiomas es desconocido.
- La clonación de voces ajenas tiende a desplazarse hacia el timbre de Tang Yuge, por lo que no es fiable para clonar hablantes arbitrarios.
- Se observan pausas intra-frase en 3 de los 38 clips evaluados, con una duración máxima de 1,24 segundos.
- La risa generada con la etiqueta `[laughing]` presenta calidad mejorable; los 87 clips de risa del entrenamiento se validaron automáticamente, sin escucha humana individual.
- En frases muy cortas puede ocurrir que solo se lea la primera mitad del texto.
- La velocidad de inferencia es notablemente inferior a la de la versión de precisión completa (8,3 frente a 26 tokens/s), lo que desaconseja su uso en servicios de alta concurrencia en tiempo real.
- Licencia restrictiva: Fish Audio Research License permite únicamente investigación y uso no comercial; cualquier uso comercial requiere autorización escrita de Fish Audio (`business@fish.audio`).
- Riesgo de uso indebido para suplantar la voz de personas reales; el autor recomienda etiquetar el contenido generado como sintético por IA.
- El repositorio tiene pocas descargas (91) y ningún «like», lo que indica una validación comunitaria escasa.
- La carga de pesos FP8 requiere tratar `torchao.quantization.Float8Tensor` como global seguro en PyTorch; el script incluido lo gestiona, pero código personalizado debe replicarlo o fallará al cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-FP8
- Modelo de precisión completa: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Variante INT4: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-Int4
- Fish Speech (repositorio oficial): https://github.com/fishaudio/fish-speech
- Fish Audio: https://fish.audio/
- torchao (librería de cuantización): https://github.com/pytorch/ao
