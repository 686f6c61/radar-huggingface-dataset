# yuanhau/Qwen2.5-32B-Instruct-VortexQ

## Resumen

Qwen2.5-32B-Instruct-VortexQ es una compresión extrema del modelo Qwen2.5-32B-Instruct de Alibaba Qwen, publicada por el usuario yuanhau. El autor aplica una técnica propia denominada VortexQ v2 que combina una transformada de Hadamard aleatorizada por bloques de 256 elementos, cuantización vectorial de 4.096 centroides en 8 dimensiones con simetría Hadamard-8 a 1,625 bits por peso, y difusión de error GPTQ por bloques de 8 con información hessiana. El resultado es un único fichero de 6,58 GiB que reduce el peso original en BF16 (65,5 GB) en un factor aproximado de 9,5 veces.

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo denso de 32.000 millones de parámetros puede caber en una GPU de 8 GB de VRAM, lo que abre la puerta a ejecutar modelos de gran tamaño en hardware de consumo. Por otro, el formato `.vxq` v2 es propietario y no estándar: no es GGUF ni safetensors, sino un fichero mapeable en memoria con el tokenizador BPE embebido, lo que implica que solo puede cargarse con el runtime específico del autor, que no se documenta en la model card.

La información pública disponible es muy escasa: cero descargas, cero likes, sin pipeline declarado, sin licencia especificada y sin idiomas declarados. La model card se limita a describir el proceso de compresión y a indicar que se construyó con una herramienta denominada "Gemini 4 Neon", sin detallar el proceso de calibración, el dataset utilizado ni métricas de degradación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.000 millones (aproximado, según el modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-32B-Instruct soporta 131.072 tokens, pero no se confirma que se preserve tras la compresión) |
| Tipos de cuantizacion | VortexQ v2 a 1,625 bits por peso (cuantización vectorial de 8 dimensiones con 4.096 centroides + Hadamard aleatorizada por bloques de 256 + difusión de error GPTQ por bloques de 8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.vxq` v2 (fichero único mapeable en memoria con tokenizador BPE embebido) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-32B-Instruct, un transformer denso de 32.000 millones de parámetros desarrollado por Alibaba Qwen, entrenado con datos multilingües y afinado con instrucciones y preferencias humanas. La model card de esta publicación no repite esos detalles y se centra exclusivamente en el proceso de compresión. No se especifica el número de tokens de calibración, la composición del dataset de calibración ni si se aplicó algún ajuste posterior a la cuantización.

La innovación técnica es el pipeline VortexQ v2, que consta de tres etapas según la descripción del autor. Primero, una transformada de Hadamard aleatorizada por bloques de 256 elementos que rota los pesos para redistribuir la energía y facilitar la cuantización. Segundo, una cuantización vectorial en 8 dimensiones con 4.096 centroides, explotando la simetría Hadamard-8, lo que equivale a 1,625 bits por peso. Tercero, una difusión de error tipo GPTQ por bloques de 8 con información hessiana para compensar el error residual. El autor no publica el código del runtime ni los scripts de compresión, por lo que la reproducibilidad es nula con la información disponible.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen2.5-32B-Instruct, aunque no se documenta la degradación introducida por la compresión a 1,625 bits por peso.
- Generación de código y matemáticas: el modelo base destaca en estas áreas, pero no hay evaluación post-compresión.
- Soporte de tool calling y function calling: presumiblemente heredado del modelo base, sin confirmación en la model card.
- Razonamiento multi-paso y uso como agente: no documentado para esta versión comprimida.
- Capacidades multilingües: no disponibles en la model card; el modelo base soporta varios idiomas, pero no se confirma su preservación.
- Modo thinking, visión o audio: no disponible; el modelo base es solo texto.
- Tokenizador BPE embebido en el fichero `.vxq`, lo que simplifica el despliegue pero ata el uso al runtime del autor.

## Casos de uso

- Inferencia de un modelo de 32.000 millones de parámetros en GPU de consumo: el caso más evidente es ejecutar el modelo en una RTX 3060 de 12 GB o incluso en una GPU de 8 GB, algo imposible con el modelo original en BF16 (65,5 GB). Requiere el runtime VortexQ, no documentado.
- Prototipado de asistentes conversacionales en estaciones de trabajo modestas: permite probar un modelo de gran tamaño sin acceso a clústeres con A100 o H100, a costa de una calidad no verificada.
- Evaluación de técnicas de cuantización extrema: útil para investigadores que quieran medir la degradación de un modelo de 32B a 1,625 bits por peso frente a alternativas como GGUF Q2_K o AWQ de 4 bits.
- Generación de código en entornos con VRAM limitada: si la calidad se preserva, podría usarse en pipelines de CI/CD o asistentes de IDE en máquinas sin GPU de datacenter, aunque no hay benchmarks que lo respalden.
- Educación y experimentación: sirve para demostrar en entornos docentes cómo un modelo grande puede comprimirse en un fichero de 6,58 GiB y cargarse mediante mmap.
- Archivado y distribución de modelos: el formato de fichero único con tokenizador embebido facilita la distribución, aunque la falta de licencia y de runtime público limita su uso práctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones con el modelo original o con otras cuantizaciones. Tampoco se documenta la latencia ni el throughput del runtime VortexQ.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,58 GiB para los pesos, más overhead de activaciones y caché KV. El autor afirma que cabe en una GPU de 8 GB y deja unos 5 GB libres en una RTX 3060 de 12 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Cualquier GPU con al menos 8 GB de VRAM podría, en teoría, cargar los pesos.
- Cabe en GPU de consumo: sí, según el autor, en GPUs de 8 GB o más.
- Opciones de despliegue: solo el runtime VortexQ del autor, que no se documenta ni se enlaza en la model card. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.vxq` no es estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct-VortexQ | 32B (denso) | no disponible | 1,625 bpw (VortexQ v2) | no disponible | Hugging Face, runtime propietario |
| Qwen2.5-32B-Instruct (original) | 32B (denso) | 131.072 tokens | BF16 | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente soportado |
| Qwen2.5-32B-Instruct GGUF (Q2_K) | 32B (denso) | 131.072 tokens | ~2,5-3 bpw | Apache 2.0 | Hugging Face, llama.cpp/Ollama |
| Qwen2.5-32B-Instruct AWQ (4 bits) | 32B (denso) | 131.072 tokens | 4 bpw | Apache 2.0 | Hugging Face, vLLM/TGI |

La comparativa muestra que VortexQ ofrece una compresión mayor que GGUF Q2_K y AWQ, pero a costa de un formato no estándar, sin runtime público, sin licencia declarada y sin benchmarks de calidad. Las alternativas estándar son preferibles para producción salvo que el objetivo sea estrictamente minimizar VRAM y se acepte el riesgo de un ecosistema cerrado.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. El modelo base Qwen2.5-32B-Instruct es Apache 2.0, pero esta derivada no declara licencia.
- Formato propietario `.vxq` v2 sin runtime público documentado: no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Calidad no verificada: no hay benchmarks ni métricas de perplejidad que cuantifiquen la degradación a 1,625 bits por peso, un régimen extremadamente agresivo.
- Riesgo de alucinación: probablemente incrementado por la cuantización extrema, aunque no hay datos que lo confirmen.
- Idiomas soportados no declarados: no se puede garantizar el comportamiento multilingüe del modelo base.
- Contexto no confirmado: no se especifica si se preservan los 131.072 tokens del modelo base.
- Repositorio sin descargas ni likes y creado en una fecha futura (2026-12-06): indicios de que la publicación es reciente, experimental o de procedencia dudosa; conviene tratarla con cautela.
- Sin código de compresión ni de inferencia: la reproducibilidad es nula.
- La model card menciona "Gemini 4 Neon" como herramienta de construcción, un nombre no verificable que no aporta información técnica útil.

## Enlaces

- Hugging Face: https://huggingface.co/yuanhau/Qwen2.5-32B-Instruct-VortexQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
