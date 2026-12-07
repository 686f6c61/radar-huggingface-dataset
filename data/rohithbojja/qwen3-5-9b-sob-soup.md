# rohithbojja/qwen3.5-9b-sob-soup

## Resumen

qwen3.5-9b-sob-soup es un modelo de extracción estructurada de información desarrollado por rohithbojja, derivado del modelo base Qwen/Qwen3.5-9B (Apache-2.0). Su propósito es recibir un contexto, una pregunta y un JSON Schema, y devolver un único objeto JSON compacto que cumpla con dicho esquema, sin razonamiento intermedio (thinking off). Fue post-entrenado para el Interfaze System-1 Extraction Challenge (Bengaluru, 13 de diciembre de 2026) y se evalúa sobre el Structured Output Benchmark (SOB) con el prompt y el scorer propios del benchmark.

El modelo es un "soup" (promedio exacto en el espacio de pesos) de seis adaptadores LoRA independientes (rango 64) fusionados en los pesos base, sin necesidad de adaptador en inferencia. Se distribuye en dos empaquetados: la arquitectura oficial Qwen3_5ForConditionalGeneration y un repack Qwen3-Next (Qwen3NextForCausalLM, 8.955B parámetros) con logits idénticos bit a bit. El repositorio contiene los pesos en bf16 (17,9 GB).

Su relevancia radica en que combina una precisión de valor de 0.8728 en SOB (5.000 filas de test) con una velocidad de 18,5 registros/s en una sola H100, superando en precisión a modelos propietarios como Gemini-3.1-Pro (0.845) y GPT-5.4 (0.825) según la tabla pública del benchmark, y con una licencia Apache-2.0 que permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated-DeltaNet (repack Qwen3-Next: Qwen3NextForCausalLM; oficial: Qwen3_5ForConditionalGeneration) |
| Parámetros totales | 8.955.384.320 (repack Qwen3-Next); 9.65B según el conteo del Hub para la arquitectura oficial |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 70.000 tokens; verificado en needle-in-haystack hasta 128.000 y 241.000 tokens con max_model_len 262.144 |
| Tipos de cuantización | bf16 y block-FP8 (ambos publicados) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se distribuye en dos empaquetados con logits idénticos: la arquitectura oficial Qwen3_5ForConditionalGeneration y un repack Qwen3-Next (Qwen3NextForCausalLM) de 8.955B parámetros. El entrenamiento se realizó mediante LoRA de rango 64 con alpha 128 aplicado a las proyecciones de atención, MLP y Gated-DeltaNet de todas las capas, con la pérdida calculada únicamente sobre el JSON objetivo. Se usaron dos etapas: la etapa 1 (1 época, tres semillas 0, 1 y 2) sobre 19.665 filas de texto de SOB train y validation; la etapa 2 incorporó filas de imagen (OCR markdown, 155 filas con aumento x2 de poda de esquema), audio (transcripciones de reuniones, 79 filas sobremuestreadas x2), 90 filas de dev de imagen y audio, 240 filas sintéticas de needle-in-haystack (de 6k a 65k tokens), 1.500 filas de replay de la etapa 1 y entre 6.250 y 15.000 filas sintéticas etiquetadas por profesor por miembro (51.481 en total).

Las filas etiquetadas por profesor se generaron a partir de HotpotQA (CC BY-SA 4.0): Qwen3.6-35B-A3B-FP8 redactó un esquema estilo SOB y una respuesta para cada fila, y Qwen3.8-27B, afinado con LoRA sobre los mismos datos públicos de SOB, etiquetó cada fila con decodificación greedy. Cada miembro se entrenó con las filas donde la respuesta del profesor difería de la del estudiante de 9B (filas informativas, entre 5.000 y 12.000) más aproximadamente un 20% de filas donde coincidían; un miembro usó además las distribuciones top-20 del profesor como objetivos suaves, sin mejora apreciable. Los seis adaptadores de la etapa 2 se promediaron de forma exacta (concatenados y escalados por 1/6) y se fusionaron en los pesos base. No se usaron datos de clientes, privados ni internos, y las filas de test de SOB nunca se emplearon en entrenamiento (se descartaron las filas que compartían fuente o contexto de HotpotQA con ellas).

