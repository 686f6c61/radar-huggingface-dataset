# trannhiem/TranNhiem-DeepCompression-Gemma4-26B-A4B-it

## Resumen

TranNhiem-DeepCompression-Gemma4-26B-A4B-it es una version comprimida del modelo vision-lenguaje multimodal Gemma-4-26B-A4B-it de Google, publicada por el usuario trannhiem en Hugging Face. Aplica una tecnica propia denominada Collaborative Deep Compression (CDC) que combina poda de expertos completos en las capas MoE con cuantizacion de 4 bits (NVFP4) sobre los expertos enrutados, manteniendo atencion, MLP densa, router y torre de vision en bf16. El resultado reduce el peso en disco de 49 GB a 17 GB y conserva, segun el autor, el 99,8 % del rendimiento medio del modelo original en ocho benchmarks multimodales.

El modelo base es un MoE de 30 capas decodificadoras con enrutamiento top-8 y tamano intermedio de experto 704, capaz de procesar texto, imagen y video. La compresion elimina 8 de los 128 expertos por capa (se quedan 120) sin reentrenamiento, y cuantiza los expertos restantes a NVFP4 W4A4 mediante NVIDIA ModelOpt. Es relevante porque demuestra que es posible servir modelos MoE multimodales de gran tamano en GPUs Blackwell con una huella de memoria de aproximadamente un tercio de la original y sin perdida medible de calidad.

