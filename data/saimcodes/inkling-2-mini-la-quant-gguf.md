# saimcodes/Inkling-2-Mini-LA-Quant-GGUF

## Resumen

Inkling-2-Mini-LA-Quant-GGUF es una cuantizacion mixta de precision del modelo thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts con bucle (looped MoE) de 26,07 mil millones de parametros totales y aproximadamente 1,6 mil millones activos, con 24 capas fisicas que se despliegan como 48 capas virtuales mediante un nucleo de bucle 3x. La variante aqui descrita, publicada por saimcodes (Muhammad Saim, National University of Computer and Emerging Sciences), aplica una tecnica propia denominada LA-Quant (Loop-Aware Quantization), descrita en el paper arXiv:2612.43567, que combina cuantizacion consciente del bucle con destilacion de escalas de bloque en formato GGUF anclada en L2 y evaluacion forward-KL.

El objetivo es claro: comprimir un MoE de 26B con 128 expertos hasta 7,74-8,44 GB en GGUF para que quepa, junto con el proyector de vision (0,64 GB) y el borrador de decodificacion especulativa DSpark (0,50 GB), en una GPU de consumo de 12 GB (RTX 3060), manteniendo el pipeline image-text-to-text y el soporte de razonamiento y tool calling de la familia Inkling-2.

Su relevancia actual radica en ser una alternativa open source (Apache-2.0) y sin parches para llama.cpp b12818+ que habilita inferencia multimodal con decodificacion especulativa en hardware de consumo, con cifras declaradas de 61,8 tok/s y menos de 2 GB de RAM host. Las cifras de benchmark proceden de evaluaciones parciales (subconjuntos de 100-200 items) que el propio autor detalla en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo de bucle (looped MoE), 24 capas fisicas / 48 virtuales (3x Loop Core) |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | Aproximadamente 1,6B |
| Longitud de contexto | Hasta 64K declarados (10.396 MiB VRAM en el archivo 2.4 bpw) |
| Tipos de cuantizacion | GGUF cuantizado mixto LA-Quant: variantes 2.4 bpw y 2.6 bpw; token_embd y output en IQ4_XS; 32 tensores de atencion en BF16; proyector vision F16; borrador DSpark Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b12818+), safetensors del modelo base en el Hub |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 128 expertos que recicla un nucleo de bucle de tres pasadas: las 24 capas fisicas se ejecutan como 48 capas virtuales, de modo que el modelo tiene 26,07B de parametros totales pero solo activa alrededor de 1,6B por token. El checkpoint distribuido aqui no es el modelo reentrenado, sino una cuantizacion: LA-Quant aplica una estrategia de precision mixta consciente de la estratificacion por pasadas del bucle, junto con una fase de destilacion diferenciable de escalas de bloque en GGUF anclada en L2 y ajuste de escalas mediante KL forward (Phase 3). El articulo arXiv:2612.43567 documenta tambien el proceso de poda de expertos (pass-stratified expert pruning) que el autor decidio detener en 7,74 GB en lugar de podar mas, y la correccion de un problema con Q2_0.

