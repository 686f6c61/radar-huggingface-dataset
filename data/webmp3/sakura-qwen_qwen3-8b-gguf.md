# webmp3/Sakura-Qwen_Qwen3-8B-GGUF

## Resumen

Sakura-Qwen_Qwen3-8B-GGUF es una cuantización comunitaria en formato GGUF del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario webmp3 bajo el paraguas del proyecto Sakura. No se trata de un modelo nuevo ni de un fine-tuning, sino de una reempaquetadura de pesos ya cuantizados: parte del GGUF BF16 de bartowski y lo recuantiza con llama.cpp aplicando una importance matrix (imatrix) calculada sobre un texto de calibración fijo. El resultado son cuatro ficheros que van de 3,3 GB (Q2_K) a 5,9 GB (Q5_K_M), pensados para ejecución local en CPU o GPU de gama media.

El modelo hereda la arquitectura qwen3 del original, con 8.190.735.360 parámetros totales según los safetensors del modelo base, y conserva la licencia Apache 2.0. Su relevancia es práctica: permite desplegar Qwen3-8B en hardware modesto con una degradación medible y documentada respecto al BF16 de origen, algo poco habitual en cuantizaciones comunitarias, que rara vez publican métricas de perplejidad y divergencia KL.

La ficha se centra en lo que el autor documenta: tamaños, hashes, método de cuantización y desviación medida. Cualquier capacidad funcional procede del modelo base Qwen3-8B, no de esta publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (transformer denso, modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 8192) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | en, zh (declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuatro ficheros, uno por cuantizacion) |

## Arquitectura y entrenamiento

Esta publicación no entrena nada: es una recuantización de un GGUF existente. El autor parte del fichero Qwen_Qwen3-8B-bf16.gguf del repositorio bartowski/Qwen_Qwen3-8B-GGUF, fijado al commit 0b69f75b7472688e6808490aa2b85efdb81b5ce7 con SHA-256 3eaf8da180bdfef9b16b22c4a9460872e8dcaaf315ee7e29413c9f8baa5fe6b8, y lo procesa con las herramientas estándar de llama.cpp. La arquitectura subyacente es la del Qwen3-8B original, un transformer denso de unos 8,19 mil millones de parámetros; los detalles de composición del dataset de preentrenamiento, número de tokens y fases de RLHF o DPO corresponden al modelo base y no se documentan en esta model card.

La innovación técnica está en el método de cuantización. Se calculó una importance matrix con llama-imatrix a partir de un texto de calibración fijo denominado hfqa-original-calibration-v2 (6144 bytes con texto en inglés, alemán y chino, código y formatos de datos, de dominio público, en 11 fragmentos de 128 tokens), y se aplicó con llama-quantize --imatrix. El autor advierte de que el texto de calibración es corto y no reclama mejoras de calidad sin benchmark que las respalde. Además, señala que llama.cpp mantiene algunos tensores (por ejemplo, los pesos de normalización) en mayor precisión, de modo que no todos los tensores se almacenan en el tipo nominal de la cuantización.

## Capacidades

Las capacidades funcionales son las del Qwen3-8B original; esta publicación solo cambia la precisión de los pesos. A partir de lo declarado en la model card y del modelo base:

- Generación de texto conversacional en inglés y chino, los dos idiomas declarados.
- Razonamiento y matemáticas: heredados del modelo base, sin benchmarks publicados en esta ficha.
- Generación de código: el texto de calibración incluye código, pero el autor no publica ninguna puntuación de benchmark de código.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere uso a través de APIs compatibles con OpenAI mediante llama-server.
- Ejecución local con llama.cpp, LM Studio y Ollama, siempre que la versión incluya soporte para la arquitectura qwen3.
- Tool calling, modo thinking, agentes multi-paso y capacidades multimodales: no documentados en la información proporcionada para esta publicación.

## Casos de uso

