# SLM-Records/fromziro__Er-Tiny-1.3M

## Resumen

Er-Tiny-1.3M es un modelo de lenguaje pequeno (SLM) de 1,33 millones de parametros desarrollado por Paul Courneya y Jonathan Ly dentro de la familia Er, publicada en el Hub bajo la organizacion SLM-Records. Es un modelo de generacion de texto autoregresiva con arquitectura Qwen3.5, disenado como experimento de escalado extremo hacia abajo: 7 capas, dimension oculta de 112 y un vocabulario reducido de 2564 tokens, entrenado sobre 34,8 mil millones de tokens de nueve fuentes de texto en ingles.

Su relevancia es metodologica, no aplicada. Permite estudiar el comportamiento de una arquitectura transformer moderna a una escala en la que el modelo apenas adquiere competencia linguistica basica (BLiMP 66,20%, HellaSwag 27,58%), sirviendo como referencia de suelo para curvas de escalado, comparaciones de familias SLM y experimentos docentes de entrenamiento completo. El entrenamiento completo se realizo en 38 horas sobre dos NVIDIA RTX 5070, lo que lo convierte en un caso reproducible con hardware de consumo.

No esta pensado para produccion: el propio autor advierte que no puede mantener conversaciones, razonar, programar ni responder preguntas, y que casi siempre produce afirmaciones no factuales. Su valor esta en la investigacion educativa, el fine-tuning experimental y el despliegue en dispositivos extremadamente limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, tag del Hub `qwen3_5_text`) |
| Parametros totales | 1,33 M (1.332.744 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el codigo de ejemplo carga float16 en CUDA y float32 en CPU/MPS) |
| Idiomas soportados | ingles (codigo `en`) |
| Licencia | Apache 2.0, con aviso del autor de leer el fichero LICENSE.txt antes de usar, distribuir, vender o modificar |
| Formato de pesos | safetensors (PyTorch, compatible con `transformers`) |

Detalles adicionales de arquitectura declarados en la model card: hidden size 112, 7 capas, intermediate size 311 (expansion de 2,7x), 4 cabezas de atencion, 1 cabeza KV (GQA), dimension de cabeza 28, vocabulario 2564 y contexto maximo 384.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 con atencion por grupos (4 cabezas de consulta frente a 1 cabeza KV), lo que reduce el coste de memoria del KV cache pero con un contexto maximo de solo 384 tokens. La configuracion es deliberadamente minima: 7 capas de 112 dimensiones y FFN de 311, con un tokenizer compartido por toda la familia Er (que incluye modelos de distinto tamano entrenados con el mismo dataset y numero de tokens, para permitir comparaciones controladas).

El entrenamiento consumio 34,8B tokens en una sola epoca, con longitud de secuencia 384 y batch size 384. La composicion del corpus es mayoritariamente web educativo: FineWeb-edu (28,2%, 35 GB), DCLM-Edu (16,1%), The Pile deduplicated (16,1%), FineWeb-HQ (16,1%), FineMath (10,5%), Cosmopedia-v2 (5,6%), Wikipedia (4,0%), Python normalizado de NpSetPython-Edu (2,8%) y un 0,5% miscelaneo con LessWrong, configuraciones de HF y model cards. El schedule de learning rate es WSD (warmup 0,02, fase estable 0,73, decaimiento 0,25) con pico de 3,3e-3, AdamW con betas (0,9, 0,95), gradient clipping 1,0, gradient checkpointing activado y `torch.compile` en modo `max-autotune-no-cudagraphs`, todo en bfloat16. No se documenta RLHF, DPO ni fine-tuning de instrucciones. La perdida final es 3,023 en entrenamiento y 3,024 en validacion (split de evaluacion del 0,25%), sin divergencia apreciable entre ambas.

Hardware de entrenamiento: dos NVIDIA RTX 5070 para el entrenamiento y un AMD Ryzen 5 2600 para la tokenizacion; tiempo total de 38 horas.

## Capacidades

- Generacion de texto libre corto en ingles, a partir de un prompt; el ejemplo de la model card parte de "Artificial intelligence is".
- Modelado de continuaciones linguisticas a nivel de n-gramas y sintaxis superficial, medido con BLiMP (66,20%).
- Capacidad muy limitada de sentido comun y conocimiento enciclopedico: HellaSwag 27,58%, SciQ 57,50%, PiQA 52,39%.
- Aritmetica elemental muy debil (ArithMark-2.0 27,12%), sin razonamiento multi-paso.
- No dispone de soporte de tool calling ni function calling documentado.
- No dispone de modo agente, thinking mode, vision ni audio.
- Multilingue: solo ingles.
- No hay modo chat ni plantilla de instrucciones publicada; es un modelo de completado puro.

## Casos de uso

