# Neurobrix/orpheus-3b-0.1-ft-nbx

## Resumen

Neurobrix/orpheus-3b-0.1-ft-nbx es un modelo de texto a voz (TTS) de 3.000 millones de parámetros publicado por Neurobrix, obtenido mediante fine-tuning del modelo canopylabs/orpheus-3b-0.1-ft. Está etiquetado con los descriptores nbx, triton, local-inference y text-to-speech, lo que indica que su propósito es la inferencia local de síntesis de voz acelerada con kernels Triton propios de Neurobrix. El repositorio ocupa 15,2 GB y se distribuye bajo licencia Apache 2.0, pero con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en que orpheus-3b es una familia de modelos TTS basados en un backbone de lenguaje de 3B, lo que permite síntesis de voz con mayor control y expresividad que los TTS clásicos de tipo encoder-decoder pequeños. Esta variante nbx se orienta a despliegue local con Triton y la librería neurobrix, con 724 descargas registradas y actualización el 24 de diciembre de 2026.

No hay información pública en la ficha sobre idiomas soportados, longitudes de audio máximas ni métricas de calidad; todos esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de texto a voz basado en el backbone canopylabs/orpheus-3b-0.1-ft; inferencia acelerada con Triton) |
| Parametros totales | 3.000 millones (indicado por el sufijo 3b del nombre) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 15,2 GB; librería neurobrix) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de canopylabs/orpheus-3b-0.1-ft, según el campo base_model de la ficha. Orpheus-3b es conocido en la familia open source como un TTS construido sobre un modelo de lenguaje autoregresivo de 3B parámetros que predice tokens de audio, lo que le permite generar voz con entonación y prosodia más naturales que los sistemas TTS pequeños. Esta variante con sufijo nbx incorpora soporte de Triton y la librería neurobrix para ejecución local, presumiblemente optimizando los kernels de atención y las operaciones del decoder.

No se dispone de información sobre el número de tokens de audio utilizados en el fine-tuning, la composición del dataset, el uso de RLHF o DPO, ni las técnicas de decodificación empleadas. Tampoco se detalla si el fine-tuning modifica el vocabulario de locutores, los estilos emocionales o únicamente la eficiencia de inferencia.

## Capacidades

- Síntesis de voz a partir de texto (pipeline text-to-speech declarado en la ficha).
- Inferencia local acelerada con Triton, según los tags triton y local-inference.
- Integración con la librería neurobrix (librería declarada en la ficha).
- Posible control de estilo o locutor heredado de orpheus-3b: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.
- Soporte de tool calling o agentes: no aplica ni está documentado.

## Casos de uso

- Narración de contenidos para blogs y podcasts: el modelo puede convertir guiones de texto en audio con una voz natural generada localmente, evitando enviar contenido a servicios TTS en la nube gracias a su enfoque local-inference.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse con Triton y la librería neurobrix, permite integrar TTS en aplicaciones Python de escritorio sin dependencias de red, útil en entornos con privacidad estricta.
- Audiolibros y lectura de documentos: con 3B parámetros, orpheus-3b produce prosodia más rica que TTS pequeños; esta variante nbx mantiene esa calidad en despliegue local.
- Prototipado de interfaces conversacionales: investigadores pueden generar respuestas de voz para evaluar sistemas de diálogo sin coste por carácter de API.
- Generación de audio para vídeo corto o contenido educativo: la síntesis local permite iterar sobre guiones sin latencia de API ni límites de cuota.
- Automatización de accesibilidad: convertir artículos o notificaciones en audio para usuarios con discapacidad visual dentro de aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un modelo de 3B parámetros en precisión FP16 se estiman aproximadamente 6-7 GB de VRAM para los pesos, más overhead de activaciones y del decoder de audio.
- GPU recomendadas: no disponibles en la ficha; por tamaño, encajan tarjetas con 8 GB o más de VRAM (RTX 3070/4060 Ti en adelante).
- Cabe en GPU de consumo: probablemente sí en modelos con al menos 8 GB de VRAM en FP16, y en 6 GB o menos si se cuantiza, aunque no se documentan tipos de cuantización.
- Opciones de despliegue: librería neurobrix con kernels Triton (declarada en la ficha). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean aplicables directamente a un modelo TTS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/orpheus-3b-0.1-ft-nbx | 3B | No disponible | Apache 2.0 | Gated en Hugging Face |
| canopylabs/orpheus-3b-0.1-ft (modelo base) | 3B | No disponible | No disponible en esta ficha | Público (según referencia del base_model) |
| Otros TTS open source de la familia Orpheus | 3B | No disponible | No disponible | No disponible en esta ficha |

La comparativa detallada con alternativas de distinto tamaño (por ejemplo, TTS pequeños tipo XTTS o Kokoro) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones de uso en Hugging Face antes de descargar los pesos.
- No se documentan los idiomas soportados; no asumir cobertura multilingüe sin verificar.
- No se especifica el formato de pesos ni los tipos de cuantización, lo que dificulta planificar el despliegue en hardware con VRAM limitada.
- No hay benchmarks publicados de calidad de voz (MOS, WER) ni de robustez, por lo que la calidad percibida no puede verificarse a priori frente al modelo base.
- Riesgo de alucinación fonética o prosódica típico de TTS basados en modelos de lenguaje: pueden producirse artefactos, omisiones o repeticiones en textos largos o con caracteres especiales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base canopylabs/orpheus-3b-0.1-ft, que no se detallan en esta ficha.
- Repositorio de 15,2 GB: el almacenamiento y el ancho de banda necesarios para la primera descarga son considerables.
- Esta ficha se actualizó el 24 de diciembre de 2026; el modelo es muy reciente y tiene pocas descargas (724), por lo que la documentación de la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/orpheus-3b-0.1-ft-nbx
- Modelo base: https://huggingface.co/canopylabs/orpheus-3b-0.1-ft
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
