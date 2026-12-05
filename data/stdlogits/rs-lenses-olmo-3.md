# stdlogits/rs-lenses-olmo-3

## Resumen

Rs-lenses-olmo-3 es un repositorio de lentes lineales de interpretabilidad (R-lens y S-lens) para la familia OLMo 3 7B de AI2, no un modelo generativo en sí. Lo desarrolla el usuario stdlogits y se apoya en el modelo base allenai/Olmo-3-7B-Instruct. Cada lente es una matriz lineal de dimensión [d, d] (4.096 × 4.096 para OLMo 3 7B) que transforma un vector interno del modelo en un ranking sobre el vocabulario de tokens, permitiendo leer qué "dice" una activación intermedia.

La aportación principal es doble: por un lado, la R-lens transporta un vector de escritura (por ejemplo, la salida de una capa o la escritura de una neurona MLP) hasta la salida de la penúltima capa, donde se aplica el norm final y el unembedding W_U; por otro, la S-lens hace el camino inverso, proyectando los embeddings W_E hacia la entrada del MLP de cada capa, de modo que se puede saber qué entradas activan una dirección concreta. Ambas se ajustan con un único estimador sobre los mismos 1.000 documentos web.

El repositorio cubre el modelo base y los checkpoints de las dos líneas de post-entrenamiento (Instruct y Think: SFT, DPO y modelo publicado), lo que permite seguir una lectura a lo largo de todo el proceso de post-entrenamiento. Está pensado para investigadores en interpretabilidad mecanicista que necesiten analizar neuronas MLP y cabezas de atención de OLMo 3 con una base matemática más rigurosa que el logit lens clásico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) sobre transformer OLMo 3 7B; matrices [d, d] por capa |
| Parametros totales | No aplica (el artefacto son matrices de 4.096 × 4.096 por capa; el modelo base tiene 7B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo base OLMo 3 7B) |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en fp32) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | Ficheros .pt (PyTorch) con diccionarios de matrices fp32 por capa |

## Arquitectura y entrenamiento

OLMo 3 7B es un transformer de 32 capas y anchura d = 4.096 con normalización post-norm: solo se normalizan las salidas de los subloques (`h + norm(attn(h))`), de modo que el MLP y las cabezas leen directamente el residual sin un peso de norm de entrada. Las lentes explotan esta propiedad: la R-lens se define como el jacobiano J[L] que mapea la salida de la capa L a la salida de la penúltima capa, con J[n−2] y J[n−1] iguales a la identidad; la S-lens se define como K[L], que mapea los embeddings de tokens a la entrada del MLP de la capa L (o a su salida).

El ajuste se realiza con un único estimador sobre 1.000 documentos web, y se reporta la diferencia split-half por capa como medida de fiabilidad: para Olmo-3-7B-Instruct, los rangos son 0,01-0,08 y 0,00-0,08 para la R-lens (desde salidas y desde entradas del MLP) y 0,00-0,08 y 0,00-0,09 para la S-lens (hacia entradas del MLP y hacia salidas), con una escala de 0,01-0,01. Se incluyen además ficheros `scale.pt` con la escala σ por coordenada en la entrada de cada norm, necesaria porque la base cruda asigna una unidad por coordenada y distorsiona las lecturas.

La innovación técnica clave es el tratamiento diferenciado de vectores y covectores: la R-lens transporta un vector (una escritura) y la S-lens retrae un covector (una fila de lectura). Para leer una fila de lectura c a través de la R-lens se usa `v = (S # Q⁻¹) c`, con S = diag(σ/|γ|) y Q = Jᵀ W̄ᵀ W̄ J (el Gram de lectura de la lente), y `#` la media geométrica matricial; los cosenos entre escritura y lectura usan solo S (`v = S c`).

## Capacidades

- Lectura de la salida de cualquier capa L del residual mediante la R-lens, aplicando el norm final y el unembedding W_U para obtener un ranking sobre tokens.
- Lectura de la entrada del MLP de cada capa (donde el MLP lee) mediante `r-lens/mid.pt` y `s-lens/mid.pt`.
- Lectura de la escritura de una neurona MLP (fila de gate/up) y de la escritura de una cabeza de atención.
- Lectura de las claves y valores que consume una cabeza de atención (capa L−1) mediante `s-lens/out.pt`.
- Lectura de una query tardía (lo que la posición está a punto de decir) mediante `r-lens/lens.pt`.
- Proyección inversa de embeddings de tokens hacia la entrada y salida del MLP de cada capa mediante la S-lens.
- Seguimiento de una misma lectura a lo largo de la escalera de post-entrenamiento (base, SFT, DPO, Instruct y Think).
- Cálculo de cosenos entre direcciones de escritura y de lectura con la métrica del residual corregida por `scale.pt`.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un artefacto de análisis, no un modelo desplegable.

## Casos de uso