La publicacion esta pensada para despliegue en produccion con vLLM (version 0.30.1 o superior) sobre hardware Blackwell, e incluye una publicacion hermana equivalente sobre Qwen3.6-35B-A3B. La licencia es Apache 2.0 y el repo pesa 18 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (vision-lenguaje), 30 capas decodificadoras, top-8 routing, tamano intermedio de experto 704 |
| Parametros totales | 13.672.578.112 (pesos safetensors del repo comprimido) |
| Parametros activos | no disponible (el modelo base es A4B, aproximadamente 4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; bf16 en atencion, MLP densa, router y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base Gemma-4-26B-A4B-it es un transformer MoE multimodal con 30 capas decodificadoras, enrutamiento top-8 sobre 128 expertos por capa y tamano intermedio de experto 704, que acepta entradas de texto, imagen y video. Sobre esa arquitectura, la version comprimida aplica dos pilares del pipeline CDC. El pilar A (poda de expertos multimodal) puntua cada experto por su contribucion efectiva, definida como el peso del router multiplicado por el tamano de su salida, promediado sobre los tokens enrutados a el. La calibracion usa 256 conversaciones de texto y 256 conversaciones con imagen, multi-imagen y video, porque calibrar solo con texto oculta perdidas de 3 a 5 puntos en benchmarks de imagen. Se eliminan los 8 expertos de menor puntuacion por capa, quedando 120, sin reentrenamiento.

El pilar C (cuantizacion solo de expertos) convierte los expertos enrutados a NVFP4 con pesos y activaciones de 4 bits usando NVIDIA ModelOpt; atencion, MLP densa, router y torre de vision permanecen en bf16. El autor justifica esta decision indicando que cuantizar tambien atencion y MLP densa cuesta de 2 a 4 puntos y es mas lento en batch. El pilar B (clustering de pesos con codebook) no se aplico porque requiere un kernel de tabla de busqueda que vLLM no incluye, y porque en estos expertos el clustering no superaba al simple snapping de pesos al codebook sin entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato instruct (sufijo -it del modelo base).
- Razonamiento multimodal: comprension de imagenes, multiples imagenes y video combinados con texto.
- Respuesta a preguntas sobre documentos, graficos y capturas (evaluado en ChartQA y OCRBench).
- Razonamiento visual y de conocimiento multimodal (MMMU, MMBench, MMStar, AI2D).
- Comprension de video (MVBench).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: modo thinking no confirmado en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas, fotos de producto o graficos, manteniendo la calidad del modelo original (MMBench retenido al 99,1 %) con una huella de 17 GB.
- Extraccion de datos de documentos y facturas: OCRBench se mantiene al 100,3 % respecto al original, por lo que es adecuado para pipelines de digitalizacion con imagenes de documentos.
- Analisis de graficos e informes financieros: ChartQA retenido al 98,9 %, util para responder preguntas sobre visualizaciones en herramientas de business intelligence.
- Moderacion y descripcion de contenido visual a escala: el aumento del 29 % en throughput por batch y la reduccion de memoria permiten procesar lotes grandes de imagenes en un solo nodo Blackwell.
- Analisis de video para vigilancia o medios: MVBench retenido al 100,2 %, apto para resumir o etiquetar clips en pipelines de postproduccion.
- Asistente de accesibilidad: descripcion de imagenes y video en tiempo real para usuarios con discapacidad visual, con latencia reducida al usar kernels FP4 nativos.
- Despliegue en estaciones de trabajo Blackwell: cabe en una RTX PRO 6000 Blackwell o en un DGX Spark (GB10) con 17,3 GiB de pesos en GPU, lo que habilita prototipado local sin cluster.
- Evaluacion academica de tecnicas de compresion: util como referencia reproducible de poda de expertos mas cuantizacion FP4 en modelos MoE multimodales.

## Benchmarks y rendimiento

Resultados de precision (%) medidos por el autor sobre el mismo stack de serving. La fila "Este modelo" es la puntuacion original mas el cambio medio emparejado sobre 3 semillas de calibracion de poda.

| Benchmark | Original bf16 | Este modelo | Rendimiento retenido |
|---|---|---|---|
| MMLU | 81,70 | 80,96 | 99,1 % |
| AI2D | 81,28 | 80,86 | 99,5 % |
| ChartQA | 70,80 | 70,00 | 98,9 % |
| MMBench | 90,30 | 89,48 | 99,1 % |
| MMMU | 70,67 | 71,33 | 100,9 % |
| MMStar | 66,00 | 66,24 | 100,4 % |
| OCRBench | 84,00 | 84,27 | 100,3 % |
| MVBench (video) | 56,97 | 57,10 | 100,2 % |

Cambio detallado frente al original en puntos porcentuales (emparejado item a item, media ± desviacion tipica sobre 3 semillas): MMLU −0,74 ± 0,21; AI2D −0,42 ± 0,33. El resto de la tabla detallada no esta disponible en la informacion proporcionada. El autor advierte que los valores por encima del 100 % estan dentro del ruido de evaluacion y deben interpretarse como ausencia de perdida medible.

Metricas de eficiencia declaradas por el autor: 64 % menos tamano (49 GB a 17 GB), +29 % de throughput por batch y 1,46x tokens por julio. Medidas sobre GB200.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,3 GiB de pesos en memoria GPU (frente a 48,5 GiB del base en bf16), mas overhead de KV cache y activaciones no especificado.
- GPU recomendadas: GB200 (medido por el autor), B200, y en general cualquier GPU Blackwell con tensor cores FP4.
- Cabe en GPU de consumo: si, en GeForce RTX 50-series (Blackwell) y en RTX PRO 6000 Blackwell de estacion de trabajo; el autor advierte que estas usan kernels FP4 distintos a los de B200/GB200 y su velocidad no fue probada.
- GPUs pre-Blackwell (Hopper, Ada, Ampere): no tienen tensor cores FP4; el modelo puede caer a una ruta weight-only mas lenta.
- Opciones de despliegue: vLLM >= 0.30.1 con kernel MoE NVFP4 nativo, y transformers como libreria de carga. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: +29 % de throughput por batch y 1,46x tokens por julio medidos en GB200; latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranNhiem-DeepCompression-Gemma4-26B-A4B-it | 13,67B en repo comprimido (base 26B-A4B) | no disponible | 99,8 % retenido vs base en 8 benchmarks | apache-2.0 | Hugging Face, vLLM >= 0.30.1 |
| google/gemma-4-26B-A4B-it (original bf16) | 26B totales, ~4B activos | no disponible | referencia de la tabla anterior | no disponible en la informacion | Hugging Face |
| TranNhiem-DeepCompression-Qwen3.6-35B-A3B | 35B-A3B (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face, publicacion hermana |

## Limitaciones y advertencias

- Dependencia estricta de hardware Blackwell: el formato NVFP4 W4A4 solo aprovecha kernels nativos en GPUs Blackwell; en Hopper, Ada o Ampere el rendimiento cae a una ruta weight-only mas lenta.
- Requiere vLLM >= 0.30.1; versiones anteriores degradan el rendimiento de los expertos.
- La velocidad y el soporte de kernels en GPUs Blackwell de consumo o estacion de trabajo no fueron probados por el autor; solo hay mediciones en GB200.
- La poda elimina 8 expertos por capa sin reentrenamiento: conservar 112 expertos cuesta unos 3,6 puntos en MMMU, por lo que reducir mas la huella no es gratis.
- La calibracion de la poda depende de la distribucion de datos (texto, imagen y video); dominios muy distintos pueden sufrir perdidas no medidas.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma esta sujeto a los terminos de Google, que deben verificarse por separado.
- El autor advierte que las puntuaciones por encima del 100 % estan dentro del ruido y no deben presentarse como mejoras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Gemma4-26B-A4B-it
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Publicacion hermana (Qwen3.6-35B-A3B): https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Qwen3.6-35B-A3B
- Paper "Collaborative Deep Compression for Foundation Models": enlace pendiente de publicacion segun la model card (no disponible)
- Repositorio vLLM: no disponible en la informacion proporcionada
- NVIDIA ModelOpt: no disponible en la informacion proporcionada
