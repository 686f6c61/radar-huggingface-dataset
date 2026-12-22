# vividh111/Indus-1.1B-GGUF

## Resumen

Indus 1.1B GGUF es una conversión no oficial a formato GGUF del modelo Indus 1.1B, un modelo de generación de texto en hindi desarrollado por Tech Mahindra Makers Lab (repositorio original `nickmalhotra/ProjectIndus`). La conversión la ha realizado Vividh Yadav tras una petición en las discusiones del repositorio original, y está pensada para su uso con llama.cpp y Ollama en hardware modesto, incluidos dispositivos móviles.

El modelo base tiene 1.176.133.632 parámetros y una arquitectura GPT-2 (`GPT2LMHeadModel`) con 1024 posiciones aprendidas, por lo que su ventana de contexto efectiva es de 1024 tokens. El tokenizador es un BPE de estilo SentencePiece con fallback a bytes, distinto del BPE byte-level de GPT-2, lo que obligó a escribir un conversor específico (`convert_indus.py`) porque el conversor estándar de llama.cpp falla con este modelo.

La relevancia de esta ficha radica en que permite ejecutar un modelo en hindi en equipos sin GPU dedicada o en móviles, con archivos que van de 0,76 GB (Q4_K_M) a 2,36 GB (F16), y con métricas de perplejidad y velocidad publicadas por el autor de la conversión.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (`GPT2LMHeadModel`) |
| Parámetros totales | 1.176.133.632 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (posiciones aprendidas) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0, F16 |
| Idiomas soportados | hindi (`hi`) |
| Licencia | project-indus-license-agreement (acuerdo de Tech Mahindra, 21 de mayo de 2024) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo GPT-2 con 1.176.133.632 parámetros y 1024 posiciones de contexto aprendidas. El tokenizador es un BPE de estilo SentencePiece con prefijo `▁` para espacios y fallback a bytes, con un vocabulario de 32.300 entradas en la matriz de embeddings (el conversor estándar escribía 32.270 tokens, lo que impedía cargar el archivo). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a GGUF requirió un script propio (`convert_indus.py`, licencia Apache-2.0) que sustituye el paso de vocabulario del conversor de llama.cpp: asigna a cada token una puntuación derivada de su rango de merge BPE, rellena el vocabulario hasta 32.300 con tokens no usados y desactiva `clean_up_tokenization_spaces`. El autor verificó que los IDs de token coinciden con el tokenizador de Hugging Face en 5.000 de 5.000 líneas de prueba (FLORES+ en hindi, bhojpuri, maithili, magahi, awadhi y chhattisgarhi, además de Dakshina Hindi en devanagari y en escritura romana) y en 49 de 49 casos límite escritos a mano (nukta, ZWJ/ZWNJ, dígitos, emoji, saltos de línea). Frente al modelo original en fp32, el F16 elige el mismo siguiente token en 200 de 200 prompts de hasta 997 tokens, con una divergencia KL media de 0,000004.

## Capacidades

- Generación de texto conversacional en hindi (pipeline `text-generation`, etiqueta `conversational`).
- Plantilla de chat incluida en el archivo GGUF y en los archivos `template` y `params` del repositorio para Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni agentes en la información disponible.
- Capacidad multilingüe limitada al hindi según la etiqueta de idioma; el autor advierte que el hindi en escritura romana y el inglés se convierten mayoritariamente en tokens de byte y consumen la ventana de 1024 tokens unas 4,5 veces más rápido que el devanagari.

## Casos de uso

- Asistente conversacional en hindi en dispositivos móviles: con el archivo Q4_K_M (0,76 GB) el modelo cabe en un teléfono y responde en devanagari; el autor lo señala explícitamente como "el que hay que probar en un móvil", aunque indica que no lo ha probado todavía en teléfono.
- Despliegue local con Ollama: `ollama run hf.co/vividh111/Indus-1.1B-GGUF:Q4_K_M "..."` permite levantar un chatbot en hindi sin infraestructura GPU, leyendo la plantilla de chat y los parámetros de muestreo desde el propio repositorio.
- Servidor de inferencia ligero con llama.cpp: `llama-server -m Indus-1.1B-Q4_K_M.gguf -c 1024 --jinja` ofrece una API HTTP para integrar generación en hindi en aplicaciones web o backends, con la restricción de mantener el contexto en 1024.
- Procesamiento de texto en hindi y lenguas relacionadas: el tokenizador está verificado sobre FLORES+ en hindi, bhojpuri, maithili, magahi, awadhi y chhattisgarhi, por lo que es adecuado para tareas de generación o normalización en esas variedades.
- Evaluación e investigación de modelos pequeños en hindi: con 1,1B parámetros y perplejidad de referencia en FLORES+ devtest (52,90 en F16, 52,83 en el original bf16), sirve como línea base reproducible para comparar cuantizaciones o tokenizadores.
- Prototipado en entornos sin GPU: las velocidades medidas con `llama-bench` en un Apple M5 Pro (Metal) van de 104 tok/s en F16 a 238 tok/s en Q4_K_M en generación, lo que permite iterar en local sobre prompts y plantillas de chat.
- Integración en pipelines de CI o pruebas de regresión de tokenización: el script `convert_indus.py` y las comprobaciones de IDs de token permiten validar conversiones GGUF de modelos con tokenizadores SentencePiece atípicos.

