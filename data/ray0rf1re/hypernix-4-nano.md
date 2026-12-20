# ray0rf1re/hyperNix.4-nano

## Resumen

hyperNix.4-nano es un modelo de lenguaje de 3,48 millones de parámetros (3.481.172, con embeddings atados) desarrollado por el usuario ray0rf1re y publicado en Hugging Face. Se trata de un fine-tuning de conversación del modelo base ray0rf1re/hyperNix.4-nano-core, entrenado sobre 100,0 millones de tokens con la librería propia `hypernix`, que implementa la arquitectura experimental HyperNix0xV3. No es un transformer convencional: sustituye la atención completa por dos mecanismos propios, Tidepool y Keel, con el objetivo de reducir el coste computacional por consulta de O(T) a O(window + T/chunk).

El modelo está pensado como un experimento de arquitectura y de entrenamiento desde cero (from-scratch) en hardware muy limitado: una única NVIDIA GTX 1080 de 8 GB, con pesos y entrenamiento en fp32 sin precisión mixta, durante 5 días y 6 horas. Su contexto es de 1664 tokens, el vocabulario de 8192 tokens BPE a nivel de byte y el idioma soportado es únicamente inglés. La relevancia actual es principalmente metodológica: documenta de forma transparente una arquitectura alternativa de atención con estado recurrente por bloques y un optimizador propio (PressureCookerV7), además de publicar muestras sin editar que evidencian sus limitaciones reales.

La licencia es "other" (no estándar) y la model card no detalla sus términos, lo que supone una barrera importante para uso comercial. Con 374 descargas y 0 likes en el momento de la consulta, se trata de un modelo de investigación de nicho, no de un candidato para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (experimental): 4 bloques de Tidepool -> Keel -> SwiGLU con residuales con compuerta |
| Parametros totales | 3.481.172 (3,48 M), embeddings atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1664 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | safetensors (model.safetensors) + tokenizer.json; requiere la libreria `hypernix`, no `transformers` |
| Dimension de modelo (d_model) | 192 |
| Dimension FFN (d_ff) | 512 |
| Cabezas de atencion | 4 query / 2 KV (head_dim 48), RoPE theta 10000 |
| Ventana Tidepool | Ventana exacta de 128 tokens, chunk de resumen de 64 |
| Estado Keel | 8 slots x 64 dimensiones, reescritos una vez por chunk |
| Vocabulario | 8192 BPE a nivel de byte; especiales `<\|endoftext\|>`, `<\|im_start\|>`, `<\|im_end\|>` |
| Precision de entrenamiento | fp32 (sin precision mixta) |
| Optimizador | PressureCookerV7 (preset balanced, momento en fp32) |
| Perdida final en held-out | 4.172 (perplejidad 64,8) |
| Tamano del repo | 0,0 GB (redondeado en metadatos del Hub) |

## Arquitectura y entrenamiento

HyperNix0xV3 reemplaza la atención completa por dos capas que se reparten su función. Tidepool attention hace que cada consulta atienda, en un único softmax, a los últimos 128 tokens de forma exacta (claves con RoPE) y a un resumen obtenido por salience pooling por cada chunk completo de 64 tokens más atrás; el coste por consulta crece con `window + T/chunk` en lugar de con T. Keel state mantiene 8 slots latentes persistentes a lo largo de la secuencia: los tokens los leen mediante cross-attention y, al final de cada chunk, los slots se reescriben mediante una compuerta aprendida. La recurrencia se ejecuta una vez por chunk, de modo que el entrenamiento es paralelo dentro de cada chunk. Cada bloque sigue el orden RMSNorm -> Tidepool -> RMSNorm -> Keel -> RMSNorm -> SwiGLU con residuales con compuerta. El entrenamiento enruta Tidepool a través de una llamada fusionada a `scaled_dot_product_attention` que se verificó numéricamente contra la implementación de referencia (salidas idénticas con los mismos pesos). La documentación upstream de la arquitectura no afirma que supere al diseño V2, y este modelo no pone a prueba esa afirmación.

El fine-tuning de conversación consumió 100,0 millones de tokens en total, todos transmitidos en streaming y con presupuesto duro de tokens por fuente: 60,0 M de smoltalk2 (subconjuntos ingleses `no_think`, formato ChatML, pérdida solo en tokens del asistente), 25,9 M de fineweb-edu (`sample-10BT`), 9,6 M de Stack v3 en Python y 3,2 M en Shell (solo shards parquet, sin script de carga, con ficheros vendorizados, minificados y duplicados descartados), 0,7 M de AO3-2020 (fan fiction, con limpieza extra de HTML, URL y espacios) y 0,5 M de Nemotron-Pretraining-SFT-v1 (carpetas General, Code y Math intercaladas). Las filas de replay reutilizan las fuentes de preentrenamiento en sus proporciones originales y rebarajadas. El procedimiento usó una sola GTX 1080 de 8 GB (Pascal), secuencia de 1664 tokens con documentos empaquetados y separados por `<\|endoftext\|>`, 212.992 tokens por paso de optimizador, 438 pasos, LR máximo 0,0006 con warmup, meseta y enfriamiento coseno hasta 6e-05, weight decay 0,1 en matrices (no en embeddings, normas ni compuertas), recorte de norma de gradiente 0,65, pérdida de entropía cruzada next-token solo en tokens del asistente y semilla 1338.

## Capacidades

