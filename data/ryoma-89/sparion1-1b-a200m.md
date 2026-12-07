# ryoma-89/Sparion1-1B-A200M

## Resumen

Sparion1-1B-A200M es un modelo de lenguaje decoder-only con arquitectura Mixture-of-Experts (MoE) dispersa, desarrollado por el autor independiente ryoma-89 bajo el identificador ryoma-89/Sparion1-1B-A200M. Se trata de un checkpoint de investigación (research preview) entrenado desde inicialización aleatoria hasta 1.000.079.360 tokens, sin instrucción tuning, sin RLHF y sin ajuste de seguridad. El modelo combina 1.031.242.944 parámetros totales con aproximadamente 200.770.560 parámetros activos por token, gracias a un esquema Top-1 sobre 12 expertos enrutados más un experto compartido.

La relevancia de este modelo no reside en su rendimiento, sino en su valor como referencia reproducible: demuestra que es posible entrenar una arquitectura MoE personalizada en una única GPU de consumo (una NVIDIA GeForce RTX 5070 Ti de 16 GB) en aproximadamente 13,4 horas y con un consumo estimado de 3,2 kWh, y ejecutarla después en llama.cpp sin modificaciones. El contexto es de 2.048 tokens, el tokenizador es un BPE a nivel de byte con vocabulario de 32.000 entradas y los idiomas soportados son japonés e inglés a partes iguales (50/50 en la mezcla de datos).

Se publica bajo licencia Apache-2.0 (código, pesos y tokenizador), lo que facilita su estudio y reutilización. No obstante, el propio autor advierte de que se trata de un checkpoint intermedio de un schedule WSD (fase de learning rate constante a 1,5e-3), antes de la fase de decaimiento y annealing, y de que sus capacidades son muy limitadas: no sigue instrucciones, alucina hechos y entra en bucles de repetición en el 78 % de las generaciones greedy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa (Top-1 sobre 12 expertos enrutados + 1 experto compartido) |
| Parámetros totales | 1.031.242.944 (~1,03B) |
| Parámetros activos | 200.770.560 (~200M, incluye 32,8M de embeddings) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | GGUF Q5_K_M (recomendado), Q4_K_M (baja memoria), Q8_0 (casi sin pérdida), F32 |
| Idiomas soportados | Japonés (ja) e inglés (en), mezcla 50/50 |
| Licencia | Apache-2.0 (código, pesos y tokenizador) |
| Formato de pesos | safetensors y GGUF |

Otras especificaciones de interés: tokenizador BPE a nivel de byte con vocabulario de 32.000 entradas, entrenado sobre el mismo corpus ja/en; EOS = id 0, sin BOS. El repositorio ocupa 9,6 GB. En los ficheros GGUF el experto compartido se almacena con padding de ceros de 1.024 a 1.536 por compatibilidad con llama.cpp (las salidas son idénticas); por eso el Hub puede mostrar ~1,06B en los GGUF, mientras que el recuento real del modelo es 1.031.242.752.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con capa MoE dispersa: en cada token se selecciona un único experto enrutado (Top-1) entre 12 disponibles, más un experto compartido que se aplica siempre. Esta configuración reduce los parámetros activos a ~200M frente a los ~1,03B totales, lo que abarata la inferencia y permite ejecutar el modelo en CPU y en GPUs de consumo. El tokenizador es un BPE a nivel de byte de 32.000 entradas entrenado sobre el mismo corpus japonés/inglés.

El entrenamiento es exclusivamente de preentrenamiento desde inicialización aleatoria, sin instruction tuning, RLHF ni ajuste de seguridad. Se procesaron 1.000.079.360 tokens (paso 7630; 64 secuencias de 2.048 tokens por paso) con un learning rate constante de 1,5e-3 dentro de un schedule WSD; este checkpoint es intermedio, anterior a la fase de decaimiento y annealing. Los datos proceden de FineWeb-Edu (inglés, 35 % de la mezcla), FineWeb-2 (japonés, 35 %), Wikipedia en japonés (15 %) y Wikipedia en inglés (15 %), con normalización NFC, filtros de calidad, identificación de idioma por script, enmascarado de correos, teléfonos, números tipo tarjeta e IPv4, y deduplicación exacta entre fuentes. El entrenamiento se realizó en una única RTX 5070 Ti de 16 GB (Windows 11, WDDM), con una potencia media de GPU de 236 W, temperatura máxima de 67 °C, ~13,4 horas de reloj de pared y ~3,2 kWh estimados solo para la GPU.