## Benchmarks y rendimiento

Perplejidad en FLORES+ devtest hindi con contexto de 1024 (menor es mejor):

| Archivo | Tamaño | Perplejidad (hindi) | Notas |
|---|---:|---:|---|
| Indus-1.1B-Q4_K_M.gguf | 0,76 GB | 54,50 | el más pequeño, para móvil |
| Indus-1.1B-Q5_K_M.gguf | 0,87 GB | 53,27 | |
| Indus-1.1B-Q8_0.gguf | 1,26 GB | 52,91 | prácticamente igual que F16 |
| Indus-1.1B-F16.gguf | 2,36 GB | 52,90 | sin cuantizar |
| Modelo original (bf16) | no disponible | 52,83 | referencia |

Q4_K_M supone aproximadamente un 3 % de coste frente al original; Q8_0 es la opción recomendada si hay memoria suficiente.

Rendimiento con `llama-bench` en Apple M5 Pro (Metal), llama.cpp b11836:

| Archivo | Mismo token top que F16 | Prompt tok/s | Generación tok/s |
|---|---:|---:|---:|
| F16 | - | 6.881 | 104 |
| Q8_0 | 98,2 % | 6.800 | 170 |
| Q5_K_M | 92,5 % | 6.383 | 214 |
| Q4_K_M | 86,1 % | 6.559 | 238 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0,76 GB (Q4_K_M), 0,87 GB (Q5_K_M), 1,26 GB (Q8_0) y 2,36 GB (F16), más el espacio del contexto de 1024 tokens.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre; no se especifican modelos concretos (RTX 4090, etc.) en la información disponible.
- Cabe en dispositivos móviles con Q4_K_M según el autor, aunque no lo ha probado en teléfono.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (ejecución directa desde el Hub o con `Modelfile`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: en Apple M5 Pro con Metal, 104 tok/s de generación en F16 y 238 tok/s en Q4_K_M; prompt processing entre 6.383 y 6.881 tok/s. No hay datos para GPU NVIDIA ni CPU.
- Ajustes recomendados: contexto fijo en 1024 (`num_ctx 1024` en el Modelfile); temperatura 0,7, top_p 0,9 y repeat penalty 1,2. La decodificación greedy entra en bucle sin penalización (70 de 100 respuestas en las pruebas del autor) y beam search provoca rechazos de peticiones normales (20 de 100 frente a 4 de 100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---:|---|---|---|
| Indus 1.1B GGUF (esta ficha) | 1,176 B | 1024 | hindi | project-indus-license-agreement | GGUF |
| ProjectIndus (original) | 1,176 B | 1024 | hindi | project-indus-license-agreement (etiqueta `osl-3.0` en el repo) | safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Tech Mahindra; el crédito del modelo corresponde al equipo de Makers Lab.
- Contexto máximo de 1024 tokens: si se configura un contexto mayor, llama.cpp aborta con `GGML_ASSERT ... failed` al superar los 1024 tokens. Ollama descarta la parte más antigua de la conversación cuando se supera ese límite.
- El hindi en escritura romana y el inglés se tokenizan mayoritariamente como tokens de byte, consumiendo la ventana unas 4,5 veces más rápido que el devanagari.
- Decodificación greedy con bucles frecuentes sin repeat penalty; beam search aumenta los rechazos de peticiones ordinarias.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la perplejidad en FLORES+ (52,90 en F16) es la única métrica de calidad disponible.
- Sesgos conocidos: no disponible.
- Licencia: los pesos están cubiertos por el acuerdo de Tech Mahindra del 21 de mayo de 2024, incluido en el repositorio como `LICENSE_AGREEMENT_PROJECT_INDUS.docx`. El repositorio original está etiquetado como `osl-3.0` y esa etiqueta se copió a los metadatos GGUF, pero el autor aclara que se aplica el acuerdo. Es necesario revisar el acuerdo antes de cualquier uso comercial. El script `convert_indus.py` es Apache-2.0.
- El autor no ha probado el modelo en teléfono; las velocidades publicadas son solo de Apple M5 Pro con Metal.
- No hay soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vividh111/Indus-1.1B-GGUF
- Modelo base: https://huggingface.co/nickmalhotra/ProjectIndus
- Acuerdo de licencia: https://huggingface.co/vividh111/Indus-1.1B-GGUF/blob/main/LICENSE_AGREEMENT_PROJECT_INDUS.docx
- Trabajo del autor de la conversión: https://vividhdesign.github.io/