El chat_template.jinja incluido está parcheado para que el prompt sin thinking sea el comportamiento por defecto (la plantilla estándar de Qwen3.5-4B/9B abre un bloque de razonamiento salvo que se pase enable_thinking=False), de modo que un cliente de chat-completions convencional recibe JSON limpio, con o sin response_format. El modelo genera unos 60 tokens de salida por registro con separadores compactos (separators=(",",":")). Las imágenes y el audio se representan como texto (OCR markdown, transcripciones ASR); no llegan píxeles ni formas de onda al modelo.

## Capacidades

- Extracción de información estructurada: dado un contexto, una pregunta y un JSON Schema, produce un objeto JSON compacto que cumple el esquema.
- Salida JSON válida con alta fiabilidad: 0.9989 de validez JSON en las 5.000 filas de test de SOB (empaquetado block-FP8 y bf16 del repack).
- Modo sin razonamiento (thinking off) por defecto, con unas 60 tokens de salida por registro.
- Contexto largo: entrenado hasta 70.000 tokens y verificado en needle-in-haystack hasta 128.000 y 241.000 tokens con max_model_len 262.144.
- Procesamiento de contenido multimodal representado como texto: filas de imagen vía OCR markdown y filas de audio vía transcripciones de reuniones.
- Compatibilidad con endpoints (tag endpoints_compatible) y con clientes de chat-completions estándar, con o sin response_format.
- No soporta tool calling ni function calling de forma nativa según la información disponible; no se documentan capacidades de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).

## Casos de uso

- Extracción de campos en pipelines de datos: el modelo recibe un contexto documental y un JSON Schema y devuelve un objeto JSON compacto, lo que permite integrarlo como paso de normalización en procesos ETL sin post-procesado complejo.
- Procesamiento de documentos OCR: las filas de imagen de SOB se representan como OCR markdown, por lo que el modelo puede extraer campos estructurados de documentos escaneados ya transcritos a texto.
- Análisis de transcripciones de reuniones: al aceptar transcripciones ASR como contexto, puede extraer acuerdos, asistentes o acciones de una reunión en formato JSON.
- Enriquecimiento de respuestas sobre corpus largos: con contexto verificado hasta 128.000 tokens (y 241.000 en pruebas), puede localizar y extraer información concreta en documentos extensos tipo needle-in-haystack.
- Evaluación comparativa de extracción estructurada: sirve como referencia Apache-2.0 para comparar contra modelos propietarios en el benchmark SOB, con prompt y scorer oficiales.
- Generación de JSON para APIs: al recibir JSON limpio por defecto en clientes de chat-completions, encaja en servicios que necesitan respuestas estructuradas sin pasar enable_thinking=False.
- Despliegue de alto throughput: con 18,5 registros/s en una H100 en block-FP8, es adecuado para lotes de extracción a gran escala donde la latencia por registro importa.

## Benchmarks y rendimiento

Resultados en SOB (prompt y scorer oficiales, sin thinking), sobre las 5.000 filas de texto de test, con vLLM 0.17.0 y max_model_len 8192 en una H100:

| Modelo | Value Accuracy | Validez JSON | Registros/s |
|---|---|---|---|
| 9B soup, repack Qwen3-Next, block-FP8 (8.955B) | 0.8728 | 0.9989 | 18.5 |
| 9B soup, arquitectura oficial, bf16 (9.65B) | 0.8725 (IC 95% 0.865-0.880) | 0.9989 | 16.6 |
| 9B soup, repack Qwen3-Next, bf16 | 0.8724 | 0.9989 | 15.8 |
| 9B soup, arquitectura oficial, block-FP8 | 0.8718 | 0.9986 | 19.6 |
| Mismo 9B, un fine-tune simple sin filas de profesor ni soup | 0.8661 (0.860-0.872) | 0.9986 | 16.4 |
| Variante 4B (etapa 2 simple), bf16 | 0.8551 (0.848-0.863) | 0.9980 | 24.6 |
| Variante 4B, block-FP8 | 0.8541 (0.846-0.862) | 0.9972 | 27.2 |
| Gemini-3.1-Pro (leaderboard público, mejor Value Accuracy de texto) | 0.845 | - | - |
| GPT-5.4 (leaderboard público, rank 1 por Overall) | 0.825 | - | - |

