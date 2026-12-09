# waxal-benchmarking/voxcpm2-multilang28-full

## Resumen

WAXAL VoxCPM2 es un ajuste fino completo del modelo VoxCPM2 de OpenBMB (2.290 millones de parametros) sobre 28 lenguas africanas, desarrollado por el proyecto WAXAL en LyngualLabs. Se trata de un modelo de sintesis de voz (text-to-speech) con capacidad de clonacion de voz, disenado especificamente para lenguas de bajos recursos que habitualmente quedan fuera de los sistemas TTS comerciales. El checkpoint es de investigacion, no de produccion.

La innovacion principal respecto al modelo base es la incorporacion de 28 etiquetas de idioma (`<lang:XX>`) registradas como tokens reales en el tokenizer y en la tabla de embeddings de texto, ya que VoxCPM2 original no dispone de mecanismo para especificar el idioma en inferencia y deduce la pronunciacion unicamente de la ortografia. El modelo base emplea una arquitectura de difusion autorregresiva sin tokenizer, con un codec AudioVAE congelado durante el ajuste.

El entrenamiento se realizo sobre un total de 7.424 horas brutas de audio procedentes de la coleccion AfroNet, con remuestreo por temperatura cuadrada (peso proporcional a la raiz cuadrada de las horas) para equilibrar lenguas que varian en un factor de 35x entre la mayor (yoruba, 1.038,7 h) y la menor (acholi, 29,7 h). El resultado es un modelo capaz de sintetizar voz en lenguas como yoruba, swahili, kinyarwanda, igbo, hausa, amharico, oromo y otras hasta 28, con clonacion de voz opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion autorregresiva (diffusion-AR) sin tokenizer, con codec AudioVAE |
| Parametros totales | 2.290.065.984 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite carga con `optimize=False`) |
| Idiomas soportados | 28 lenguas africanas: yo, sw, rw, ig, ha, wal, luo, am, om, sid, tig, kik, kal, mlg, lug, dagr, som, ewe, ikp, wol, dagb, maa, sna, aka, nya, mas, lus, ach |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de VoxCPM2 de OpenBMB, un TTS de difusion autorregresiva sin tokenizer que incorpora un codec AudioVAE. Durante el ajuste fino se congelo el codec AudioVAE y se entrenaron todos los demas parametros (ajuste completo). Antes de iniciar el entrenamiento se anadieron 28 tokens `<lang:XX>` al tokenizer y se redimensiono la tabla de embeddings de texto con filas inicializadas por la media, que luego se aprendieron durante el ajuste. Se trata de una ejecucion independiente desde cero, no construida sobre ajustes finos anteriores mas estrechos.

Los datos proceden de la coleccion de habla AfroNet (7.424 horas brutas en total). Para compensar el desequilibrio de tamano entre lenguas se aplico remuestreo por temperatura cuadrada: peso proporcional a la raiz cuadrada de las horas, renormalizado para preservar el volumen total. Esto reduce las lenguas grandes al 58-97% de sus horas brutas y amplia las pequenas a 1,4-3,4x mediante submuestreo y repeticion controlada. El conjunto resultante contiene 2.929.563 filas de entrenamiento (clips) y 9.450 filas de validacion reservadas. El entrenamiento duro 44.000 pasos (aproximadamente 0,99 epocas sobre el conjunto remuestreado), con tamano de lote 3 x acumulacion de gradiente 11 x 2 GPU (lote efectivo 66), sobre 2x NVIDIA H200 mediante `torchrun` DDP, con tasa de aprendizaje 1e-5 y 100 pasos de calentamiento.

## Capacidades

- Sintesis de voz (text-to-speech) en 28 lenguas africanas, con etiqueta de idioma obligatoria (`<lang:XX>`) antepuesta al texto.
- Clonacion de voz: acepta `prompt_wav_path` y `prompt_text` (transcripcion literal del audio de referencia) junto al texto etiquetado.
- Generacion de audio controlable mediante `cfg_value` (valor de guia sin clasificador) e `inference_timesteps`.
- Soporte de texto con ortografia nativa de cada lengua (por ejemplo, caracteres yoruba con diacriticos).
- No dispone de soporte documentado de tool calling, agentes, vision ni audio de entrada.
- Capacidades multilingues limitadas a las 28 lenguas listadas; el modelo base infiere pronunciacion de la ortografia, pero este ajuste anade el control explicito por etiqueta.

## Casos de uso

