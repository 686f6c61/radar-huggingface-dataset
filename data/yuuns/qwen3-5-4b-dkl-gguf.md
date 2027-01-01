# yuuns/Qwen3.5-4B-DKL-GGUF

## Resumen

Qwen3.5-4B-DKL-GGUF es una cuantización GGUF del modelo base Qwen/Qwen3.5-4B publicada por el usuario yuuns el 1 de enero de 2027. El modelo está pensado para su uso con llama.cpp y se ha generado con una técnica de cuantización guiada por delta-KL (DKL), un método que optimiza la asignación de bits por tensor midiendo el impacto real de cada tensor en la divergencia de la distribución de salida frente al modelo de referencia en BF16.

La cuantización resultante ocupa 2,40 GB (2.289,52 MiB) y alcanza un error de divergencia media de KLD de 0,030858 frente a la referencia BF16, con un 90,656 % de coincidencia en el token Top-1. Según la model card, este resultado supera al cuantizado de referencia unsloth/UD-Q3_K_XL (2,44 GB, KLD de 0,052190, Top-1 del 88,971 %) en 64 chunks de WikiText-2, lo que lo convierte en una opción relevante para ejecutar el modelo en hardware con poca VRAM manteniendo una calidad cercana al peso original.

El modelo base es un Qwen3.5-4B de 4.205.751.296 parámetros (4,21 mil millones) con formato conversacional, orientado a ejecución local y a entornos con hardware modesto. No se dispone de información sobre licencia, idiomas, arquitectura interna ni datos de entrenamiento del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (DKL, tamaño objetivo 2300M) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible) |
| Tamaño del repositorio | 2,4 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Método de cuantización | llama.cpp (commit 6ea86e8), imatrix Bartowski v6 (583 chunks), solver de delta-KL medido (`--dkl-probe`) sobre 201 tensores |
| Referencia de calibración | WikiText-2, 64 chunks, `-c 512`, PPL BF16 = 9,3833 ± 0,19738 |
| Fecha de creación | 2027-01-01 |
| Fecha de actualización | 2027-01-01 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Qwen/Qwen3.5-4B en la información proporcionada. La model card indica que la conversión a GGUF se realizó con `--no-nextn` y tensores GDN fusionados, lo que sugiere una arquitectura con mecanismos de atención o capas de tipo Gated Delta Network, aunque no se especifica el número de capas, cabezas de atención ni dimensión de los embeddings.

El proceso de cuantización emplea una matriz de calibración imatrix de Bartowski versión 6 con 583 chunks y un solver de delta-KL medido sobre 201 tensores, con un tamaño objetivo de 2300 MiB. Este método asigna presupuesto de bits por tensor en función de su contribución medida a la divergencia KL respecto al modelo BF16 en el conjunto de evaluación WikiText-2. No se indica nada sobre datos de entrenamiento, RLHF, DPO ni lenguajes de programación ni idiomas soportados.

## Capacidades

- Generación de texto conversacional: el pipeline se clasifica como conversacional, aunque no se detalla el formato de chat.
- Ejecución local mediante llama.cpp: el formato GGUF y la integración con llama.cpp permiten inferencia en CPU y GPU con librerías compatibles.
- Compatible con endpoints: el tag `endpoints_compatible` indica aptitud para despliegue en servicios de inferencia compatibles.
- Capacidades de razonamiento, código, matemáticas, visión, audio y tool calling: no disponibles en la información proporcionada.
- Soporte de agentes y reasoning multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial de thinking mode: no disponible.

## Casos de uso

