# opencompose/compose1

## Resumen

Compose1 es un modelo de lenguaje de 122,7 millones de parámetros entrenado desde cero por el autor `opencompose` siguiendo la arquitectura Llama. Su objetivo declarado es generar respuestas cortas, de una o dos frases, lo que lo sitúa en la categoría de modelos pequeños orientados a conversación breve y tareas de baja latencia. La model card advierte explícitamente de que, por su tamaño y por un presupuesto de entrenamiento reducido, produce respuestas fluidas pero frecuentemente inexactas.

El modelo emplea una arquitectura transformer tipo Llama con 12 capas, dimensión oculta de 768, 12 cabezas de atención, vocabulario de 49.152 tokens y embeddings atados. La longitud de contexto es de solo 512 tokens, un valor muy limitado en comparación con los estándares actuales, que lo restringe a interacciones cortas. El tokenizador es un BPE a nivel de bytes heredado de `HuggingFaceTB/SmolLM2-135M` (Apache-2.0), con tokens especiales en formato ChatML.

Su relevancia práctica es acotada: se trata de un experimento de entrenamiento desde cero publicado con licencia Apache-2.0 y con pesos en safetensors y GGUF (f16, Q8_0, Q4_K_M), además de un Modelfile para Ollama. Resulta útil como banco de pruebas para pipelines de despliegue ligero, para estudiar el comportamiento de modelos diminutos o para entornos con recursos muy limitados, no como modelo de producción para tareas que requieran precisión factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (12 capas, hidden 768, 12 cabezas, embeddings atados) |
| Parametros totales | 122.702.592 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | f16, GGUF Q8_0, GGUF Q4_K_M (pesos originales en fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16), GGUF (f16, Q8_0, Q4_K_M) |
| Vocabulario | 49.152 tokens (BPE a nivel de bytes, de SmolLM2-135M) |
| Formato de prompt | ChatML (`<|im_start|>user ... <|im_end|><|im_start|>assistant`) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

Compose1 es un transformer decoder-only denso con la configuración estándar de Llama: 12 capas, dimensión de modelo de 768, 12 cabezas de atención y embeddings de entrada y salida atados, lo que reduce el recuento de parámetros al aprovechar la matriz de vocabulario en ambos extremos. No incorpora mecanismos de atención lineal, decodificación especulativa ni mezcla de expertos; es una implementación convencional a pequeña escala.

El entrenamiento se realizó desde cero en dos fases. La pre-trenamiento utilizó FineWeb-Edu, Simple Wikipedia y TinyStories; el ajuste fino empleó subconjuntos de respuestas cortas de Alpaca-cleaned, Dolly-15k y Everyday-Conversations. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos figuran como no disponibles. El tokenizador se tomó prestado de SmolLM2-135M, lo que acelera la puesta en marcha pero introduce una dependencia de un vocabulario diseñado para otro modelo.

## Capacidades

- Generación de texto conversacional breve, orientada a respuestas de una o dos frases.
- Respuesta a preguntas factuales sencillas, con precisión limitada según advierte el propio autor.
- Conversación multi-turno dentro del formato ChatML, aunque restringida a 512 tokens de contexto total.
- Soporte de plantilla de chat mediante `apply_chat_template` en Transformers.
- Ejecución en llama.cpp y Ollama a través de los ficheros GGUF y el Modelfile incluidos.
- Capacidad multilingüe: únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.

## Casos de uso

- Despliegue en dispositivos de borde y entornos con RAM muy limitada: con cuantización Q4_K_M el modelo ocupa del orden de decenas de megabytes, por lo que puede ejecutarse en Raspberry Pi, móviles o contenedores mínimos para tareas de respuesta corta.
- Prototipado rápido de pipelines de chat: sirve para validar plantillas ChatML, integración con Transformers, llama.cpp u Ollama antes de migrar a un modelo mayor, gracias a su reducido tiempo de carga.
- Generación de respuestas de una frase en asistentes embebidos: adecuado para confirmaciones, saludos o respuestas de FAQ muy acotadas donde la latencia prima sobre la precisión.
- Docencia y experimentación sobre entrenamiento desde cero: al ser un modelo pequeño con arquitectura Llama estándar y pesos abiertos, permite estudiar el efecto del presupuesto de tokens y de los datasets de ajuste fino en el comportamiento final.
- Pruebas de regresión de infraestructura de inferencia: su tamaño permite ejecutar baterías de tests de servidores compatibles con TGI, endpoints o llama.cpp de forma económica y repetible.
- Generación de texto creativo muy breve (títulos, eslóganes, micro-relatos) en inglés, aceptando que la calidad factual no está garantizada y que requiere revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y el autor solo indica cualitativamente que las respuestas son fluidas pero frecuentemente inexactas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (unos 250 MB de pesos más overhead de activaciones y KV cache); en Q8_0 aproximadamente 130 MB y en Q4_K_M en torno a 70-80 MB.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 o superiores. En A100 o H100 el modelo queda infrautilizado.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers, llama.cpp, Ollama (Modelfile incluido), Text Generation Inference (el repo incluye el tag `text-generation-inference`) y endpoints compatibles según los tags del repositorio.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera latencia de milisegundos en GPU y de decenas de milisegundos por token en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Compose1 | 122,7 M | 512 | Apache-2.0 | HF, GGUF, Ollama | Entrenado desde cero, solo inglés, respuestas cortas |
| SmolLM2-135M | 135 M | 8.192 (según su model card pública) | Apache-2.0 | HF, GGUF | De donde procede el tokenizador; mayor contexto y más datos de entrenamiento |
| Qwen2.5-0.5B | 494 M | 32.768 (según su model card pública) | Apache-2.0 | HF, GGUF, Ollama | Multilingüe, mayor tamaño y contexto, mayor coste de inferencia |
| TinyLlama-1.1B | 1,1 B | 2.048 (según su model card pública) | Apache-2.0 | HF, GGUF | Mayor capacidad pero requiere más recursos |

Los datos de SmolLM2-135M, Qwen2.5-0.5B y TinyLlama-1.1B provienen de sus model cards públicas y no de una evaluación comparativa realizada aquí; no se dispone de benchmarks de Compose1 para contrastar rendimiento de forma empírica.

## Limitaciones y advertencias

- Precisión factual muy limitada: el autor advierte de que las respuestas son fluidas pero frecuentemente incorrectas, con riesgo alto de alucinación.
- Contexto de solo 512 tokens, insuficiente para documentos largos, conversaciones extensas o razonamiento multi-paso.
- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Sesgos potenciales heredados de FineWeb-Edu, Wikipedia, TinyStories, Alpaca-cleaned, Dolly-15k y Everyday-Conversations; no se documenta ninguna mitigación.
- La licencia del modelo es Apache-2.0, pero la model card recomienda revisar las licencias de los datasets de entrenamiento antes de un uso comercial, ya que algunas fuentes pueden imponer restricciones adicionales.
- No se documentan evaluaciones de seguridad, filtros de contenido ni técnicas de alineación (RLHF/DPO); no es adecuado para aplicaciones sensibles sin capas adicionales de control.
- El tokenizador procede de otro modelo, lo que puede provocar ineficiencias o comportamientos atípicos en la tokenización de ciertos textos.
- No soporta tool calling, agentes ni multimodalidad, por lo que no debe emplearse en arquitecturas que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencompose/compose1
- Demo interactiva: https://opencompose-trycompose1.static.hf.space
- Tokenizador de origen (SmolLM2-135M): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset Everyday-Conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
