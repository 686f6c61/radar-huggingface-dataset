# ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg4bit

## Resumen

OkiAI-Sarashina-3B-MLX-Avg4bit es una cuantizacion en formato MLX de 4 bits (media efectiva de 4,000107 bits) del modelo OkiAI-Sarashina-3B, un ajuste fino en japones de sbintuitions/sarashina2.2-3b-instruct-v0.1 orientado a responder preguntas cortas sobre la wiki ficticia "Wplace Oki-no-Torishima". Lo publica el usuario ultimate-1113 y esta pensado para funcionar en local con Apple Silicon (aunque el autor lo valido con MLX para Linux y CUDA, no con Metal). La cuantizacion reduce el peso de los safetensors a 1.677.934.216 bytes, frente a un modelo base de 3.355.609.600 parametros.

Su relevancia es limitada pero concreta: sirve como ejemplo de cuantizacion mixta por capas (3 y 4 bits, con grupos de 32, 64 y 128, normalizacion en BF16 y correccion de error del redondeo) sobre un modelo japones de 3B, con un caso de uso especializado en QA factual sobre un corpus cerrado y sin recuperacion en tiempo de inferencia. No es un modelo generalista: su conocimiento esta acotado a 469 articulos de una wiki con contenido ficticio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (sarashina2.2-3b-instruct-v0.1 como base), cuantizado en MLX |
| Parametros totales | 3.355.609.600 (modelo base); cuantizado a una media de 4,000107 bits |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afine con combinacion de 3 y 4 bits por capa; tamanos de grupo 32, 64 y 128; capas de normalizacion en BF16; precision media 4,000107 bits |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT (con licencia separada del modelo base en LICENSE-Sarashina.txt) |
| Formato de pesos | safetensors (MLX), 1,7 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base es sbintuitions/sarashina2.2-3b-instruct-v0.1, un transformer de 3.355.609.600 parametros con tokenizer Unigram (se incluye tokenizer.json). Sobre ese base se aplico un ajuste fino con QLoRA de rango 32 y alpha 64 sobre 469 articulos de la wiki Wplace Oki-no-Torishima capturados el 2026-12-27. Los datos de entrenamiento consisten en el texto de los articulos (dos pasadas) y un conjunto de preguntas y respuestas (QA) extraido de ese texto (15 pasadas); el QA se genero con IA, reglas sobre tablas y revalidacion de candidatos, y se usaron 17.413 de 18.132 preguntas verificadas. No se realizo inspeccion humana completa.

Tras integrar las actualizaciones de QLoRA en los pesos del base, se cuantizo en MLX combinando 3 y 4 bits con grupos de 32, 64 y 128 por capa. El proceso de cuantizacion uso 512 preguntas de entrenamiento para corregir el error de redondeo de los pesos mediante las columnas posteriores; la configuracion por capa esta en config.json. No se usa adaptador en inferencia ni hay recuperacion sobre la wiki o el conjunto QA.

## Capacidades

- Generacion de texto y respuesta conversacional en japones de un solo turno.
- Question answering factual sobre el corpus de la wiki Wplace Oki-no-Torishima (configuracion ficticia).
- Respuestas de hasta 96 tokens en modo determinista (temperatura 0, argmax).
- Capacidad multilingue fuera del japones: no disponible (el modelo esta entrenado unicamente en ja).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- No mantiene historial de conversacion; cada pregunta debe ser autocontenida.

## Casos de uso

- Consulta factual sobre la wiki ficticia: el modelo responde preguntas como la fecha de apertura del "Okinotorishima Linear" (el autor suele obtener "2025年8月15日"); util en demos locales de QA sobre conocimiento cerrado.
- Prototipo de cuantizacion MLX en investigacion: sirve para evaluar tecnicas de cuantizacion mixta 3/4 bits con grupos variables antes de aplicarlas a modelos mayores en fondos Apple Silicon.
- Evaluacion de perdida de calidad tras cuantizar: el autor compara BF16 frente a 4 bits sobre 100/235/335/149 preguntas, lo que conviene para medir el impacto de la cuantizacion en un dominio concreto.
- Entorno offline en macOS: al no requerir red ni recuperacion, permite desplegar un asistente de consulta estatica sin dependencias externas.
- Benchmark de tokenizer Unigram en japones: el modelo viene con su tokenizer emparejado y sirve para medir calidad de tokenizacion en japones frente a alternativas.
- Aplicaciones de estudio de sesgos y alucinacion en QA de dominio cerrado: como el corpus es ficticio, puede utilizarse para ensenar a distinguir respuestas fieles a una fuente de invenciones.

