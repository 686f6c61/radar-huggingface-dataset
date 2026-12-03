# yadavkapil7155/Falcon3-10B-Instruct-GGUF

## Resumen

Falcon3-10B-Instruct-GGUF es una colección de cuantizaciones GGUF del modelo Falcon3-10B-Instruct, desarrollado originalmente por el Technology Innovation Institute (TII) de Abu Dabi y publicado bajo licencia Apache 2.0. Esta variante concreta ha sido generada y evaluada por el usuario yadavkapil7155, que ofrece seis cuantizaciones distintas (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M) pensadas para inferencia local eficiente con llama.cpp. No se ha realizado entrenamiento ni ajuste fino adicional: se parte del GGUF F16 oficial y se aplican técnicas de cuantización con importance matrix calibrada sobre WikiText-2.

El modelo base es un transformer decoder-only de 10.305.653.760 parámetros (aproximadamente 10,3 mil millones), orientado a generación de texto, seguimiento de instrucciones y asistencia en código. Su relevancia radica en que permite ejecutar un modelo de 10B en hardware de consumo con cuantizaciones de 4 bits que ocupan entre 5,2 y 5,9 GiB, manteniendo una perplejidad cercana a la referencia Q8_0.

La colección incluye benchmarks propios de velocidad (prompt processing y token generation) y perplejidad sobre WikiText-2, además de pruebas funcionales de generación. Destaca IQ4_XS por ofrecer el mejor equilibrio observado entre tamaño, throughput de decodificación y perplejidad, con un 48,9 % de reducción de tamaño frente a Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Falcon3-10B-Instruct de TII) |
| Parametros totales | 10.305.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas se hicieron con 512 y 1024 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado desde el F16 GGUF oficial de tiiuae) |

## Arquitectura y entrenamiento

El modelo subyacente es Falcon3-10B-Instruct, un transformer decoder-only de TII con 10.305.653.760 parámetros. Esta ficha describe únicamente la variante cuantizada: no se ha realizado entrenamiento, ajuste fino ni RLHF adicional sobre el modelo base. El proceso de cuantización parte del archivo `Falcon3-10B-Instruct-f16.gguf` del repositorio oficial `tiiuae/Falcon3-10B-Instruct-GGUF`, evitando recuantizar pesos ya comprimidos.

La metodología empleada genera primero Q8_0 sin importance matrix y lo usa para calibrar una matriz de importancia sobre texto de entrenamiento de WikiText-2 (100 chunks). Las cinco variantes restantes se generan con esa matriz. Cada variante se produjo y evaluó por separado para limitar el uso de disco. No se detalla en la información disponible la composición del dataset de entrenamiento original de Falcon3-10B-Instruct, ni si hubo fases de RLHF/DPO, ni innovaciones arquitectónicas específicas más allá de lo que corresponde al modelo base.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones conversacionales.
- Razonamiento aritmético básico (probado con 37 × 24 en las pruebas funcionales).
- Explicaciones instructivas (probado con una explicación de dos frases sobre la gravedad).
- Generación de código: las pruebas incluyen una función Python para detectar palíndromos ignorando mayúsculas y espacios.
- Inferencia local con llama.cpp, LM Studio y Ollama (estas dos últimas no evaluadas de forma independiente por el autor).
- Servidor compatible con API OpenAI mediante `llama-server`.
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada para esta variante.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistencia de código en local: con IQ4_XS (5,21 GiB) se puede cargar en una GPU de consumo y generar funciones Python o resolver tareas de programación sin conexión, como demuestra la prueba de la función palíndromo completada en 7,61 s incluyendo carga del modelo.
- Chat de instrucciones en estación de trabajo: Q4_K_M ofrece 782,07 tok/s de prompt processing y 36,21 tok/s de generación, adecuado para conversaciones multi-turno con prompts moderadamente largos en una sola GPU.
- Despliegue con API compatible OpenAI: `llama-server` permite exponer el modelo en `127.0.0.1:8080` y conectarlo a clientes que hablen el protocolo de OpenAI, útil para prototipos de aplicaciones internas.
- Investigación en cuantización: la colección incluye seis variantes con métricas de perplejidad y throughput comparables, lo que permite estudiar el impacto de la cuantización en un modelo de 10B con datos reproducibles (artefactos CSV y logs).
- Entornos con almacenamiento limitado: Q3_K_M ocupa 4,71 GiB (53,9 % menos que Q8_0), apropiado para portátiles o contenedores con cuotas de disco estrictas, aceptando una perplejidad mayor (7,5388).
- Referencia de alta fidelidad: Q8_0 (10,20 GiB) sirve como baseline experimental para comparar la degradación introducida por cuantizaciones más agresivas, con perplejidad 7,2694.
- Pruebas de razonamiento aritmético y explicaciones sencillas: las pruebas funcionales confirman que todas las variantes responden correctamente a prompts de aritmética, instrucción general y código con temperatura 0 y semilla fija.

## Benchmarks y rendimiento

