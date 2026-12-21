# niswanth/TextSQL-GPT-v1

## Resumen

TextSQL-GPT-v1 es un modelo de lenguaje causal decoder-only de 34,42 millones de parámetros, desarrollado por el usuario niswanth y entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) para la tarea de traducción de lenguaje natural a SQL (text-to-SQL). El modelo toma una pregunta en inglés junto con un esquema de base de datos en formato `CREATE TABLE` y genera la consulta SQL correspondiente.

A diferencia de los enfoques habituales basados en ajuste fino de modelos generalistas, este modelo emplea una arquitectura Transformer propia (`TextSQLGPT`) con 8 capas, dimensión de embedding de 512, 8 cabezas de atención y una ventana de contexto de 2.048 tokens, junto con un tokenizador Byte-Level BPE personalizado de 16.000 tokens. El entrenamiento se realizó sobre 226.145 registros de secuencias `(pregunta, esquema, sql)`.

Su relevancia es principalmente académica y experimental: demuestra que un modelo de tamaño reducido puede especializarse en una tarea estructurada concreta mediante entrenamiento desde cero, y resulta ligero y desplegable en hardware muy modesto. La licencia es MIT y el modelo está publicado en Hugging Face con pesos en safetensors y el checkpoint de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con Pre-LayerNorm (`TextSQLGPT`) |
| Parametros totales | 34.423.808 (34,42 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento; sin versiones GGUF publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (137,7 MB) y checkpoint original `model.pt` (413,2 MB) |
| Vocabulario | 16.000 tokens (Byte-Level BPE personalizado) |
| Dimension de embedding (`d_model`) | 512 |
| Capas (`n_layers`) | 8 |
| Cabezas de atencion (`n_heads`) | 8 (`head_dim` = 64) |
| Dimension feed-forward (`d_ff`) | 2.048 |
| Embeddings posicionales | aprendidos (absolutos), `[2048, 512]` |
| Embeddings atados | sí (cabeza LM compartida con embedding de entrada) |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only con Pre-LayerNorm. Cada uno de los 8 bloques aplica `LayerNorm` antes de la atención multi-cabeza causal y antes de la red feed-forward (512 → 2.048 → 512 con activación GELU), con conexiones residuales. La atención usa `F.scaled_dot_product_attention` con máscara causal (`is_causal=True`) y una proyección `qkv` fusionada (`512 → 1536`, sin sesgo). Los embeddings de token (`[16000, 512]`) y los posicionales aprendidos (`[2048, 512]`) se suman elemento a elemento. La cabeza de lenguaje está atada a la matriz de embeddings de entrada. La generación es autorregresiva token a token, recomendándose decodificación greedy (`temperature=0.0`) para SQL determinista, con parada en `<|endoftext|>` (ID 5) o al alcanzar 2.048 tokens.

El entrenamiento se realizó desde cero con inicialización aleatoria y objetivo de predicción del siguiente token con entropía cruzada. El conjunto de datos comprende 203.648 registros de entrenamiento, 11.501 de validación y 10.996 de test (226.145 en total). Se usó el optimizador AdamW (`lr = 3e-4`, `weight_decay = 0.1`, `beta1 = 0.9`, `beta2 = 0.95`), tamaño de microbatch 1 con acumulación de gradiente de 16 pasos, recorte de gradiente de 1.0 y entrenamiento en precisión mixta con `GradScaler`. El checkpoint publicado corresponde al paso global 38.007 (`phase16E`). No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de consultas SQL a partir de una pregunta en inglés y un esquema relacional en formato `CREATE TABLE`.
- Generación de texto autorregresiva condicionada mediante tokens especiales (`<|question|>`, `<|schema|>`, `<|sql|>`, `<|endoftext|>`).
- Especialización en sintaxis SQL y correspondencia entre columnas/tablas del esquema y la consulta generada.
- Decodificación determinista con greedy decoding para resultados reproducibles.
- Soporte de esquemas multilínea y con comentarios mediante la función `normalize_schema()` incluida en `inference.py`.
- No dispone de tool calling, function calling, modo de razonamiento (etiquetas think), visión, audio ni capacidades de agente multi-paso.
- Capacidad multilingüe limitada al inglés; no hay soporte documentado de otros idiomas.

## Casos de uso

- Generación de SQL en herramientas de análisis de datos: el modelo traduce preguntas de negocio en inglés a consultas SQL contra el esquema de la base de datos, con 2.048 tokens de contexto suficientes para esquemas de tamaño pequeño y medio.
- Asistentes de consulta para bases de datos internas: integrado en una interfaz de chat o CLI, permite a usuarios no técnicos obtener consultas SQL a partir de preguntas, usando greedy decoding para minimizar variabilidad.
- Prototipado educativo de text-to-SQL: al ser un modelo de 34,42 M de parámetros entrenado desde cero, sirve como referencia didáctica para estudiar arquitecturas decoder-only y pipelines de entrenamiento completos.
- Generación de consultas en pipelines de ETL y validación: el modelo puede proponer SQL que luego se valida sintácticamente y se ejecuta contra el esquema, actuando como generador de borradores en un flujo con verificación humana.
- Investigación sobre modelos especializados pequeños: útil como línea base para comparar enfoques de entrenamiento desde cero frente a ajuste fino de modelos preentrenados en tareas estructuradas.
- Despliegue en entornos con recursos muy limitados: su tamaño reducido permite ejecutarlo en CPU o en GPU de gama baja para tareas de generación de SQL en lote, sin necesidad de infraestructura de inferencia pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,14 GB para los pesos en safetensors (137,7 MB) más la memoria de activaciones y caché KV; en la práctica, menos de 1 GB en precisión de entrenamiento.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: inferencia directa con PyTorch mediante `inference.py` del repositorio GitHub; no hay versiones GGUF, ni integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextSQL-GPT-v1 | 34,42 M | 2.048 | Entrenado desde cero para text-to-SQL | MIT | Hugging Face y GitHub |
| Modelos generalistas ajustados para text-to-SQL (p. ej. variantes de 7B) | ~7.000 M | 4.096-32.768 | Ajuste fino de base preentrenada | Variable | Hugging Face |
| Modelos encoder-decoder pequeños para text-to-SQL | no disponible | no disponible | Seq2seq especializado | Variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas; la comparativa anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- Modelo entrenado desde cero con solo 34,42 M de parámetros: su capacidad de generalización a esquemas y preguntas fuera de la distribución de entrenamiento es limitada en comparación con modelos preentrenados de mayor tamaño.
- Riesgo de alucinación en nombres de tablas, columnas y sintaxis SQL cuando el esquema o la pregunta son ambiguos o complejos.
- Ventana de contexto de 2.048 tokens: los esquemas muy extensos o las preguntas con múltiples tablas pueden truncarse o degradar la calidad.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta evaluación de sesgos ni de seguridad.
- No dispone de tool calling, agentes ni modo de razonamiento; no es adecuado para tareas generales de generación de texto fuera del dominio text-to-SQL.
- La generación es autorregresiva con parada en `<|endoftext|>`; sin validación posterior, las consultas generadas pueden no ser ejecutables.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy escasa.

## Enlaces

- Hugging Face: https://huggingface.co/niswanth/TextSQL-GPT-v1
- GitHub: https://github.com/42637/text-sql-llm