## Benchmarks y rendimiento

El autor publica una tabla de coincidencias exactas con la wiki (respuestas argmax hasta 96 tokens; las diferencias de formato y espacios cuentan como no coincidencia):

| Formato | Oral 100 preguntas | Parafraseo 235 preguntas | Hechos de validacion 335 preguntas | Articulos excluidos del QA 149 preguntas |
|---|---:|---:|---:|---:|
| Integrado BF16 | 79 | 234 | 91 | 23 |
| MLX media 4 bits | 74 | 227 | 90 | 23 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos ocupan 1,7 GB en el repositorio (safetensors MLX, 1.677.934.216 bytes). La VRAM efectiva depende del runtime y de la longitud de contexto; no se han publicado cifras.
- GPU recomendadas: no disponible. El autor valido la carga con MLX en Linux + CUDA; en Mac con Metal no lo ha verificado.
- Que quepa en GPU de consumo: el tamano de 4 bits es compatible en principio con GPUs de 8 GB o menos, pero no hay datos publicados; en Apple Silicon se ejecutaria en memoria unificada, de nuevo sin validar.
- Despliegue: libreria mlx / mlx-lm (versiones probadas: mlx==0.33.0, mlx-lm==0.32.2, transformers==5.27.1, tokenizers==0.23.3, sentencepiece==0.2.3). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no aplica al formato MLX; existe una variante GGUF en ultimate-1113/OkiAI-Sarashina-3B-Avg-GGUF para esos runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---:|---|---|---|---|
| OkiAI-Sarashina-3B-MLX-Avg4bit | 3.355.609.600 (base) | No disponible | MLX safetensors (4,000107 bits medios) | MIT (+ licencia del base) | 74/100, 227/235, 90/335, 23/149 |
| OkiAI-Sarashina-3B (BF16 integrado) | 3.355.609.600 | No disponible | BF16 safetensors | MIT | 79/100, 234/235, 91/335, 23/149 |
| OkiAI-Sarashina-3B-MLX-4bit (normal) | 3.355.609.600 | No disponible | MLX safetensors 4 bits | MIT | No publicado en la informacion disponible |
| OkiAI-Sarashina-3B-MLX-Avg8bit | 3.355.609.600 | No disponible | MLX safetensors 8 bits | MIT | No publicado en la informacion disponible |
| sbintuitions/sarashina2.2-3b-instruct-v0.1 | No especificado en la ficha | No disponible | Safetensors | Licencia propia (LICENSE-Sarashina.txt) | No publicado en la informacion disponible |

## Limitaciones y advertencias

- El contenido de la wiki es ficticio; el modelo puede afirmar datos inventados con seguridad y confundir fechas o nombres de empresa. No es apto para verificar hechos reales.
- La cuantizacion media 4 bits reduce las coincidencias exactas frente al BF16 integrado (por ejemplo, 74 frente a 79 en las 100 preguntas orales; 227 frente a 234 en las 235 de parafraseo). Los autores advierten que las diferencias de pocas preguntas pueden no reproducirse en otros conjuntos.
- El ajuste no elimina el conocimiento del modelo base ni lo sustituye por completo; pueden aparecer respuestas mezcladas con datos previos del modelo.
- No usa historial conversacional; las preguntas deben ser autocontenidas.
- Solo japones; el uso en castellano o ingles no esta soportado.
- El autor no verifico el funcionamiento en Metal (Mac); solo en MLX Linux con CUDA.
- El QA de entrenamiento se genero con IA, sin inspeccion humana completa; puede contener errores.
- Los datos de entrenamiento (wiki, QA, logs) no se distribuyen, pero las expresiones aprendidas pueden aparecer en las salidas.
- Licencia MIT para la adaptacion, pero el modelo base tiene su propia licencia separada (LICENSE-Sarashina.txt) que debe revisarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg4bit
- BF16 integrado: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B
- Version MLX 4 bits estandar: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-4bit
- GGUF media 4 y 8 bits: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-Avg-GGUF
- Version MLX media 8 bits: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-Avg8bit
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1/tree/796f0837319e8a52dce4e1cf65cfc642de7697d3
- Licencia de la adaptacion: ./LICENSE (en el repositorio)
- Licencia del base: ./LICENSE-Sarashina.txt (en el repositorio)
- Sumas SHA-256: ./SHA256SUMS (en el repositorio)
