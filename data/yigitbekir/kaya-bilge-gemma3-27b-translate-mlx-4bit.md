# yigitbekir/Kaya-Bilge-gemma3-27b-translate-MLX-4bit

## Resumen

Kaya-Bilge-gemma3-27b-translate-MLX-4bit es una cuantizacion en 4 bits del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un modelo de traduccion derivado de la familia Gemma 3 de Google con 27.009.346.304 parametros totales. Lo publica el usuario yigitbekir en Hugging Face, empaquetado en formato MLX para su ejecucion sobre Apple Silicon (chips M-series de Apple). El modelo base lo desarrolla BILGEM-AI, un consorcio turco de investigacion en IA, y esta especializado en traduccion turco-ingles (tr, en).

La relevancia de esta ficha es doble. Por un lado, permite ejecutar localmente en un Mac un modelo de 27.000 millones de parametros en 4 bits, algo inviable en precision completa en hardware de consumo. Por otro, es un ejemplo de cuantizacion post-entrenamiento orientada a un caso de uso concreto (traduccion) sobre una arquitectura Gemma 3. El repositorio ocupa 15,2 GB y esta restringido (gated): requiere aceptar las condiciones de la licencia Gemma en Hugging Face antes de descargarlo.

Conviene subrayar que no se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos del modelo base a MLX con cuantizacion de 4 bits. No hay informacion publicada sobre el proceso exacto de cuantizacion ni sobre evaluaciones especificas de esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), pesos convertidos a MLX |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors en formato MLX (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo base Bilge-gemma3-27b-translate parte de la arquitectura Gemma 3, un transformer decoder-only con atencion por ventanas deslizantes y atencion global combinadas, disenado por Google DeepMind. BILGEM-AI realiza un ajuste fino orientado a traduccion sobre esa base, restringiendo el foco a la pareja de idiomas turco-ingles. No se dispone de informacion publicada sobre el volumen de tokens de entrenamiento, la composicion del dataset de traduccion ni si se aplicaron tecnicas de RLHF o DPO en el ajuste.

Esta version concreta es una conversion a MLX con cuantizacion de 4 bits realizada por yigitbekir. La cuantizacion reduce el peso del modelo a 15,2 GB, lo que permite cargarlo en memoria unificada de equipos Apple Silicon con suficiente RAM. No hay documentacion sobre la estrategia de cuantizacion (por grupo, granularidad, calibracion) ni sobre la perdida de calidad asociada. El pipeline declarado es text-generation, con soporte conversacional.

## Capacidades

- Traduccion turco-ingles e ingles-turco, caso de uso principal del modelo base.
- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Razonamiento y generacion de texto general heredados de Gemma 3, aunque el ajuste fino esta orientado a traduccion.
- Soporte de tool calling / function calling: no confirmado para esta version; no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no documentadas para esta version; el modelo base es de texto.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles: el modelo puede traducir manuales, README y guias manteniendo terminologia, aprovechando el ajuste fino especifico en la pareja de idiomas.
- Localizacion de interfaces y contenidos web: integrado en un pipeline de preproduccion para generar borradores de traduccion que un revisor humano pule, reduciendo coste frente a servicios en la nube.
- Traduccion de correspondencia y correo profesional: al ejecutarse localmente en un Mac, permite procesar textos sensibles sin enviarlos a APIs externas, lo que ayuda con requisitos de privacidad.
- Subtitulado y transcripcion traducida: combinado con un modelo de reconocimiento de voz, se usa para generar subtitulos en ingles a partir de audio en turco en flujos offline.
- Investigacion en traduccion automatica: sirve como punto de comparacion cuantizado para estudiar el impacto de la cuantizacion 4-bit en calidad de traduccion sobre Apple Silicon.
- Prototipado rapido en equipos de desarrollo con Mac: permite validar ideas de producto de traduccion sin infraestructura GPU, gracias a MLX y a los 15,2 GB del repo.
- Procesamiento por lotes de textos turcos en estaciones de trabajo Apple: traduccion de grandes volumenes de documentos en local, con la ventaja de no depender de conectividad ni de cuotas de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de BLEU, COMET, MMLU ni otras metricas para esta version cuantizada ni para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: al ser MLX sobre memoria unificada, se necesita al menos el tamano del repo (15,2 GB) mas overhead de inferencia; en la practica, un Mac con 24 GB o 32 GB de memoria unificada es el minimo recomendable.
- GPU recomendadas: chips Apple Silicon (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) con 32 GB o mas de memoria unificada para margen comodo.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no esta pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: MLX (libreria mlx y mlx-lm); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kaya-Bilge-gemma3-27b-translate-MLX-4bit | 27,0 B | no disponible | tr, en | Gemma | MLX 4-bit |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | 27,0 B | no disponible | tr, en | Gemma | safetensors |
| Gemma 3 27B (Google) | 27 B | no disponible | multilingue | Gemma | safetensors, GGUF, etc. |
| Modelos de traduccion dedicados (p. ej. NLLB, Helsinki-NLP) | variable (menor) | variable | multilingue | variable | safetensors |

La comparativa de rendimiento no esta disponible: no hay metricas publicadas para esta version cuantizada ni para el modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar los terminos de la licencia Gemma en Hugging Face antes de la descarga.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google Gemma, que imponen restricciones y obligaciones (incluida la redistribucion de la licencia y politicas de uso aceptable).
- Cuantizacion 4-bit: puede degradar la calidad de traduccion respecto al modelo base en precision completa; no hay evaluacion publicada de esta perdida.
- Cobertura limitada a turco e ingles: no es adecuado para otros idiomas sin validacion previa.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en traducciones de textos ambiguos o tecnicos.
- Sesgos: no hay documentacion sobre sesgos del modelo base ni de la version cuantizada.
- Plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA sin reconversion.
- Sin benchmarks: no se puede garantizar calidad en produccion sin evaluacion propia.
- Fecha de creacion futura en los metadatos (2026-12-11): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yigitbekir/Kaya-Bilge-gemma3-27b-translate-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Libreria MLX: https://github.com/ml-explore/mlx
- Documentacion de Gemma (Google): https://ai.google.dev/gemma
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
