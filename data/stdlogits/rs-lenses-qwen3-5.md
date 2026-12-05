# stdlogits/rs-lenses-qwen3.5

## Resumen

rs-lenses-qwen3.5 es un artefacto de interpretabilidad publicado por stdlogits, no un modelo de lenguaje generativo. Contiene lentes lineales (R-lens y S-lens) que traducen un vector interno de un modelo Qwen3.5 a un ranking sobre el vocabulario de tokens, permitiendo leer qué "dice" una activación intermedia y qué entradas la producen. El repositorio se construye sobre Qwen/Qwen3.5-2B (24 capas, anchura 2.048) y está pensado para auditar neuronas MLP, neuronas de atención y cabezas de atención de la familia Qwen3.5.

La relevancia es doble: por un lado, Qwen3.5 introduce una arquitectura híbrida que intercala tres capas Gated DeltaNet con una capa de atención softmax con compuerta, lo que rompe las suposiciones de las lentes clásicas (logit lens, J-lens). Por otro, el autor publica la metodología completa (referencias §N en GitHub) y los mapas por capa en fp32, de modo que un investigador puede reproducir el análisis sin reentrenar estimadores.

El repo pesa 1,6 GB y sigue creciendo: la model card indica que los ficheros de otras variantes (0.8B, 2B-Base, 4B, 35B-A3B) se irán añadiendo. La licencia es CC-BY-4.0, lo que facilita su uso académico y comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens, S-lens) sobre un transformer híbrido Gated DeltaNet + atención softmax con compuerta |
| Parametros totales | No aplica (artefacto de interpretabilidad); modelo base Qwen3.5-2B con 24 capas y anchura 2.048 |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible para el artefacto; las lentes se ajustan sobre documentos de 512 tokens |
| Tipos de cuantizacion | No disponible (matrices en fp32) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | Ficheros PyTorch `.pt` (dict de matrices fp32 por capa) |

## Arquitectura y entrenamiento

El artefacto contiene dos familias de lentes lineales. La R-lens (`J[L]`) transporta un vector de la corriente residual en la capa L hasta la salida de la penúltima capa, es decir, modela el efecto de las capas posteriores sobre esa activación; se lee después con la norm final y la matriz de desanclaje `W_U`. La S-lens (`K[L]`) hace el camino inverso: parte de los embeddings de tokens y estima qué entradas producen un vector dado en la capa L, leyéndose con `W_E`. Ambas se ajustan con un único estimador sobre los mismos 1.000 documentos web.

La innovación técnica principal es el tratamiento de las capas Gated DeltaNet como atención: la salida por cabeza de valor es `o = A v`, donde `A` es la matriz de mezcla de la regla delta (que depende de queries, keys, fuerza de escritura β y decaimiento, pero no de `v`), de modo que la lente puede empujar tangentes a través de ella igual que a través del patrón de atención softmax. Las compuertas elementales de ambos mixers (σ(gate) en atención, norma de salida y silu(z) en DeltaNet) convierten cada canal de salida en una unidad con simetría de neurona. Las lentes de texto se ajustan sobre documentos de 512 tokens en lugar de 128, porque esta última longitud apenas ejercita el olvido de la regla delta. La card también documenta que Qwen3.5-0.8B se poda de Qwen3.5-2B y Qwen3.5-4B de Qwen3.5-9B (§20).

## Capacidades

- Lectura de la corriente residual: dado un vector en la capa L, la R-lens devuelve un ranking de tokens que el modelo tendería a producir tras las capas posteriores.
- Atribución de entradas: la S-lens identifica qué tokens de entrada producen una activación concreta en una capa dada.
- Análisis de neuronas MLP: lectura de la dirección de escritura y de la dirección de lectura (filas gate y up) de cada neurona.
- Análisis de cabezas de atención: lectura de keys y values, queries tardías y escrituras de cada cabeza.
- Análisis de neuronas de atención: lectura de filas de valor y de compuerta, y de su escritura en la entrada del MLP.
- Escalas de la corriente residual por coordenada (`scale.pt`) en la entrada de cada norm, útiles para normalizar covectors antes de pasarlos por la R-lens.
- Cobertura multi-familia: la metodología se replica para Qwen3, Gemma 4 12B, OLMo 3 7B y Pythia en repositorios hermanos.
- No incluye generación de texto, tool calling, agentes ni capacidades multimodales: es un artefacto de análisis.

## Casos de uso

