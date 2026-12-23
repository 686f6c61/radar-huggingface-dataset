# rajdeepsingh67/dawasaathi-reader-4b

## Resumen

DawaSaathi Reader 4B es un modelo multimodal de tipo imagen-texto a texto, ajustado a partir de Qwen/Qwen3.5-4B por el autor rajdeepsingh67, especializado en leer facturas de farmacia, prescripciones y notas de voz de la India y devolver únicamente los datos impresos en formato JSON. Forma la mitad "lectora" de DawaSaathi, un asistente en hindi que indica a una familia si el mismo medicamento se vende en una tienda pública Jan Aushadhi, cuánto ahorraría al mes y si se le cobró por encima del precio máximo legal de la NPPA. El modelo solo lee: los cálculos los hace el código de la aplicación y, cuando la lectura es incierta, el sistema pregunta al usuario en lugar de responder.

El ajuste se realizó con Adaption AutoScientist (ejecución 6, LoRA r32 fusionado) sobre el modelo base Qwen3.5-4B. El repositorio ocupa 27,7 GB e incluye pesos en safetensors; existe además una versión GGUF Q4_K_M de 2,6 GB que se ejecuta en la CPU de un portátil en unos 40 segundos por factura. El modelo cubre 12 idiomas (hindi, inglés, bengalí, maratí, telugu, tamil, guyaratí, canarés, malabar, panyabí, odia y urdu) y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que, según los datos declarados por el autor, un modelo de 4B ejecutado en CPU iguala en precisión de lectura de líneas de medicamentos a modelos mucho mayores como Qwen3.5-397B o GLM-5.2 sobre facturas reales nunca vistas durante el entrenamiento, y además comete menos errores confiados que el modelo de 397B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-4B; ajuste LoRA r32 fusionado |
| Parametros totales | 4B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 2,6 GB); pesos safetensors en el repo principal |
| Idiomas soportados | hi, en, bn, mr, te, ta, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF (repo separado dawasaathi-reader-4b-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4B parámetros con capacidad de entrada imagen-texto. Sobre él se aplicó un ajuste fino LoRA con rango 32, fusionado posteriormente en los pesos, mediante Adaption AutoScientist en la ejecución número 6. El pipeline declarado es image-text-to-text y la librería es transformers.

Los datos de entrenamiento provienen de los datasets rajdeepsingh67/dawasaathi-reader-data y rajdeepsingh67/indian-pharmacy-invoices, orientados a facturas de farmacia indias reales, con etiquetas de líneas de medicamentos. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó sobre dos conjuntos de facturas reales nunca usadas en el entrenamiento: uno held-out de 33 facturas etiquetado tras congelar los datos de la ejecución 6, y otro ciego de 68 facturas con protocolo pre-registrado y verificación humana de etiquetas (95 de 95 confirmadas, 0 correcciones).

## Capacidades

- Lectura de facturas de farmacia, prescripciones y notas de voz indias a partir de texto mecanografiado, fotos de móvil o PDF, devolviendo solo los hechos impresos en formato JSON.
- Extracción de información estructurada (information extraction) y OCR sobre documentos médicos y farmacéuticos.
- Comprensión de hindi, hinglish e inglés, con soporte declarado para otros diez idiomas indios.
- Capacidad multimodal imagen-texto a texto (pipeline image-text-to-text).
- Diseñado para integración con lógica externa: el modelo no calcula, solo lee; el código de la aplicación realiza las comparaciones con el catálogo Jan Aushadhi y los precios legales NPPA.
- Comportamiento de abstención: cuando la lectura es incierta, el sistema pregunta al usuario en lugar de responder, lo que reduce los errores confiados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Verificación de precios en farmacias: el modelo lee la factura o recibo y extrae las líneas de medicamentos; el código compara cada línea con el catálogo Jan Aushadhi y el precio máximo legal NPPA para avisar al usuario si se le cobró de más. Es adecuado porque devuelve JSON limpio con los datos impresos y se abstiene cuando la lectura no es fiable.
- Ahorro mensual en medicamentos crónicos: a partir de una receta o factura recurrente, el sistema identifica los genéricos equivalentes en Jan Aushadhi y calcula el ahorro mensual estimado. Según los datos del autor, el 69% de las líneas de comprimidos y cápsulas reconocidas tienen un genérico equivalente con un precio mediano un 72,5% inferior.
- Digitalización de facturas de farmacia para pequeños comercios: el modelo procesa fotos de móvil o PDFs y extrae las líneas de medicamentos en JSON para su integración en sistemas de contabilidad o inventario, funcionando incluso en CPU de portátil con la versión GGUF Q4_K_M.
- Asistencia en mostrador para farmacias rurales: con el modelo ejecutándose localmente en un portátil, el farmacéutico puede fotografiar una factura o receta y obtener una lectura estructurada sin depender de servicios en la nube, útil en zonas con conectividad limitada.
- Evaluación de prescripciones en hindi o hinglish: el modelo lee recetas manuscritas o impresas en hindi, inglés o hinglish y extrae nombres de medicamentos y dosis para su revisión posterior por un profesional.
- Benchmark y evaluación de OCR médico en la India: el modelo y los datasets asociados (indian-pharmacy-invoices) sirven como referencia para medir la precisión de lectura de líneas de medicamentos en facturas reales, con protocolo ciego pre-registrado.
- Integración en aplicaciones de atención al ciudadano: el modelo actúa como capa de lectura en un asistente conversacional que informa sobre precios legales y alternativas genéricas, delegando todos los cálculos al código de la aplicación.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) sobre facturas reales de farmacia indias nunca usadas en el entrenamiento, con el mismo texto OCR, el mismo prompt y el mismo código de puntuación para todos los modelos:

