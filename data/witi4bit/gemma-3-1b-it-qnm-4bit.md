# WiTi4Bit/gemma-3-1b-it-qnm-4bit

## Resumen

WiTi4Bit/gemma-3-1b-it-qnm-4bit es una version cuantizada a 4 bits del modelo Gemma 3 1B instructivo de Google, publicada por el usuario WiTi4Bit. Aplica una tecnica propia denominada QNM (quantization noise mitigation, segun la nomenclatura del repositorio) orientada a preservar la dinamica de transicion de precision durante la cuantizacion, un enfoque que el autor etiqueta como "precision-transition-dynamics". El resultado es un checkpoint de aproximadamente 0,6 GB de pesos en formato safetensors, pensado para despliegue en entornos de edge computing.

El modelo subyacente, Gemma 3 1B IT, es un transformer decoder-only de la familia Gemma 3 de Google, disenado para tareas de generacion de texto e instrucciones con un equilibrio entre calidad y eficiencia. La cuantizacion a 4 bits reduce drasticamente el peso en disco y la VRAM necesaria, lo que permite ejecutar el modelo en dispositivos con recursos limitados como Raspberry Pi, moviles de gama alta o GPUs de consumo de gama baja.

La relevancia de esta ficha radica en que combina una familia de modelos ampliamente adoptada (Gemma 3) con una tecnica de cuantizacion agresiva (4 bits) y un enfoque de mitigacion de ruido que, segun el autor, busca minimizar la degradacion de calidad tipica de las cuantizaciones de baja precision. No obstante, la informacion publica disponible es limitada: no se detallan los resultados de evaluacion ni la metodologia completa de QNM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), derivada de google/gemma-3-1b-it |
| Parametros totales | 584.673.536 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (q4m), con tecnicas de mitigacion de ruido de cuantizacion (QNM) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Gemma 3, que soporta multilingue, pero sin confirmacion explicita) |
| Licencia | other (heredada de Gemma, sujeta a los terminos de uso de Gemma) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Libreria | transformers |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Modelo base | google/gemma-3-1b-it |
| DOI | 10.57967/hf/11408 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 1B IT: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm y las innovaciones propias de la familia Gemma 3 (incluyendo mejoras en la ventana de contexto respecto a generaciones anteriores, aunque el valor exacto no se detalla en la informacion disponible). El checkpoint aqui descrito no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento del modelo instructivo de Google.

El proceso de cuantizacion aplicado es QNM (quantization noise mitigation) a 4 bits, con la etiqueta "precision-transition-dynamics" que sugiere un analisis de como se propaga el error al reducir la precision de los pesos. El autor no documenta en la informacion proporcionada el numero de tokens de calibracion, la composicion del dataset de calibracion ni si se aplico algun ajuste fino posterior a la cuantizacion. Tampoco se detalla si se emplearon tecnicas como GPTQ, AWQ o variantes propias. El modelo base Gemma 3 1B IT fue entrenado por Google con datos multilingues y ajustado con RLHF, pero esos detalles corresponden al modelo original y no se reproducen aqui.

## Capacidades

- Generacion de texto e instrucciones en varios idiomas (heredadas del modelo base Gemma 3 1B IT, aunque el conjunto exacto de idiomas no esta confirmado en la informacion disponible).
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1B parametros.
- Generacion de codigo simple y explicaciones tecnicas de nivel introductorio.
- Operaciones matematicas sencillas y aritmetica de varios pasos, con fiabilidad limitada por el tamano del modelo.
- Capacidad de seguir instrucciones conversacionales multi-turno, dependiendo de la ventana de contexto del modelo base.
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio en esta variante cuantizada.
- Orientado a despliegue en edge AI, con requisitos de memoria reducidos gracias a los 4 bits.

## Casos de uso

- Asistentes locales en dispositivos de borde: el checkpoint de 0,6 GB permite ejecutar un modelo de instrucciones en Raspberry Pi 5, moviles de gama alta o mini-PCs sin GPU dedicada, ofreciendo respuestas conversacionales offline.
- Clasificacion y extraccion de informacion en pipelines ligeros: con 1B parametros y cuantizacion 4 bits, se puede integrar en servicios de etiquetado de texto o extraccion de entidades donde la latencia y el coste de memoria son criticos.
- Prototipado rapido de aplicaciones de chat: al ser un modelo instructivo pequeno, sirve para validar interfaces conversacionales y flujos de prompt engineering antes de escalar a modelos mayores.
- Generacion de texto asistida en entornos con restricciones de privacidad: al ejecutarse localmente, evita enviar datos a APIs externas, adecuado para borradores de documentos internos.
- Educacion y demos de cuantizacion: util como caso de estudio para investigadores que analizan el impacto de QNM y la degradacion de calidad en modelos de 1B a 4 bits.
- Filtrado y resumen de textos cortos en aplicaciones moviles: la ventana de contexto del modelo base permite procesar parrafos o correos, con la ventaja de un peso minimo en el dispositivo.
- Pruebas de integracion con transformers: al estar en formato safetensors y libreria transformers, facilita la evaluacion comparativa frente al modelo base en FP16/BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,0 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 3 GB dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPUs de datacenter (A100, H100) el modelo es sobredimensionado para el hardware y se infrautilizaria.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs de consumo modernas, e incluso en iGPUs con memoria unificada.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama si se convierte a GGUF, vLLM (previa conversion y compatibilidad con el esquema de cuantizacion), TGI con soporte limitado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del backend y del hardware, pero en un dispositivo de borde se espera un throughput de decenas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WiTi4Bit/gemma-3-1b-it-qnm-4bit | 584 M (checkpoint cuantizado) | No disponible | 4 bits (QNM) | other (Gemma) | Gated en HF |
| google/gemma-3-1b-it | 1 B (aprox.) | No disponible en esta ficha | FP16/BF16 original | Gemma terms | Gated en HF |
| Llama 3.2 1B Instruct | 1,2 B | 128 K | Multiples (GGUF, AWQ) | Llama 3.2 Community | Abierto con aceptacion |
| Qwen2.5 1.5B Instruct | 1,5 B | 32 K | Multiples (GGUF, AWQ) | Apache 2.0 | Abierto |

La comparativa se limita a datos publicos de los modelos base; no se dispone de resultados de benchmarks de esta variante cuantizada que permitan una comparacion de rendimiento real.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion de calidad respecto al modelo base en FP16/BF16; el grado exacto no esta documentado con metricas en la informacion disponible.
- El modelo base de 1B parametros tiene capacidad limitada para razonamiento complejo, matematicas avanzadas y conocimiento factual extenso; es propenso a alucinaciones en preguntas especializadas.
- Los sesgos del modelo base Gemma 3 (derivados de sus datos de entrenamiento) se heredan y pueden amplificarse o alterarse por la cuantizacion.
- La licencia "other" remite a los terminos de uso de Gemma; es necesario revisar las condiciones de Google para uso comercial, que incluyen restricciones de uso aceptable.
- El acceso es restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva tras la cuantizacion; conviene validar ambos aspectos antes de usarlo en produccion.
- No hay informacion sobre el dataset de calibracion ni sobre posibles sesgos introducidos por QNM; la reproducibilidad de la cuantizacion no esta garantizada.
- Para produccion con requisitos de calidad alta, se recomienda comparar contra el modelo base en BF16 y contra alternativas de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WiTi4Bit/gemma-3-1b-it-qnm-4bit
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- DOI asociado: https://doi.org/10.57967/hf/11408
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
