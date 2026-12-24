# stdlogits/rs-lenses-olmicro

## Resumen

`stdlogits/rs-lenses-olmicro` no es un modelo generativo, sino un paquete de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas para la familia de modelos base Olmicro de AI2, que abarca cinco tamanos: 275M, 450M, 810M, 1.4B y 2.7B de parametros. Las lentes transforman un vector intermedio del modelo en un ranking de tokens: la R-lens lee que hara decir al modelo un vector del residual stream de la capa `L` despues de que actuen las capas posteriores, y la S-lens lee que entradas producen un vector en la capa `L`. Ambas se ajustaron con un unico estimador sobre los mismos 1.000 documentos web.

El interes practico esta en que permiten inspeccionar cada neurona MLP, neurona OV y cabeza de atencion de los modelos Olmicro, que son hibridos de Gated DeltaNet y atencion softmax con puerta. El resultado de aplicar estas lentes se publica como dataset en `stdlogits/neuron-lens-olmicro`, y el codigo, metodos y hallazgos estan en el repositorio GitHub del autor. El repo ocupa 2,1 GB en total y contiene matrices en punto flotante de 32 bits organizadas por capa.

El modelo base principal al que se refiere el ID (`olmicro-1.4b-base`) tiene 20 capas y anchura `d = 1.280`, aunque el paquete cubre los cinco tamanos de la familia. La ficha describe el conjunto de lentes, sus especificaciones por tamano y los requisitos de hardware para cargarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) ajustadas sobre modelos hibridos Gated DeltaNet + atencion softmax con puerta; no es un modelo generativo |
| Parametros totales | No aplica (matrices de lente de `[d, d]` por capa); modelos base: 275M, 450M, 810M, 1.4B y 2.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Olmicro, no del paquete de lentes) |
| Tipos de cuantizacion | No disponible; los ficheros de lente se distribuyen en fp32 (`lens.pt`, `mid.pt`, `out.pt`, `scale.pt`) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Ficheros `.pt` (PyTorch, diccionarios de matrices fp32 por capa) |

Detalle por modelo base cubierto:

| Modelo base | Capas, d | R-lens (desde salidas, desde entradas MLP) | S-lens (a entradas MLP, a salidas) | Escala |
|---|---|---|---|---|
| olmicro-275m-base | 10, 640 | 0,01-0,03 / 0,01-0,03 | 0,00-0,03 / 0,01-0,03 | 0,01-0,02 |
| olmicro-450m-base | 15, 768 | 0,01-0,04 / 0,00-0,04 | 0,00-0,04 / 0,00-0,04 | 0,01-0,02 |
| olmicro-810m-base | 15, 1.024 | 0,01-0,05 / 0,01-0,05 | 0,00-0,05 / 0,00-0,05 | 0,01-0,01 |
| olmicro-1.4b-base | 20, 1.280 | 0,01-0,05 / 0,00-0,05 | 0,00-0,06 / 0,00-0,06 | 0,01-0,02 |
| olmicro-2.7b-base | 30, 1.536 | 0,00-0,06 / 0,00-0,06 | 0,00-0,06 / 0,00-0,06 | 0,01-0,01 |

Los rangos indican la diferencia entre mitades (split-half) por capa, es decir, una medida de fiabilidad de la lente.

## Arquitectura y entrenamiento

Las lentes se ajustaron con un unico estimador sobre los mismos 1.000 documentos web para los cinco tamanos de la familia. La R-lens (`r-lens/lens.pt`) contiene los mapas `J[L]` que llevan la salida de la capa `L` al vector residual de la penultima capa, con `J[n-2]` y `J[n-1]` iguales a la identidad. El fichero `r-lens/mid.pt` hace lo mismo desde la entrada del MLP de la capa `L` hasta la salida de la penultima capa, con `J[n-1]` igual a la identidad. La S-lens (`s-lens/mid.pt` y `s-lens/out.pt`) contiene los mapas `K[L]` que llevan los embeddings de tokens a la entrada o a la salida del MLP de la capa `L`. El fichero `scale.pt` guarda la escala del residual: `in[L]` es la sigma por coordenada a la entrada de la capa `L` (con `in[n]` para la norma final) y `mid[L]` a la entrada de su MLP.