- Generación de texto en inglés en formato de chat con las etiquetas especiales `<\|im_start\|>` y `<\|im_end\|>`.
- Conversación de un solo turno o multiturno dentro de la ventana de 1664 tokens, con pérdida entrenada únicamente en los tokens del asistente.
- Capacidad incipiente de generación de código (Python y Shell estuvieron presentes en el mezcla de entrenamiento con 12,8 M de tokens combinados), aunque las muestras publicadas muestran código sintácticamente roto.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está entrenado y etiquetado solo para inglés.
- No dispone de modo de razonamiento (thinking), visión, audio ni otras modalidades.
- La inferencia no implementa caché KV: `generate` recalcula la secuencia completa en cada paso, lo que la model card considera aceptable por el tamaño del modelo.

## Casos de uso

- Investigación sobre arquitecturas de atención eficiente: el modelo sirve como banco de pruebas reproducible de Tidepool y Keel, con código de carga y entrenamiento documentado, para medir si el coste O(window + T/chunk) se traduce en ventajas reales frente a atención completa en secuencias cortas.
- Estudio de entrenamiento en hardware de gama baja: reproduce un pipeline completo (preentrenamiento + SFT con replay) en una GTX 1080 de 8 GB, útil para docencia y para validar optimizadores propios como PressureCookerV7.
- Evaluación de olvido catastrófico: la mezcla de SFT con replay de datos de preentrenamiento en proporciones originales permite analizar empíricamente hasta qué punto el replay mitiga el olvido en modelos pequeños.
- Generación de texto experimental en entornos sin GPU: con 3,48 M de parámetros y pesos fp32, el modelo cabe en cualquier CPU y en memoria de móvil, por lo que puede usarse en demos educativas de inferencia local sin requisitos de aceleración.
- Análisis de calidad de datos y tokenizadores: el vocabulario BPE de 8192 tokens a nivel de byte y el empaquetado con `<\|endoftext\|>` permiten estudiar el efecto de vocabularios pequeños en modelos de escala reducida.
- Referencia para evaluación de alucinación y coherencia: las muestras sin editar publicadas (salidas repetitivas e incoherentes a temperatura 0,7) lo convierten en un caso de estudio útil sobre los límites de la escala de 3,5 M de parámetros y sobre cómo documentar fallos de forma honesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo de calidad es la pérdida final en held-out: 4,172, con perplejidad 64,8, medida sobre bloques reservados de la mezcla de entrenamiento. No se reportan MMLU, HumanEval, GSM8K ni ninguna otra métrica estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 para los pesos (3,48 M de parámetros x 4 bytes ≈ 14 MB), más el estado de activaciones de la secuencia de 1664 tokens; el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna específica; el entrenamiento se realizó en una NVIDIA GTX 1080 de 8 GB (Pascal). Para inferencia basta con cualquier GPU con soporte de PyTorch o directamente CPU.
- Cabe en GPU consumer: sí, en todas las generaciones actuales y en tarjetas antiguas de 2 GB o menos.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI, llama.cpp ni Ollama. Requiere la librería `hypernix` (clase `HyperNix0xV3Model`), `tokenizers` y `safetensors`, cargando `config.json`, `model.safetensors` y `tokenizer.json` desde el snapshot del Hub.
- Latencia y throughput: no disponibles. La model card advierte de que `generate` recalcula la secuencia completa en cada paso al no existir caché KV, por lo que la latencia crece de forma cuadrática con la longitud generada.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. A modo de referencia estructural, se contrasta con modelos de escala cercana de la familia SmolLM, que sirven como punto de comparación por tamaño y propósito divulgativo:

| Modelo | Parametros | Contexto | Libreria | Licencia | Idiomas |
|---|---|---|---|---|---|
| hyperNix.4-nano | 3,48 M | 1664 | hypernix (propia) | other | en |
| SmolLM-135M | 135 M | 2048 | transformers | Apache 2.0 | en (principalmente) |
| SmolLM2-135M | 135 M | 8192 | transformers | Apache 2.0 | en (principalmente) |
| Qwen2.5-0.5B | 0,49 B | 32768 | transformers | Apache 2.0 | multilingue |

Los datos de los modelos de comparación provienen de conocimiento general y no de la información proporcionada en esta ficha; no se dispone de resultados de benchmarks del modelo evaluado para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Escala muy reducida: con 3,48 M de parámetros y 100 M de tokens de SFT, las muestras sin editar publicadas por el propio autor muestran degeneración, repetición de frases y código inválido, incluso a temperatura 0,7.
- Sesgos conocidos: no documentados; el entrenamiento incluye fineweb-edu, AO3-2020 (fan fiction) y código, por lo que puede heredar sesgos de esas fuentes, pero no hay análisis publicado.
- Riesgo de alucinación: alto y esperable por la escala; el modelo no tiene mecanismos de verificación ni de razonamiento multi-paso.
- Limitaciones de contexto e idioma: contexto de solo 1664 tokens y soporte exclusivo de inglés; no hay evaluación multilingüe.
- Restricciones de licencia: la licencia es "other" y la model card no especifica términos, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- Arquitectura experimental: la documentación upstream de HyperNix0xV3 no afirma que supere al diseño V2, y este modelo no evalúa esa afirmación; no debe asumirse superioridad frente a transformers estándar.
- Sin caché KV: la generación recalcula la secuencia completa en cada paso, lo que limita el throughput en producción.
- Ecosistema limitado: no funciona con `transformers`, vLLM, TGI, llama.cpp ni Ollama; depende de la librería `hypernix` del autor, lo que añade riesgo de mantenimiento.
- Sin cuantizaciones publicadas: no hay GGUF ni variantes int8/int4, aunque el tamaño en fp32 es ya muy pequeño.
- Metadatos incompletos: el tamaño del repo figura como 0,0 GB en el Hub y no se detallan términos de licencia ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Banner del proyecto: https://huggingface.co/spaces/ray0rf1re/HyperNix
