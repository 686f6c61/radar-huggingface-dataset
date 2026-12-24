# samuelolubukun/murivo-tts-deca-21m

## Resumen
Murivo-TTS DeCA 21M es un modelo de sintesis de voz (text-to-speech) multilingue desarrollado por el usuario de Hugging Face samuelolubukun, disenado para 10 lenguas africanas: swahili, hausa, yoruba, igbo, luganda, fulfulde, luo, twi, ewe y wolof. Combina un backbone acustico de Diffusion Transformer (DiT) con Flow-Matching de aproximadamente 21 millones de parametros con el vocoder neuronal VoxCPM2 Causal AudioVAE, que permite sintetizar audio nativo a 48 kHz.

El modelo es un ajuste fino (finetune) de Murivo-TTS Octa 21M, ampliandolo con ewe y wolof, y se entrena sobre grabaciones de Google WaxalNLP y galsenai/wolof_tts. Es relevante porque ofrece sintesis de voz a 48 kHz con una huella minima (archivo PyTorch de unos 42 MB en FP16, repositorio de 0,1 GB), lo que facilita el despliegue en entornos con recursos limitados y cubre lenguas africanas con escasa representacion en los sistemas TTS comerciales.

La licencia Apache 2.0 y el reducido tamano lo convierten en una opcion practica para investigacion y despliegue en produccion de aplicaciones de voz para comunidades hablantes de estas lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 8 capas con Flow-Matching y RoPE Aligner; vocoder VoxCPM2 Causal AudioVAE |
| Parametros totales | ~21 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | sw, ha, yo, ig, lg, ff, luo, tw, ee, wo (10 lenguas africanas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`murivo_tts_deca.pt`, ~42 MB en FP16) |

## Arquitectura y entrenamiento
El modelo emplea un backbone acustico de Diffusion Transformer (DiT) de 8 capas con Flow-Matching y un modulo de alineamiento RoPE, acoplado al vocoder neuronal VoxCPM2 Causal AudioVAE para generar audio a 48.000 Hz. El modelo se inicializa (warm-start) desde Murivo-TTS Octa 21M y se entrena durante 16.000 pasos.

Los datos de entrenamiento provienen de las grabaciones TTS de Google WaxalNLP, complementadas con galsenai/wolof_tts para el wolof. El alineamiento palabra-a-audio se realiza mediante alineamiento forzado de Meta MMS, descartando el 5% de clips peor alineados. Cada hablante de yoruba, ewe y wolof dispone de su propia ranura de voz; en yoruba se conservan las marcas tonales tanto en entrenamiento como en inferencia. Para preservar las lenguas originales de Octa se aplica una perdida de destilacion que mantiene los pesos cercanos al modelo base, y los pesos publicados corresponden a una media movil exponencial (EMA).

Distribucion aproximada de clips de entrenamiento: wolof 2.834, yoruba 926, ewe 785, y 364 cada una para swahili, hausa, igbo, luganda, fulfulde, luo y twi.

## Capacidades
- Sintesis de voz (text-to-speech) a 48 kHz para 10 lenguas africanas.
- Generacion de audio mono/multihablante segun la ranura de voz definida por hablante (yoruba, ewe y wolof con voz propia; el resto con la voz principal de cada lengua).
- Soporte de marcas tonales en yoruba en la entrada de texto.
- Salida de audio de alta fidelidad gracias al vocoder AudioVAE a 48 kHz.
- No se menciona soporte de tool calling, function calling, agentes ni otras modalidades en la informacion disponible.
- No se dispone de informacion sobre control de emocion, velocidad o estilo.

