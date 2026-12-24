# stdlogits/rs-lenses-olmo-hybrid

## Resumen

`stdlogits/rs-lenses-olmo-hybrid` es un paquete de lentes lineales (R-lens y S-lens) entrenadas para la familia Olmo Hybrid 7B de AI2, un modelo hibrido de 7 000 millones de parametros que intercala capas Gated DeltaNet con capas de atencion softmax. No es un modelo generativo en si: es un conjunto de matrices de interpretabilidad que proyectan vectores internos (residual stream, entradas de MLP, embeddings) a un ranking de tokens, lo que permite inspeccionar que "querria decir" el modelo en cada capa.

El paquete cubre cuatro checkpoints: el modelo base `allenai/Olmo-Hybrid-7B` y tres versiones post-entrenadas (Instruct SFT, Instruct DPO y Think SFT). Todas las lentes se ajustaron con un mismo estimador sobre los mismos 1 000 documentos web, lo que hace comparables las lecturas entre checkpoints.

Su relevancia es metodologica: extiende el logit lens y el Jacobian lens clasicos a arquitecturas hibridas con DeltaNet, donde las capas de atencion no tienen codificacion posicional y las capas DeltaNet aplican una regla delta con matriz de mezcla dependiente de queries, keys y decaimiento. El repositorio ocupa 30,2 GB y complementa al dataset `stdlogits/neuron-lens-olmo-hybrid`, que cataloga neuronas MLP, neuronas OV y cabezas de atencion leidas a traves de estas lentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) sobre Olmo Hybrid 7B: 24 capas Gated DeltaNet + 8 capas de atencion softmax (32 capas, d=3 840) |
| Parametros totales | 7 000 millones (modelo base de 7B); las lentes son matrices densas fp32 de [d, d] por capa |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al modelo base Olmo-Hybrid-7B) |
| Tipos de cuantizacion | No aplica: las lentes se distribuyen en fp32; cuantizacion del modelo base no disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Ficheros `.pt` (PyTorch, fp32): `r-lens/lens.pt`, `r-lens/mid.pt`, `s-lens/mid.pt`, `s-lens/out.pt`, `scale.pt` por checkpoint |

## Arquitectura y entrenamiento

Olmo Hybrid 7B combina capas Gated DeltaNet (tipo state-space lineal con regla delta) y capas de atencion softmax en proporcion 3:1 (24 DeltaNet, 8 softmax sobre 32 capas, con 8 cabezas y ancho de clave 96 y valor 192 en DeltaNet). Las capas DeltaNet se leen como atencion: su salida es `o = A v`, donde `A` es la matriz de mezcla de la regla delta que depende de queries, keys, la fuerza de escritura beta (hasta 2) y el decaimiento, pero no de `v`; por tanto las lentes propagan tangentes a traves de `A` igual que a traves del patron de atencion softmax. Las capas de atencion no tienen codificacion posicional: el orden llega a traves de las capas DeltaNet. Las capas DeltaNet normalizan las entradas de sus subcapas (como Qwen3.5) y las de atencion normalizan sus salidas (como OLMo 3). La puerta elementwise de DeltaNet, `norm(o) · silu(z)`, convierte cada canal de salida en una unidad con la simetria de una neurona MLP, lo que da lugar a las neuronas OV del catalogo.

