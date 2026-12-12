# Tohirju/chatterbox-mtl-uzbek

## Resumen

Tohirju/chatterbox-mtl-uzbek es un modelo de síntesis de voz (text-to-speech) especializado en uzbeko, obtenido mediante fine-tuning del modelo base ResembleAI/chatterbox. Lo desarrolla el usuario Tohirju y su propósito es cubrir una laguna evidente en los sistemas TTS multilingües: la práctica ausencia de voces neuronales de calidad para lenguas de Asia Central, y en concreto para el uzbeko, que apenas está representado en los grandes modelos comerciales y abiertos. El modelo se publica bajo licencia MIT, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

La relevancia del modelo es doble. Por un lado, amplía la cobertura lingüística del ecosistema Chatterbox, un TTS abierto de Resemble AI pensado para generación de voz con clonación y control de expresividad. Por otro, el repositorio ocupa 3,2 GB, un tamaño coherente con un modelo de voz de rango medio que puede desplegarse en infraestructura modesta, lo que lo hace atractivo para aplicaciones de accesibilidad, doblaje y asistentes de voz en uzbeko.

No se dispone de información publicada sobre arquitectura interna, número de parámetros, longitud de contexto o datos de entrenamiento más allá de los metadatos del repositorio, por lo que los apartados correspondientes se marcan como no disponibles cuando procede.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz basado en ResembleAI/chatterbox) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 3,2 GB; librería chatterbox) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de ResembleAI/chatterbox, según declaran las etiquetas del repositorio (base_model y base_model:finetune). Chatterbox es un sistema TTS abierto de Resemble AI orientado a generación de voz con clonación y control de emoción; sin embargo, la información proporcionada no detalla la arquitectura concreta (componentes de tokenizador de texto, modelo acústico y vocoder), el número de parámetros ni la composición exacta del dataset de ajuste.

Tampoco se especifican el volumen de horas de audio uzbeko empleado, la procedencia de las grabaciones, ni si hubo etapas de alineamiento o evaluación perceptual (MOS). Dado que el modelo se publica con la etiqueta voice-cloning, es razonable inferir que conserva las capacidades de clonación del modelo base, pero no hay documentación que confirme el procedimiento de entrenamiento ni las innovaciones técnicas aplicadas.

## Capacidades

- Síntesis de voz en uzbeko a partir de texto, con salida de audio.
- Clonación de voz, heredada presumiblemente del modelo base Chatterbox (etiqueta voice-cloning).
- Generación de habla con posible control de expresividad, si el fine-tuning preserva las funciones del base.
- Integración con la librería chatterbox para carga y ejecución del modelo.
- No consta soporte de tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje, sino un TTS.
- Capacidades multilingües limitadas al uzbeko según los metadatos; no se documenta transferencia a otras lenguas.
- No se documentan modos especiales como thinking, visión o audio de entrada.

## Casos de uso

- Accesibilidad para personas con discapacidad visual en Uzbekistán: lectura de textos, prensa y documentos en uzbeko con voz natural, aprovechando que el modelo está ajustado específicamente a esa lengua.
- Doblaje y localización de vídeo: generación de pistas de voz en uzbeko para contenido educativo o corporativo, con la posibilidad de clonar una voz concreta si se confirma que la función se conserva.
- Asistentes de voz para atención al cliente: integración en IVR o chatbots telefónicos que necesiten responder en uzbeko con una voz consistente y de marca.
- Audiolibros y contenido editorial: conversión de texto largo a audio para plataformas de lectura o podcast, usando la librería chatterbox para el pipeline de inferencia.
- Sistemas de navegación y avisos hablados: generación de indicaciones cortas en uzbeko para apps de transporte o mapas, donde la latencia y el tamaño del modelo (3,2 GB) son manejables.
- Investigación en lenguas de Asia Central: uso como baseline para experimentos de TTS de bajo recurso, comparación de fine-tunings y evaluación de calidad perceptual en uzbeko.
- Preservación lingüística y educativa: materiales de aprendizaje del uzbeko con pronunciación sintética para estudiantes y hablantes de la diáspora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 3,2 GB, por lo que en FP32 el modelo podría requerir del orden de 6-8 GB de VRAM y en FP16 alrededor de 3-4 GB, aunque estas cifras son estimaciones y no datos oficiales.
- GPU recomendadas: no disponibles. Por tamaño, una GPU consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) debería ser suficiente para inferencia en FP16, y una A100 o H100 para despliegues con concurrencia.
- Cabe en GPU consumer: probablemente sí, en tarjetas con 8 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: la librería chatterbox es la vía documentada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI, que además están orientados a modelos de lenguaje y no a TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Licencia | Acceso | Parametros | Contexto |
|---|---|---|---|---|---|
| Tohirju/chatterbox-mtl-uzbek | Uzbeko | MIT | Restringido (gated) | no disponible | no disponible |
| ResembleAI/chatterbox | Inglés y otros | MIT | Abierto | no disponible | no disponible |
| Coqui XTTS v2 | Multilingüe (incluye lenguas de Asia Central de forma limitada) | Coqui Public Model License | Abierto | no disponible | no disponible |
| Meta MMS-TTS | Multilingüe (uz incluido) | CC-BY-NC 4.0 | Abierto | no disponible | no disponible |

La comparación se limita a licencia, idioma y disponibilidad, ya que no hay datos públicos de parámetros ni benchmarks para este fine-tuning. Frente a XTTS v2 y MMS-TTS, la ventaja principal es la especialización en uzbeko y una licencia MIT permisiva para uso comercial, aunque el acceso restringido y la ausencia de documentación técnica reducen su atractivo frente a alternativas con soporte y evaluación publicados.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se detallan datos de entrenamiento, arquitectura ni evaluación, lo que dificulta reproducir o auditar el modelo.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que añade fricción a pipelines automatizados.
- Riesgo de alucinación acústica: como todo TTS, puede generar pronunciaciones incorrectas, artefactos o prosodia anómala en palabras poco frecuentes, nombres propios y préstamos.
- Sesgos potenciales: al desconocerse la procedencia del audio de entrenamiento, no puede evaluarse el sesgo de género, dialecto o registro (formal frente a coloquial) en la voz generada.
- Cobertura limitada al uzbeko: no se documenta soporte de otras lenguas ni cambio de idioma en una misma síntesis.
- Riesgo de uso indebido de la clonación de voz: si la función de voice-cloning está activa, debe aplicarse consentimiento explícito y medidas de verificación para evitar suplantaciones.
- Licencia MIT declarada, pero conviene verificar que el modelo base ResembleAI/chatterbox y los datos de entrenamiento no impongan restricciones adicionales.
- Sin benchmarks ni MOS publicados: no hay evidencia objetiva de calidad frente a alternativas como XTTS v2 o MMS-TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/chatterbox-mtl-uzbek
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Repositorio de Resemble AI (referencia del ecosistema Chatterbox): https://github.com/resemble-ai/chatterbox
