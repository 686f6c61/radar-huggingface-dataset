# Tohirju/chatterbox-mtl-tajik

## Resumen

Tohirju/chatterbox-mtl-tajik es un ajuste fino (finetune) del modelo Chatterbox de Resemble AI, especializado en síntesis de voz (text-to-speech) en lengua tayika (código ISO `tg`). Lo desarrolla el usuario Tohirju y se distribuye bajo licencia MIT, aunque el acceso al repositorio está restringido y requiere aceptar las condiciones en Hugging Face. El modelo hereda la arquitectura y el pipeline de Chatterbox, un TTS de código abierto orientado a clonación de voz y generación expresiva, y lo adapta a una lengua de bajos recursos dentro de la familia de lenguas túrquicas de Asia Central.

La relevancia del modelo radica en su carácter de recurso lingüístico: el tayiko dispone de muy pocos sistemas TTS públicos de calidad, y este finetune cubre ese hueco reutilizando un backbone ya entrenado. El repositorio ocupa 3,2 GB, lo que sugiere pesos en precisión completa o fp16 junto con los componentes auxiliares del pipeline (encoder de voz, vocoder y tokenizador). El pipeline declarado es `text-to-speech` y la librería es `chatterbox`.

No se dispone de información publicada sobre el número de parámetros, la longitud de contexto ni los datos exactos de entrenamiento empleados en el ajuste. La ficha refleja únicamente lo verificable en la información del repositorio y en las características conocidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de ResembleAI/chatterbox (TTS neuronal con clonación de voz); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 3,2 GB; presumiblemente safetensors/checkpoint, sin confirmar) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint ResembleAI/chatterbox, un sistema TTS de código abierto de Resemble AI diseñado para síntesis de voz expresiva y clonación de voz zero-shot. La arquitectura concreta del backbone (componentes de encoder de texto, modelo acústico y vocoder) no se detalla en la información disponible; el tag `base_model:finetune:ResembleAI/chatterbox` confirma la relación de ajuste fino sobre el modelo original.

No se han publicado datos sobre el volumen de horas de audio tayiko utilizado, la composición del corpus, ni si hubo etapas de alineación o ajuste perceptual posteriores. Tampoco se documentan innovaciones técnicas específicas del finetune más allá de la adaptación lingüística al tayiko. Cualquier afirmación sobre número de tokens, dataset o metodología de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Síntesis de voz (text-to-speech) en tayiko a partir de texto de entrada.
- Clonación de voz, heredada de las capacidades del modelo base Chatterbox (condicionamiento por audio de referencia).
- Generación de habla expresiva, según las características del backbone original.
- Integración con la librería `chatterbox` para inferencia programática.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del condicionamiento de voz propio del TTS.
- Cobertura multilingüe limitada al tayiko según el tag de idioma del repositorio; no se confirma soporte de otras lenguas.

## Casos de uso

- Locución de contenidos en tayiko para medios digitales: el modelo permite generar narraciones en tayiko sin depender de hablantes nativos en estudio, útil para podcasts, audionoticias y boletines.
- Accesibilidad para hablantes de tayiko: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad dirigidas a una comunidad lingüística con escaso soporte TTS.
- Preservación lingüística: generación de material audioeducativo en tayiko para escuelas y programas de revitalización, aprovechando la licencia MIT para uso institucional.
- Doblaje y localización de vídeo: síntesis de pistas de voz en tayiko para contenidos formativos o divulgativos, con clonación de voz para mantener coherencia de locutor.
- Asistentes de voz en tayiko: integración en interfaces conversacionales de dominio restringido (información pública, transporte, sanidad) donde se requiere salida de voz en la lengua local.
- Prototipado de productos de voz: gracias a la licencia MIT y al ecosistema `chatterbox`, equipos pequeños pueden experimentar con TTS en tayiko sin costes de licencia, validando casos de negocio antes de invertir en datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (3,2 GB) sugiere que los pesos caben en GPUs de consumo con 8-12 GB de VRAM en fp16, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, una RTX 3060/4060 con 8 GB o superior sería un punto de partida razonable, sin garantía documentada.
- Cabe en GPU de consumo: probablemente sí, en función del componente vocoder y del modo de inferencia; no confirmado por el autor.
- Opciones de despliegue: librería `chatterbox` (declarada en el repositorio). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que en general no aplican a pipelines TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma principal | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Tohirju/chatterbox-mtl-tajik | Tayiko | no disponible | no disponible | MIT | Restringido (gated) |
| ResembleAI/chatterbox | Inglés y multilingüe | no disponible | no disponible | MIT | Abierto |
| Coqui XTTS v2 | Multilingüe (incluye lenguas de bajos recursos limitadas) | no disponible | no disponible | Coqui Public Model License (no comercial) | Abierto |
| VITS finetunes comunitarios | Variable por lengua | no disponible | no disponible | Variable | Abierto |

La comparación cuantitativa no es posible con los datos disponibles; la tabla recoge solo atributos verificables de licencia y acceso.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar los pesos.
- Cobertura monolingüe: el tag de idioma es únicamente `tg`; no se garantiza un comportamiento correcto con texto en otras lenguas o con mezcla de scripts.
- Sin datos de evaluación: no hay benchmarks publicados de naturalidad (MOS), inteligibilidad (WER) ni similitud de hablante, por lo que la calidad real del finetune no está verificada de forma independiente.
- Riesgo de alucinación acústica: los sistemas TTS pueden producir artefactos, prosodia incorrecta o pronunciaciones erróneas en palabras poco frecuentes; en tayiko, con corpus limitados, este riesgo es mayor.
- Sesgos de hablante: si el corpus de ajuste es reducido o de un solo locutor, la voz generada puede reproducir un acento o registro concreto y no representar la diversidad dialectal del tayiko.
- Uso comercial: la licencia MIT lo permite, pero debe verificarse la licencia del modelo base y de los datos de voz empleados en el finetune, no documentados aquí.
- Clonación de voz: la capacidad de clonación exige consentimiento explícito del hablante y cumplimiento de la normativa aplicable sobre deepfakes y protección de datos.
- Mantenimiento incierto: el repositorio tiene 0 descargas y un único autor; no hay garantía de soporte, actualizaciones ni corrección de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/chatterbox-mtl-tajik
- Modelo base Chatterbox: https://huggingface.co/ResembleAI/chatterbox