- Investigacion educativa sobre escalado: el modelo permite reproducir el entrenamiento completo (38 horas en dos RTX 5070) y estudiar curvas de perdida y comportamiento a 1,33M de parametros con un pipeline bien documentado.
- Punto de referencia ("baseline") en estudios comparativos de SLMs: al compartir tokenizer, dataset y numero de tokens con el resto de la familia Er, sirve para aislar el efecto del tamano del modelo.
- Pruebas de infraestructura y de frameworks: su huella de memoria minima lo hace util para validar pipelines de `transformers`, `torch.compile`, carga de safetensors o servidores de inferencia sin consumir GPU.
- Fine-tuning educativo: tareas de clasificacion o continuacion sobre corpus muy especificos (por ejemplo, dominios tecnicos pequenos) donde el coste de ajuste es de minutos y no de horas.
- Despliegue en microcontroladores o dispositivos embebidos: con 1,33M de parametros, en float16 son ~2,7 MB, apto para entornos con menos de 10 MB de RAM donde no cabe ningun modelo mayor.
- Generacion de prototipos de texto sintetico y experimentos de privacidad diferencial o destilacion, donde el modelo actua como caballo de Troya docente para modelos mas grandes.
- Tests de regresion en pipelines de evaluacion de SLMs (por ejemplo, sobre el Open SLM Leaderboard) para comprobar que los arneses de evaluacion funcionan a escala minima.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Tarea | Er-Tiny-1.3M |
|---|---|
| BLiMP | 66,20% |
| ARC Easy | 30,13% |
| HellaSwag | 27,58% |
| PiQA | 52,39% |
| SciQ | 57,50% |
| SWAG | 32,50% |
| Winogrande | 49,80% |
| ArithMark-2.0 | 27,12% |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; el autor remite al espacio [Open_SLM_Leaderboard](https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard) para comparar con modelos similares. La perdida final es 3,024 (val) y 3,023 (train).

## Requisitos de hardware

- Inferencia en float16: aproximadamente 2,7 MB de pesos mas el KV cache (minimo, con 1 cabeza KV y 384 de contexto). En float32, entorno a 5,3 MB.
- Cabe sobradamente en cualquier GPU de consumo (RTX 4090, RTX 5070, RTX 3060), en Apple Silicon via MPS, e incluso en CPU de escritorio o en un Raspberry Pi moderno.
- No requiere A100 ni H100; cualquier acelerador con al menos 8 MB de memoria es suficiente.
- Despliegue: compatible con `transformers` (probado en el ejemplo del autor con `AutoModelForCausalLM`), y dado el formato safetensors puede convertirse a GGUF para llama.cpp/Ollama; no hay receta publicada para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. Con 1,33M de parametros el throughput estara dominado por el coste de tokenizacion y de bucle autoregresivo, no por los calculos; en una RTX 5070 se esperan cientos de tokens por segundo, pero sin cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Er-Tiny-1.3M | 1,33 M | 384 | Apache 2.0 | Familia Er, dataset compartido con el resto de la familia |
| Otros modelos de la familia Er | no disponible | no disponible | Apache 2.0 | Misma tokenizer, dataset y numero de tokens segun la model card; escalados a mayor tamano |
| TinyStories / modelos <=5M | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

No hay comparativa cuantitativa publicada en la informacion disponible. El autor remite al Open SLM Leaderboard para comparaciones con otros modelos pequenos.

## Limitaciones y advertencias

- El propio autor declara que el modelo no puede conversar, razonar, programar ni responder preguntas, y que "casi siempre es no factual". Es un modelo experimental, no un asistente.
- Contexto maximo de solo 384 tokens: no hay gestion de contexto largo ni tecnicas de ventana deslizante documentadas.
- Entrenado exclusivamente en ingles; no hay cobertura multilingue.
- Riesgo muy alto de alucinacion y de texto incoherente; cualquier uso en produccion requeriria validacion humana o filtros posteriores.
- Sesgos y toxicidades no evaluadas: no se publican analisis de sesgo, y al entrenar sobre Common Crawl filtrado por criterios de calidad educativa es probable la presencia de sesgos de dominio y de estilo anglosajon.
- Licencia Apache 2.0 en el Hub, pero la model card exige leer el fichero `LICENSE.txt` antes de usar, distribuir, vender o modificar; conviene verificar ese texto antes de cualquier uso comercial.
- El ejemplo de inferencia desactiva `use_cache` (cache de KV), lo que penaliza la latencia en entornos de generacion larga; no se documenta la razon.
- Tamanos y recursos: el repo del Hub aparece con tamano 0.0 GB y 0 descargas, lo que sugiere un modelo experimental no mantenido.
- No hay plantilla de chat ni instrucciones especiales, por lo que integrar el modelo en pipelines de instrucciones convencionales puede producir resultados inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/fromziro__Er-Tiny-1.3M
- Licencia en el repo original: https://huggingface.co/fromziro/Er-Tiny-1.3M/blob/main/LICENSE.txt
- Open SLM Leaderboard (referencia comparativa): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset FineWeb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset The Pile Deduplicated: https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset LessWrong: https://huggingface.co/datasets/Harley-ml/lesswrong
- Dataset HFMC: https://huggingface.co/datasets/Harley-ml/HFMC
- Dataset NPset-2-Python-Edu: https://huggingface.co/datasets/AxiomicLabs/NPset-2-Python-Edu