## Capacidades

- Generación de texto por completación (text completion) en japonés e inglés; no es un modelo conversacional.
- Razonamiento y conocimiento factual muy limitados: falla en preguntas elementales como el planeta más grande del sistema solar o la altura del monte Fuji.
- Aritmética y lógica débiles: errores en sumas simples y en problemas verbales de varios pasos.
- Generación de código muy limitada: repite secuencias como `"""` tras un docstring de Python.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin modo thinking ni capacidades de visión o audio.
- Capacidades multilingües reducidas a japonés e inglés.
- Tokenización compatible con llama.cpp sin modificar: con entrada de texto, el pre-tokenizador integrado `gpt-4o` coincide con el tokenizador de entrenamiento en el 99,99–100 % de los tokens en japonés, 99,98–100 % en inglés y 100 % en código.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo sirve como referencia reproducible para estudiar enrutamiento Top-1 con experto compartido, balanceo de expertos y comportamiento de checkpoints intermedios en schedules WSD, con un coste de entrenamiento de apenas 3,2 kWh.
- Experimentos de cuantización: los ficheros GGUF Q5_K_M, Q4_K_M y Q8_0 permiten medir el impacto de la cuantización en perplejidad (ratios de 1,002–1,008 frente a F32) sobre un modelo MoE real y no solo sobre transformers densos.
- Validación de portabilidad a llama.cpp: el autor documenta una coincidencia del 100 % en top-1 y de 18/18 secuencias greedy idénticas entre F32 en PyTorch y llama.cpp en CPU, lo que lo convierte en un banco de pruebas para verificar implementaciones de MoE.
- Educación en preentrenamiento a pequeña escala: permite mostrar de principio a fin el pipeline de datos (FineWeb-Edu, FineWeb-2, Wikipedia), filtrado, deduplicación y entrenamiento en una sola GPU de consumo.
- Inferencia en CPU y entornos con poca memoria: con Q4_K_M y `--no-repack` el modelo ocupa 0,73 GB en tiempo de ejecución, adecuado para demostraciones en portátiles o dispositivos sin GPU dedicada.
- Estudio de fallos y limitaciones: los bucles de repetición (78 % en greedy, 19 % con temperatura 0,7 y top-p 0,9) y las alucinaciones documentadas lo convierten en un caso de estudio para técnicas de decodificación y mitigación de repeticiones.
- Base para futuros ajustes: al publicarse pesos y tokenizador bajo Apache-2.0, puede servir como punto de partida para fine-tuning didáctico, aunque su calidad base es muy baja.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| BPC de validación ja / en | 2,746 / 1,126 | dev_v1 (ventanas fijas del split de validación reservado) |
| BPC de test reservado ja / en | 2,681 / 1,096 | final_v1 (no usado durante el desarrollo; usado una vez para este checkpoint) |
| Sonda de verosimilitud de opción múltiple | 0,41 (28/68) | probe_v1: conocimiento, aritmética, lógica, código, ja/en, 68 ítems; muestra pequeña, alta varianza |
| Tasa de bucles de repetición en greedy | 0,78 | gen_v1, 18 prompts × 128 tokens |
| Tasa de bucles con t=0,7 / top-p 0,9 | 0,19 (ja 0,11) | mismas condiciones |
| llama.cpp F32 vs PyTorch | top-1 100 %, 18/18 secuencias greedy de 32 tokens idénticas | entrada por token-id, CPU |
| Cuantización Q5_K_M / Q4_K_M | ratio de perplejidad 1,002–1,006 / 1,005–1,008 | llama-perplexity vs F32, ja/en 49 × 512 tokens cada uno |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las únicas reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M y `--no-repack`, 0,73 GB en tiempo de ejecución; Q5_K_M ocupa 0,75 GB en disco y Q4_K_M 0,65 GB, por lo que la VRAM necesaria es inferior a 1 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de memoria libre; el propio autor entrenó el modelo en una RTX 5070 Ti de 16 GB, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp sin modificaciones (recomendado), con los GGUF Q5_K_M (por defecto), Q4_K_M + `--no-repack` (baja memoria) o Q8_0 (casi sin pérdida); también es posible la inferencia en PyTorch con los pesos safetensors y `tokenizer.json`.
- Latencia y throughput: no se han publicado cifras de latencia ni de throughput en la información disponible; el autor solo documenta tiempos de entrenamiento (~13,4 horas para 1,0B tokens en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sparion1-1B-A200M | 1,03B totales / ~200M activos | 2.048 | Apache-2.0 | Hugging Face (safetensors y GGUF) | MoE Top-1, solo preentrenamiento, sin benchmarks estándar |
| TinyLlama-1.1B | 1,1B densos | 2.048 | Apache-2.0 | Hugging Face | Transformer denso, entrenado con ~3T tokens y ajuste instructivo |
| Qwen2.5-0.5B | 0,49B densos | 32.768 | Apache-2.0 | Hugging Face | Denso, multilingüe amplio, con variantes instruct |
| OLMo-1B | 1,2B densos | 2.048 | Apache-2.0 | Hugging Face | Denso, con datos y recetas abiertas |

La comparación es orientativa: Sparion1 es un MoE de investigación con ~200M parámetros activos y solo 1B tokens de entrenamiento, mientras que los alternativas densas citadas se entrenaron con volúmenes de datos muy superiores y, en varios casos, con ajuste instructivo. No se dispone de benchmarks comunes que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Bucles de repetición: el 78 % de las generaciones greedy entran en bucle (gen_v1, 18 prompts × 128 tokens); con temperatura 0,7 y top-p 0,9 la tasa baja al 19 % (11 % en japonés).
- Conocimiento factual incorrecto: por ejemplo, responde que el planeta más grande del sistema solar es el Sol o que el monte Fuji mide 100 metros, y no acierta la capital de Japón en generaciones greedy.
- Lógica, aritmética y código débiles: falla en sumas simples y en problemas verbales, y repite `"""` tras un docstring de Python.
- Sin seguimiento de instrucciones: es un modelo de completación de texto, no conversacional.
- Sin ajuste de seguridad ni filtrado de salidas: puede generar contenido dañino, sesgado o personal a partir de datos web.
- Contexto limitado a 2.048 tokens e idiomas restringidos a japonés e inglés.
- Checkpoint intermedio: es la fase de learning rate constante de un schedule WSD, antes de decaimiento y annealing; existe un checkpoint de desarrollo de 1,415B tokens (paso 10794) no evaluado y no incluido en la release.
- Uso fuera de alcance: no debe emplearse para búsqueda de hechos, asesoramiento médico, legal o financiero, ni integrarse en productos o sistemas conversacionales de cara al usuario.
- Licencia Apache-2.0 permisiva para uso comercial, pero la calidad del modelo hace inviable su uso en producción; la atribución de datos de entrenamiento se detalla en licensing.md del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryoma-89/Sparion1-1B-A200M
- Repositorio GitHub: https://github.com/ryoma-89/sparion1
- Documentación de licencias y atribución de datos: https://github.com/ryoma-89/sparion1/blob/main/docs/en/licensing.md
- Limitaciones y problemas conocidos: https://github.com/ryoma-89/sparion1/blob/main/docs/en/limitations.md
- Datos y configuración de entrenamiento: https://github.com/ryoma-89/sparion1/blob/main/docs/en/training.md
- Evaluación: https://github.com/ryoma-89/sparion1/blob/main/docs/en/evaluation.md
- Benchmarks de inferencia: https://github.com/ryoma-89/sparion1/blob/main/docs/en/benchmarks.md
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
