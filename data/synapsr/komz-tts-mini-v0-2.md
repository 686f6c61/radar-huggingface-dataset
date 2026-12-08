# Synapsr/komz-tts-mini-v0.2

## Resumen

Komz-TTS Mini v0.2 es un modelo de síntesis de voz (text-to-speech) y clonación de voz zero-shot especializado exclusivamente en bretón (`br`), desarrollado por Synapsr. Se trata de un destilado del modelo profesor de 24 capas del propio autor (316M de parámetros) hacia un estudiante de 6 capas FlowLM combinado con el VAE Mimi de 24 kHz de Kyutai, partiendo de la base `kyutai/pocket-tts`. El resultado es un modelo de aproximadamente 100M de parámetros (109.502.146 reales según safetensors) empaquetado en un único fichero de 418 MB.

Su relevancia radica en que consigue inferencia en tiempo real sobre CPU pura (RTF 0.227, es decir, 4,41 veces más rápido que tiempo real con 4 hilos de CPU) y alrededor de 100 veces tiempo real en GPU de consumo, lo que lo sitúa en la categoría de modelos para edge y móvil. Además, mantiene clonación de voz zero-shot con una similitud de hablante (SECS) de 0.805 sobre una voz de estudio no vista durante el entrenamiento, y una calidad de audio de estudio a 24 kHz con DNSMOS OVRL de 3.262.

El modelo está pensado para un nicho muy concreto: aplicaciones de voz en bretón (lectura de noticias, asistentes, accesibilidad, doblaje) donde el despliegue en hardware modesto es un requisito. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: FlowLM de 6 capas + VAE Mimi de 24 kHz (encoder y decoder continuos de 32 dimensiones) |
| Parametros totales | 109.502.146 (~100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizador Unigram nativo de 4.000 tokens para bretón) |
| Tipos de cuantizacion | no disponible (release en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | Bretón (`br`) unicamente |
| Licencia | CC-BY-4.0 (derivada de `kyutai/pocket-tts`) |
| Formato de pesos | safetensors (fichero unico `model.safetensors`, 418 MB) + `tokenizer.json` + `config.yaml` |

## Arquitectura y entrenamiento

La arquitectura es la de Kyutai Pocket TTS: un modelo FlowLM de 6 capas que genera representaciones latentes continuas de 32 dimensiones, decodificadas por el VAE Mimi a 24 kHz. El modelo base es `kyutai/pocket-tts` y el autor lo ha afinado (finetune) para bretón mediante destilación desde su profesor de 24 capas, con la guía sin clasificador (CFG 2.0) "horneada" en una única pasada de inferencia con `cfg=1.0`, lo que elimina la necesidad de doble forward y explica la ganancia de velocidad.

El corpus de entrenamiento es Emilia-Breizh v2: 118,30 horas de bretón único a 24 kHz procedente de 372 voces verificadas con WeSpeaker, incluyendo 47,29 horas de habla de estudio de calidad "Diamond" y cobertura de todos los dialectos KLTG. El pipeline incluye alineamiento a nivel de palabra de 48.566 clips (99,91% de éxito) con `Synapsr/komz-pro-v3`, empaquetado en 28.699 pistas multi-frase del mismo hablante (117,0 h, 14,68 s de media) y un tokenizador Unigram nativo de 4.000 tokens con 99,99% de cobertura de caracteres. No se documenta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en bretón a 24 kHz con salida PCM.
- Clonación de voz zero-shot a partir de un prompt de audio de 3 a 5 segundos del hablante objetivo.
- Inferencia en tiempo real sobre CPU (RTF 0.227 con 4 hilos) y ~100× tiempo real en GPU de consumo.
- Control de estabilidad de fin de secuencia (EOS) con umbral configurable (`eos_threshold=-4.0`) y decodificación en un solo paso (`sampler_decode_steps=1`).
- Normalización de texto específica para bretón incluida en el repo (`breton_tts_norm`, `normalize_breton_for_tts`).
- Cobertura de dialectos KLTG y de fenómenos fonéticos del bretón (mutaciones iniciales, `c'h`, nasales, números en base 20).
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del prompt de voz, ni otros idiomas distintos del bretón.

## Casos de uso

- Lectura de noticias y boletines en bretón: el modelo sintetiza texto periodístico con WER de 6,1% en la categoría "Standard News" del benchmark del autor, adecuado para portales de noticias y radios comunitarias que necesitan publicar audio sin estudio de grabación.
- Accesibilidad y lectores de pantalla en bretón: al correr a 4,41× tiempo real en 4 hilos de CPU, puede integrarse en aplicaciones de escritorio o navegador sin GPU, permitiendo lectura en voz alta de contenidos web para usuarios bretonohablantes.
- Asistentes de voz embebidos en dispositivos móviles o edge: el tamaño de 418 MB y la inferencia en CPU lo hacen viable en smartphones y hardware de bajo consumo donde no cabe un TTS de mayor tamaño.
- Doblaje y localización de contenido audiovisual: la clonación zero-shot con SECS 0.805 permite mantener la identidad de un actor de voz a partir de 3-5 segundos de muestra, útil para doblar vídeos educativos o divulgativos al bretón.
- Preservación y enseñanza del idioma: la cobertura de dialectos KLTG y de trampas fonéticas permite generar material didáctico con pronunciación controlada para escuelas Diwan y cursos de bretón.
- Anuncios y avisos automatizados (transporte, meteorología, administración): el modelo maneja números en base 20 y unidades, con WER de 14,4% en esa categoría, suficiente para avisos donde el contexto limita la ambigüedad.
- Audiolibros y podcast de nicho: la estabilidad de EOS al 100% y la calidad DNSMOS BAK 4.078 (fondo limpio) permiten generar pistas largas sin ruido de fondo ni cortes prematuros.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Komz Voice Breton Gold Suite v1 (60 frases, voz de estudio no vista). No verificados de forma independiente.

| Modelo | Params / tamano | Velocidad | Composite | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|---|---|
| Profesor bretón 24 capas (cfg=2.0) | 316M / 1,3 GB | ~17-35× RT (GPU) | 83,5 / 100 | 10,04% | 3,92% | 0.798 | 3.24 / 4.05 |
| Komz-TTS Mini v0.2 (6L, cfg=1.0) | 100M / 418 MB | 4,41× RT en 4 hilos CPU (RTF 0.227); ~100× GPU | 84,2 / 100 | 9,94% | 4,08% | 0.805 | 3.26 / 4.08 |

Desglose por categoría lingüística (WER del estudiante frente al profesor):

| Categoria (10 frases) | WER profesor | WER Mini | CER | DNSMOS OVRL |
|---|---|---|---|---|
| Noticias estandar | 8,8% | 6,1% | 2,5% | 3.19 |
| Dialectos KLTG | 7,1% | 6,8% | 2,6% | 3.27 |
| Prosodia y dialogo | 9,8% | 7,1% | 3,3% | 3.34 |
| Mutaciones iniciales | 8,7% | 8,9% | 2,3% | 3.29 |
| Trampas foneticas (`c'h`, nasales) | 12,2% | 16,4% | 5,8% | 3.19 |
| Numeros base 20 y unidades | 13,7% | 14,4% | 8,0% | 3.29 |

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 418 MB en safetensors; en FP32 en memoria rondaría 0,44 GB y en FP16 alrededor de 0,22 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta ~100× tiempo real en GPU de consumo. Para producción con múltiples peticiones concurrentes, A100 o H100 aportan margen, aunque no son necesarias.
- CPU: funciona en tiempo real con 4 hilos (RTF 0.227). Un portátil o un mini-PC actual es suficiente.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series 20xx o inferiores) y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la librería oficial `pocket-tts` (PyTorch) es la vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: 4,41× tiempo real en CPU con 4 hilos; ~100× tiempo real en GPU de consumo según el autor.