- Audiolibros y narracion en lenguas africanas: el modelo sintetiza texto largo en yoruba, swahili o amharico con pronunciacion controlada por etiqueta de idioma, adecuado para digitalizar contenidos educativos en lenguas con poca presencia en TTS comerciales.
- Accesibilidad y lectura de pantalla: integracion en lectores de pantalla para usuarios de lenguas de bajos recursos, donde los sistemas convencionales no ofrecen voces nativas.
- Locucion para medios locales: generacion de voces para radios comunitarias o podcasts en lenguas como hausa, igbo o wolof, con la posibilidad de clonar la voz de un locutor concreto a partir de una muestra de referencia.
- Preservacion linguistica: creacion de archivos de audio en lenguas con pocos hablantes (acholi, masaaba, lusoga) a partir de textos escritos, apoyando la documentacion y ensenanza.
- Prototipado de asistentes de voz: experimentacion con interfaces conversacionales en lenguas africanas antes de invertir en grabaciones de estudio, usando clonacion para mantener una identidad de voz coherente.
- Investigacion en TTS multilingue: banco de pruebas para estudiar el equilibrio entre lenguas de distinto tamano, el efecto del remuestreo por temperatura cuadrada y la evaluacion con ASR y DNSMOS en lenguas de bajos recursos.

## Benchmarks y rendimiento

Evaluacion automatica con CER basado en ASR (Omnilingual ASR de Meta, `omniASR_CTC_7B`) comparando la transcripcion del audio generado con el texto de entrada, y DNSMOS como proxy de naturalidad sin referencia. Los resultados piloto se obtuvieron con 5 clips de validacion reservados por lengua y sin voz de referencia.

| Metrica | Resultado |
|---|---|
| DNSMOS (naturalidad) | 2,78-3,41 en las 28 lenguas, sin valores atipicos |
| CER (ASR) | Dato no disponible en la informacion proporcionada (la model card menciona el metodo pero no los valores) |

Advertencia del autor: DNSMOS esta entrenado con valoraciones de oyentes de ingles y lenguas de altos recursos, por lo que los valores deben interpretarse como relativos entre lenguas y checkpoints, no como absolutos. Varias lenguas presentan CER no trivial incluso en grabaciones humanas reales (por ejemplo, fante en un piloto previo de AfroNet obtuvo CER 0,49-0,57 sobre audio real), por lo que un CER de TTS sin esa linea base carece de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.290 millones de parametros, en precision completa (fp32) serian aproximadamente 9,2 GB solo de pesos, y en fp16/bf16 unos 4,6 GB, mas el codec AudioVAE y los buffers de inferencia.
- GPU recomendadas: el autor entreno con 2x NVIDIA H200; para inferencia se puede usar una sola GPU de gama alta (A100, H100) o consumer con suficiente VRAM.
- Cabe en GPU consumer: probablemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB) en fp16; en tarjetas de 8-12 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: libreria `voxcpm` (con `load_denoiser=False` y `optimize=False`); `optimize=False` es obligatorio porque `torch.compile` conflicta con algunos entornos de inferencia como HF ZeroGPU Spaces.
- Latencia y throughput: no disponibles. El autor indica que desactivar `optimize` reduce la velocidad pero evita fallos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAXAL VoxCPM2 multilang28 | 2.290 M | No disponible | 28 lenguas africanas | Apache 2.0 | Hugging Face (28 descargas) |
| openbmb/VoxCPM2 (base) | 2.290 M | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (modelo base) |
| Otros TTS multilingue de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor advierte explicitamente que no esta pulido para produccion y que no debe usarse mas alla de la experimentacion.
- La etiqueta `<lang:XX>` es obligatoria; omitirla produce un comportamiento no definido, ya que el modelo base no infiere el idioma.
- Desequilibrio de datos: las lenguas pequenas (acholi 29,7 h, lusoga 39,0 h, masaaba 42,7 h) tienen mucha menos cobertura y probablemente peor calidad que yoruba o swahili.
- Riesgo de sobreajuste y repeticion en lenguas pequenas por el remuestreo con repeticion controlada.
- DNSMOS no es una metrica absoluta para estas lenguas; no debe usarse para afirmar calidad objetiva.
- El CER de TTS carece de sentido sin la linea base de CER sobre audio humano real de la misma lengua.
- No hay datos publicados de sesgos, alucinacion (en TTS, artefactos o pronunciacion incorrecta) ni latencia.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigacion del checkpoint desaconseja produccion sin validacion adicional.
- `optimize=False` es necesario en ciertos entornos; no se documentan alternativas de cuantizacion ni despliegue en llama.cpp, vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waxal-benchmarking/voxcpm2-multilang28-full
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Proyecto WAXAL en Hugging Face: https://huggingface.co/waxal-benchmarking
- LyngualLabs: https://lynguallabs.org
- Demo Space: https://huggingface.co/spaces/Professor/voxcpm-multilingual28-demo
- Coleccion AfroNet (datos de habla): https://huggingface.co/Professor
- Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
