# Sentovara/Sentinel-214M-Base

## Resumen

Sentinel-214M-Base es un modelo de lenguaje de 214 millones de parametros desarrollado desde cero por Sentovara, un proyecto liderado por Jonathan Harriss. Se trata de un modelo base (no instruido) que continua texto y no sigue instrucciones conversacionales; la version de chat se publica por separado como Sentinel-214M-Instruct. La arquitectura es la de Qwen3, con embeddings atados (tied embeddings) y una ventana de contexto de 2.048 tokens, y carga con la libreria estandar `transformers`.

El entrenamiento se realizo sobre 58.000 millones de tokens en dos fases (8B y 50B), partiendo de inicializacion aleatoria sin reutilizar pesos de otros modelos. El dataset combina FineWeb-Edu (~58%), DCLM-baseline (20%), Cosmopedia v2 (10%), FineMath-4plus (7,5%), problemas aritmeticos generados internamente (~2-5%) y texto sintetico generado con Qwen3-30B-A3B-Instruct-2507 (~2-4,5%). Aproximadamente el 12% del texto de entrenamiento fue escrito por otros modelos de IA.

Su relevancia radica en ser un ejercicio de entrenamiento from-scratch completamente documentado y con licencia permisiva (CC-BY-4.0), util como referencia para investigacion en modelos pequenos, estudios de escalado y experimentacion con arquitecturas Qwen3 en entornos con recursos limitados. No obstante, su tamano y su rendimiento lo sitúan como un modelo de proposito experimental o educativo, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, arquitectura Qwen3 (embeddings atados) |
| Parametros totales | 213.945.344 (~214M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (full precision), Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |
| Tokenizer | Propio, vocabulario de 32k |
| Tamano del repo | 1,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, con embeddings atados entre la capa de entrada y la de salida, y un tokenizer propio de 32.000 tokens. Los pesos se inicializaron aleatoriamente y no se reutilizo ningun peso de otros modelos. La carga se realiza con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`, y existe compatibilidad verificada con llama.cpp (tokenizacion y salida greedy coinciden con la version de transformers).

El entrenamiento consumio 58.000 millones de tokens en dos etapas: primero 8B y despues 50B tokens nuevos, cada una finalizada con un cool-down de learning rate. La composicion del dataset es: FineWeb-Edu (~58%, ODC-BY), DCLM-baseline (20%, CC-BY-4.0), Cosmopedia v2 (10%, ODC-BY), FineMath-4plus (7,5%, ODC-BY), problemas aritmeticos generados internamente (~2-5%) y texto sintetico de Qwen3-30B-A3B-Instruct-2507 (~0,45B tokens, ~2-4,5%). Se eliminaron documentos que compartian cualquier secuencia de 13 palabras con HellaSwag, ARC, PIQA o ArithMark, asi como lineas aritmeticas con expresiones exactas de ArithMark, para evitar contaminacion en la evaluacion. No se menciona uso de RLHF ni DPO; es un modelo base preentrenado.

## Capacidades

- Generacion de texto en ingles mediante continuacion de prompt (modelo base, no instruido).
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por su tamano.
- Aritmetica elemental, apoyada por el 2-5% de datos aritmeticos del entrenamiento.
- Capacidad de seguir patrones de texto y completar estructuras (listas, parrafos, codigo simple).
- No soporta tool calling ni function calling de forma nativa (modelo base sin post-entrenamiento).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Investigacion academica en modelos pequenos: sirve como punto de partida controlado y reproducible para estudiar efectos del escalado de datos (58B tokens) y del curriculum en dos fases sobre un modelo de 214M, con dataset y receta documentados.
- Experimentacion con arquitectura Qwen3 en hardware modesto: permite validar configuraciones, tokenizer propio y flujos de carga en `transformers` o llama.cpp antes de escalar a modelos mayores de la misma familia.
- Generacion de texto asistida en entornos embebidos: con cuantizacion Q8_0 y 2.048 tokens de contexto, puede ejecutarse en CPU o GPU de gama baja para tareas de completado de texto sin requisitos de instruccion.
- Educacion y docencia: util para demostrar el ciclo completo de preentrenamiento (tokenizacion, dataset mixto, cool-down de LR, evaluacion con lm-evaluation-harness) en cursos de machine learning.
- Evaluacion de tecnicas de mitigacion de contaminacion: el filtrado por secuencias de 13 palabras frente a HellaSwag, ARC, PIQA y ArithMark lo convierte en un caso practico para estudiar metodologias anti-leakage.
- Base para fine-tuning posterior: al ser un modelo base con licencia CC-BY-4.0, puede adaptarse con SFT o LoRA a dominios concretos en ingles (clasificacion, extraccion, generacion de resumenes) antes de comparar con la version Instruct.
- Pruebas de pipelines de despliegue: su compatibilidad verificada entre transformers y llama.cpp (tokenizacion y salida greedy identicas) lo hace adecuado para validar integraciones de inferencia (Ollama, LM Studio) con bajo coste computacional.

## Benchmarks y rendimiento

Resultados zero-shot con precision normalizada, evaluados con lm-evaluation-harness 0.4.13:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 44,9 |
| ARC-Easy | 53,9 |
| ARC-Challenge | 28,6 |
| PIQA | 68,4 |
| ArithMark-3 | 44,9 |

No se han publicado resultados de benchmarks adicionales ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,43 GB en BF16 (214M parametros x 2 bytes), alrededor de 0,22 GB en Q8_0, mas overhead de activaciones y KV cache para 2.048 tokens (reducido por el contexto corto).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, asi como en A100 o H100 sin aprovechar su capacidad. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: `transformers`, llama.cpp (GGUF BF16 y Q8_0), LM Studio, Ollama, text-generation-inference (segun tags del Hub).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sentinel-214M-Base | 214M | 2.048 | CC-BY-4.0 | Entrenado from-scratch, solo ingles, modelo base |
| Qwen3 (familia) | Variable (incluye modelos pequenos) | Mayor en versiones grandes | Apache-2.0 (segun referencia al modelo usado en datos) | Arquitectura de referencia; Sentinel reutiliza su diseno pero no sus pesos |
| Modelos tipo SmolLM2-135M | 135M | 8.192 (segun version) | Apache-2.0 | Alternativa pequena de uso comun; datos no verificados en esta ficha |

No se dispone de datos comparativos de rendimiento entre Sentinel-214M-Base y alternativas en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones conversacionales; para uso dialogado debe emplearse Sentinel-214M-Instruct.
- Riesgo alto de alucinacion: el propio autor advierte que "a menudo afirma cosas incorrectas" y desaconseja su uso para datos factuales, consejos o cualquier tarea importante.
- Solo ingles: no soporta otros idiomas.
- Contexto muy limitado (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Rendimiento bajo en tareas de razonamiento (ARC-Challenge 28,6), coherente con su tamano.
- Sesgos conocidos: no se documentan sesgos especificos, pero el dataset (FineWeb-Edu, DCLM, Cosmopedia) puede introducir sesgos propios de datos web filtrados.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial, comparticion y adaptacion con atribucion obligatoria a Sentovara y enlace a la pagina del modelo.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin historial de uso en produccion; se recomienda evaluacion exhaustiva antes de cualquier despliegue.
- Aproximadamente el 12% de los datos de entrenamiento fue generado por otros modelos de IA, lo que puede introducir artefactos sinteticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-214M-Base
- Version Instruct: https://huggingface.co/Sentovara/Sentinel-214M-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