## Comparativa con modelos similares

| Modelo | Params | Contexto / idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Komz-TTS Mini v0.2 | ~100M | Bretón unicamente | CC-BY-4.0 | Hugging Face (`Synapsr/komz-tts-mini-v0.2`) | TTS + clonación zero-shot, CPU/edge |
| Profesor bretón 24 capas (Synapsr) | 316M | Bretón | no disponible en la informacion | Referenciado en la model card | Mayor calidad potencial, 3× más pesado |
| `kyutai/pocket-tts` (base) | no disponible en la informacion | Multilingue segun modelo base | no disponible en la informacion | Hugging Face | Modelo base del que deriva este finetune |

No se dispone en la informacion proporcionada de comparativas con otros TTS multilingues (XTTS, Bark, Piper) ni con modelos específicos de lenguas minoritarias, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- El modelo solo sintetiza bretón; cualquier texto en otro idioma producirá una pronunciación incorrecta o fallida.
- El WER sube al 16,4% en trampas fonéticas (`c'h`, nasales) y al 14,4% en números en base 20, categorías donde conviene revisión humana.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index). El conjunto de evaluación es propio (60 frases) y de tamano reducido.
- Riesgo de alucinación acústica y de inestabilidad prosódica en frases muy largas o con puntuación atípica; el autor reporta 100% de estabilidad de EOS, pero no hay validación externa.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y deepfakes; el autor anonimiza las demos públicas, pero no se documentan salvaguardas técnicas en el release.
- Sesgos de hablante: el corpus tiene 372 voces y 47,29 h de estudio, lo que puede infrarrepresentar variedades dialectales minoritarias dentro del propio bretón.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero obliga a citar autor y modelo base; conviene revisar la licencia de `kyutai/pocket-tts` para el modelo derivado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad; tratar como release experimental.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en runtimes que no sean PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-mini-v0.2
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Tokenizador y pipeline de alineamiento referenciado: https://huggingface.co/Synapsr/komz-pro-v3
- Demos de audio (rutas relativas dentro del repo): `demos/01_mini_standard_news.wav`, `demos/02_mini_base20_meteo.wav`, `demos/03_mini_mutations.wav`, `demos/04_mini_phonetics_ch.wav`, `demos/05_mini_dialect_kltg.wav`, `demos/06_mini_prosody_dialogue.wav`
- Libreria de inferencia: `pip install pocket-tts` (no se proporciona URL de repositorio en la informacion disponible)
