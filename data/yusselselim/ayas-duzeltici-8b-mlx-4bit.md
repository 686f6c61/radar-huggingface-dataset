# yuSSelSelim/ayas-duzeltici-8b-mlx-4bit

## Resumen

Ayas-Düzeltici 8B MLX 4-bit es una version cuantizada del corrector ortografico y gramatical turco Ayas-Düzeltici, construido por yuSSelSelim mediante un ajuste fino con LoRA sobre el modelo base Qwen/Qwen3-8B. El modelo resuelve un problema muy concreto: la correccion automatica de errores de escritura y gramatica en turco segun las normas de la Real Academia de la Lengua Turca (TDK), incluyendo erratas por teclado Q/F, caracteres turcos ausentes, particulas como de/da/ki/mi, armonia vocalica en sufijos y abreviaturas.

Esta variante concreta esta pensada para ejecutarse en Apple Silicon mediante MLX, con cuantizacion de 4 bits en grupos de 64 y los pesos LoRA ya fusionados, lo que reduce el repositorio a unos 4,6 GB y permite inferencia local en un Mac con 16 GB de memoria unificada a aproximadamente 1,7 segundos por frase. El modelo base Qwen3-8B aporta 8.190.735.360 parametros totales y una ventana de contexto amplia, aunque el flujo de uso recomendado trabaja frase a frase con entradas de hasta 400 caracteres.