Los modelos Olmicro sobre los que se ajustan intercalan cuatro capas Gated DeltaNet con una capa de atencion softmax. Las lentes explotan dos propiedades de su bloque: en DeltaNet, la salida por cabeza de valor es `o = A v`, donde `A` es la matriz de mezcla de la regla delta (a traves de queries, keys, fuerza de escritura beta y decaimiento), matriz que no depende de `v`, de modo que la lente puede propagar tangentes a traves de ella igual que a traves del patron de atencion softmax; y cada subcapa esta normalizada tanto en su entrada como en su salida (peri-norm), ademas de una norma de embedding al inicio del residual, `embed_norm(E · embed_scale)`. La atencion tiene puerta de salida `sigma(W_g x)` con proyeccion propia y normas q/k por cabeza, y no usa codificacion posicional. En ambos mixers existen neuronas OV (en DeltaNet `norm(o) · silu(z)`, en atencion `o · sigma(gate)`), con el doble de neuronas OV en las capas DeltaNet que en las de atencion. Solo se ajustan los modelos base, sin token BOS, y no se ajustan los checkpoints de entrenamiento de AI2.

Cada fichero es un diccionario de matrices fp32 por capa, de tamano `[d, d]` para un modelo de anchura `d` y `n` capas (9 MB por capa en `olmicro-2.7b-base`, unos 0,3 GB por fichero). El formato de `lens.pt` sigue la disposicion de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`), mientras que los ficheros de S-lens llevan `K` y `layers` en su lugar; `provenance` registra el corpus, las reglas y la diferencia split-half por capa.

Regla de lectura de las lentes: `out` lee salidas de MLP y entradas de atencion; `mid` lee entradas de MLP y salidas de atencion. Para leer la escritura de una neurona MLP en la salida de la capa `L`, se usa la R-lens; para leer que entradas producen un vector en la capa `L`, la S-lens.

## Capacidades

- Transformar un vector del residual stream en un ranking de tokens (R-lens) y, a la inversa, los embeddings de tokens en un vector del modelo (S-lens).
- Inspeccionar cada neurona MLP, neurona OV y cabeza de atencion de los cinco modelos Olmicro; el resultado esta publicado como dataset.
- Aplicar la misma metodologia de lentes lineales a un modelo hibrido Gated DeltaNet + atencion con puerta, tratando las capas DeltaNet como atencion.
- Lectura por capa y por fichero (`lens.pt`, `mid.pt`, `out.pt`, `scale.pt`) con mapas `[d, d]` en fp32.
- Fiabilidad documentada: diferencias split-half por capa entre 0,00 y 0,06 segun modelo y tipo de lente.
- No incluye generacion de texto ni inferencia generativa por si mismo: es un componente de analisis que se acopla al modelo base.
- No soporta tool calling, agentes, vision ni audio; no se dispone de datos de multilingue.

## Casos de uso

- Analisis de mecanismos interno en investigacion de interpretabilidad: aplicar la R-lens a la salida de cada capa de `olmicro-1.4b-base` para observar que tokens predice el residual stream antes de que actuen las capas posteriores, y comparar con la prediccion real del modelo para localizar donde se decide un token.
- Atribucion de neuronas MLP: leer la escritura de cada neurona MLP a traves de `r-lens/mid.pt` y reproducir el dataset `stdlogits/neuron-lens-olmicro` o extenderlo a nuevos prompts y documentos.
- Analisis de cabezas de atencion en modelos hibridos: usar `s-lens/out.pt` para ver que entradas producen el vector de salida de cada capa, tratando las cabezas de valor de DeltaNet como cabezas de atencion mediante la matriz de mezcla `A`.
- Estudio de la dinamica del residual por capa: combinar `in[L]` y `mid[L]` de `scale.pt` con los mapas `J[L]` y `K[L]` para normalizar el residual en cada norma de entrada y comparar magnitudes entre capas y tamanos.
- Investigacion de sesgos y alucinacion a nivel de mecanismo: localizar tokens candidatos en capas tempranas frente a tardias con la R-lens y correlacionar con errores observados en el modelo base.
- Formacion y docencia: reproducir el articulo `arXiv:2508.21258` y los hallazgos del repositorio `neuron-lens` sobre uno de los modelos mas pequenos (olmicro-275m-base) requiere pocos recursos y permite experimentos completos con GPU de consumo.
- Integracion en pipelines de auditoria de modelos: los ficheros `.pt` se cargan como diccionarios de matrices y se aplican como operacion lineal, por lo que se pueden incorporar a scripts de analisis de modelos sin depender de frameworks de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de calidad disponible es la diferencia split-half por capa (entre 0,00 y 0,06 segun modelo y tipo de lente), que indica la fiabilidad de la lente entre dos mitades del conjunto de ajuste, no un benchmark de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el paquete de lentes pesa 2,1 GB en total en fp32. Un solo fichero de `olmicro-2.7b-base` ronda 0,3 GB y 9 MB por capa; en `olmicro-1.4b-base` (d = 1.280, 20 capas) los mapas `[d, d]` son de unos 6,5 MB por capa.
- La aplicacion de las lentes es una operacion matricial; la memoria dominante procede de cargar el modelo base Olmicro correspondiente (desde 275M hasta 2.7B parametros).
- GPU recomendadas: no disponible. Para el modelo base mas pequeno (olmicro-275m-base) y las lentes es plausible usar GPU de consumo, pero no hay datos publicados de requisitos exactos.
- Opciones de despliegue: no disponible en la informacion proporcionada; los ficheros son `.pt` de PyTorch y el codigo de referencia esta en el repositorio `stdlogits/neuron-lens`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Paquete | Modelo base | Tipo de lente | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stdlogits/rs-lenses-olmicro` | Olmicro (275M-2.7B), hibrido Gated DeltaNet + atencion | R-lens y S-lens | MIT | Hugging Face |
| `stdlogits/rs-lenses-qwen3` | Qwen3 | R-lens y S-lens | no disponible | Hugging Face |
| `stdlogits/rs-lenses-qwen3.5` | Qwen3.5 | R-lens y S-lens | no disponible | Hugging Face |
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B | R-lens y S-lens | no disponible | Hugging Face |
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B | R-lens y S-lens | no disponible | Hugging Face |
| `stdlogits/rs-lenses-olmo-hybrid` | Olmo Hybrid 7B | R-lens y S-lens | no disponible | Hugging Face |
| `stdlogits/rs-lenses-pythia` | Pythia | R-lens y S-lens | no disponible | Hugging Face |
| `camilablank/workspace-lenses` | no disponible | Formato de referencia para `lens.pt` | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos paquetes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts por si mismo; requiere el modelo base Olmicro correspondiente y codigo que aplique los mapas.
- Las lentes se ajustaron solo con modelos base, sin token BOS, y con los checkpoints de entrenamiento de AI2 excluidos; no se garantiza validez sobre modelos afinados (SFT/DPO) ni sobre checkpoints intermedios.
- El estimador se ajusto sobre 1.000 documentos web; el dominio y el idioma de ese corpus no se detallan, por lo que la fiabilidad fuera de ese dominio no esta documentada.
- La fiabilidad split-half es baja en terminos absolutos (diferencias de hasta 0,06), y no hay benchmarks de tarea que cuantifiquen la calidad de la lectura.
- No hay datos publicados de idiomas soportados ni de sesgos; la lectura de las lentes hereda el comportamiento y los sesgos del modelo base.
- En modelos hibridos, las capas DeltaNet se leen tratando la matriz de mezcla `A` como patron de atencion; esa aproximacion depende de las propiedades del bloque Olmicro (peri-norm, norma de embedding, neuronas OV) y puede no trasladarse a otras arquitecturas.
- La licencia MIT cubre los ficheros de lente; el uso comercial del modelo base Olmicro depende de la licencia de AI2, que debe verificarse por separado.
- El repositorio tiene poco uso publicado (0 descargas, 0 likes en el momento de la consulta); no hay evidencia de soporte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Dataset de neuronas leidas con las lentes: https://huggingface.co/datasets/stdlogits/neuron-lens-olmicro
- Codigo, metodos y hallazgos: https://github.com/stdlogits/neuron-lens
- Articulo: https://arxiv.org/abs/2508.21258
- Formato de referencia de `lens.pt`: https://huggingface.co/camilablank/workspace-lenses
- Modelos base Olmicro:
  - https://huggingface.co/allenai/olmicro-275m-base
  - https://huggingface.co/allenai/olmicro-450m-base
  - https://huggingface.co/allenai/olmicro-810m-base
  - https://huggingface.co/allenai/olmicro-1.4b-base
  - https://huggingface.co/allenai/olmicro-2.7b-base
- Otros paquetes de lentes de la misma familia:
  - https://huggingface.co/stdlogits/rs-lenses-qwen3
  - https://huggingface.co/stdlogits/rs-lenses-qwen3.5
  - https://huggingface.co/stdlogits/rs-lenses-gemma-4
  - https://huggingface.co/stdlogits/rs-lenses-olmo-3
  - https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
  - https://huggingface.co/stdlogits/rs-lenses-pythia