- Interpretabilidad mecanicista de neuronas MLP: aplicar `r-lens/lens.pt` a la fila de escritura de una neurona concreta permite obtener el ranking de tokens que esa neurona impulsa, útil para catalogar circuitos en OLMo 3 7B.
- Análisis de cabezas de atención: leer las claves y valores que consume una cabeza con `s-lens/out.pt` y su escritura con `r-lens/mid.pt` permite caracterizar qué información copia o mueve cada cabeza.
- Estudio del efecto del post-entrenamiento: al existir lentes para base, SFT, DPO, Instruct y Think, se puede medir cómo cambia la lectura de una misma neurona o dirección entre checkpoints y atribuir cambios de comportamiento al ajuste.
- Detección de direcciones de lectura sesgadas: la corrección con `scale.pt` y el Gram de lectura Q permite identificar coordenadas donde el residual apenas se mueve y evitar lecturas engañosas del logit lens clásico.
- Auditoría de seguridad de modelos: localizar neuronas o cabezas asociadas a tokens sensibles mediante la S-lens (qué entradas activan una dirección) y la R-lens (qué produce esa dirección) para construir informes de riesgo.
- Investigación reproducible en lentes: el layout compatible con `camilablank/workspace-lenses` (campos `J`, `n_prompts`, `source_layers`, `d_model`, `provenance`) facilita comparar resultados con otras familias (Qwen3, Qwen3.5, Gemma 4 12B, Pythia) publicadas por el mismo autor.
- Docencia y divulgación: visualizar cómo evoluciona la predicción de tokens capa a capa en un modelo abierto con licencia permisiva, sin depender de pesos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la fiabilidad split-half por capa (diferencias de 0,00-0,09 según lente y capa), que no constituye una comparación de rendimiento frente a otros métodos.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 8,6 GB; cada fichero de lente pesa 2,1 GB (67 MB por capa para Olmo-3-7B-Instruct, 32 capas).
- VRAM para inferencia del modelo base: no disponible en la información proporcionada; depende de la cuantización elegida para OLMo 3 7B.
- VRAM para usar las lentes: al menos los 2,1 GB del fichero de lente en fp32 más el estado del modelo base; se recomienda cargar solo las capas necesarias para reducir memoria.
- GPU recomendadas: no disponible; el cálculo de productos matriz-vector [4.096, 4.096] es ligero y cabe en cualquier GPU consumer, pero el modelo base condiciona el requisito global.
- Cabe en GPU consumer: las lentes en sí sí; el modelo base OLMo 3 7B requiere cuantización para GPUs de 8-16 GB.
- Opciones de despliegue: PyTorch para cargar los ficheros `.pt`; el código y los métodos están en el repositorio GitHub `stdlogits/neuron-lens`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Modelo base | Capas / anchura | Licencia | Formatos | Cobertura |
|---|---|---|---|---|---|
| stdlogits/rs-lenses-olmo-3 | OLMo 3 7B (base, SFT, DPO, Instruct, Think) | 32 / 4.096 | cc-by-4.0 | .pt (fp32) | R-lens y S-lens por checkpoint |
| stdlogits/rs-lenses-qwen3 | Qwen3 | no disponible | no disponible | .pt | R-lens y S-lens |
| stdlogits/rs-lenses-qwen3.5 | Qwen3.5 | no disponible | no disponible | .pt | R-lens y S-lens |
| stdlogits/rs-lenses-gemma-4 | Gemma 4 12B | no disponible | no disponible | .pt | R-lens y S-lens |
| stdlogits/rs-lenses-pythia | Pythia | no disponible | no disponible | .pt | R-lens y S-lens |
| camilablank/workspace-lenses | no disponible | no disponible | no disponible | .pt (layout compatible) | Lentes de workspace |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para inferencia de texto, tool calling ni agentes; es un artefacto de análisis que requiere el modelo base OLMo 3 7B cargado.
- El repositorio se describe como "en construcción" en la propia model card: los ficheros de algunos checkpoints (base, SFT, DPO, Think) pueden no estar todavía disponibles aunque el texto los mencione.
- Las lentes se ajustan sobre 1.000 documentos web; su validez fuera de ese dominio (código, matemáticas, otros idiomas) no está garantizada y no se reporta.
- La lectura de covectores sin la corrección con `scale.pt` y el Gram Q puede landing en coordenadas donde el residual apenas se mueve, produciendo rankings engañosos; es un error documentado en la propia model card (§29).
- La fiabilidad split-half alcanza 0,09 en algunas capas, lo que indica cierto ruido en la estimación; conviene interpretar las lecturas con margen.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero no se detallan restricciones adicionales sobre los pesos del modelo base, que se rigen por la licencia de OLMo 3.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias, ya que el artefacto no genera texto; hereda las del modelo base.
- Los ficheros están en fp32 y no se ofrecen versiones cuantizadas, lo que limita su uso en entornos con poca memoria si se cargan todas las capas a la vez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-olmo-3
- Código y métodos: https://github.com/stdlogits/neuron-lens
- Paper de referencia: https://arxiv.org/abs/2508.21258
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Checkpoints OLMo 3: https://huggingface.co/allenai/Olmo-3-1025-7B, https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT, https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO, https://huggingface.co/allenai/Olmo-3-7B-Think-SFT, https://huggingface.co/allenai/Olmo-3-7B-Think-DPO, https://huggingface.co/allenai/Olmo-3-7B-Think
- Otras familias de lentes: https://huggingface.co/stdlogits/rs-lenses-qwen3, https://huggingface.co/stdlogits/rs-lenses-qwen3.5, https://huggingface.co/stdlogits/rs-lenses-gemma-4, https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
