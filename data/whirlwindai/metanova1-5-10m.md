# WhirlwindAI/MetaNova1.5-10M

## Resumen
MetaNova1.5-10M es un modelo de lenguaje causal de tipo "small language model" (SLM) desarrollado por WhirlwindAI. Con 9.468.832 parámetros (~9,47 M), se posiciona como una alternativa compacta dentro de la categoría de modelos sub-10M orientados a experimentación e inferencia en entornos con recursos muy limitados.

El modelo destaca por su arquitectura híbrida: cuatro capas que alternan bloques de atención con RoPE (RoPE base 10.000) y bloques de Gated DeltaNet (atención lineal con estado recurrente), cada uno seguido por un feed-forward SwiGLU. Se entrenó sobre 1.6384B de tokens con precisión BF16, y su ventana de contexto es de 1.024 tokens con un vocabulario de 4.096 tokens.

Su relevancia actual reside en que explora mecanismos híbridos de memoria (KV cache alternada con estado recurrente) a escala muy pequeña, lo que permite estudiar el comportamiento de arquitecturas de atención lineal sin los costes computacionales de modelos grandes. Está publicado bajo licencia Apache 2.0 y disponible en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 4 capas con atención RoPE (capas 1 y 3) y Gated DeltaNet (capas 2 y 4), feed-forward SwiGLU |
| Parametros totales | 9.468.832 (~9,47 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (publicado en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18,9 MB) |

Datos adicionales: hidden size de 384, 8 cabezas de atención, vocabulario de 4.096 tokens, `rope_base` 10.000,0, `gdn_head_dim` 64, `gdn_expand_v` 1,0 y proyección de embedding compartida entre entrada y salida.

## Arquitectura y entrenamiento
MetaNova1.5-10M emplea una arquitectura híbrida de tipo `hybrid_gated_deltanet_swiglu` con cuatro capas que alternan dos tipos de mezcla de secuencia. Las capas 1 y 3 son bloques de atención con RoPE que mantienen KV cache; las capas 2 y 4 son bloques de Gated DeltaNet, un mecanismo de atención lineal con estado recurrente. Cada mezcla va seguida de un bloque feed-forward SwiGLU. La proyección de embedding y la de salida comparten los mismos pesos, de modo que no se almacena una cabeza de salida separada, lo que contribuye a mantener el tamaño del checkpoint en 18,9 MB.

El modelo se entrenó sobre 1.6384B de tokens (checkpoint en el paso 50.000) y se publica en BF16. La model card no detalla la composición del dataset de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO. Los metadatos de Hugging Face indican `custom_code`, por lo que su carga en `transformers` requiere ejecutar código personalizado del repositorio.

## Capacidades
- Generación de texto causal en inglés (pipeline `text-generation`).
- Modelado de lenguaje autoregresivo con contexto de hasta 1.024 tokens.
- Manejo de secuencias mediante memoria híbrida: KV cache en capas de atención y estado recurrente en capas Gated DeltaNet.
- Capacidad aritmética destacable para su escala: 97,90 % en ArithMark-3.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado al inglés y a un vocabulario de 4.096 tokens.

## Casos de uso
- Experimentación con arquitecturas híbridas atención/atención lineal: el modelo sirve como banco de pruebas de bajo coste para comparar el comportamiento de Gated DeltaNet frente a atención RoPE en tareas de modelado de lenguaje.
- Prototipado rápido de pipelines de generación de texto: con un checkpoint de 18,9 MB y BF16, se puede cargar en cualquier máquina para validar código de inferencia antes de escalar a modelos mayores.
- Clasificación o scoring de secuencias cortas: su ventana de 1.024 tokens y su vocabulario reducido permiten usar el modelo para puntuar o filtrar textos breves en inglés.
- Investigación educativa sobre modelos de lenguaje: su tamaño sub-10M y su arquitectura en cuatro capas lo hacen adecuado para estudiar mecánicas internas de atención y estado recurrente.
- Evaluación comparativa de SLMs: permite reproducir y ampliar los benchmarks publicados (HellaSwag, ARC, PIQA, ArithMark-3) frente a otros modelos de ~10M.
- Generación de texto en entornos embebidos o con restricciones de memoria muy severas, donde un modelo de 18,9 MB en BF16 cabe en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento
Los resultados publicados en la model card comparan MetaNova1.5-10M con cuatro modelos de ~10M:

| Benchmark | MetaNova1.5-10M | min-spark-1.7 | PyraLM-10M | Ethoric-10M | ForgePlex-M2.1-10M |
|---|---:|---:|---:|---:|---:|
| Parámetros | 9,47M | 9,98M x4* | 9,99M | 9,97M | 9,99M |
| HellaSwag | 36,75 % | 29,65 % | 28,44 % | 28,75 % | 29,09 % |
| ARC-Easy | 33,50 % | 39,90 % | 40,36 % | 37,58 % | 36,45 % |
| ARC-Challenge | 22,44 % | 24,15 % | 24,15 % | 24,66 % | 22,87 % |
| PIQA | 59,14 % | 60,39 % | 58,32 % | 59,85 % | 59,14 % |
| ArithMark-3 | 97,90 % | 36,60 % | 57,90 % | 41,60 % | 35,50 % |

\*La model card señala "9,98M ×4" para min-spark-1.7 sin detallar el significado del multiplicador.

Según la propia model card, MetaNova1.5-10M lidera en HellaSwag y ArithMark-3 dentro del grupo, pero no en ARC-Easy, ARC-Challenge ni PIQA. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware
- VRAM estimada: el checkpoint BF16 ocupa menos de 20 MB; en la práctica, el consumo vendrá dominado por el runtime de PyTorch y las dependencias, no por los pesos.
- GPU recomendadas: el modelo cabe en cualquier GPU, incluida una GTX 1060 o incluso integradas; no requiere A100, H100 ni RTX 4090.
- Caben en consumer GPU y también en CPU sin problema; el límite real es el overhead del framework.
- Opciones de despliegue: al usar `custom_code`, la vía principal es `transformers` con `trust_remote_code=True`. No consta soporte oficial publicado para vLLM, llama.cpp, Ollama ni TGI, al no distribuirse en GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado |
|---|---:|---|---|---|
| MetaNova1.5-10M | 9,47M | 1.024 | Apache 2.0 | ArithMark-3 97,90 %; HellaSwag 36,75 % |
| min-spark-1.7 | 9,98M x4 | no disponible | no disponible | ARC-Easy 39,90 %; PIQA 60,39 % |
| PyraLM-10M | 9,99M | no disponible | no disponible | ARC-Easy 40,36 %; ArithMark-3 57,90 % |
| Ethoric-10M | 9,97M | no disponible | no disponible | ARC-Challenge 24,66 %; PIQA 59,85 % |
| ForgePlex-M2.1-10M | 9,99M | no disponible | no disponible | PIQA 59,14 %; ARC-Easy 36,45 % |

MetaNova1.5-10M se distingue por su arquitectura híbrida Gated DeltaNet y por su resultado en ArithMark-3, mientras que los competidores publican resultados superiores en ARC-Easy y PIQA. Los datos de contexto, licencia y disponibilidad de los modelos comparados no constan en la información disponible.

## Limitaciones y advertencias
- Escala muy pequeña (9,47M): la calidad general de generación es limitada y los benchmarks publicados se sitúan lejos de modelos de miles de millones de parámetros.
- Riesgo alto de alucinación y de coherencia limitada más allá de textos cortos.
- Ventana de contexto de solo 1.024 tokens, insuficiente para tareas que requieran memoria extendida.
- Vocabulario de 4.096 tokens: cobertura léxica reducida, especialmente en dominios técnicos.
- Soporte únicamente en inglés; no se documentan otros idiomas.
- Requiere `custom_code` (ejecutar código del repositorio con `trust_remote_code=True`), lo que introduce riesgo de seguridad y dependencia de la librería `transformers`.
- No se documentan técnicas de alineación (RLHF/DPO) ni medidas de mitigación de sesgos.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluación de seguridad recomienda no desplegarlo en aplicaciones sensibles sin validación adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WhirlwindAI/MetaNova1.5-10M
- min-spark-1.7: https://huggingface.co/MinimaLabs/min-spark-1.7
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
- ForgePlex-M2.1-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