Resultados publicados por el autor (29 de noviembre de 2026, 2 × NVIDIA Tesla T4, llama.cpp/CUDA, 99 capas en GPU, 4 hilos de CPU, batch 128, prompt 128 tokens, generación 32 tokens, perplejidad sobre WikiText-2 con contexto de 512 tokens y 8 chunks):

| Cuantizacion | Tamano (GiB) | Reduccion vs Q8_0 | PP128 (tok/s) | TG32 (tok/s) | Perplejidad | Delta PPL vs Q8_0 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 10,20 | 0,0 % | 731,63 | 23,02 | 7,2694 | +0,0000 |
| Q6_K | 7,88 | 22,8 % | 696,79 | 27,91 | 7,2851 | +0,0157 |
| Q5_K_M | 6,84 | 33,0 % | 643,05 | 31,65 | 7,2592 | -0,0102 |
| Q4_K_M | 5,86 | 42,6 % | 782,07 | 36,21 | 7,3128 | +0,0434 |
| IQ4_XS | 5,21 | 48,9 % | 774,25 | 41,02 | 7,2126 | -0,0568 |
| Q3_K_M | 4,71 | 53,9 % | 669,55 | 37,02 | 7,5388 | +0,2694 |

Desviaciones estándar de throughput reportadas (no intervalos de confianza): PP entre 62,23 y 101,28 tok/s; TG entre 0,04 y 1,03 tok/s. Tiempo de proceso de perplejidad entre 7,87 y 9,92 s.

Pruebas funcionales de generación (tiempos en segundos, incluyen carga del modelo; no son latencia pura de decodificación):

| Cuantizacion | Aritmetica (s) | Instruccion (s) | Codigo (s) | Procesos correctos |
|---|---:|---:|---:|---:|
| Q8_0 | 9,13 | 5,55 | 9,94 | 3/3 |
| Q6_K | 7,89 | 4,91 | 10,81 | 3/3 |
| Q5_K_M | 7,09 | 4,23 | 9,15 | 3/3 |
| Q4_K_M | 5,85 | 3,88 | 6,64 | 3/3 |
| IQ4_XS | 5,63 | 3,92 | 7,61 | 3/3 |
| Q3_K_M | 5,58 | 3,79 | 8,19 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más overhead de contexto. IQ4_XS ≈ 5,2 GiB, Q4_K_M ≈ 5,9 GiB, Q3_K_M ≈ 4,7 GiB, Q8_0 ≈ 10,2 GiB.
- GPU recomendadas: el autor validó con 2 × NVIDIA Tesla T4 (16 GB cada una) usando 99 capas offloaded. Cualquier GPU con al menos 8 GB de VRAM puede ejecutar IQ4_XS o Q4_K_M con contexto moderado; 12-16 GB permiten Q6_K o Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para cuantizaciones de 4 bits (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4080, RTX 4090). Con 6 GB conviene Q3_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama (no evaluados independientemente por el autor). vLLM y TGI no se mencionan en la información disponible.
- Throughput medido: 23,02 tok/s (Q8_0) hasta 41,02 tok/s (IQ4_XS) en generación de 32 tokens; prompt processing entre 643,05 y 782,07 tok/s con 128 tokens de prompt. IQ4_XS supuso un 78,2 % más de throughput de decodificación que Q8_0 en esta configuración.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks estándar ni de comparaciones directas con otros modelos de la misma categoría. La comparación más inmediata es con el propio modelo base sin cuantizar (F16), del que esta colección deriva y cuya perplejidad de referencia no se reporta en la model card.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Falcon3-10B-Instruct (F16) | 10,3 B | no disponible | apache-2.0 | safetensors/GGUF F16 | Referencia de maxima fidelidad |
| Falcon3-10B-Instruct-GGUF (esta ficha) | 10,3 B | no disponible | apache-2.0 | GGUF Q8_0 a Q3_K_M | Cuantizaciones locales con benchmarks propios |
| Alternativas de 7-13 B | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion |

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La cuantización puede alterar el comportamiento del modelo respecto al original; Q3_K_M muestra un aumento de perplejidad de +0,2694 frente a Q8_0, señal de mayor degradación.
- La perplejidad más baja de IQ4_XS (7,2126) es una observación preliminar del autor y no prueba una precisión general superior.
- Riesgo de alucinación, sesgos y contenido inseguro: la model card advierte explícitamente de que las salidas pueden ser incorrectas, sesgadas o inseguras y recomienda revisión humana en aplicaciones de consecuencias.
- Las pruebas funcionales son smoke tests con tres prompts, no evaluaciones estandarizadas de precisión.
- La longitud de contexto del modelo base no se especifica en la información disponible; las pruebas se hicieron con 512 y 1024 tokens.
- LM Studio y Ollama se mencionan como compatibles pero no fueron evaluados de forma independiente por el autor.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución correspondiente al modelo base de TII y respetarse los términos de dicha licencia.
- El repositorio pesa 64,3 GB en total; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yadavkapil7155/Falcon3-10B-Instruct-GGUF
- Modelo base: https://huggingface.co/tiiuae/Falcon3-10B-Instruct
- GGUF oficial de origen: https://huggingface.co/tiiuae/Falcon3-10B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración/evaluación: https://huggingface.co/datasets/Salesforce/wikitext
