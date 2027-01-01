# SLM-Records/TriPrism__TinyLattice-10M

## Resumen

TinyLattice-10M es un modelo de lenguaje causal de tipo decoder-only con 10,36 millones de parámetros, desarrollado por SLM-Records (identificado en la model card como TriPrism) y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito declarado es experimental: explorar hasta dónde puede llegar un modelo de tamaño minúsculo entrenado desde cero, no servir como asistente conversacional.

Arquitectónicamente es un transformer convencional de 12 capas con tamaño oculto de 256, atención GQA (4 cabezas de consulta y 2 de clave-valor) con QK-norm, MLP SwiGLU, posiciones RoPE y tokenizador BPE a nivel de byte con vocabulario de 8.192 tokens y embeddings atados. La ventana de contexto es de 1.024 tokens y el único idioma declarado es el inglés.

Su relevancia es metodológica más que práctica: sirve como referencia de bajo coste para estudiar dinámicas de entrenamiento, evaluar pipelines de lm-eval o como baseline en investigación sobre modelos de menos de 100 millones de parámetros. Los propios autores advierten que los resultados en benchmarks difíciles están cerca del azar y que el texto generado es corto y poco coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), GQA con QK-norm, MLP SwiGLU, RoPE |
| Parametros totales | 10.362.624 (10,36 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Vocabulario | 8.192 tokens, BPE a nivel de byte, embeddings atados |
| Capas / tamano oculto | 12 capas / 256 |
| Cabezas de atencion | GQA: 4 query / 2 KV heads |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de 12 capas y dimensión oculta 256, con atención de tipo grouped-query (4 cabezas de consulta frente a 2 de clave-valor) y normalización QK aplicada a las consultas y claves. El bloque MLP usa SwiGLU y las posiciones se codifican con RoPE. El tokenizador es un BPE a nivel de byte con 8.192 entradas y embeddings atados entre entrada y salida, lo que reduce el recuento total de parámetros.

El entrenamiento se documenta en dos ejecuciones. La primera (etiqueta `run1-final`) se realizó desde cero en dos etapas. La segunda continuó el entrenamiento con una tasa de aprendizaje recalentada, de 6e-4 a 6e-5, sobre una mezcla filtrada de texto de interfaz de usuario, matemáticas y código, más el conjunto SciQ, con contexto de 1.024 tokens. La model card no especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; dado el tamaño y el propósito del modelo, no se declara ningún ajuste de alineación o seguridad.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto máximo de 1.024 tokens.
- Continuación de texto y generación condicionada por prompt mediante la API estándar de `transformers` (`AutoModelForCausalLM`).
- Capacidad muy limitada de razonamiento y conocimiento factual: los benchmarks sitúan el rendimiento cerca del azar en tareas complejas (ARC-Challenge, WinoGrande).
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- Sin modo de razonamiento explícito ni capacidades de visión o audio.
- Sin ajuste multilingüe: el único idioma declarado es el inglés, con sesgo hacia texto de interfaz, matemáticas y código.
- Sin ajuste de seguridad ni de instrucciones: no está diseñado para seguir órdenes de forma fiable.

## Casos de uso

- Investigación sobre escalado en modelos diminutos: sirve como baseline entrenado desde cero con 10,36 M de parámetros para comparar curvas de pérdida y comportamiento frente a modelos mayores en estudios de scaling laws de bajo coste.
- Validación de pipelines de evaluación: al ser un causal LM estándar cargable con `transformers`, permite probar integraciones de lm-eval o harnesses propios (HellaSwag, PIQA, ARC, SciQ) con un modelo cuyo tiempo de ejecución es mínimo.
- Pruebas de infraestructura de despliegue: útil para verificar endpoints compatibles con text-generation-inference y la carga de safetensors en entornos de CI sin consumir recursos de GPU.
- Enseñanza de arquitecturas transformer: sus 12 capas y dimensión 256 hacen viable inspeccionar pesos, activaciones y mecanismos de atención GQA en un modelo que cabe en memoria de CPU.
- Generación de texto de relleno o sintético a pequeña escala: para completar plantillas cortas en inglés en tareas de prueba donde no se requiere corrección factual.
- Experimentos de tokenización: el vocabulario BPE de 8.192 tokens a nivel de byte permite estudiar el efecto del tamaño de vocabulario y los embeddings atados en modelos de muy baja capacidad.
- Benchmark de cuantización y velocidad en CPU: al ser un modelo de ~10 M de parámetros, es adecuado para medir latencias de inferencia en hardware sin acelerador.

## Benchmarks y rendimiento

Evaluación zero-shot sobre conjuntos completos. HellaSwag y SWAG son las cifras originales; de PIQA a LAMBADA proceden de una ejecución completa de lm-eval. `acc_norm` está normalizado por longitud.

| Benchmark | acc | acc_norm | Azar |
|---|---:|---:|---:|
| HellaSwag | 31,9 | 34,8 | 25 |
| SWAG | 32,6 | 39,9 | 25 |
| PIQA | 57,89 | 56,42 | 50 |
| ARC-Easy | 37,46 | 35,35 | 25 |
| ARC-Challenge | 17,32 | 24,06 | 25 |
| SciQ | 61,80 | 53,10 | 25 |
| OpenBookQA | 13,80 | 27,20 | 25 |
| WinoGrande | 50,43 | — | 50 |
| LAMBADA | 19,33 (perplejidad 231) | — | — |
| ArithMark-3 (50 items) | 38,0 | — | — |

Los autores señalan que el modelo supera claramente el azar en HellaSwag, SWAG, ARC-Easy y SciQ, y se sitúa en el nivel del azar en WinoGrande y ARC-Challenge. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 41 MB solo de pesos, más activaciones y caché KV; en la práctica cabe en cualquier GPU consumer y en CPU.
- En fp16/bf16: alrededor de 21 MB de pesos.
- GPU recomendadas: no requiere GPU; funciona en CPU, y cualquier GPU consumer (incluso integradas) es suficiente. No aplica el concepto de GPU de数据中心 como A100 o H100, aunque puede ejecutarse en ellas.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en memoria de CPU.
- Opciones de despliegue: `transformers` (vía `AutoModelForCausalLM`), text-generation-inference (el modelo está etiquetado como `endpoints_compatible` y `text-generation-inference`), y cualquier runtime que cargue safetensors. No se documentan pesos GGUF ni integración con Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño, se espera una generación muy rápida en CPU y prácticamente instantánea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de transformers decoder-only de ~10 M de parámetros, pero no se han encontrado resultados de benchmarks de terceros para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyLattice-10M | 10,36 M | 1.024 | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad muy reducida: los hechos son poco fiables y las salidas largas derivan; los propios autores lo describen como no apto para uso como asistente.
- Riesgo alto de alucinación: con 10,36 M de parámetros y sin datos de entrenamiento documentados, la generación factual no es fiable.
- Sesgo lingüístico: solo inglés, con dominancia de texto de interfaz, matemáticas y código; no hay soporte multilingüe.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para tareas de contexto largo.
- Sin ajuste de seguridad ni de instrucciones: no debe usarse en aplicaciones donde la salida tenga consecuencias (atención al cliente, código en producción, decisiones automatizadas).
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo no está diseñado para producción y no se ofrece garantía de idoneidad.
- Los resultados en ARC-Challenge y WinoGrande están en el nivel del azar; cualquier métrica de razonamiento debe interpretarse con cautela.
- No se documentan cuantizaciones oficiales ni formatos GGUF; el despliegue en runtimes ligeros requeriría conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/TriPrism__TinyLattice-10M
- Repositorio referenciado en la model card: TriPrism/TinyLattice-10M (mencionado en el ejemplo de carga)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
