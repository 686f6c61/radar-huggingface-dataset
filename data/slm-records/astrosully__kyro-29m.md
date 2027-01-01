# SLM-Records/Astrosully__Kyro-29M

## Resumen
Kyro-29M es un modelo de lenguaje de 29,13 millones de parametros desarrollado por SLM-Records (Astrosully) y entrenado desde cero sobre 30.000 millones de tokens en ingles. Se trata de un transformer decoder-only de 6 capas, ancho 448 y 7 cabezas de atencion (dimensión 64), con una ventana de contexto de 512 tokens y un vocabulario de 16.384 tokens en BPE a nivel de byte.

Su interes no reside en la escala (es deliberadamente diminuto) sino en el proceso: la arquitectura y la receta de entrenamiento no fueron disenadas a mano, sino descubiertas por un agente de investigacion autonomo que ejecuto cientos de experimentos cronometrados de 5 minutos en una GPU de portatil (RTX 4060 Laptop) sobre TinyStories. La configuracion ganadora se congelo y se entreno a escala completa en una unica tirada de 14,9 horas sobre una RTX 5090, con un coste computacional de unos 5,2 x 10^18 FLOPs.

El repositorio contiene el modelo base (pretrained); la version instruida se publica por separado como Kyro-29M-Instruct. La licencia Apache 2.0, el formato safetensors en float32 y una implementacion de unas 200 lineas que solo requiere PyTorch, safetensors y tiktoken lo hacen util para experimentacion didactica y para validar recetas de entrenamiento a bajo coste, no para tareas de produccion serias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pre-norm; RMSNorm sin parametros, MLP SwiGLU (expansion 8/3), RoPE parcial, value residual, atajos U-Net, token smear |
| Parametros totales | 29.125.844 (~29,13 M; 14,7 M en embedding de entrada y cabeza de salida) |
| Parametros activos | No aplica: no es MoE (denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible en la informacion (los pesos se publican en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 117 MB); tokenizador en formato tiktoken (`kyro.tiktoken`) mas `tokenizer_config.json` |
| Capas / ancho / cabezas | 6 / 448 / 7 (dimension de cabeza 64) |
| Vocabulario | 16.384 tokens (BPE a nivel de byte) |
| Tokens de entrenamiento | 30.000 millones (~1.030 tokens por parametro) |
| Coste de entrenamiento | ~5,2 x 10^18 FLOPs; 14,9 h en 1 x RTX 5090 |
| Perplejidad (validacion) | 1,084 bits por byte en FineWeb-Edu |
| Libreria | pytorch (no es una arquitectura `transformers`; `AutoModel` no la carga) |

## Arquitectura y entrenamiento
Kiro-29M es un transformer decoder-only pre-norm descendiente de nanochat de Karpathy, al que se anadieron cuatro mecanismos que el agente de investigacion conservo porque reducian mediblemente el loss a presupuesto de tiempo fijo. La configuracion base incluye RMSNorm sin parametros, MLP SwiGLU con factor de expansion 8/3, embeddings de entrada y salida no atados (sin pesos compartidos), sin sesgos (biases) y sin logit softcap.

Las innovaciones principales son: (1) RoPE parcial, aplicado solo al primer cuarto de cada cabeza de 64 dimensiones, mientras la otra mitad no lleva senal de posicion; (2) escalares residuales y de skip de entrada por capa, de modo que cada bloque recibe λ_res·x + λ_0·x₀, donde x₀ es el embedding normalizado; (3) value residual al estilo ResFormer (arXiv 2410.17897), por el que las capas 1 a 5 suman a sus propios valores de atencion un multiplo aprendido de los valores de la capa 0; y (4) atajos U-Net, donde la capa 5−i reincorpora la entrada de la capa i mediante un escalar aprendido. Se anade ademas un token smear, una puerta aprendida por canal que mezcla el embedding de cada posicion con el del token anterior de forma estrictamente causal. Todos estos parametros extra se inicializan a cero, por lo que el modelo arranca como un transformer plano y aprende cuanto de cada componente usar. La cabeza de salida se entrena con Muon en lugar de AdamW, con un tamano de update del doble que el de una matriz de bloque.

El diseno se obtuvo mediante un bucle de autoresearch: un agente LLM modifica un unico `train.py` y cada edicion se entrena durante exactamente 5 minutos en una RTX 4060 Laptop GPU sobre TinyStories con el mismo tokenizador de 16K. El harness solo acepta el cambio si mejora la metrica de validacion (bits por byte) por encima del ruido medido, y aplica controles de honestidad: las metricas las mide el harness y nunca el agente, se ejecutan tests de causalidad y de fuga de datos en cada candidato, se imponen una banda de recuento de parametros y una reserva de VRAM, y el codigo corre en una burbuja de sandbox sin red. Los candidatos prometedores se re-auditan a los 15 minutos para distinguir una ganancia real de un arranque mas rapido. Se mantuvieron Muon para matrices con LR alto (0,08 en un batch de referencia de 2^19 tokens) y momentum constante 0,95, 32K tokens por paso, decaimiento lineal del LR hasta cero junto con el weight decay, preferencia por redes anchas y poco profundas frente a profundas y estrechas, y vocabulario de 16K. Se rechazaron, tras medirlos, differential attention, hyper-connections, QK-norm, atencion comprimida, memoria de n-gramas y pesos ternarios.

Las fuentes de datos declaradas son FineWeb-Edu, SmolLM-Corpus, FineMath y Wikipedia (Wikimedia). La model card no detalla la mezcla exacta, el protocolo de RLHF/DPO ni el esquema de calentamiento; el entrenamiento descrito es exclusivamente preentrenamiento autoregresivo.

## Capacidades
- Generacion de texto autoregresivo en ingles con prompts libres; el ejemplo oficial usa temperatura 0,7.
- Continuacion y razonamiento de sentido comun ligero: puntuaciones por encima del azar en HellaSwag (29,4%), PIQA (58,7%) y SciQ (63,3%), lejos aun de un asistente util.
- Aritmetica y preguntas de cultura general de forma limitada (37,2% en ArithMark 3.0, 25% en LAMBADA OpenAI).
- Conocimiento cientifico basico y preguntas de opcion multiple en ingles (ARC-Easy 41%, ARC-Challenge 23,2%).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso; la ventana de 512 tokens limita el encadenamiento.
- No soporta vision, audio ni modo de razonamiento explicito (no hay etiquetas think).
- No es multilingue: solo ingles.
- Se distribuie con codigo propio (`modeling_kyro.py`, ~200 lineas) y tokenizador tiktoken sin pickles, lo que facilita la inspeccion completa del pipeline.

## Casos de uso
- Docencia y laboratorio de LLM desde cero: el repositorio permite cargar el modelo con `modeling_kyro.load(path)` y estudiar capa a capa un transformer real de 29M entrenado en una sola GPU, incluidos value residual, atajos U-Net y token smear.
- Validacion de recetas de entrenamiento: sirve como referencia reproducible (5,2 x 10^18 FLOPs, 30B tokens, 14,9 h en RTX 5090) para comparar hiperparametros de Muon, decaimiento lineal de LR o vocabulario de 16K frente a alternativas.
- Experimentos de busqueda arquitectonica autonomos: el harness descrito (5 minutos por edicion, tests de causalidad y fuga de datos, re-auditoria a 15 minutos) se puede reutilizar para avaluar cambios en `train.py` con presupuesto de tiempo fijo.
- Prototipado de utilidades de tokenizacion y cuantizacion: al pesar solo 117 MB en float32 y usar tiktoken, es adecuado para pruebas de integracion de tokenizadores BPE y de conversion a formatos de inferencia en CPU.
- Generacion de texto de bajo coste en entornos embebidos: con 512 tokens de contexto y sin requisitos de GPU, puede ejecutarse en CPU para tareas triviales de continuacion en ingles, siempre que no se espere precision factual.
- Base para experimentos de destilacion y fine-tuning de juguete: su tamano permite entrenar adaptadores o reentrenar la cabeza de salida en un portatil, como demuestra el propio proceso de autoresearch sobre TinyStories.
- Generacion de datos sinteticos de baja calidad para pruebas de pipelines: util para llenar sistemas de evaluacion o de monitorizacion con texto ingles realista sin coste de API.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (0-shot; `verified: false`, es decir, no verificados de forma independiente):

| Benchmark | Metrica | Kyro-29M |
|---|---|---|
| HellaSwag | acc_norm | 29,4 |
| ARC-Easy | acc_norm | 41,0 |
| ARC-Challenge | acc_norm | 23,2 |
| PIQA | acc_norm | 58,7 |
| SciQ | acc_norm | 63,3 |
| LAMBADA (OpenAI) | acc | 25,0 |
| ArithMark 3.0 | acc_norm | 37,2 |

Dato adicional declarado por el autor: 1,084 bits por byte en la validacion de FineWeb-Edu. No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K) ni comparativas numericas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos ocupan 117 MB en float32; con activaciones y cache KV para 512 tokens, el consumo desplaza holgadamente cualquier GPU consumer. No se han publicado medidas exactas de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento completo se hizo en 1 x RTX 5090, y el bucle de autoresearch en una RTX 4060 Laptop GPU.
- Cabe en GPU consumer (RTX 4090, RTX 4060 Laptop, etc.) y tambien en CPU: el codigo de carga elige GPU si esta disponible y CPU en caso contrario.
- Opciones de despliegue: inferencia en PyTorch mediante `modeling_kyro.py` y `safetensors` mas `tiktoken`; no se ha validado con vLLM, llama.cpp, Ollama ni TGI, y al no ser una arquitectura `transformers` (`AutoModel` no la carga) haria falta una conversion previa para esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencias contextuales, el propio autor cita nanochat (de Karpathy) como ancestro arquitectonico y SmolLM-Corpus y FineWeb-Edu como corpus de entrenamiento, pero sin datos comparativos de parametros, contexto ni rendimiento. Los motivos de inclusion: escala de ~29M parametros, contexto corto de 512 tokens, licencia Apache 2.0 y disponibilidad en Hugging Face.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Kyro-29M | 29,13 M | 512 | Apache 2.0 | Disponible en Hugging Face |
| Alternativas de ~30M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Escala muy reducida: 29,13 M de parametros, de los cuales 14,7 M se consumen en embedding y cabeza de salida; el rendimiento en tareas de conocimiento y aritmetica es muy bajo (25% en LAMBADA, 23,2% en ARC-Challenge).
- Solo ingles: no hay soporte multilingue y el castellano no esta cubierto.
- Contexto restringido a 512 tokens, insuficiente para documentos largos, resumen generativo o conversaciones multi-turno extensas.
- Riesgo alto de alucinacion y de contenido incoherente, propio de un modelo base sin alineamiento; no se ha aplicado RLHF ni DPO.
- No es un modelo instruido: el repositorio contiene el modelo base; para instrucciones debe usarse Kyro-29M-Instruct, publicado aparte.
- Benchmarks declarados como no verificados (`verified: false`), realizados por el autor; conviene reproducirlos antes de usarlos como referencia.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se han documentado restricciones adicionales, pero el autor no ofrece ninguna garantia sobre el contenido generado.
- Integracion limitada: no es una arquitectura `transformers`, por lo que las herramientas estandar (AutoModel, pipelines, vLLM, TGI) requieren codigo o conversion propios.
- No se han publicado detalles del dataset de preentrenamiento (mezcla exacta, filtrado, decontaminacion) mas alla de los corpus declarados, ni datos de sesgos evaluados.
- Descargas y likes en el momento de la consulta: 0 y 0; no hay evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Astrosully__Kyro-29M
- Version instruida: https://huggingface.co/Astrosully/Kyro-29M-Instruct
- Paper de ResFormer (value residual): https://arxiv.org/abs/2410.17897
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu , https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus , https://huggingface.co/datasets/HuggingFaceTB/finemath , https://huggingface.co/datasets/wikimedia/wikipedia
- Repositorio nanochat (ancestro arquitectonico): no disponible
