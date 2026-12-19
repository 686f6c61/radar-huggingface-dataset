# TNSA/NGen-5-5B-GGUF

## Resumen

NGen-5 5B es un modelo de lenguaje de tipo transformer con bucles ("looped transformer") desarrollado por TNSA y distribuido en formato GGUF (F16, Q8_0, Q5_K_M y Q4_K_M) junto con soporte para Ollama. El modelo se presenta como una alternativa de 4.17B parametros activos que emplea una arquitectura propia denominada NGen5OW, escrita en OpenArchX y PyTorch, con una innovacion central llamada Tri-Flux Attention (TFA) inyectada como ruta recurrente de memoria constante.

La propuesta tecnica destaca por su columna vertebral con 22 capas fisicas ejecutadas en 2 bucles (44 capas logicas), atencion GQA con 48 cabezas de consulta y 8 de clave/valor, y una ventana de contexto declarada de 524K tokens. La relevancia actual radica en la combinacion de un contexto muy largo con un mecanismo de atencion de coste O(1) en memoria, lo que lo posiciona como candidato para cargas de trabajo con documentos extensos en entornos con recursos limitados.

El modelo esta publicado bajo licencia Apache 2.0, soporta ingles e hindi, y su repositorio GGUF ocupa 32.1 GB con un total de 7.318.809.600 parametros segun los metadatos del Hub. La ficha refleja unicamente los datos disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (NGen5OW) con Tri-Flux Attention (TFA) y embeddings residuales dedicados |
| Parametros totales | 7.318.809.600 (metadatos del Hub); 4.17B declarados por el autor |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 524K tokens (declarada en la model card) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien referenciado el checkpoint original en OpenArchX/PyTorch) |

## Arquitectura y entrenamiento

NGen-5 5B utiliza una columna vertebral de tipo transformer con bucles: 22 capas fisicas de decodificador que se ejecutan dos veces, dando lugar a 44 capas logicas. La atencion sigue el esquema GQA con 48 cabezas de consulta y 8 de clave/valor, con `head_dim=128`. Sobre esta base se inyecta Tri-Flux Attention (TFA) como una ruta recurrente de memoria constante O(1) en las capas [3, 7, 11, 15, 19, 21], lo que anade aproximadamente 453M de parametros. Ademas, el modelo incorpora embeddings residuales dedicados (`model.extra_embed_tokens`) con unos 510M de parametros adicionales, integrados mediante una compuerta en el flujo residual de entrada.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta una fase de ajuste ("Pre-Tune" frente a "Final") cuyos efectos se reflejan en los benchmarks: la perplejidad en WikiText-2 baja de 57.396 a 29.852 y la perplejidad de razonamiento en Fable-5.1 cae de 288.462 a 9.268, mientras que ARC-Challenge se mantiene en 42.0. El checkpoint GGUF ocupa aproximadamente 14.64 GB segun la model card, aunque el repositorio completo en el Hub ocupa 32.1 GB.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Modo de razonamiento con etiquetas think, visible en los ejemplos de la model card.
- Generacion de codigo, con ejemplos de funciones Python (busqueda del subcadena palindromica mas larga en O(n^2)).
- Contexto largo de hasta 524K tokens, adecuado para documentos extensos.
- Atencion con memoria constante mediante TFA en capas seleccionadas.
- Compatibilidad con Ollama y con la libreria `transformers` mediante `trust_remote_code=True`.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con una ventana de 524K tokens, el modelo puede procesar contratos, informes tecnicos o libros completos en una sola pasada sin necesidad de fragmentacion agresiva, aprovechando la ruta TFA de memoria constante para mantener el coste de atencion acotado.
- Generacion de codigo asistida en local: los ejemplos de la model card muestran resolucion de problemas algoritmicos en Python; el formato GGUF permite ejecutarlo en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama.
- Chat conversacional multilingue en ingles e hindi: util para productos dirigidos a mercados del sur de Asia, con un modelo de 4.17B parametros activos que cabe en hardware modesto.
- Razonamiento con traza explicita: el modo think permite obtener cadenas de razonamiento antes de la respuesta final, lo que resulta util en tareas de analisis donde se requiere auditar el proceso.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q4_K_M y Q5_K_M reducen el peso del checkpoint por debajo de los 14.64 GB del F16, facilitando la inferencia en GPUs de 8-16 GB.
- Prototipado de investigacion sobre atencion recurrente: la combinacion de bucles y TFA lo convierte en una base para estudiar mecanismos de memoria constante en transformers.
- Integracion via Ollama: la publicacion incluye soporte explicito para Ollama, lo que simplifica su uso en flujos de desarrollo local sin infraestructura adicional.

## Benchmarks y rendimiento

| Benchmark | Pre-Tune | NGen-5 5B (Final) | Delta |
|---|---|---|---|
| ARC-Challenge (50Q Acc %) | 42.0 | 42.0 | +0.00 |
| Fable-5.1 Reasoning PPL (held-out, menor es mejor) | 288.462 | 9.268 | -279.19 |
| WikiText-2 PPL (menor es mejor) | 57.396 | 29.852 | -27.54 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint F16 ocupa aproximadamente 14.64 GB, por lo que requiere al menos 16 GB de VRAM para cargar pesos y margen para el contexto. Las cuantizaciones Q8_0, Q5_K_M y Q4_K_M reducen el consumo proporcionalmente, aunque la model card no detalla el tamano exacto de cada variante.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, encaja en GPUs de 16-24 GB (RTX 4090, RTX A5000) en F16, y en GPUs de 8-12 GB con cuantizaciones Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con F16, y en tarjetas de 8-12 GB con cuantizacion agresiva.
- Opciones de despliegue: llama.cpp, Ollama (soporte explicito), y `transformers` con `trust_remote_code=True` para el checkpoint original en OpenArchX/PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, un transformer denso de ~4B parametros con contexto estandar (8K-128K) seria el comparable natural, pero no se han aportado cifras de benchmarks ni especificaciones de alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NGen-5 5B | 4.17B declarados / 7.32B en metadatos | 524K | Apache 2.0 | GGUF, OpenArchX/PyTorch |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- El riesgo de alucinacion no esta cuantificado; los benchmarks disponibles se limitan a perplejidad y ARC-Challenge, sin evaluaciones de factualidad.
- El soporte multilingue se limita a ingles e hindi; no hay datos sobre otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del autor y revisar su contenido antes de desplegarlo en produccion.
- Existe una discrepancia entre los parametros declarados en la model card (4.17B) y los metadatos del Hub (7.318.809.600), que conviene verificar antes de dimensionar hardware.
- La ventana de contexto de 524K tokens es una declaracion del autor sin validacion independiente en la informacion disponible.
- El checkpoint GGUF ocupa 14.64 GB en F16 y el repositorio 32.1 GB, lo que exige espacio en disco considerable.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados que dependan de function calling.
- El numero de descargas (438) y likes (0) indica una adopcion muy baja, con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TNSA/NGen-5-5B-GGUF
- Checkpoint original referenciado en la model card: https://huggingface.co/TNSA/NGen-5-5B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
