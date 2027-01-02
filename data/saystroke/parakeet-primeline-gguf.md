# Saystroke/parakeet-primeline-gguf

## Resumen

Parakeet Primeline es un modelo de reconocimiento automático del habla (ASR) con 627 millones de parámetros, distribuido en formato GGUF cuantizado a Q8_0 por Saystroke a partir del modelo original `primeline/parakeet-primeline`. Su propósito es transcribir audio grabado en 25 códigos de idioma europeos, con detección automática de idioma y marcas de tiempo, ejecutándose de forma local mediante el motor transcribe.cpp.

Esta ficha documenta la redistribución cuantizada publicada por Saystroke para su aplicación de transcripción, que no modifica los pesos más allá de la cuantización realizada previamente por Handy. El archivo principal `parakeet-primeline-Q8_0.gguf` ocupa 739,5 MB en disco, lo que permite desplegar un sistema de transcripción multilingüe en equipos sin GPU dedicada.

Su relevancia radica en que ofrece cobertura de 25 idiomas (incluido el español) en un único artefacto de menos de 1 GB, con inferencia local y licencia CC BY 4.0, lo que facilita integrar transcripción en aplicaciones de escritorio, flujos de post-procesado de grabaciones y pipelines de datos sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura interna no detallada en la información disponible) |
| Parámetros totales | 627.052.166 (627M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | 25 códigos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (`parakeet-primeline-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de encoder/decoder, mecanismo de atención o estrategia de tokenización acústica). Se trata de un modelo de reconocimiento automático del habla con 627M de parámetros, orientado a transcripción tras la grabación («transcription after recording»), con detección automática del idioma y generación de marcas de tiempo como características declaradas.

Tampoco se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. La versión aquí documentada es una conversión a GGUF Q8_0 realizada por Handy y redistribuida sin cambios por Saystroke; no se describe ninguna innovación técnica adicional introducida en la cuantización más allá del propio formato GGUF y del motor transcribe.cpp.

## Capacidades

- Transcripción de audio a texto tras finalizar la grabación (modo batch, no streaming declarado).
- Detección automática del idioma de entrada entre los 25 códigos soportados.
- Generación de marcas de tiempo en la transcripción.
- Cobertura multilingüe de 25 idiomas europeos, incluidos español, inglés, francés, alemán, italiano, portugués, neerlandés, polaco, rumano, sueco, danés, finés, checo, griego, húngaro, búlgaro, croata, estonio, letón, lituano, maltés, ruso, eslovaco, esloveno y ucraniano.
- Inferencia local en el equipo del usuario mediante transcribe.cpp.
- Integración en la aplicación Saystroke (descarga y uso desde el catálogo de modelos).
- No se declaran capacidades de tool calling, agentes, visión ni otros dominios distintos de ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones completas en texto con marcas de tiempo, útil para generar actas y permitir búsqueda sobre el contenido; su tamaño (739,5 MB en Q8_0) permite ejecutarlo en portátiles sin GPU.
- Subtitulado y post-producción de audio: las marcas de tiempo facilitan alinear transcripciones con pistas de vídeo o audio en flujos de edición, y la detección automática de idioma evita configurar el idioma manualmente en material multilingüe.
- Actas y notas de voz en aplicaciones de escritorio: integrado en Saystroke o en un cliente propio sobre transcribe.cpp, permite transcribir notas de voz localmente sin enviar audio a servicios externos, lo que reduce riesgos de privacidad.
- Indexación y búsqueda de archivos de audio: transcripciones en 25 idiomas alimentan índices de texto para buscar fragmentos por palabra clave en archivos históricos de podcast, radio o grabaciones corporativas.
- Pipelines de datos para entrenamiento de modelos de lenguaje: la transcripción por lotes de corpus de audio en varios idiomas europeos permite construir datasets de texto etiquetados por idioma y con timestamps.
- Accesibilidad: generación de transcripciones para contenido hablado dirigido a personas con discapacidad auditiva, ejecutable en local y sin coste por minuto de API.
- Documentación clínica o legal dictada: en entornos con requisitos de confidencialidad, la inferencia local evita sacar el audio de la organización; la licencia CC BY 4.0 permite uso comercial con atribución.

## Benchmarks y rendimiento

La model card incluye una única medición de calidad, atribuida a mediciones upstream de la conversión GGUF de Handy y no reproducida de forma independiente por Saystroke:

| Evaluación | Word error rate |
|---|---:|
| FLEURS · de | 6,0% |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 739,5 MB en disco y la model card indica que hay que reservar memoria adicional para el motor y los búferes de audio.
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de un modelo de 627M en Q8_0, es candidato razonable para GPU de gama consumer, aunque no se documenta compatibilidad específica.
- Cabe en GPU consumer: previsiblemente sí por tamaño (menos de 1 GB de pesos), pero no se confirma en la información disponible.
- Opciones de despliegue: transcribe.cpp (runtime declarado) y la aplicación Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado en la información disponible modelos comparables con datos verificables de parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-primeline-gguf | 627M | no disponible | WER 6,0% en FLEURS de | CC BY 4.0 | GGUF en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al cubrir 25 idiomas europeos, el rendimiento puede variar de forma desigual entre idiomas y no hay métricas publicadas más allá del alemán en FLEURS.
- Riesgo de alucinación y errores de transcripción: existe un WER del 6,0% en FLEURS alemán según mediciones upstream no reproducidas por el redistribuidor; en audio con ruido, solapamiento de voces o acentos no representados el error puede ser mayor.
- Cobertura lingüística: limitada a los 25 códigos declarados; no se mencionan idiomas fuera de esa lista ni variantes regionales.
- Modo de uso: el modelo está orientado a transcripción tras la grabación, no a streaming en tiempo real, según la propia model card.
- Licencia: CC BY 4.0, que permite uso comercial con atribución; la model card advierte de que la licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke.
- Cuantización: solo se ofrece Q8_0; no hay variantes de menor precisión (Q4, Q5) en la información disponible, lo que limita el ahorro de memoria en equipos muy restringidos.
- Verificación: la SHA-256 del archivo es `dbd1ec2985aea64d16550a0068ea9153c0bc01955bf2a5c18b74ca213546d3cd`; conviene comprobarla tras la descarga.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica una distribución reciente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/parakeet-primeline-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/parakeet-primeline-gguf/resolve/main/parakeet-primeline-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-primeline-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/parakeet-primeline-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/primeline/parakeet-primeline
- Conversión GGUF de Handy: https://huggingface.co/handy-computer/parakeet-primeline-gguf/blob/90880dc372f8cc0025ae7a08d2c887278124a538/README.md
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