- Ejecución local en portátiles y equipos de sobremesa: con 2,40 GB de pesos en GGUF, el modelo cabe en cuantizaciones de 8 GB de VRAM o incluso en inferencia parcialmente en CPU, lo que permite un asistente conversacional offline.
- Integración en llama.cpp y Ollama: el formato GGUF directamente consumible por llama.cpp (commit 6ea86e8 y posteriores) facilita el despliegue mediante servidor de inferencia local o como backend de aplicaciones de escritorio.
- Evaluación de técnicas de cuantización: el benchmark de KLD frente a unsloth/UD-Q3_K_XL lo convierte en un caso de estudio para comparar métodos DKL frente a cuantizaciones uniformes en modelos de ~4B.
- Prototipado rápido de aplicaciones conversacionales: al tratarse de un modelo conversacional de 4B, es adecuado para validar prompts, formatos de chat y flujos de diálogo en un entorno de desarrollo de bajo coste antes de escalar a modelos mayores.
- Fine-tuning o adaptación sobre GGUF: el modelo cuantizado puede servir como punto de partida para pruebas de LoRA o adaptación de bajo rango, aunque la cuantización impone restricciones en la precisión.
- Servicio de inferencia en entornos con pocos recursos: mediante endpoints compatibles (tag `endpoints_compatible`), puede desplegarse en contenedores con límites de memoria de 4-6 GB.
- Educación y demostraciones en investigación: el bajo coste de ejecución lo hace idóneo para talleres y pruebas reproduciibles de modelos de 4B en GPUs de consumo.

## Benchmarks y rendimiento

La model card incluye un benchmark de divergencia KLD en WikiText-2 (64 chunks, `-c 512`) frente a la referencia BF16 con PPL de 9,3833 ± 0,19738:

| Modelo | Tamaño | Mean KLD | 99,9 % KLD | Median KLD | Same Top-1 |
|---|---|---|---|---|---|
| Qwen3.5-4B-V4-DKL-2.30GB | 2.289,52 MiB (2,40 GB) | 0,030858 ± 0,000855 | 0,711010 | 0,018716 | 90,656 ± 0,228 % |
| unsloth/UD-Q3_K_XL (baseline) | 2.324 MiB (2,44 GB) | 0,052190 ± 0,001129 | 1,539623 | 0,028386 | 88,971 ± 0,245 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 2,40 GB; para cargar el modelo completo en GPU se recomienda reservar entre 3 y 4 GB de VRAM si se usa `-ngl` completo y se dejan capas en CPU según la cuantización y el backend.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo íntegramente en GPU. Para despliegue en servidor, A100, H100 y L4 son compatibles aunque excesivas para un 4B.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 3050 (8 GB) y GPUs de 6 GB o superiores; también puede ejecutarse parcialmente en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (commit 6ea86e8 o posterior), Ollama (si el modelo se importa como GGUF), servidores compatibles con GGUF y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Mean KLD (WikiText-2) | Same Top-1 | Formato | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-DKL-GGUF (este modelo) | 2,40 GB | 0,030858 | 90,656 % | GGUF | no disponible |
| unsloth/UD-Q3_K_XL (Qwen3.5-4B) | 2,44 GB | 0,052190 | 88,971 % | GGUF | no disponible |
| Otros cuantizados GGUF de Qwen3.5-4B | no disponible | no disponible | no disponible | GGUF | no disponible |

Comparativa con modelos de otros desarrolladores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: el 99,9 % KLD de 0,711010 indica colas de divergencia no despreciables respecto al BF16.
- Las capacidades del modelo base (idiomas, tool calling, contexto, licencia) no están documentadas en la ficha consultada, por lo que no se puede confirmar su idoneidad para producción sin verificar la model card de Qwen/Qwen3.5-4B.
- Licencia: no disponible; se debe comprobar la licencia del modelo base antes de cualquier uso comercial.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible.
- La cuantización se ha calibrado con WikiText-2 en inglés; el comportamiento en otros idiomas o dominios (código, matemáticas) no está verificado.
- El autor tiene 0 descargas y 0 likes en el momento de la consulta; se recomienda validar la reproducibilidad del proceso de cuantización antes de adoptarlo en producción.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/yuuns/Qwen3.5-4B-DKL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp (commit citado 6ea86e8): https://github.com/ggml-org/llama.cpp
- Modelo de referencia para comparación: https://huggingface.co/unsloth (repositorio de cuantizaciones UD-Q3_K_XL)
