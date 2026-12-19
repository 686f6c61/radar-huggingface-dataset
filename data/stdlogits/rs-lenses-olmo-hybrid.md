# stdlogits/rs-lenses-olmo-hybrid

## Resumen

`stdlogits/rs-lenses-olmo-hybrid` es un conjunto de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas sobre la familia Olmo Hybrid 7B de AI2: el modelo base `Olmo-Hybrid-7B` y tres checkpoints post-entrenados (Instruct SFT, Instruct DPO y Think SFT). No es un modelo generativo en si mismo, sino un artefacto de analisis que permite proyectar vectores internos del modelo (residual stream, entradas de MLP, embeddings) a un ranking sobre el vocabulario de tokens, y viceversa.

Las lentes se ajustan con un unico estimador sobre los mismos 1.000 documentos web para los cuatro checkpoints, y se distribuyen como matrices fp32 por capa de dimension `[d, d]` (d = 3.840, 32 capas; 59 MB por capa, 1,9 GB por fichero). El repositorio completo ocupa 30,2 GB. La relevancia principal es metodologica: permite auditar que dice el modelo en cada capa, atribuir neuronas MLP, cabezas de atencion y neuronas OV, y comparar representaciones entre checkpoints de la misma arquitectura.

La arquitectura subyacente, Olmo Hybrid 7B, intercala 24 capas de Gated DeltaNet (atencion lineal con regla delta) con 8 capas de softmax attention, sin codificacion posicional en las capas de atencion. El proyecto se publica bajo licencia CC-BY-4.0 y esta vinculado al articulo arXiv:2508.21258.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens, S-lens) sobre Olmo Hybrid 7B (hibrido Gated DeltaNet + softmax attention) |
| Parametros totales | 7B (modelo base subyacente); las lentes son matrices `[d, d]` por capa |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (matrices en fp32) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ficheros `.pt` (PyTorch) con diccionarios de matrices fp32 por capa |

## Arquitectura y entrenamiento

El artefacto contiene dos familias de transformaciones lineales por checkpoint: la R-lens (`J[L]`), que mapea la salida de la capa `L` (o su entrada de MLP) a la salida de la penultima capa, es decir, el residual que entra al ultimo bloque, con `J[n-2]` y `J[n-1]` iguales a la identidad; y la S-lens (`K[L]`), que mapea embeddings de tokens a la entrada de MLP o a la salida de la capa `L`. Ademas se incluye `scale.pt` con la escala del residual por coordenada en la entrada de cada normalizacion (`in[L]`, `mid[L]`, `in[n]`).

El ajuste se realiza con un unico estimador sobre los mismos 1.000 documentos web para los cuatro checkpoints. Los ficheros incluyen metadatos de procedencia (`provenance`) con el corpus, las reglas y la diferencia split-half por capa, que actua como medida de fiabilidad: los valores reportados oscilan entre 0,00 y 0,08 segun capa y checkpoint. La regla de lectura es que `out` lee salidas de MLP y entradas de atencion, mientras que `mid` lee entradas de MLP y salidas de atencion.

La arquitectura Olmo Hybrid 7B subyacente intercala tres capas Gated DeltaNet por cada capa de softmax attention (24 y 8 de sus 32 capas). Las capas DeltaNet normalizan las entradas de sus subcapas (como Qwen3.5) y las capas de atencion normalizan sus salidas (como OLMo 3). Las claves DeltaNet tienen anchura 96 y los valores 192; sus cabezas de valor son las cabezas del catalogo. Las capas DeltaNet aplican una compuerta elemento a elemento (`norm(o) · silu(z)`), lo que convierte cada canal de salida en una unidad con la simetria de una neurona MLP (neuronas OV). Las capas de atencion no tienen compuerta y carecen de codificacion posicional: el orden llega a traves de las capas DeltaNet.

## Capacidades

- Proyeccion de vectores del residual stream a rankings de tokens mediante la R-lens (lectura de "que hara decir el modelo" a partir de un vector en la capa `L`).
- Proyeccion inversa de embeddings de tokens a representaciones internas mediante la S-lens (lectura de "que entradas producen un vector" en la capa `L`).
- Lectura de neuronas MLP, neuronas OV y cabezas de atencion a traves de estas lentes, materializada en el dataset `stdlogits/neuron-lens-olmo-hybrid`.
- Cobertura de cuatro checkpoints de la misma familia: base, Instruct SFT, Instruct DPO y Think SFT, con lentes propias para cada uno.
- Comparacion entre checkpoints de la misma arquitectura para estudiar cambios representacionales inducidos por SFT, DPO y entrenamiento de razonamiento.
- Soporte para analisis por capa (32 capas, `d = 3.840`) con mapas `[d, d]` en fp32.
- No es un modelo de generacion: no realiza tool calling, agentes, vision ni audio por si mismo.

## Casos de uso

