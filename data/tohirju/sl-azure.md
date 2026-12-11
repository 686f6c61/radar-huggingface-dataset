# Tohirju/sl-azure

## Resumen

Tohirju/sl-azure es un modelo publicado en Hugging Face por el usuario Tohirju, distribuido en formato safetensors y etiquetado como Whisper, lo que indica que se trata de un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Whisper de OpenAI. Con 1.543.490.560 parametros (aproximadamente 1,54 mil millones), el tamano encaja con la variante Whisper large, si bien no se dispone de confirmacion oficial por parte del autor. El repositorio ocupa 18,5 GB, un tamano coherente con pesos en fp32 de un modelo de esta magnitud.

El modelo esta alojado bajo acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo, y la licencia figura como "other", sin que se detallen sus terminos en la informacion disponible. No se especifican los idiomas soportados ni la tarea concreta del pipeline, aunque la etiqueta whisper sugiere transcripcion de audio a texto.

La relevancia de esta ficha es limitada por la escasez de documentacion publica: no hay model card descriptiva, no se han publicado resultados de benchmarks y el numero de descargas es muy bajo (4), lo que apunta a un modelo experimental o de uso privado. Se recomienda precaucion antes de integrarlo en produccion y verificar directamente con el autor las condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), segun la etiqueta del repositorio; no confirmado en model card |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura es la etiqueta "whisper" del repositorio, que remite a la familia de modelos Whisper de OpenAI: un transformer encoder-decoder entrenado para reconocimiento automatico del habla sobre pares audio-transcripcion. El recuento de parametros (1,54 mil millones) es consistente con la variante large de dicha familia, pero no se ha publicado ninguna confirmacion al respecto.

No se dispone de datos sobre el volumen de entrenamiento, la composicion del dataset, el uso de fine-tuning sobre un checkpoint preentrenado, ni sobre tecnicas de alineacion como RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). Todo ello debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), inferido de la etiqueta whisper; no verificado en documentacion.
- Generacion de texto a partir de audio, propia de la arquitectura encoder-decoder de Whisper.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en el repositorio.
- Capacidades especiales (modo thinking, vision, audio adicional): no disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz: si el modelo es efectivamente un Whisper large, podria emplearse para convertir grabaciones en texto; requiere validacion previa con muestras reales del dominio objetivo.
- Subtitulado de video: generacion de pistas de subtitulos a partir de la banda sonora, previa comprobacion de la calidad en el idioma de interes.
- Procesamiento por lotes de archivos de audio en pipelines internos: el formato safetensors permite cargarlo con las librerias habituales de transformers y ejecutarlo en GPU.
- Prototipado de asistentes de voz: integracion como modulo ASR en una cadena de reconocimiento + LLM + sintesis de voz.
- Investigacion y experimentacion: comparacion de checkpoints Whisper ajustados frente al modelo original de OpenAI.
- Archivado y busqueda de contenido hablado: indexacion de transcripciones para recuperacion posterior, siempre que la licencia lo permita.
- Evaluacion interna de calidad ASR: uso como referencia en pruebas comparativas con otros modelos de la misma familia.

En todos los casos, la idoneidad practica no puede confirmarse sin benchmarks ni documentacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,54 mil millones de parametros, en fp32 se requieren aproximadamente 6,2 GB solo para pesos, mas memoria para activaciones y buffers de audio; en fp16, alrededor de 3,1 GB.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para uso individual.
- Compatibilidad con GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM en fp16 (no verificado).
- Opciones de despliegue: transformers con safetensors; no se distribuyen pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa; vLLM y TGI no estan confirmados para esta arquitectura concreta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tohirju/sl-azure | 1,54 B | no disponible | other | Gated en Hugging Face |
| OpenAI Whisper large (referencia de familia) | ~1,55 B | 30 s de audio por ventana | MIT (en el repositorio original de OpenAI) | Abierto |
| Whisper large-v3 | ~1,55 B | 30 s de audio por ventana | MIT | Abierto |
| Modelos ASR alternativos (p. ej. wav2vec 2.0, Conformer) | variable | variable | variable | Abierto en su mayoria |

La comparacion se basa unicamente en el recuento de parametros y en la etiqueta de arquitectura; no hay datos de rendimiento que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, idiomas, metricas ni limitaciones conocidas.
- Acceso restringido: es obligatorio aceptar condiciones en Hugging Face; el uso comercial depende de una licencia "other" cuyos terminos no se detallan.
- Riesgo de alucinacion y errores de transcripcion: inherente a los modelos ASR, especialmente en audio con ruido, acentos o vocabulario tecnico; no cuantificado para este checkpoint.
- Sesgos desconocidos: al no conocerse la composicion del dataset, no es posible evaluar sesgos de idioma, genero o dialecto.
- Idiomas no declarados: no se puede asumir cobertura multilingue sin verificacion.
- Madurez dudosa: 4 descargas y 0 likes sugieren un modelo experimental sin validacion comunitaria.
- Sin garantias de soporte: no hay repositorio de codigo, paper ni canal de soporte identificados.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-azure
- Repositorio original de Whisper (referencia de arquitectura): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
