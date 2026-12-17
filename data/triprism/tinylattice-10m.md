# TriPrism/TinyLattice-10M

## Resumen
TinyLattice-10M es un transformer decoder-only de 10,36 millones de parametros entrenado desde cero por TriPrism. Se trata de un experimento de investigacion cuyo objetivo explicito es medir hasta donde puede llegar un modelo de capacidad minima, no de un asistente utilizable en produccion. Su arquitectura es convencional (12 capas, hidden size 256, atencion GQA con 4 cabezas de query y 2 de KV, QK-norm, MLP SwiGLU, RoPE) con un tokenizador byte-level BPE de 8.192 tokens y embeddings atados.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y solo soporta ingles. Su relevancia es metodologica: sirve como linea base de escala minima para estudiar leyes de escalado, coste de entrenamiento y comportamiento emergente, y como banco de pruebas barato para pipelines de evaluacion o para validar infraestructura de inferencia (transformers, TGI, endpoints compatibles) sin coste de GPU apreciable.

La model card advierte de forma explicita de que no es un asistente: los textos generados son cortos y poco coherentes, y en los benchmarks mas duros los resultados se acercan al azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) |
| Parametros totales | 10.362.624 (10,36 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; al ser 10 M, la cuantizacion es innecesaria en la practica) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 12 capas, hidden size 256, atencion GQA con 4 query heads y 2 KV heads, QK-norm, MLP SwiGLU, posiciones RoPE, tokenizador byte-level BPE con vocabulario de 8.192 tokens y embeddings atados (tied embeddings).

## Arquitectura y entrenamiento
El modelo sigue el diseno estandar de un transformer decoder-only causal con las optimizaciones habituales de modelos pequenos: GQA para reducir el coste de KV cache, QK-norm para estabilizar el entrenamiento, SwiGLU en el MLP y RoPE para la codificacion posicional. Con 12 capas y 256 dimensiones ocultas, el presupuesto de parametros se reparte entre atencion, MLP y embeddings atados de 8.192 x 256.

El entrenamiento se realizo en dos ejecuciones documentadas en la model card. La Run 1 (etiqueta `run1-final`) se hizo desde cero en dos etapas. La Run 2 consistio en un entrenamiento continuado con un re-warm del learning rate (de 6e-4 a 6e-5) sobre una mezcla filtrada de texto de UI, matematicas y codigo, mas el dataset SciQ, con contexto de 1024 tokens. No se indica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; la model card senala que no hay ajuste de seguridad.

## Capacidades
- Generacion de texto causal en ingles, con salidas cortas y coherencia limitada.
- Continuacion de prompts y completado de texto a nivel de token.
- Capacidad muy debil de razonamiento y matematicas: en ArithMark-3 (50 items) obtiene 38,0, y en los benchmarks de sentido comun se queda cerca del azar en varios casos.
- No dispone de tool calling, function calling ni soporte de agentes.
- Sin capacidades multimodales (ni vision ni audio).
- Sin modo de razonamiento explicito ni etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso
- Linea base de investigacion en leyes de escalado: entrenar y evaluar un modelo de 10 M permite comparar curvas de perdida frente a modelos de 100 M o 1 B con un coste de computo minimo.
- Validacion de pipelines de evaluacion: sirve para probar arneses de lm-eval, scripts de generacion y metricas de perplejidad sin consumir GPU.
- Pruebas de integracion de infraestructura de despliegue: al caber en CPU, permite verificar endpoints compatibles con text-generation-inference, transformers y servidores ligeros antes de pasar a modelos grandes.
- Educacion y docencia: es un caso practico para explicar tokenizacion BPE, GQA, RoPE y embeddings atados con un modelo que se carga en memoria en milisegundos.
- Generacion de texto de relleno o placeholders: en tareas de simulacion donde se necesita texto sintetico en ingles sin requisitos de calidad, el modelo produce continuaciones rapidas y deterministas con temperatura baja.
- Experimentos de destilacion o inicializacion: puede usarse como inicializacion o comparativa en estudios de poda, cuantizacion extrema o destilacion desde modelos mayores.
- Filtrado y clasificacion aproximada por perplejidad: util para prototipar scoring de frases en ingles con un coste despreciable, aunque con precision limitada.

## Benchmarks y rendimiento
Resultados zero-shot sobre conjuntos completos, segun la model card. `acc_norm` es la exactitud normalizada por longitud.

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
| LAMBADA | 19,33 (ppl 231) | — | — |
| ArithMark-3 (50 items) | 38,0 | — | — |

El modelo supera claramente el azar en HellaSwag, SWAG, ARC-Easy y SciQ, y se situa en el nivel del azar en WinoGrande y ARC-Challenge. La perplejidad de 231 en LAMBADA refleja la capacidad muy limitada del modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 21 MB en fp32 (10,36 M x 4 bytes) mas la KV cache, que con 1024 tokens de contexto, 12 capas y 2 KV heads de 128 dimensiones es del orden de unos pocos MB. En la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en todas, con un consumo de memoria despreciable.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (el repo esta marcado como endpoints_compatible) y cualquier runtime que cargue safetensors; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la generacion en CPU deberia ser del orden de decenas a cientos de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TinyLattice-10M | 10,36 M | 1024 | Apache 2.0 | Ingles, entrenado desde cero, sin ajuste de seguridad |
| GPT-2 small | 124 M | 1024 | MIT | Ingles, ~12x mas parametros, ampliamente usado como linea base |
| SmolLM2-135M | 135 M | 8192 | Apache 2.0 | Ingles, ajustado con instrucciones, ~13x mas parametros |
| Qwen2.5-0.5B | 494 M | 32768 | Apache 2.0 | Multilingue, ~48x mas parametros |

No se dispone de datos de benchmarks de estos modelos en la informacion proporcionada para comparar directamente; las diferencias de escala y de contexto son, no obstante, determinantes. TinyLattice-10M ocupa un nicho distinto: es un modelo de escala minima para investigacion, no un competidor de los modelos de 100 M o superiores.

## Limitaciones y advertencias
- Capacidad muy limitada: los hechos son poco fiables y las salidas largas derivan; la propia model card lo advierte.
- Riesgo alto de alucinacion y de texto incoherente, incluso en prompts sencillos.
- Contexto maximo de 1024 tokens, insuficiente para documentos o conversaciones largas.
- Solo ingles; no hay soporte multilingue.
- Sin ajuste de seguridad ni alineacion: no debe usarse en aplicaciones con usuarios reales ni en ningun caso donde los errores importen.
- Sesgos desconocidos: no se documenta analisis de sesgos, pero el sesgo hacia texto de UI, matematicas y codigo en el entrenamiento puede sesgar las continuaciones.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas hacen inviable su uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB en los metadatos del Hub, lo que sugiere que los pesos pueden no estar subidos o que el tamano se redondea a cero; conviene verificar la disponibilidad real de los ficheros antes de usarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TriPrism/TinyLattice-10M
