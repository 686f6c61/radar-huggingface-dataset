# sferical-ai/sferical-1B-base

## Resumen

sferical-1B-base es un modelo de lenguaje de 925 millones de parametros (0,93B) entrenado desde cero por Sferical sobre texto web educativo en ingles. Se trata de un transformer decoder-only de estilo Llama con 16 capas, anchura de 2.048 y atencion multi-cabeza convencional (16 cabezas de query y 16 de key/value), lo que lo situa en la categoria de modelos pequenos de investigacion. Su ventana de contexto es de 2.048 tokens y emplea un vocabulario de 50.304 entradas basado en el tokenizador tiktoken `gpt2` con cuatro tokens de chat adicionales.

El modelo se presenta explicitamente como un proyecto educativo y de demostracion: el autor lo describe como un ejercicio para mostrar el ciclo de vida completo del entrenamiento de un LLM en su propio cluster de GPU. Se entreno sobre unos 20.000 millones de tokens de FineWeb-Edu, un subconjunto filtrado de Common Crawl con contenido educativo en ingles, en 19.073 pasos de 1.048.576 tokens cada uno, utilizando 16 GPU NVIDIA GB300 durante 1,85 horas.

Su relevancia es fundamentalmente didactica y de investigacion sobre entrenamiento desde cero a pequena escala. No es un modelo orientado a produccion: es un modelo base que continua texto, sin alineamiento de seguridad ni ajuste por instrucciones, y sus pesos no son checkpoints compatibles con `transformers`, lo que limita su adopcion fuera del ecosistema de codigo del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 925.173.760 (0,93B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (repo en bfloat16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (otros idiomas mucho menos fiables) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) + config.json propio (no transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con 16 capas, anchura de 2.048, 16 cabezas de query y 16 cabezas de key/value (sin GQA), anchura de feed-forward de 5.632 con activacion SwiGLU y embeddings atados (tied). El vocabulario es de 50.304 tokens, construido sobre el tokenizador tiktoken `gpt2` mas cuatro tokens de chat. Los pesos del repositorio estan en bfloat16.

El entrenamiento consistio en un preentrenamiento puro sobre aproximadamente 20.000 millones de tokens de FineWeb-Edu (`sample/100BT`, 28 ficheros parquet), en 19.073 pasos de 1.048.576 tokens cada uno, con 16 GPU NVIDIA GB300 y un tiempo total de 1,85 horas. No se menciona en la model card ninguna fase de RLHF, DPO, SFT ni ajuste por instrucciones: es un modelo estrictamente base. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas; el diseno es deliberadamente clasico y orientado a la ensenanza.

## Capacidades

- Generacion de texto por continuacion: el modelo completa secuencias a partir de un prefijo, sin seguir instrucciones de forma fiable.
- Capacidad limitada de razonamiento y conocimiento general, heredada del corpus educativo de FineWeb-Edu.
- Rendimiento muy bajo en matematicas y razonamiento multi-paso (GSM8K 5-shot: 0,014).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: practicamente limitadas al ingles; otros idiomas son mucho menos fiables segun el autor.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- No dispone de alineamiento de seguridad ni de red-teaming sistematico.

## Casos de uso

- Docencia sobre entrenamiento de LLMs: el modelo sirve como ejemplo reproducible de un pipeline completo de preentrenamiento desde cero (tokenizacion, configuracion, entrenamiento y evaluacion) en un cluster pequeno de GPU.
- Investigacion en eficiencia de entrenamiento: permite estudiar la relacion entre tokens vistos (20B), numero de parametros (0,93B) y metricas como HellaSwag en un regimen de compute relativamente bajo.
- Experimentos de continuacion de texto controlada: util para probar tecnicas de decodificacion (temperatura, top-k) sobre un modelo base pequeno con contexto de 2.048 tokens.
- Evaluacion comparativa de modelos pequenos: sirve como linea base para comparar con Pythia-1B o GPT-2 XL en tareas de sentido comun y comprension lectora.
- Estudio de sesgos y memorizacion en datos web: al entrenarse sobre Common Crawl filtrado, es un sujeto de analisis para medir reproduccion de contenido toxico, sesgado o memorizado del corpus.
- Prototipado de infraestructura de inferencia: su tamano (1,9 GB en bf16) permite desplegarlo en una sola GPU consumer para probar servidores de inferencia, aunque requiere el cargador propio del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Modelo | HellaSwag (evaluador del proyecto) |
|---|---:|
| sferical-1B-base | 0,452 |
| Pythia-1B (300B tokens) | 0,445 |
| GPT-2 XL (1,5B) | 0,489 |

Resultados con lm-evaluation-harness (prefijo `<|endoftext|>` igual al usado en entrenamiento):

| Benchmark | Resultado |
|---|---:|
| HellaSwag | 0,478 |
| ARC-Easy | 0,597 |
| ARC-Challenge | 0,326 |
| PIQA | 0,706 |
| WinoGrande | 0,534 |
| MMLU (5-shot) | 0,262 |
| GSM8K (5-shot) | 0,014 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bfloat16 para los pesos (1,9 GB de repo), mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB con contexto completo de 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el entrenamiento se realizo en 16 NVIDIA GB300, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs de 8 GB.
- Opciones de despliegue: no hay soporte directo en vLLM, TGI, llama.cpp u Ollama porque los pesos no son checkpoints de `transformers`; el cargador previsto es `sferical_llm.hub.load` del codigo educativo del autor (repositorio privado para participantes del curso).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| sferical-1B-base | 0,93B | 2.048 | 0,452 (evaluador propio) / 0,478 (harness) | Apache 2.0 | Pesos publicos, cargador propio |
| Pythia-1B | 1B | 2.048 | 0,445 (evaluador propio) | Apache 2.0 | Pesos transformers publicos |
| GPT-2 XL | 1,5B | 1.024 | 0,489 (evaluador propio) | MIT (pesos) | Pesos transformers publicos |

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones de forma fiable; una pregunta suele continuarse como si fuera una pagina web o una FAQ.
- Alucinacion frecuente: afirma hechos plausibles pero falsos; requiere verificacion contra fuentes fiables.
- Debilidad en aritmetica y razonamiento multi-paso (GSM8K 5-shot de 0,014).
- Conocimiento limitado por la fecha de corte de los datos de entrenamiento.
- Funciona mejor en ingles; otros idiomas son mucho menos fiables.
- Los datos web pueden contener material toxico, sesgado, personal o con copyright; el modelo puede reproducirlo y memorizar fragmentos del corpus.
- Puede generar hasta llenar el contexto; el llamador debe imponer un limite de tokens.
- No se ha realizado red-teaming ni alineamiento de seguridad; se recomienda supervision humana.
- Restricciones de licencia: los pesos son Apache 2.0, pero los avisos de atribucion de FineWeb-Edu (ODC-BY 1.0) y de Common Crawl deben conservarse en usos derivados.
- Los pesos no son compatibles con `AutoModelForCausalLM.from_pretrained`; requieren el cargador del proyecto, lo que dificulta su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sferical-ai/sferical-1B-base
- Modelo chat relacionado: https://huggingface.co/sferical-ai/sferical-1B-chat
- Modelo 8B base relacionado: https://huggingface.co/sferical-ai/sferical-8B-base
- Modelo 8B chat relacionado: https://huggingface.co/sferical-ai/sferical-8B-chat
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
- Terminos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Perfil del autor en Hugging Face: https://huggingface.co/sferical-ai