- Auditoria de representaciones internas: aplicar la R-lens a la salida de cada capa para observar en que punto el modelo "decide" el siguiente token y detectar capas donde la prediccion se vuelve estable. Adecuado porque las matrices `J[L]` estan ajustadas capa por capa con fiabilidad split-half documentada.
- Analisis de atribucion de neuronas MLP: usar las lentes para leer cada neurona MLP como un ranking de tokens y construir catalogos de neuronas interpretables, tal como se publica en `stdlogits/neuron-lens-olmo-hybrid`.
- Estudio de cabezas de atencion y neuronas OV: en las capas DeltaNet, leer las cabezas de valor a traves de las lentes para identificar que informacion escriben en el residual, aprovechando que la compuerta elemento a elemento las hace unidades comparables a neuronas MLP.
- Comparacion entre checkpoints post-entrenados: aplicar las lentes de Instruct SFT, Instruct DPO y Think SFT sobre las mismas prompts para medir como el post-entrenamiento desplaza las representaciones por capa, con la ventaja de que las cuatro lentes comparten corpus de ajuste.
- Investigacion de mecanismos de razonamiento: en el checkpoint Think SFT, rastrear la evolucion de representaciones durante cadenas de razonamiento y localizar capas donde aparecen tokens intermedios.
- Validacion de tecnicas de interpretabilidad: usar el par R-lens/S-lens como referencia para comparar con logit lens clasico o J-lens en una arquitectura hibrida con atencion lineal, donde el logit lens estandar puede fallar.
- Docencia y formacion en interpretabilidad: el repositorio incluye figuras y codigo en GitHub, lo que facilita reproducir el flujo completo de ajuste y lectura de lentes sobre un modelo de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada es la diferencia split-half por capa (fiabilidad del ajuste), con rangos de 0,00 a 0,08 segun capa y checkpoint:

| Checkpoint | R-lens (salidas, entradas MLP) | S-lens (entradas MLP, salidas) | Escala |
|---|---|---|---|
| Olmo-Hybrid-7B | 0,00-0,06, 0,00-0,06 | 0,00-0,07, 0,00-0,07 | 0,01-0,01 |
| Olmo-Hybrid-Instruct-SFT-7B | 0,00-0,07, 0,00-0,07 | 0,00-0,07, 0,00-0,07 | 0,01-0,01 |
| Olmo-Hybrid-Instruct-DPO-7B | 0,00-0,07, 0,00-0,07 | 0,00-0,07, 0,00-0,08 | 0,01-0,01 |
| Olmo-Hybrid-Think-SFT-7B | 0,00-0,07, 0,00-0,07 | 0,00-0,07, 0,00-0,07 | 0,01-0,01 |

## Requisitos de hardware

- VRAM para las lentes: cada fichero ocupa 1,9 GB en fp32 (59 MB por capa, 32 capas). Cargar un checkpoint completo de lentes (R-lens `lens.pt` + `mid.pt`, S-lens `mid.pt` + `out.pt`, `scale.pt`) requiere del orden de 6-8 GB en RAM/VRAM.
- Repositorio completo: 30,2 GB, correspondiente a los cuatro checkpoints; conviene descargar solo la carpeta del checkpoint de interes.
- GPU recomendadas: no se especifican. Para ejecutar el modelo base Olmo Hybrid 7B junto con las lentes se necesita ademas la VRAM del modelo (aproximadamente 14-16 GB en fp16/bf16, no confirmado en la informacion disponible).
- Cabe en GPU consumer: si, para el modelo base en cuantizacion de 4-8 bits junto con las lentes en fp32, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: no disponible. El artefacto son ficheros `.pt` de PyTorch que se cargan con el codigo del repositorio `stdlogits/neuron-lens`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/rs-lenses-olmo-hybrid` | Lentes de interpretabilidad sobre Olmo Hybrid 7B | 7B (base subyacente) | no disponible | cc-by-4.0 | Hugging Face, 0 descargas, 0 likes |
| `stdlogits/rs-lenses-qwen3` | Lentes de interpretabilidad sobre Qwen3 | no disponible | no disponible | no disponible | Hugging Face |
| `stdlogits/rs-lenses-olmo-3` | Lentes de interpretabilidad sobre OLMo 3 7B | 7B (base subyacente) | no disponible | no disponible | Hugging Face |
| `camilablank/workspace-lenses` | Lentes de espacio de trabajo (formato de referencia) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa relevante es entre familias de lentes del mismo autor: Qwen3, Qwen3.5, Gemma 4 12B, OLMo 3 7B, Olmicro y Pythia, ademas de esta familia Olmo Hybrid. Todas comparten metodologia y formato, lo que permite comparar representaciones entre arquitecturas. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo ni tareas de inferencia directa; es un artefacto de analisis que requiere el modelo base y codigo adicional.
- Las lentes se ajustan sobre 1.000 documentos web; su validez fuera de ese dominio de texto no esta garantizada.
- La fiabilidad split-half llega hasta 0,08 en algunas capas, lo que indica cierto ruido en la estimacion por capa.
- Las matrices estan en fp32 y ocupan 1,9 GB por fichero; no se ofrecen versiones cuantizadas.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo base Olmo Hybrid 7B tiene su propia licencia que debe verificarse por separado.
- El repositorio no reporta idiomas soportados ni longitud de contexto; cualquier uso que dependa de esas propiedades debe consultarse en la model card de Olmo Hybrid 7B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- Las lentes dependen de la arquitectura exacta del checkpoint: no son transferibles entre checkpoints ni entre familias sin reajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-olmo-hybrid
- Codigo y metodos: https://github.com/stdlogits/neuron-lens
- Articulo: https://arxiv.org/abs/2508.21258
- Modelo base: https://huggingface.co/allenai/Olmo-Hybrid-7B
- Checkpoint Instruct SFT: https://huggingface.co/allenai/Olmo-Hybrid-Instruct-SFT-7B
- Checkpoint Instruct DPO: https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B
- Checkpoint Think SFT: https://huggingface.co/allenai/Olmo-Hybrid-Think-SFT-7B
- Lentes de Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes de Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes de Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes de OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes de Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes de Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Formato de referencia: https://huggingface.co/camilablank/workspace-lenses
