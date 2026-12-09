# samuelolubukun/xtts-v2-yoruba-openbible

## Resumen

XTTS-v2 Yoruba (OpenBibleTTS 8-Epoch Fine-Tune) es un ajuste fino del modelo de sintesis de voz Coqui XTTS-v2, desarrollado por el usuario samuelolubukun, orientado a la sintesis de voz en yoruba (`yo`) con capacidad de clonacion de voz a partir de una muestra de referencia de 3 a 10 segundos. El modelo parte de la arquitectura original de XTTS-v2 (codificador autorregresivo GPT de texto/mel mas un vocoder VAE discreto de espectrogramas) y anade un token de idioma `[yo]` junto con un vocabulario BPE ampliado en 2.000 tokens para cubrir la ortografia y los tonos del yoruba.

El ajuste se realizo sobre la particion yoruba del dataset `multilingual-tts/open-bible`, con 8.000 pares audio-texto remuestreados a 22.050 Hz, durante 8 epocas (31.360 pasos de optimizacion) en una GPU NVIDIA A10G de 24 GB. El modelo tiene 521,8 millones de parametros y mantiene las capacidades multilingues y de transferencia entre idiomas del XTTS-v2 original, lo que permite clonar una voz a partir de audio de referencia y sintetizar en yoruba aunque la referencia sea de otro idioma.

Su relevancia actual radica en la escasez de sistemas TTS de calidad para lenguas africanas de bajos recursos: el yoruba, con millones de hablantes y una ortografia tonal compleja, apenas cuenta con modelos abiertos funcionales. Este ajuste ofrece una via practica para generar voz sintetica en yoruba con clonacion, si bien su licencia (Coqui Public Model License, no comercial) limita su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coqui XTTS-v2: codificador autorregresivo GPT de texto/mel + vocoder VAE discreto de espectrogramas |
| Parametros totales | 521,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la referencia de voz para clonacion es de 3 a 10 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | yoruba (`yo`); conserva las capacidades multilingues del XTTS-v2 base |
| Licencia | Coqui Public Model License (coqui-mrcul), uso no comercial |
| Formato de pesos | `.pth` (PyTorch), `config.json`, `vocab.json`, `dvae.pth`, `mel_stats.pth` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de XTTS-v2: un codificador autorregresivo basado en GPT que procesa texto y representaciones mel, acoplado a un VAE discreto que decodifica espectrogramas en forma de onda. La clonacion de voz se realiza mediante latentes de condicionamiento extraidos de un clip de referencia de 3 a 10 segundos, lo que permite transferir timbre y estilo entre hablantes e incluso entre idiomas. El ajuste fino anade un token especial de idioma `[yo]` y amplia el vocabulario BPE en 2.000 tokens para representar correctamente los caracteres diacriticos tonales del yoruba.

El entrenamiento utilizo 8.000 pares audio-texto del split yoruba de `multilingual-tts/open-bible`, remuestreados a 22.050 Hz, con optimizador AdamW, scheduler MultiStep, tasa de aprendizaje de 5e-6 y tamano de lote efectivo de 8, durante 8 epocas completas (31.360 pasos). La perdida de entropia cruzada de texto cayo de 0,2430 a 0,0323 (reduccion del 86,7%) y la perdida mel de 3,9983 a 2,1748 (reduccion del 45,6%), con una validacion monotonicamente decreciente de 2,6773 a 2,2072. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre pares audio-texto.

## Capacidades