## Casos de uso
- Audiolibros y narracion en lenguas africanas: el modelo genera locucion a 48 kHz de calidad suficiente para publicacion en plataformas de audio, cubriendo lenguas con poca oferta TTS comercial.
- Interfaces de voz para atencion ciudadana en administraciones locales: permite leer en swahili, hausa o yoruba avisos, menus telefonicos y respuestas automaticas a traves de un archivo de 42 MB desplegable en servidores modestos.
- Educacion y alfabetizacion digital: sintesis de textos escolares en luganda, twi o ewe para aplicaciones de aprendizaje de lectura y pronunciacion dirigidas a poblacion infantil y adulta.
- Sistemas de accesibilidad para personas con discapacidad visual: lectura de noticias o documentos en las 10 lenguas soportadas con una huella de memoria baja que cabe en dispositivos con GPU de gama media.
- Generacion de contenido para medios y redes sociales: produccion de piezas de audio informativas o institucionales en wolof, fulfulde o igbo con voces consistentes por hablante y sin depender de servicios en la nube.
- Investigacion en procesamiento de habla de bajos recursos: el modelo sirve como referencia para experimentos de fine-tuning, alineamiento forzado o destilacion entre lenguas, con pesos abiertos y licencia permisiva.
- Prototipado de asistentes conversacionales locales: gracias a su tamano reducido y licencia Apache 2.0 se puede integrar en pipelines de experimentacion con TTS offline antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye demos de audio comparando grabaciones del split de test con sintesis del modelo para cada una de las 10 lenguas, pero no cifras de MOS, WER ni otras metricas objetivas.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB para inferencia en FP16 (pesos ~42 MB) mas el coste del vocoder VoxCPM2 AudioVAE; el requisito total real depende del codigo de inferencia, no disponible.
- Cabe con holgura en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 y similares, asi como en CPUs modernas con PyTorch.
- Entornos de servidor como A100, H100 o L4 son sobredimensionados para un modelo de 21M; es mas adecuado para GPUs pequenas o edge devices.
- Formatos de despliegue: el repositorio distribuye un unico archivo PyTorch (`murivo_tts_deca.pt`); no hay informacion disponible sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Muestreo | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Murivo-TTS DeCA 21M | ~21M | 48 kHz | 10 africanos | Apache 2.0 | Finetune de Octa; incluye ewe y wolof |
| Murivo-TTS Octa 21M | ~21M | 48 kHz | 8 africanos | Apache 2.0 | Modelo base; sin ewe ni wolof |
| Otros TTS pan-africanos (p. ej. proyectos sobre WaxalNLP) | no disponible | no disponible | no disponible | no disponible | No hay informacion especifica en la fuente |

La comparacion detallada con modelos como XTTS, MMS-TTS de Meta o modelos comerciales (ElevenLabs) no consta en la informacion disponible; no obstante, MMS-TTS es la referencia mas cercana en cobertura de lenguas africanas mediante alineamiento MMS, si bien su soporte no esta documentado en esta ficha.

## Limitaciones y advertencias
- La model card indica `inference: false` en los metadatos, por lo que el modelo no tiene una demo de inferencia habilitada en Hugging Face Hub.
- Distintas lenguas comparten voz principal (todo el bloque de 364 clips), lo que reduce la variabilidad de locutores fuera de yoruba, ewe y wolof.
- La cobertura de datos es muy desigual (wolof con 2.834 clips frente a 364 por lengua), lo que puede traducirse en calidad inferior en las lenguas con menos datos.
- No hay metricas objetivas publicadas (MOS, WER, similitud de locutor), por lo que la calidad debe evaluarse mediante escucha humana.
- Riesgo de artefactos y mala pronunciacion en textos fuera del dominio de entrenamiento o con puntuacion atipica; el comportamiento en palabras no vistas es incierto.
- La conservacion de marcas tonales afecta solo al yoruba; no se documenta gestion de tonos en otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero no se aportan garantias sobre derechos de las grabaciones originales subyacentes (WaxalNLP, wolof_tts); conviene verificar sus condiciones antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de redactar: no hay evidencia publica de uso en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/samuelolubukun/murivo-tts-deca-21m
- Modelo base Murivo-TTS Octa 21M: https://huggingface.co/samuelolubukun/murivo-tts-octa-21m
- Dataset Google WaxalNLP: https://huggingface.co/datasets/google/WaxalNLP
- Dataset galsenai/wolof_tts: https://huggingface.co/datasets/galsenai/wolof_tts
- Banner del modelo: https://huggingface.co/samuelolubukun/murivo-tts-deca-21m/resolve/main/murivo-banner.jpg