Los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion proporcionada. Para la cuantizacion se empleo una imatrix equilibrada de 618 chunks, decontaminada con 13-gramas (imatrix_rich_v200.gguf), que se distribuye como artefacto de reproducibilidad. Se incluye ademas un borrador de decodificacion especulativa (dspark-Inkling-2-Mini-Q8_0.gguf) que permite ejecutar decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-dspark`, con tasas de aceptacion del 62,2% declaradas en la variante 2.4 bpw.

## Capacidades

- Generacion de texto y razonamiento con soporte de modo de pensamiento (etiquetas think segun la familia Inkling-2).
- Soporte de tool calling y function calling, con un 100% declarado en el benchmark Tool-100.
- Capacidades de agente y razonamiento multi-paso, incluida la automatizacion de navegador (el autor reporta resultados en un benchmark Som Playwright).
- Entrada multimodal image-text-to-text mediante el proyector `mmproj-F16.gguf`, con localizacion de coordenadas sobre pantallas de 1280x800.
- Generacion de codigo (Python, con resultados en HumanEval y MBPP) y matematicas (GSM8K).
- Cuantizacion optimizada para llama.cpp sin parches (b12818+) con decodificacion especulativa DSpark integrada.
- Multilingue: no disponible (los idiomas no estan declarados en la ficha).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 64K de contexto y tool calling al 100% en Tool-100, lo que permite integrar busquedas en bases de conocimiento o consultas a sistemas internos desde una unica GPU de 12 GB.
- Agentes de navegador y automatizacion GUI: con la entrada image-text-to-text y el proyector `mmproj-F16.gguf`, el modelo puede interpretar capturas de pantalla de 1280x800 y emitir coordenadas; el autor reporta 5/5 en una tarea Playwright en 2,62 s con la variante 2.4 bpw.
- Generacion de codigo en produccion: la variante 2.4 bpw declara un 85,4% en HumanEval y un 82,0% en MBPP, y el soporte de tool calling permite integrarla en pipelines de CI/CD para revisiones o generacion de parches sin depender de APIs externas.
- Orquestacion multi-paso de tareas: al combinar 48 capas virtuales con un modo de razonamiento y un paso activo de solo 1,6B de parametros, es adecuado para cadenas de agentes con latencias bajas (61,8 tok/s medidas en RTX 3060 con DSpark n=2).
- Inferencia multimodal local en estaciones de trabajo modestas: con 7,74 GB de pesos, 0,64 GB de proyector de vision y 0,50 GB de borrador especulativo, el conjunto cabe en una RTX 3060 de 12 GB con menos de 2 GB de RAM host, lo que permite prototipar aplicaciones imagen-texto en entornos sin acceso a la nube.
- Evaluacion de tecnicas de cuantizacion: la imatrix de 618 chunks y el codigo del cuantizador (github.com/saim-x/inkling-prune, Apache-2.0) permiten reproducir cuantizaciones propias, por ejemplo ajustar el bpw segun la VRAM disponible.
- Automatizacion de razonamiento matematico: con un 93,3% declarado en GSM8K (variante 2.4 bpw), sirve para resolver problemas aritmeticos en lotes sobre datos propios sin coste de API.
- Clasificacion y respuesta a cuestionarios de opcion multiple: un 90,4% en ARC-C y un 41,5% en MMLU-Pro (subconjunto de 200 items de negocios) permiten usarlo como componente de evaluacion o filtrado en pipelines internos.

## Benchmarks y rendimiento

Los resultados proceden de evaluaciones parciales del autor (subconjuntos de 100-200 items, con las salvedades que el propio autor documenta en arXiv:2612.43567: MMLU-Pro cubre solo preguntas de negocios, MBPP incluye aserciones de test, Tool-100 repite cuatro plantillas y GSM8K se ejecuto con un limite de 768 tokens frente a 1.536). No se han publicado resultados comparativos completos con otros modelos en la informacion disponible.

| Benchmark | LA-Quant 2.4 bpw | LA-Quant 2.6 bpw | Q8_0 (referencia del autor) |
|---|---:|---:|---:|
| HumanEval (164) | 85,4% (140/164) | 85,4% | 89,0% (146/164) |
| MBPP-100 | 82,0% | 83,0% | No disponible |
| GSM8K | 93,3% | 88,3% | No disponible |
| Tool-100 | 100% | 100% | No disponible |
| ARC-C | 90,4% | 92,4% | No disponible |
| MMLU-Pro (200, negocios) | 41,5% | 41,0% | No disponible |
| HellaSwag (200) | 50,5% | No disponible | 66,5% |
| Retencion media 4 suites vs Q8_0 | 98,0% | 96,9% | 100% |
| Velocidad (RTX 3060, DSpark n=2) | 61,8 tok/s (62,2% accept) | 55,2 tok/s | No disponible |

## Requisitos de hardware

- VRAM estimada: 7,74 GB para el archivo 2.4 bpw y 8,44 GB para el 2.6 bpw; el autor mide 11.172 MiB en RTX 3060 12 GB con DSpark n=2 para 2.4 bpw, 10.396 MiB a 64K de contexto, y 11.837 MiB para 2.6 bpw.
- Componentes adicionales: `mmproj-F16.gguf` (0,64 GB) obligatorio para vision y `dspark-Inkling-2-Mini-Q8_0.gguf` (0,50 GB) opcional para decodificacion especulativa.
- RAM host: inferior a 2 GB segun el autor al ejecutar todo el conjunto en la GPU.
- GPU recomendadas: RTX 3060 12 GB como referencia declarada; cualquier GPU con 12 GB o mas de VRAM (RTX 4070, RTX 4080, RTX 4090, A100, H100) deberia ejecutarlo con margen, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con llama.cpp b12818+.
- Opciones de despliegue: llama.cpp b12818+ (con `--mmproj` y `--spec-type draft-dspark`); vLLM, TGI y Ollama no se mencionan en la informacion disponible, aunque el formato GGUF es compatible con Ollama en general.
- Latencia y throughput: 61,8 tok/s (2.4 bpw, DSpark n=2) y 55,2 tok/s (2.6 bpw, DSpark n=2) en RTX 3060; 2,62 s para la tarea Playwright 5/5 con 2.4 bpw.

## Comparativa con modelos similares

No hay comparativas publicadas con modelos de la misma categoria en la informacion disponible. La unica referencia del autor es el propio modelo cuantizado en Q8_0, cuyas diferencias se recogen a continuacion:

| Aspecto | LA-Quant 2.4 bpw | LA-Quant 2.6 bpw | Q8_0 (referencia) |
|---|---:|---:|---:|
| Tamano | 7,74 GB | 8,44 GB | No disponible |
| HumanEval | 140/164 | No disponible | 146/164 |
| HellaSwag (200) | 50,5% | No disponible | 66,5% |
| Velocidad en RTX 3060 | 61,8 tok/s | 55,2 tok/s | No disponible |
| Ajuste en 12 GB | Si, con DSpark | Si, con DSpark | No disponible |

## Limitaciones y advertencias

- Los benchmarks son subconjuntos pequenos (100-200 items) con posibles sesgos de seleccion: MMLU-Pro solo cubre preguntas de negocios, MBPP incluye aserciones de test y Tool-100 repite cuatro plantillas.
- La distancia frente al Q8_0 es notable en HellaSwag (50,5% frente a 66,5%), lo que sugiere degradacion en tareas de sentido comun, aunque los resultados en tareas de codigo y matematicas son mas cercanos.
- Riesgo de alucinacion: no disponible (no se documentan metricas de fidelidad ni de factualidad).
- Sesgos conocidos: no disponible; los datos de entrenamiento del modelo base no se detallan.
- Idiomas soportados: no disponibles; no hay evaluacion multilingue publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales ni condiciones de atribucion; conviene revisar el texto completo de la licencia antes de produccion.
- El proyector de vision es obligatorio para entradas de imagen; sin `mmproj-F16.gguf` el modelo solo acepta texto.
- La decodificacion especulativa depende de llama.cpp b12818+ y del flag `--spec-type draft-dspark`; versiones anteriores no la soportaran.
- La cuantizacion se hara sobre el modelo base de 26,07B con 128 expertos completos; los resultados podrian variar al utilizar otros checkpoints derivados.

## Enlaces

- Hugging Face (repositorio de este modelo): https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper arXiv: https://arxiv.org/abs/2612.43567
- PDF del paper: https://arxiv.org/pdf/2612.43567
- AlphaXiv: https://www.alphaxiv.org/abs/2612.43567
- DOI: https://doi.org/10.48550/arXiv.2612.43567
- Preprint previo en Zenodo: https://zenodo.org/badge/DOI/10.5281/zenodo.25058774
- Codigo y benchmarks: https://github.com/saim-x/inkling-prune
- Coleccion completa en Hugging Face: https://huggingface.co/collections/saimcodes/inkling-2-mini-loop-aware-compression-la-quant-and-la-reap-6b216e0be882b9463fb23586
- Perfil ORCID del autor: https://orcid.org/0009-0002-0077-6012
- Cuenta del autor en X: https://x.com/saimcodes
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
