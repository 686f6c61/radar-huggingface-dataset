# PedroCassiano/beespeak-pasketti-onnx

## Resumen

BeeSpeak pasketti-phonetic ONNX INT8 es una exportación cuantizada en formato ONNX del modelo `drivendata/pasketti-phonetic`, publicada por el usuario PedroCassiano. Su propósito es el reconocimiento fonético de habla infantil (child-speech) mediante CTC, orientado a tareas de deletreo (spelling-bee) y transcripción a IPA. El modelo está diseñado para inferencia ligera en CPU en entornos serverless, sin necesidad de instalar el runtime de PyTorch.

La cuantización dinámica INT8 con pesos QUInt8 reduce el tamaño del repositorio a 0,4 GB, lo que facilita su despliegue en servicios con recursos limitados. La relevancia actual reside en su enfoque específico: el reconocimiento de habla infantil presenta desafíos acústicos distintos al habla adulta (mayor variabilidad de tono, articulación incompleta), y las soluciones cuantizadas para CPU permiten integrar esta capacidad en aplicaciones educativas sin infraestructura GPU.

La información pública disponible sobre el modelo es mínima: la model card se limita a indicar el origen, el método de cuantización y el caso de uso previsto. No se proporcionan datos de arquitectura, parámetros, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base emplea CTC, según las etiquetas; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica con pesos QUInt8 (ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | bigcode-openrail-m |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `drivendata/pasketti-phonetic`. Las etiquetas indican que se trata de un modelo de reconocimiento de habla basado en CTC (Connectionist Temporal Classification), orientado a habla infantil y a la transcripción a IPA. No se especifica si el backbone es un transformer, un modelo convolucional o una arquitectura híbrida.

Tampoco hay información sobre los datos de entrenamiento (número de tokens o horas de audio, composición del corpus, idiomas o acentos), ni sobre el proceso de ajuste (RLHF, DPO u otros). La única innovación técnica documentada es la exportación a ONNX con cuantización dinámica INT8 de pesos QUInt8, que permite ejecutar el modelo en CPU sin PyTorch.

## Capacidades

- Reconocimiento de habla infantil (child-speech) mediante CTC.
- Transcripción fonética a IPA (International Phonetic Alphabet).
- Tareas de deletreo (spelling-bee), según las etiquetas del repositorio.
- Inferencia en CPU sin runtime de PyTorch (formato ONNX cuantizado).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): solo audio, dado el dominio de reconocimiento de habla.

## Casos de uso

- Aplicaciones educativas de deletreo: el modelo puede integrarse en una app de spelling-bee para evaluar la pronunciación infantil y transcripción fonética en IPA, gracias a su salida CTC y su despliegue ligero en CPU.
- Backend serverless de bajo coste: al ser ONNX INT8 de 0,4 GB, puede desplegarse en funciones serverless o contenedores sin GPU, reduciendo el coste de inferencia en servicios de corrección de pronunciación.
- Herramientas de terapia del habla: permite transcribir grabaciones infantiles a IPA para ayudar a logopedas a detectar patrones de articulación, siempre que se valide la precisión del modelo base.
- Análisis de lectura en voz alta: útil en plataformas educativas que evalúan la lectura de niños y necesitan una transcripción fonética rápida en CPU.
- Investigación en ASR infantil: sirve como punto de partida cuantizado para experimentos de reconocimiento de habla infantil en entornos sin GPU.
- Integración en pipelines de evaluación fonética: el formato ONNX permite incrustarlo en aplicaciones web o móviles mediante ONNX Runtime, sin dependencias pesadas de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en GPU; el modelo está pensado para CPU. El repositorio ocupa 0,4 GB, por lo que se estima un uso de RAM del orden de 0,5 a 1 GB durante la inferencia, aunque no se documenta oficialmente.
- GPU recomendadas: no aplica (diseñado para CPU serverless).
- Cabe en consumer GPU: no aplica; no requiere GPU.
- Opciones de despliegue: ONNX Runtime (CPU); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no son adecuados para un modelo de ASR ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos del modelo base `drivendata/pasketti-phonetic` no están disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PedroCassiano/beespeak-pasketti-onnx | no disponible | no disponible | no disponible | bigcode-openrail-m | Hugging Face |
| drivendata/pasketti-phonetic | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ASR infantil | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una exportación cuantizada (INT8): la cuantización puede degradar la precisión respecto al modelo base, y no se publican métricas que lo cuantifiquen.
- No hay datos de entrenamiento ni evaluación: se desconoce el rendimiento real en habla infantil, acentos, ruido o audio fuera del dominio previsto.
- Idiomas no especificados: no se puede asumir soporte multilingüe ni de variedades dialectales.
- Sesgos conocidos: no disponibles, pero al tratarse de un modelo entrenado sobre datos no documentados existe riesgo de sesgo de dominio.
- Alucinación: en modelos CTC de ASR, la salida es una transcripción forzada; el riesgo principal es la transcripción errónea más que la alucinación generativa, pero no hay datos que lo confirmen.
- Licencia `bigcode-openrail-m`: impone condiciones de uso (uso responsable, posibles restricciones para aplicaciones comerciales y de alto impacto); conviene revisar los términos completos antes de producir.
- Repositorio con 0 descargas y 0 likes: el modelo no tiene validación comunitaria; se recomienda evaluar antes de usar en producción.
- No se especifica si el modelo base `drivendata/pasketti-phonetic` impone restricciones adicionales que se hereden en esta exportación.

## Enlaces

- Hugging Face: https://huggingface.co/PedroCassiano/beespeak-pasketti-onnx
- Modelo base: https://huggingface.co/drivendata/pasketti-phonetic