| Líneas de medicamentos leídas correctamente | Held-out (77 líneas) | Ciego (125 líneas) | Ambos (202 líneas) |
|---|---|---|---|
| Qwen3.5-4B sin ajustar (base) | 16 (21%) | 12 (10%) | 28 (14%) |
| DawaSaathi run 6 (este modelo, 4B, CPU de portátil) | 55 (71%) | 75 (60%) | 130 (64%) |
| Qwen3.5-397B (~100× mayor) | 53 (69%) | 80 (64%) | 133 (66%) |
| GLM-5.2 | 46 (60%) | 81 (65%) | 127 (63%) |
| DeepSeek-V4.1-Flash | 39 (51%) | 71 (57%) | 110 (54%) |
| Gemma-4-26B-A4B | 43 (56%) | 63 (50%) | 106 (52%) |
| Gemma-4-31B | 35 (45%) | 68 (54%) | 103 (51%) |
| Qwen4-35B-A3B | 35 (45%) | 48 (38%) | 83 (41%) |

Métricas oficiales del model-index:

| Conjunto | Métrica | Valor |
|---|---|---|
| Real Indian Pharmacy Invoices (held-out, 33 facturas) | Medicine lines read right (%) | 71,4 |
| Real Indian Pharmacy Invoices (ciego, 68 facturas, pre-registrado) | Medicine lines read right (%) | 60,0 |

Datos adicionales declarados por el autor: en el conjunto ciego de 68 facturas, facturas totalmente correctas / preguntadas / confiadamente erróneas: base sin ajustar 1 / 36 / 31; run 6 15 / 46 / 7; Qwen3.5-397B 20 / 38 / 10; GLM-5.2 15 / 47 / 6. La comparación run 6 frente a su base en el conjunto ciego arroja McNemar exacto p = 3×10⁻¹⁷ (65 líneas solo leídas por run 6 frente a 2 solo por la base); facturas totalmente correctas 15 frente a 1 (p = 0,0001). Frente a Qwen3.5-397B y GLM-5.2 los resultados son estadísticamente equivalentes en el conjunto ciego (p = 0,46 y 0,34). GLM-5.2 queda significativamente por detrás en held-out (p = 0,02) y Qwen4-35B-A3B en ciego (p = 0,0001). GLM-5.3-Flash puntuó por debajo del 4B sin ajustar (datos en results/significance.json).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el repo principal ocupa 27,7 GB en safetensors y la versión GGUF Q4_K_M pesa 2,6 GB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Ejecución en CPU: la versión GGUF Q4_K_M de 2,6 GB se ejecuta en la CPU de un portátil en aproximadamente 40 segundos por factura, según el autor.
- Opciones de despliegue: transformers (librería declarada), GGUF mediante llama.cpp u Ollama (implícito por el formato GGUF); vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: ~40 segundos por factura en CPU de portátil con Q4_K_M; no se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Líneas correctas (ambos, 202) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DawaSaathi Reader 4B | 4B | No disponible | 130 (64%) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-4B (base) | 4B | No disponible | 28 (14%) | No disponible | Hugging Face |
| Qwen3.5-397B | ~397B | No disponible | 133 (66%) | No disponible | API de Adaption |
| GLM-5.2 | No disponible | No disponible | 127 (63%) | No disponible | API de Adaption |
| Gemma-4-31B | 31B | No disponible | 103 (51%) | No disponible | API de Adaption |

La comparativa se limita a la tarea específica de lectura de líneas de medicamentos en facturas indias; los modelos de la API de Adaption se evaluaron con thinking desactivado y temperatura 0. No se dispone de datos de contexto ni de licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo puede leer incorrectamente líneas de medicamentos; en el conjunto ciego cometió 7 errores confiados de 68 facturas, y en 46 de 68 facturas el sistema tuvo que preguntar al usuario por incertidumbre.
- Precisión limitada: la tasa de acierto declarada es del 60% en el conjunto ciego y del 71,4% en held-out, insuficiente para uso clínico sin supervisión humana.
- El modelo solo lee; no debe usarse para cálculos de precios ni decisiones médicas por sí solo: la arquitectura DawaSaathi delega los cálculos al código y requiere verificación humana.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento se centra en facturas de farmacia indias, por lo que el rendimiento fuera de ese dominio no está evaluado.
- Limitaciones de idioma: aunque declara 12 idiomas, la evaluación se realizó sobre facturas indias en hindi, inglés e hinglish; el rendimiento en los demás idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets asociados tienen licencia CC BY 4.0 y deben citarse.
- Caveat para producción: los resultados de benchmarks están declarados por el autor y no verificados (verified: false en el model-index); el tamaño del repo (27,7 GB) puede ser excesivo para despliegues con almacenamiento limitado, por lo que conviene usar la versión GGUF.
- No se dispone de información sobre longitud de contexto, tool calling ni modo de pensamiento, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b
- Versión GGUF Q4_K_M: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de facturas: https://huggingface.co/datasets/rajdeepsingh67/indian-pharmacy-invoices
- Dataset de entrenamiento: https://huggingface.co/datasets/rajdeepsingh67/dawasaathi-reader-data
- Demo en Kaggle: https://www.kaggle.com/code/rjdpsk/dawasaathi-demo-medicine-bill-checker
- Protocolo del conjunto ciego: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b/blob/main/code/data/real/BLIND_PROTOCOL.md
- Vídeo de demostración: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b/blob/main/dawasaathi_demo.mp4