- Sintesis de voz en yoruba con soporte de marcas tonales y ortografia diacritica.
- Clonacion de voz zero-shot a partir de 3 a 10 segundos de audio de referencia.
- Transferencia de voz entre hablantes (cross-speaker) y entre idiomas (cross-lingual), heredada del XTTS-v2 base.
- Generacion de habla con prosodia y claridad acustica mejoradas respecto al modelo base para el dominio del corpus OpenBible.
- Capacidades multilingues residuales del XTTS-v2 original, aunque el ajuste esta orientado a yoruba.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Audiolibros y narracion de contenido en yoruba: el modelo puede narrar textos largos con una voz clonada consistente, adecuado por su entrenamiento sobre un corpus de narracion biblica continua.
- Locucion para medios y radio comunitaria: generar cuñas y boletines en yoruba con la voz de un locutor de referencia, reduciendo costes de grabacion.
- Accesibilidad para personas con discapacidad visual: convertir articulos y documentos en yoruba a audio con voces naturales y clonables.
- Preservacion linguistica: crear material didactico audio para la ensenanza del yoruba con pronunciacion tonal correcta, aprovechando la mejora del 86,7% en la perdida de texto.
- Prototipado de asistentes conversacionales en yoruba: integrar el modelo como capa TTS en pipelines de dialogo, con clonacion de la voz del usuario o de un personaje.
- Doblaje y localizacion de contenido audiovisual: transferir la voz de un actor a yoruba manteniendo el timbre mediante latentes de condicionamiento, util en produccion de bajo presupuesto.
- Investigacion en TTS para lenguas africanas: servir como punto de partida para ajustes en otras lenguas de bajos recursos con la misma receta y corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD) en la informacion disponible. La model card unicamente reporta metricas de convergencia del entrenamiento:

| Metrica | Inicio | Final (epoca 8) | Reduccion |
|---|---|---|---|
| Train loss total | 1,0603 | 0,6133 | 42,2% |
| Train text CE | 0,2430 | 0,0386 | 84,1% |
| Train mel CE | 3,9983 | 2,4146 | 39,6% |
| Eval total loss | 2,6773 | 2,2072 | 17,6% |
| Eval text CE | 0,0543 | 0,0323 | 40,5% |
| Eval mel CE | 2,6230 | 2,1748 | 17,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base XTTS-v2 de 521,8 M de parametros requiere aproximadamente 2-4 GB en FP16, mas overhead del vocoder y del codificador de referencia; el entrenamiento se realizo en una A10G de 24 GB.
- GPU recomendadas: NVIDIA A10G, A100, H100 para produccion; RTX 3090, RTX 4090 y RTX 4080 para inferencia en consumer.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM (RTX 3060 en adelante).
- Opciones de despliegue: `coqui-tts` (requiere `transformers<4.45.0`), PyTorch y torchaudio; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, al ser un modelo TTS y no un LLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/referencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XTTS-v2 Yoruba (este modelo) | 521,8 M | 3-10 s de audio de referencia | yoruba + herencia multilingue | Coqui Public Model License (no comercial) | Hugging Face |
| Coqui XTTS-v2 base | 521,8 M | 3-10 s de audio de referencia | 17 idiomas (sin yoruba) | Coqui Public Model License | Hugging Face |
| Modelos TTS comerciales multilingues | no disponible | no disponible | decenas de idiomas | propietaria | APIs comerciales |

No se dispone de datos de benchmarks comparativos con otros modelos TTS para yoruba en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Coqui Public Model License: restringe el uso comercial; es imprescindible revisar los terminos antes de desplegar en produccion.
- Entrenado sobre un unico corpus (OpenBible, dominio religioso): puede presentar sesgo de dominio y menor naturalidad en registros coloquiales, tecnicos o conversacionales.
- Riesgo de alucinacion acustica: en textos fuera de dominio pueden aparecer pronunciaciones incorrectas o artefactos, especialmente en tonos y diacriticos poco representados.
- La clonacion de voz plantea riesgos de suplantacion y uso indebido; se recomienda consentimiento explicito y marcas de agua o deteccion en produccion.
- Cobertura limitada a yoruba: aunque hereda capacidades multilingues, el ajuste puede degradar la calidad en otros idiomas respecto al XTTS-v2 original.
- Dependencia de versiones concretas de `transformers` (<4.45.0) y de `coqui-tts`, lo que complica el mantenimiento a largo plazo.
- Solo 21 descargas y 0 likes en el momento de la ficha: ecosistema de validacion muy reducido, sin evaluaciones independientes de calidad (MOS) publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/xtts-v2-yoruba-openbible
- Modelo base Coqui XTTS-v2: https://huggingface.co/coqui/XTTS-v2
- Licencia Coqui Public Model License: https://coqui.ai/cpml
- Dataset OpenBible: https://huggingface.co/datasets/multilingual-tts/open-bible
- Dataset de referencia Nigerian Common Voice: https://huggingface.co/datasets/benjaminogbonna/nigerian_common_voice_dataset
- Repositorio coqui-tts: https://github.com/coqui-ai/TTS