Su relevancia actual radica en que demuestra un caso de uso muy especializado (correccion gramatical en un idioma de recursos medios) con resultados medidos de forma honesta: 95,9% de coincidencia exacta de frase en un test realista de 316 frases y 97,3% en un examen retenido de 150 frases, usando el pipeline completo. Es, por tanto, una pieza de infraestructura linguistica mas que un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Qwen3-8B; el flujo recomendado limita la entrada a 400 caracteres por frase) |
| Tipos de cuantizacion | 4 bits, grupos de 64 (MLX); el autor menciona tambien una version bf16 del mismo ajuste |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`) mediante LoRA con rango 32, alpha 64 y aplicado a todas las capas lineales. Los adaptadores se han fusionado con los pesos base y posteriormente se han cuantizado a 4 bits en grupos de 64 para su uso con MLX en Apple Silicon. No se trata de un modelo MoE ni de una arquitectura hibrida: es un transformer decoder-only denso convencional.

El entrenamiento utilizo 235.318 ejemplos compuestos por el split de entrenamiento de GECTurk (excluyendo el conjunto de test), frases de Wikipedia en turco, y frases formales y coloquiales generadas con Qwen3.8-27B y filtradas por auto-consistencia. Se anadieron ejemplos generados programaticamente de erratas de teclado Q/F, texto sin caracteres turcos, confusiones de de/da/ki/mi, abreviaturas, armonia de sufijos, formas dialectales y errores frecuentes. Los objetivos se limpiaron aplicando reglas TDK. El entrenamiento duro 7.350 pasos (aproximadamente una epoca) con learning rate 2e-4 sobre una unica GPU AMD Instinct MI300X. El autor especifica que el modelo debe usarse con el modo de pensamiento de Qwen3 desactivado (etiquetas think deshabilitadas) y temperatura 0.

## Capacidades

- Correccion ortografica en turco: erratas de teclado Q/F, caracteres turcos ausentes (i/ı, s/ş, c/ç, g/ğ, o/ö, u/ü), errores de escritura frecuentes segun TDK.
- Correccion gramatical: armonia vocalica y consonantica en sufijos, uso de las particulas de/da/ki/mi, sufijos de abreviatura y numero, formas dialectales o coloquiales.
- Normalizacion de estilo en correspondencia oficial: reescribe frases hacia registro formal sin alterar el significado, el estilo ni la eleccion lexica, segun la instruccion del sistema.
- Preservacion de texto correcto: devuelve la entrada intacta cuando no hay errores, con una tasa de falsos positivos muy baja (0/106 y 0/61 en los conjuntos de frases correctas del pipeline completo).
- Generacion de texto conversacional: al heredar Qwen3-8B conserva la capacidad general de text-generation, aunque el ajuste esta orientado a la tarea de correccion.
- Soporte de tool calling y function calling: no disponible como capacidad entrenada especifica; no se menciona en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el flujo recomendado es de una sola pasada por frase.
- Capacidades multilingues: limitadas al turco; el modelo esta ajustado exclusivamente para ese idioma.
- Capacidades especiales: no dispone de vision ni audio; el modo de pensamiento de Qwen3 debe desactivarse durante la inferencia.

## Casos de uso

- Correccion de textos administrativos y correspondencia oficial: el modelo reescribe frases con registro formal y corrige sufijos y abreviaturas (por ejemplo, "2024'de" a "2024'te"), lo que encaja en la revision de escritos dirigidos a organismos publicos turcos.
- Preprocesado de corpus para NLP en turco: integrado en pipelines de limpieza de datos, normaliza erratas y caracteres ausentes antes de tareas de etiquetado, traduccion automatica o entrenamiento de embeddings.
- Revision ortografica en editores y herramientas de escritorio: al ejecutarse en local sobre Apple Silicon con 4,6 GB y ~1,7 s por frase, puede alimentar plugins de correccion en aplicaciones de escritura sin enviar texto a la nube.
- Moderacion y normalizacion de contenido generado por usuarios: corrige comentarios y formularios antes de almacenarlos, reduciendo ruido en busquedas y analitica sobre texto turco.
- Apoyo a la ensenanza de turco: el modelo aplica reglas TDK explicitas y devuelve solo la frase corregida, lo que permite construir ejercicios de correccion con referencia automatica.
- Digitalizacion de documentos escaneados con OCR: tras el reconocimiento optico, el pipeline corrige errores tipicos de OCR (caracteres turcos perdidos, sufijos mal separados) antes de indexar el texto.
- Integracion en flujos de traduccion turco a otros idiomas: normalizar la ortografia de origen antes de traducir reduce errores propagados en sistemas de traduccion automatica.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentaje de frases con coincidencia exacta; conjuntos de test escritos a mano):

| Modelo / configuracion | Test realista (316 frases) | Examen-2 (150 frases, retenido) | Cambios innecesarios en frases correctas |
|---|---|---|---|
| Qwen3-8B (base, solo modelo) | 62,3 | 63,3 | 18/106 · 12/61 |
| Qwen3.8-27B FP8 (solo modelo) | 81,0 | 82,0 | 12/106 · 3/61 |
| Ayas-Düzeltici (solo modelo, bf16) | 93,4 | 97,3 | 1/106 · 0/61 |
| Ayas-Düzeltici (pipeline completo, MLX 4-bit) | 95,9 | 97,3 | 0/106 · 0/61 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas de la tarea de correccion gramatical en turco.

## Requisitos de hardware

- VRAM/memoria: el repositorio MLX 4-bit ocupa 4,6 GB; el autor reporta ejecucion en un Apple M4 con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada para la version MLX 4-bit. Para la version bf16 se requiere aproximadamente el doble de memoria (del orden de 16 GB solo para pesos, mas overhead).
- GPU de consumo: cabe en Mac con memoria unificada de 16 GB o superior. En GPUs NVIDIA de consumo no se distribuye una version GGUF en este repositorio; seria necesario convertir los pesos.
- Opciones de despliegue: MLX y el paquete `ayas-duzeltici[mlx]` del autor (recomendado, incluye el pipeline con reglas previas, proteccion morfologica con zeyrek, reparacion ortografica, proteccion de direcciones y reglas TDK estrictas). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 1,7 segundos por frase en un M4 con 16 GB, segun el autor, usando el pipeline completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayas-Düzeltici 8B MLX 4-bit | 8,19 B | no disponible (entrada de 400 caracteres por frase en el flujo) | Correccion ortografica y gramatical turca (LoRA sobre Qwen3-8B) | Apache-2.0 | Hugging Face, formato MLX 4-bit |
| Qwen3-8B (base) | 8,19 B | no disponible en la informacion | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Qwen3.8-27B FP8 | no disponible | no disponible | Modelo generalista de mayor tamano, usado como referencia y generador de datos | no disponible | no disponible |

La comparativa se limita a los modelos citados por el autor en su model card; no se dispone de datos de otros correctores gramaticales turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en turco; no debe esperarse calidad en otros idiomas pese a heredar un base multilingue.
- El rendimiento optimo depende del pipeline completo del repositorio GitHub (reglas previas, proteccion morfologica, reparacion ortografica, proteccion de direcciones y reglas TDK); usar solo el modelo reduce la exactitud (93,4% frente a 95,9% en el test realista).
- Requiere el modo de pensamiento de Qwen3 desactivado (etiquetas think deshabilitadas) y temperatura 0; otros ajustes pueden degradar la salida.
- La entrada debe ser una sola frase de hasta 400 caracteres; el pipeline del autor se encarga de segmentar textos largos.
- Riesgo de alucinacion y de cambios innecesarios: aunque el autor reporta 0 cambios en frases correctas con el pipeline, el modelo solo (bf16) realizo 1 cambio innecesario sobre 106 frases correctas.
- Sesgos: al entrenarse con Wikipedia, GECTurk y salidas de Qwen3.8-27B, puede heredar sesgos de esas fuentes y favorecer el registro formal frente a variantes dialectales.
- Licencia Apache-2.0 permisiva para uso comercial, pero el dataset de entrenamiento combina GECTurk (Apache-2.0), Wikipedia turca (CC BY-SA 4.0) y salidas de Qwen3.8-27B (Apache-2.0); conviene revisar el archivo NOTICE del repositorio para el cumplimiento de atribuciones.
- El autor advierte de que existen notas de honestidad de medicion y debilidades conocidas documentadas en el README del repositorio GitHub, no reproducidas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuSSelSelim/ayas-duzeltici-8b-mlx-4bit
- Repositorio GitHub (codigo, reglas y mediciones): https://github.com/yuSSelSelim/ayas-duzeltici
- Dataset de entrenamiento: https://huggingface.co/datasets/yuSSelSelim/ayas-duzeltici-veri
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
