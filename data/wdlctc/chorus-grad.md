# wdlctc/chorus-grad

## Resumen

CHORUS-GRAD es una familia de checkpoints preentrenados de modelos de lenguaje publicados por el autor wdlctc (Cheng Luo) bajo el identificador `wdlctc/chorus-grad`. La propuesta tecnica central es escapar del cuello de botella del vocabulario en la capa de salida (LM head) mediante memoria condicional multigranularidad y unembeddings con equilibrio de gradiente, manteniendo un coste de inferencia de 1,0x FLOPs en la LM head gracias a un plegado algebraico de los parametros extra de entrenamiento.

El repositorio incluye tres variantes: una densa de 330M (24 capas, 349,0M activos mas 250M de Chorus-PLE descargables), una densa de 1B (20 capas, 1,053B activos mas 500M de Chorus-PLE) y una MoE de 1B (20 capas, 8 expertos top-2, 3,08B totales y aproximadamente 1,05B activos mas 400M de Chorus-PLE). Los tres se distribuyen en BF16 `safetensors` con licencia Apache 2.0 y soporte exclusivo de ingles.

La relevancia actual reside en que las mejoras reportadas (reduccion de perplejidad en LAMBADA y WikiText-2, y ganancias en un promedio de 8 tareas) se obtienen sin incrementar el coste de la LM head en inferencia, lo que abre la puerta a aplicar la tecnica sobre arquitecturas existentes sin penalizar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (330M y 1B) y MoE 8-expertos top-2 (1B-MoE), con memoria condicional Chorus-PLE y Generalized Sigsoftmax en la LM head |
| Parametros totales | 349,0M activos + 250M Chorus-PLE (330M dense); 1,053B activos + 500M Chorus-PLE (1B dense); 3,08B totales / ~1,05B activos + 400M Chorus-PLE (1B-MoE) |
| Parametros activos | ~1,05B en la variante MoE; no aplica en las densas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints publicados en BF16; escalares 0D/1D, RMSNorms y parametros de Generalized Sigsoftmax en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16, con indexado por shards) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo decoder-only con dos innovaciones principales: una memoria condicional multigranularidad denominada Chorus-PLE (parametros de embeddings descargables de la GPU, lo que permite separar el coste de almacenamiento del coste de computo) y una LM head con Generalized Sigsoftmax combinada con unembeddings con equilibrio de gradiente. Los checkpoints publicados estan "plegados" algebraicamente (`train_only_extra = 0`), de modo que el coste de inferencia en la LM head vuelve a ser 1,0x FLOPs pese a haberse entrenado con parametros adicionales.

Los presupuestos de entrenamiento reportados son de 40 TPP (13,20B tokens) para el modelo de 330M dense, 20 TPP (20,66B tokens) para el 1B dense y 5,24B tokens sin repeticion para el 1B MoE. El tokenizador usado en la evaluacion es el de GPT-2 con un vocabulario de 50.304 entradas. No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento, ni si se aplicaron fases de RLHF o DPO.

Como innovaciones tecnicas destacables: el enrutamiento MoE sin descarte (drop-free routing) empleado en la variante 1B-MoE, la Generalized Sigsoftmax como alternativa a la softmax estandar en la proyeccion final, y el uso de Chorus-PLE como mecanismo de memoria condicional que puede descargarse de la GPU sin afectar al coste de la LM head.

## Capacidades

- Generacion de texto autoregresiva en ingles con calidad medida en LAMBADA y WikiText-2.
- Razonamiento y evaluacion en un conjunto de 8 tareas (el promedio reportado es de 53,70% en 330M, 58,51% en 1B dense y ganancias de 7/8 en la MoE).
- Modelado de lenguaje con perplejidades competitivas para su escala: 26,71 (LAMBADA) y 40,71 (WikiText-2) en 330M; 15,71 y 30,90 en 1B dense; 21,84 y 35,73 en 1B MoE.
- Enrutamiento MoE top-2 con 8 expertos en la variante MoE, con routing sin descarte.
- Memoria condicional Chorus-PLE descargable de la GPU, pensada para despliegues con presupuesto de VRAM ajustado.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Soporte multilingue limitado al ingles segun la metadata del repositorio.

## Casos de uso