El soup supera al fine-tune simple en 0,67 puntos sobre las mismas 5.000 filas (bootstrap pareado, intervalo 95% +0,28 a +1,05; 371 filas mejores y 249 peores). Los miembros individuales destilados del profesor están entre 0,03 y 0,38 puntos por encima de su equivalente simple, sin significación individual; es el promedio de los seis lo que hace medible la ganancia. Los resultados de modalidades (54 filas de imagen y 36 de audio en dev) no son held-out para el soup, porque dos de sus seis miembros entrenaron con esas filas, y las filas de imagen y audio de SOB solo se publican como splits de train.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en bf16 para los 8.955B parámetros, más overhead de contexto; el block-FP8 reduce el peso de los pesos a la mitad, en torno a 9-10 GB, con margen para la caché KV.
- GPU recomendadas: H100 para las cifras publicadas (18,5 registros/s en block-FP8); A100 válida por memoria; RTX 4090 (24 GB) puede alojar el modelo en bf16 justo, y con más holgura en block-FP8.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 16 GB si se usa block-FP8.
- Opciones de despliegue: vLLM 0.17.0 (versión fijada por SOB, usada en los benchmarks), transformers con el repack Qwen3-Next o la arquitectura oficial; no se documentan GGUF, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 18,5 registros/s en block-FP8 y 15,8 registros/s en bf16 sobre una H100 con max_model_len 8192; ruido de medición de aproximadamente ±5% en las filas de 9B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Value Accuracy (SOB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-sob-soup (repack, block-FP8) | 8.955B | 70k entrenado; verificado hasta 241k | 0.8728 | Apache-2.0 | Hugging Face |
| Mismo 9B, fine-tune simple | 9B | no disponible | 0.8661 | Apache-2.0 | no disponible |
| Variante 4B del mismo soup | 4B | no disponible | 0.8541-0.8551 | Apache-2.0 | no disponible |
| Gemini-3.1-Pro | no disponible | no disponible | 0.845 | propietaria | API |
| GPT-5.4 | no disponible | no disponible | 0.825 | propietaria | API |

## Limitaciones y advertencias

- Solo inglés: el único idioma declarado es en, por lo que el rendimiento en castellano u otros idiomas no está evaluado.
- Especialización estrecha: está entrenado para extracción JSON según esquema; no se documentan tool calling, agentes, matemáticas ni código, y su uso fuera de la extracción estructurada no está respaldado por evaluaciones.
- Riesgo de alucinación: aunque la validez JSON es de 0.9989, la precisión de valor es de 0.8728, lo que implica que aproximadamente un 13% de los valores extraídos pueden ser incorrectos en el benchmark.
- Resultados de modalidades no held-out: las cifras de imagen y audio del soup no son de validación limpia, porque dos de sus seis miembros entrenaron con esas filas; además, SOB solo publica esas filas como train.
- Dependencia de la plantilla: el comportamiento sin thinking depende del chat_template.jinja parcheado; con la plantilla estándar de Qwen3.5 es necesario pasar enable_thinking=False para evitar un bloque de razonamiento.
- Sin datos de sesgo documentados: la model card no incluye evaluaciones de sesgo ni de robustez frente a entradas adversarias.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y verificar las obligaciones de las fuentes de datos (HotpotQA es CC BY-SA 4.0 y SOB es MIT).
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rohithbojja/qwen3.5-9b-sob-soup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