- Asistente conversacional local en inglés o chino: con el fichero Q4_K_M (5,0 GB) se puede servir un chat multi-turno en un portátil con GPU de 8 GB o incluso en CPU, usando llama-server con la API compatible con OpenAI en /v1.
- Prototipado de aplicaciones sobre API compatible con OpenAI: llama-server expone http://127.0.0.1:8080/v1, lo que permite apuntar clientes existentes al modelo local sin cambiar el código de integración.
- Despliegue en entornos con VRAM limitada: Q2_K (3,3 GB) y Q3_K_M (4,1 GB) permiten ejecutar un modelo de 8B en GPUs de 4 a 6 GB, aceptando la pérdida de fidelidad documentada (ratio de perplejidad 1,3826 en Q2_K frente al BF16).
- Evaluación de cuantizaciones en pipelines de investigación: las métricas publicadas (perplejidad, KL y coincidencia de token top) permiten comparar el efecto de la imatrix y de cada nivel de cuantización sobre un mismo texto de referencia.
- Procesamiento de texto en chino: el autor mide la desviación también sobre Hongloumeng, de modo que el modelo es adecuado para tareas de procesamiento de lenguaje natural en chino cuando se busca un compromiso entre tamaño y fidelidad.
- Experimentación educativa con cuantización GGUF: los hashes, el texto de calibración y los comandos de verificación documentados permiten reproducir el proceso y estudiar cómo afecta la imatrix a la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor lo indica expresamente: no reclama puntuaciones de código, perplejidad ni calidad salvo los valores medidos que lista. Lo que sí publica es la desviación respecto al BF16 de origen, medida con llama-perplexity estándar sobre dos textos de dominio público no usados en la calibración (Pride and Prejudice en inglés y Hongloumeng en chino, 4 ventanas de 512 tokens). El BF16 de origen tiene una perplejidad de 8,590 sobre ese texto.

| Cuantizacion | Perplejidad | Ratio frente al origen | Divergencia KL media | Mismo token top |
|---|---:|---:|---:|---:|
| Q2_K | 11,877 | 1,3826 ± 0,0528 | 0,35194 | 74,51 % |
| Q3_K_M | 10,352 | 1,2051 ± 0,0316 | 0,14697 | 84,02 % |
| Q4_K_M | 8,804 | 1,0249 ± 0,0150 | 0,04487 | 90,39 % |
| Q5_K_M | 8,678 | 1,0101 ± 0,0093 | 0,01966 | 93,14 % |

Estos números describen únicamente la concordancia con el origen sobre ese texto; no son benchmarks de tarea y no dicen nada sobre otros idiomas o tareas, tal como advierte el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el contexto y el overhead de llama.cpp. Q2_K ronda 3,5-4 GB, Q3_K_M 4,5-5 GB, Q4_K_M 5,5-6 GB y Q5_K_M 6,5-7 GB en configuraciones típicas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones mayores; A100 o H100 no son necesarias para un modelo de 8B y solo aportarían throughput.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs de 8 GB o más; Q2_K y Q3_K_M pueden caber en 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio y Ollama, siempre con una versión cuyo llama.cpp incluya soporte para la arquitectura qwen3. El autor indica que no ha probado LM Studio ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-Qwen_Qwen3-8B-GGUF (esta publicacion) | 8,19 B | no disponible | GGUF Q2_K a Q5_K_M | apache-2.0 | Cuantizacion con imatrix y metricas de desviacion publicadas |
| bartowski/Qwen_Qwen3-8B-GGUF | 8,19 B | no disponible | GGUF (incluye BF16) | apache-2.0 | Origen de esta recuantizacion; sin metricas de desviacion en la informacion disponible |
| Qwen/Qwen3-8B | 8,19 B | no disponible | safetensors (BF16) | apache-2.0 | Modelo original; requiere mas VRAM (16,4 GB en BF16) |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de perplejidad y KL ya mostradas, que solo comparan cada cuantización con el BF16 de origen.

## Limitaciones y advertencias

- No es una publicación oficial de Qwen: es una cuantización comunitaria independiente y los autores originales conservan su licencia y atribución.
- La calibración de la imatrix usa solo 6144 bytes de texto; el autor no reclama mejora de calidad sin benchmark y advierte de que el texto es corto.
- Q2_K presenta una degradación notable: ratio de perplejidad 1,3826, KL 0,35194 y solo 74,51 % de coincidencia en el token top. No es recomendable para tareas sensibles a la fidelidad.
- Las métricas publicadas se limitan a dos textos (inglés y chino) y no cubren código, matemáticas ni otros idiomas.
- Idiomas declarados: solo inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: propios del modelo base Qwen3-8B; no se documentan análisis específicos en esta publicación.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución a Qwen y a los autores de la cuantización intermedia.
- Dependencia de la versión de llama.cpp: hace falta una build que soporte la arquitectura qwen3; LM Studio y Ollama no han sido probados por el autor.
- El contexto máximo real no se documenta en esta ficha; el ejemplo de llama-server usa -c 8192, que no debe confundirse con el máximo del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen_Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GGUF de origen (bartowski): https://huggingface.co/bartowski/Qwen_Qwen3-8B-GGUF
- Model card del origen en el commit fijado: https://huggingface.co/bartowski/Qwen_Qwen3-8B-GGUF/blob/0b69f75b7472688e6808490aa2b85efdb81b5ce7/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