Las lentes se ajustaron con un unico estimador sobre 1 000 documentos web, para cada uno de los cuatro checkpoints (base, Instruct SFT, Instruct DPO y Think SFT). La R-lens (`J[L]`) mapea la salida de la capa L a la salida de la penultima capa (el residual que entra al ultimo bloque), con `J[n-2]` y `J[n-1]` iguales a la identidad; su variante `mid.pt` mapea la entrada de MLP de la capa L a la salida de la penultima capa, con `J[n-1]` identidad. La S-lens (`K[L]`) mapea embeddings de token a la entrada de MLP de la capa L (`mid.pt`) o a la salida de la capa L (`out.pt`). `scale.pt` almacena la desviacion sigma por coordenada en la entrada de cada norma (`in[L]`, `mid[L]`), lo que permite normalizar lecturas. Regla de lectura: `out` lee salidas de MLP y entradas de atencion; `mid` lee entradas de MLP y salidas de atencion. El diseno de ficheros sigue el layout de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`). Las diferencias split-half por capa, indicador de fiabilidad, se situan entre 0,00 y 0,08 en todas las variantes y checkpoints.

## Capacidades

- Lectura de vectores internos: convierte un vector del residual stream en una distribucion de tokens mediante la norma final y la matriz de unembedding `W_U` (R-lens) o mediante los embeddings `W_E` (S-lens).
- Localizacion de neuronas: permite leer neuronas MLP, neuronas OV (canales de las capas DeltaNet) y cabezas de atencion, catalogadas en el dataset `stdlogits/neuron-lens-olmo-hybrid`.
- Comparacion entre checkpoints: las lentes se ajustaron sobre el mismo corpus (1 000 documentos web) para los cuatro checkpoints, lo que permite contrastar representaciones entre base, SFT, DPO y Think SFT.
- Cobertura de todas las capas: ficheros por capa (32 capas) con matrices [3 840, 3 840] fp32, unos 59 MB por capa y 1,9 GB por fichero.
- Soporte para arquitecturas hibridas: tratamiento explicito de la matriz de mezcla de DeltaNet como patron de atencion.
- No es un modelo de generacion: no incluye capacidades de tool calling, agentes, vision ni audio.
- Multilingue: no disponible.

## Casos de uso

- Auditoria de mecanismos internos en modelos hibridos: aplicar la R-lens capa a capa sobre Olmo Hybrid 7B para identificar en que capa aparece la prediccion de un token concreto y como evoluciona hasta la salida final, aprovechando que las matrices `J[L]` estan calibradas sobre el mismo corpus en los cuatro checkpoints.
- Analisis de neuronas MLP y OV: usar el catalogo `stdlogits/neuron-lens-olmo-hybrid` junto con `r-lens/mid.pt` y `s-lens/mid.pt` para etiquetar neuronas con los tokens que activan (S-lens) y los tokens que producen (R-lens), util para estudios de monosemanticidad y circuitos.
- Estudio del efecto del post-entrenamiento: comparar las lecturas de la R-lens entre el modelo base y las versiones Instruct SFT, Instruct DPO y Think SFT para medir como el ajuste cambia la representacion de conceptos en capas intermedias, con diferencias split-half de 0,00 a 0,08 como cota de ruido.
- Investigacion de mecanismos en capas DeltaNet: la lente trata la matriz `A` de la regla delta como patron de atencion, lo que permite extender tecnicas de interpretabilidad de atencion (patrones, composicion de cabezas) a capas recurrentes lineales sin codificacion posicional.
- Deteccion de conocimiento latente antes de la capa final: inspeccionar el residual en capas tempranas con `lens.pt` para saber si el modelo "sabe" la respuesta antes de emitirla, aplicable a estudios de alucinacion y calibracion.
- Formacion e investigacion academica: material reproducible con codigo y metodo publicados (GitHub `stdlogits/neuron-lens`, paper arXiv:2508.21258) para ensenar tecnicas de logit lens y Jacobian lens sobre arquitecturas hibridas, partiendo de un caso con lentes ya ajustadas.
- Evaluacion de fiabilidad de lentes: usar `provenance` en los ficheros y las diferencias split-half por capa (0,00-0,07/0,08) para decidir en que capas la lectura es fiable antes de publicar conclusiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos publicados son las diferencias split-half por capa de fiabilidad de las lentes (0,00-0,07 en R-lens y 0,00-0,08 en S-lens, segun checkpoint) y el tamano de las matrices (59 MB por capa, 1,9 GB por fichero).

## Requisitos de hardware

- Espacio en disco: 30,2 GB para el repositorio completo con los cuatro checkpoints; 1,9 GB por fichero de lentes en fp32 (59 MB por capa x 32 capas).
- VRAM: las lentes en si son matrices [3 840, 3 840] por capa; cargar un fichero completo ocupa unos 1,9 GB. Para aplicar la lente hace falta ademas cargar (o ejecutar) el modelo Olmo Hybrid 7B subyacente, cuya VRAM de inferencia no esta detallada en la informacion proporcionada.
- GPU recomendadas: no se especifican en la informacion disponible. Dado que el modelo base es de 7B y las lentes son fp32, el uso tipico en interpretabilidad requiere una GPU con al menos 16 GB para el modelo cuantizado y margen para un fichero de lentes; cifras concretas no disponibles.
- Opciones de despliegue: el formato es PyTorch (`.pt`), consumido por el codigo del repositorio GitHub `stdlogits/neuron-lens`. vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion proporcionada y no son aplicables a las lentes.
- Latencia y throughput: no disponibles (no es un modelo de inferencia generativa, sino un artefacto de analisis).

## Comparativa con modelos similares

| Modelo/artefacto | Tipo | Cobertura | Contexto/forma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/rs-lenses-olmo-hybrid` | Lentes R y S sobre Olmo Hybrid 7B (hibrido DeltaNet + atencion) | 4 checkpoints, 32 capas, d=3 840 | Matrices [d, d] fp32 por capa | MIT | Hugging Face |
| `stdlogits/rs-lenses-olmo-3` | Lentes R y S sobre OLMo 3 7B (transformer con atencion) | Familia OLMo 3 7B | Matrices [d, d] fp32 | No disponible | Hugging Face |
| `stdlogits/rs-lenses-qwen3` y `rs-lenses-qwen3.5` | Lentes R y S sobre familias Qwen3 y Qwen3.5 | Familias Qwen3 | Matrices [d, d] fp32 | No disponible | Hugging Face |
| `camilablank/workspace-lenses` | Lentes de workspace (layout de referencia seguido por este repo) | No disponible | Formato `J`, `n_prompts`, `source_layers`, `d_model` | No disponible | Hugging Face |