- Evaluacion de investigacion sobre cuellos de botella de vocabulario: el modelo sirve como referencia reproducible para comparar tecnicas de LM head (Sigsoftmax, unembeddings, memoria condicional) frente a baselines de la misma profundidad y presupuesto de entrenamiento, dado que el repositorio incluye `eval_paper_suite.json` con los logs completos.
- Prototipado de modelos de lenguaje en ingles con requisitos de VRAM moderados: la variante 330M con Chorus-PLE descargable permite ejecutar inferencia en GPUs de consumo manteniendo el coste de la LM head en 1,0x FLOPs.
- Fine-tuning ligero sobre dominios en ingles (clasificacion, resumen, generacion controlada): los checkpoints en BF16 `safetensors` son directamente cargables con `safetensors.torch.load_file` y compatibles con el codigo `src.model.WideGradLM` incluido en el repositorio.
- Estudio de arquitecturas MoE de bajo coste: la variante 1B-MoE con 8 expertos top-2 y routing sin descarte permite analizar el compromiso entre parametros totales (3,08B) y activos (~1,05B) en tareas de modelado de lenguaje.
- Benchmarking de tecnicas de inicializacion y equilibrio de gradiente: el uso de unembeddings con equilibrio de gradiente hace de estos checkpoints un punto de partida para experimentos sobre estabilidad de entrenamiento en la proyeccion final.
- Base para experimentos academicos de eficiencia: al mantener 1,0x FLOPs en la LM head, el modelo es adecuado para comparaciones controladas de latencia y throughput frente a arquitecturas estandar sin sesgo por el coste de la capa de salida.
- Generacion de texto en ingles para tareas de baja exigencia computacional (autocompletado, generacion de descripciones cortas) en entornos donde no se dispone de GPUs de datacenter.

## Benchmarks y rendimiento

| Modelo | Val Loss (↓) | LAMBADA PPL (↓) | WikiText-2 PPL (↓) | 8-Task Avg (↑) |
|---|---|---|---|---|
| chorus-grad-330m-dense | 2,5373 (-0,0162 vs 28L Std) | 26,71 (-12,2%) | 40,71 (-4,1%) | 53,70% (+0,73 pp) |
| chorus-grad-1b-dense | 2,3667 (-0,0152 vs 20L Std) | 15,71 (-10,6%) | 30,90 (-0,5%) | 58,51% (+1,62 pp, 7/8 wins) |
| chorus-grad-1b-moe | 2,4643 (-0,0185 vs Std MoE) | 21,84 (-9,0%) | 35,73 (-4,8%) | 7/8 wins (+0,90 pp en promedio de 7 tareas) |

Los datos proceden de la model card y siguen el protocolo de evaluacion de `arXiv:2611.10556v2` con tokenizador GPT-2 (V = 50.304). No se han publicado resultados individuales por tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (BF16): aproximadamente 0,7 GB para el 330M dense (349M activos) mas 0,5 GB de Chorus-PLE si se mantiene en GPU; aproximadamente 2,1 GB para el 1B dense (1,053B activos) mas 1,0 GB de Chorus-PLE; aproximadamente 6,2 GB para el 1B-MoE (3,08B totales) mas 0,8 GB de Chorus-PLE. La carga real depende de si los parametros Chorus-PLE se descargan a CPU o disco.
- GPU recomendadas: no se especifican en la documentacion. Por tamano, el 330M y el 1B dense caben en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090); el 1B-MoE en BF16 requiere al menos 8 GB de VRAM, por lo que encaja en RTX 4070/4090 y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, las tres variantes en BF16 en GPUs con 8 GB o mas, siempre que se descarguen los Chorus-PLE.
- Opciones de despliegue: el repositorio proporciona codigo PyTorch propio (`src/model.py`, clase `WideGradLM`) y carga via `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a modelos externos en la informacion proporcionada. Las unicas referencias son los baselines internos citados en la model card (28L Std para el 330M, 20L Std para el 1B dense y Std MoE para el 1B-MoE), con las diferencias de val loss, LAMBADA PPL, WikiText-2 PPL y promedio de 8 tareas ya recogidas en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chorus-grad-330m-dense | 349,0M activos + 250M Chorus-PLE | no disponible | Apache 2.0 | Hugging Face (`wdlctc/chorus-grad`) |
| chorus-grad-1b-dense | 1,053B activos + 500M Chorus-PLE | no disponible | Apache 2.0 | Hugging Face (`wdlctc/chorus-grad`) |
| chorus-grad-1b-moe | 3,08B totales / ~1,05B activos + 400M Chorus-PLE | no disponible | Apache 2.0 | Hugging Face (`wdlctc/chorus-grad`) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse solo en ingles, es esperable un sesgo linguistico hacia el ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el modelo es de escala pequena (hasta ~1B activos), por lo que la generacion de hechos debe tratarse con cautela.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita al ingles segun la metadata.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se han documentado restricciones adicionales.
- Caveats para produccion: los checkpoints dependen de codigo propio (`src/model.py`, `WideGradLM`) incluido en el repositorio, no de una implementacion estandar de transformers; no hay integracion documentada con servidores de inferencia populares (vLLM, TGI, llama.cpp, Ollama). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa. El articulo asociado (`arXiv:2611.10556`) es un preprint del autor. La fecha de creacion del repositorio es 2026-12-15, por lo que se trata de un lanzamiento muy reciente sin ecosistema de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/wdlctc/chorus-grad
- Articulo (preprint): arXiv:2611.10556, "Escaping the Vocabulary Bottleneck at Zero LM-Head Overhead: Multi-Granularity Conditional Memory and Gradient-Balanced Unembeddings" (Cheng Luo, 2026)
- Codigo de carga e inferencia: incluido en el repositorio (`src/model.py`, clase `WideGradLM` y `ModelConfig`)
- Logs de evaluacion: `eval_paper_suite.json` dentro de cada subdirectorio de modelo
