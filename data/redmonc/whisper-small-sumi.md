# redmonc/whisper-small-sumi

## Resumen

`redmonc/whisper-small-sumi` es un modelo de reconocimiento automático del habla (ASR) publicado en Hugging Face por el usuario redmonc. Se construye sobre la arquitectura Whisper small de OpenAI, un transformer encoder-decoder orientado a transcripción y traducción de audio, y el repositorio contiene pesos en formato safetensors con un total de 241.734.912 parámetros. El nombre sugiere un ajuste fino (fine-tuning) sobre la variante small de Whisper, aunque la model card no detalla el corpus ni el procedimiento empleado.

El modelo es relevante únicamente como artefacto experimental: cuenta con 16 descargas y 0 likes, no declara licencia, idiomas ni pipeline, y no incluye documentación técnica en la información disponible. Para cualquier uso en producción sería imprescindible verificar la procedencia de los datos de entrenamiento y los términos legales aplicables, dado que la licencia original de Whisper (MIT) no queda reflejada en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small estándar: ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper small, un modelo seq2seq con encoder de audio y decoder de texto que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos. El recuento de parámetros (241,7 M) coincide con la variante small estándar de Whisper, lo que confirma que se trata de un ajuste fino y no de una arquitectura nueva.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o horas de audio utilizadas, la composición del corpus, ni si se aplicaron técnicas de ajuste como LoRA, full fine-tuning o destilación. Tampoco hay datos sobre el idioma o dominio objetivo del ajuste, más allá de lo que sugiere el sufijo "sumi" del nombre del repositorio.

## Capacidades

- Transcripción de audio a texto (ASR) en la medida en que la variante small de Whisper lo permite.
- Traducción de audio a inglés, capacidad nativa de los modelos Whisper.
- Detección de idioma y marcas de tiempo a nivel de segmento (funcionalidad estándar de Whisper).
- No hay evidencia en la información disponible de soporte de tool calling, agentes, visión ni modos de razonamiento extendido.
- Capacidades multilingües: no disponibles en los metadatos; dependen del ajuste realizado.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo puede convertir audio en texto aprovechando la ventana de 30 segundos de Whisper, aunque la ausencia de documentación sobre el ajuste obliga a validar la calidad antes de usarlo.
- Subtitulado automático de vídeo: la salida con marcas de tiempo de Whisper permite generar subtítulos SRT, si bien el ajuste podría haber alterado esta capacidad.
- Prototipado de pipelines ASR en investigación: útil como punto de partida para comparar el efecto de un fine-tuning frente al Whisper small original.
- Evaluación de ajustes sobre dominios específicos: el sufijo "sumi" sugiere un dominio concreto que convendría verificar empíricamente antes de integrarlo.
- Transcripción en entornos con recursos limitados: con 241 M de parámetros, el modelo cabe en GPUs de consumo y permite inferencia local con bibliotecas como faster-whisper o whisper.cpp tras conversión.
- Base para experimentos de destilación o cuantización: el tamaño reducido facilita iterar sobre técnicas de compresión y comparar métricas WER.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos, más overhead de activaciones (en torno a 2-3 GB en total para audio de 30 s).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060 o superiores; también funciona en CPU.
- Cabe en GPU de consumo sin problemas gracias a sus 241 M de parámetros.
- Opciones de despliegue: transformers, faster-whisper, whisper.cpp (requiere conversión a GGML), Ollama no soporta Whisper de forma nativa.
- Latencia y throughput: no disponibles; en GPUs modernas se espera una transcripción varias veces más rápida que en tiempo real, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| redmonc/whisper-small-sumi | 241,7 M | 30 s (Whisper small) | no disponible | Hugging Face, 16 descargas |
| openai/whisper-small | 244 M | 30 s | MIT | Hugging Face, ampliamente usado |
| openai/whisper-base | 74 M | 30 s | MIT | Hugging Face |
| openai/whisper-medium | 769 M | 30 s | MIT | Hugging Face |

Frente al Whisper small original de OpenAI, este ajuste no aporta información pública sobre mejoras de WER ni sobre el dominio de especialización, por lo que en ausencia de benchmarks el modelo de referencia sigue siendo la opción más segura.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados: el ajuste podría haber degradado el multilingüismo del Whisper small original.
- Riesgo de alucinación en pasajes de silencio o audio ruidoso, comportamiento conocido en toda la familia Whisper.
- Sin model card ni datos de entrenamiento: imposible evaluar sesgos, calidad del corpus o posibles filtraciones de datos.
- Repositorio con muy poca tracción (16 descargas, 0 likes): no hay evidencia de validación por la comunidad.
- El sufijo "sumi" no está explicado; podría referirse a un idioma o dominio concreto que conviene confirmar antes de desplegar.
- No hay garantía de que las marcas de tiempo y la detección de idioma sigan funcionando tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/redmonc/whisper-small-sumi
- Repositorio original de Whisper (OpenAI): https://github.com/openai/whisper
- Modelo base Whisper small: https://huggingface.co/openai/whisper-small