La diferencia principal frente a los demas paquetes de la misma familia es que este cubre una arquitectura hibrida con capas Gated DeltaNet, no un transformer de atencion pura. Los datos de rendimiento comparativo entre paquetes no estan disponibles.

## Limitaciones y advertencias

- Validacion sobre un unico corpus: todas las lentes se ajustaron con un solo estimador sobre 1 000 documentos web; la generalizacion a otros dominios no esta garantizada.
- Fiabilidad por capa: las diferencias split-half llegan hasta 0,08, por lo que lecturas en capas concretas pueden tener ruido no despreciable.
- No es un modelo generativo: no debe usarse para generar texto, codigo ni responder preguntas; su uso es exclusivamente de analisis.
- Dependencia de controles internos: las lentes asumen el layout de normas y subcapas de Olmo Hybrid 7B; aplicarlas a otros modelos o a versiones modificadas produce resultados invalidos.
- Restricciones de licencia: la licencia MIT del repositorio de lentes no exime de cumplir las condiciones del modelo base `allenai/Olmo-Hybrid-7B` y de sus checkpoints, cuyas licencias no se detallan en la informacion proporcionada.
- Riesgo de sobreinterpretacion: como toda tecnica de logit/Jacobian lens, las lecturas son aproximaciones; no equivalen al estado latente real del modelo y deben presentarse como evidencia correlacional.
- Idiomas: no se especifican los idiomas cubiertos por las lentes ni por el corpus de ajuste.
- Sin benchmarks publicados: no hay evidencia cuantitativa de utilidad ni comparaciones con lineas base (logit lens clasico, J-lens) en la informacion disponible.
- Repositorio reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Dataset asociado: https://huggingface.co/datasets/stdlogits/neuron-lens-olmo-hybrid
- Codigo y metodo: https://github.com/stdlogits/neuron-lens
- Paper: https://arxiv.org/abs/2508.21258
- Modelo base: https://huggingface.co/allenai/Olmo-Hybrid-7B
- Checkpoint Instruct SFT: https://huggingface.co/allenai/Olmo-Hybrid-Instruct-SFT-7B
- Checkpoint Instruct DPO: https://huggingface.co/allenai/Olmo-Hybrid-Instruct-DPO-7B
- Checkpoint Think SFT: https://huggingface.co/allenai/Olmo-Hybrid-Think-SFT-7B
- Lentes para Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes para Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes para Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes para OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes para Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes para Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia de lentes: https://huggingface.co/camilablank/workspace-lenses