- Auditoría de mecanismos internos en Qwen3.5-2B: aplicar la R-lens a activaciones recogidas durante inferencia para identificar qué tokens "anticipa" el modelo en cada capa, útil para estudiar planificación y circuitos.
- Detección de neuronas con comportamiento anómalo: usar las lentes para leer las filas gate/up de neuronas MLP concretas y localizar unidades que disparan con entradas tóxicas o sesgadas.
- Investigación en arquitecturas híbridas: estudiar cómo la regla delta de las capas Gated DeltaNet olvida información comparando lecturas S-lens a distintas longitudes (128 frente a 512 tokens).
- Validación de técnicas de poda: dado que 0.8B se poda de 2B, las lentes permiten comparar qué neuronas sobreviven y si su función se preserva.
- Docencia y divulgación: ilustrar el funcionamiento del logit lens y sus variantes con mapas reales de un modelo moderno y código reproducible.
- Reproducción de experimentos de interpretabilidad mecanicista: el layout sigue `camilablank/workspace-lenses` (claves `J`, `n_prompts`, `source_layers`, `d_model`, `provenance`), lo que permite reutilizar pipelines existentes.
- Desarrollo de herramientas de depuración: integrar las lentes en un visor de activaciones para ingenieros que ajustan prompts o hacen fine-tuning sobre Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la fiabilidad de las lentes como diferencia entre mitades (split-half) por capa:

| Modelo | Capas, d | R-lens (desde salidas, desde entradas MLP) | S-lens (a entradas MLP, a salidas) | Escala |
|---|---|---|---|---|
| Qwen3.5-2B | 24, 2.048 | 0,00-0,03 / 0,00-0,03 | 0,01-0,03 / 0,01-0,04 | 0,00-0,02 |

## Requisitos de hardware

- Almacenamiento: 1,6 GB para el repo completo; cada fichero de lente ocupa aproximadamente 0,4 GB (17 MB por capa en Qwen3.5-2B).
- VRAM para cargar las lentes: menos de 2 GB en fp32; se pueden cargar por capa para reducir el pico.
- VRAM para el análisis: hay que ejecutar además el modelo base Qwen3.5-2B para extraer activaciones; en fp16 ronda los 4-5 GB, por lo que cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090.
- GPU recomendadas: cualquier GPU con al menos 8 GB para el flujo completo; A100/H100 solo necesarias si se procesan lotes grandes de documentos.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. El consumo es vía PyTorch y el código de `github.com/stdlogits/neuron-lens`.
- Latencia y throughput: no disponibles; dependen del coste de extraer activaciones del modelo base, no del artefacto en sí.

## Comparativa con modelos similares

| Artefacto | Modelo base | Familia | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/rs-lenses-qwen3.5 | Qwen3.5-2B (y familia) | Qwen3.5 | cc-by-4.0 | Hugging Face, en construcción |
| stdlogits/rs-lenses-qwen3 | Qwen3 | Qwen3 | no disponible | Hugging Face |
| stdlogits/rs-lenses-gemma-4 | Gemma 4 12B | Gemma | no disponible | Hugging Face |
| stdlogits/rs-lenses-olmo-3 | OLMo 3 7B | OLMo | no disponible | Hugging Face |
| camilablank/workspace-lenses | No disponible | Varios | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal produce errores.
- Cobertura incompleta: en el momento de la consulta solo está publicado el conjunto para Qwen3.5-2B; el resto de variantes "aterrizarán" según la card.
- Fiabilidad limitada en capas concretas: aunque las diferencias split-half son bajas (≤0,04), no son cero y pueden amplificarse al combinar varias lecturas.
- Dependencia de la calibración: las lentes se ajustan sobre 1.000 documentos web; dominios muy distintos (código, matemáticas, multilingüe) pueden degradar la lectura.
- Las lentes de texto se ajustan a 512 tokens: lecturas sobre contextos mucho más largos no están validadas, especialmente en lo relativo al olvido de DeltaNet.
- Los covectors deben normalizarse con `scale.pt` antes de pasarlos por la R-lens; la card advierte que las escalas por coordenada pueden variar hasta 1.600× en otros modelos, lo que invalida el uso directo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías de exactitud ni soporte.
- Sin datos de sesgo, alucinación o rendimiento downstream: cualquier afirmación sobre el comportamiento del modelo base a partir de estas lentes requiere validación empírica adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-qwen3.5
- Código y metodología: https://github.com/stdlogits/neuron-lens
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Familia Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-0.8B, https://huggingface.co/Qwen/Qwen3.5-0.8B-Base, https://huggingface.co/Qwen/Qwen3.5-2B-Base, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Lentes de otras familias: https://huggingface.co/stdlogits/rs-lenses-qwen3, https://huggingface.co/stdlogits/rs-lenses-gemma-4, https://huggingface.co/stdlogits/rs-lenses-olmo-3, https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
- Paper citado en tags: arXiv:2508.21258
