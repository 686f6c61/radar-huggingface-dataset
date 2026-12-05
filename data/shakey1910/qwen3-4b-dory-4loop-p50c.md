# shakey1910/Qwen3-4B-Dory-4Loop-p50c

## Resumen

Qwen3-4B-Dory-4Loop-p50c es una variante experimental del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario shakey1910 en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional, sino de una modificación arquitectónica aplicada en tiempo de inferencia sobre los pesos originales de Qwen3-4B: se introduce un grafo de ejecución recurrente de estilo Dory que repite el bloque de capas 8 a 27 un número configurable de veces (K), sin ningún entrenamiento adicional. La estabilidad numérica se consigue mediante una proyección de norma en doble esfera (Dual-Sphere Norm Projection) con un factor de reinyección alpha de 0,15 y una edición de rango 1 denominada p50c.

El modelo conserva los 4.022.468.096 parámetros del Qwen3-4B original y su licencia Apache 2.0, y su interés reside en que demuestra que es posible aplicar recurrencia sobre un transformer denso ya entrenado manteniendo la distribución de salida prácticamente intacta: en K=1 la perplejidad coincide con la del modelo base hasta cuatro decimales, y en K=2 la degradación media en siete benchmarks es de solo -0,42 puntos porcentuales, con mejoras marginales en MBPP-Sanitized (+0,78), HellaSwag (+0,14) y ARC-Challenge (+0,09).

Es relevante ahora como banco de pruebas para investigadores que exploran arquitecturas recurrentes o looped transformers sin presupuesto de preentrenamiento: el autor concluye explícitamente que la recurrencia sin entrenamiento preserva la estabilidad pero no reproduce las ganancias del 3-8 % de los modelos looped entrenados nativamente, y recomienda como siguiente paso un fine-tuning LoRA sobre las capas 8-27 con K aleatorio en {1, 2, 4}. La implementación requiere `trust_remote_code=True` y un fichero `modeling_qwen3_dory.py` con código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con grafo de ejecucion recurrente Dory sobre capas 8-27; requiere codigo personalizado (`modeling_qwen3_dory.py`) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B, valor no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors y la evaluacion se hizo en float16 y se recomienda bfloat16 |
| Idiomas soportados | No disponible en la model card (heredados de Qwen3-4B, no confirmados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos intactos de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros con atencion por causal estandar. La modificacion Dory inserta un driver de bucle en la capa 27 que vuelve a ejecutar el bloque de capas 8 a 27 un numero configurable de veces (`dory_num_loops`, con valores recomendados 1, 2 o 4). Para evitar la divergencia del estado oculto tras pasadas repetidas se aplica Dual-Sphere Norm Projection con `dory_alpha_reinjection=0.15` (0,25 minimiza la NLL en GSM8K), acompanada de una edicion de rango 1 llamada p50c que garantiza que en K=1 la salida sea identica a la del modelo base. La cache KV se gestiona en modo `last_loop`, lo que mantiene un consumo de memoria KV de 1,0x respecto al modelo sin recurrencia.

No hay entrenamiento ni fine-tuning: el autor lo describe como adaptacion multi-loop con cero entrenamiento. Las 20 capas compartidas nunca fueron entrenadas con recurrencia, de modo que el bucle preserva la estabilidad de la distribucion en lugar de aportar mejoras de razonamiento. La evaluacion se realizo en Kaggle sobre 2x Tesla T4 en float16 con decodificacion greedy y `use_cache=False` para las mediciones de perplejidad. El siguiente paso recomendado por el autor es un fine-tuning LoRA sobre las capas 8-27 con K aleatorio en {1, 2, 4}.

## Capacidades

- Generacion de texto y razonamiento general heredados de Qwen3-4B, con rendimiento en K=1 identico al modelo base.
- Generacion de codigo: 78,66 % pass@1 en HumanEval y 71,98 % pass@1 en MBPP-Sanitized en K=1.
- Razonamiento matematico: 92,19 % exact match en GSM8K en K=1.
- Seguimiento de instrucciones: 71,16 % prompt_strict en IFEval en K=1.
- Razonamiento de sentido comun: 67,65 % acc_norm en HellaSwag y 66,14 % acc en WinoGrande en K=1.
- Control explicito del numero de pasadas recurrentes (K=1, 2 o 4) mediante configuracion, lo que permite explorar el equilibrio entre coste computacional y calidad.
- Soporte de tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada (la model card no los menciona para esta variante).
- Capacidades multilingues: no documentadas en la model card de esta variante.

## Casos de uso

- Investigacion en arquitecturas recurrentes: sirve como linea base controlada para medir el efecto de la recurrencia sin entrenamiento sobre un transformer denso ya entrenado, comparando K=1, 2 y 4 con las metricas de la model card.
- Experimentos de fine-tuning LoRA sobre capas recurrentes: el propio autor propone entrenar las capas 8-27 con K aleatorio en {1, 2, 4}; este checkpoint actua como inicializacion estable para ese entrenamiento.
- Generacion de codigo en entornos de investigacion: con 78,66 % pass@1 en HumanEval y 71,98 % en MBPP-Sanitized, es util para prototipos de asistencia a programacion donde se quiera evaluar si la recurrencia ayuda en tareas de codigo.
- Razonamiento matematico de varios pasos: el 92,19 % en GSM8K en K=1 lo hace adecuado para tutoria o resolucion de problemas aritmeticos en pruebas internas, aunque el autor advierte que K=2 reduce esta metrica a 91,08 %.
- Evaluacion comparativa de eficiencia: al mantener la cache KV en 1,0x y permitir K configurable, permite estudiar el coste real de pasadas adicionales frente a la ganancia marginal en tareas como MBPP-Sanitized (+0,78) o HellaSwag (+0,14).
- Analisis de estabilidad numerica: la proyeccion de norma en doble esfera y el modo `last_loop` lo convierten en un caso de estudio para medir divergencia de estados ocultos en transformers con pasadas repetidas.
- Clasificacion y respuesta a preguntas de opcion multiple: los resultados en ARC-Challenge (54,01 % en K=1) y WinoGrande (66,14 %) permiten usarlo en pipelines de evaluacion de razonamiento cientifico y de sentido comun.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en 2x Tesla T4 con float16 y decodificacion greedy:

| Benchmark | Split (N) | Metrica | K=1 | K=2 | Delta (1 a 2) |
|---|---|---|---|---|---|
| MBPP-Sanitized | sanitized test (257) | pass@1 | 71,98 % | 72,76 % | +0,78 % |
| HellaSwag | validation (10.042) | acc_norm | 67,65 % | 67,79 % | +0,14 % |
| ARC-Challenge | test (1.172) | acc_norm | 54,01 % | 54,10 % | +0,09 % |
| IFEval | train (541) | prompt_strict | 71,16 % | 70,98 % | -0,18 % |
| WinoGrande | winogrande_xl val (1.267) | acc | 66,14 % | 65,90 % | -0,24 % |
| GSM8K | main test (1.319 / 1.088 en K=2) | EM | 92,19 % | 91,08 % | -1,11 % |
| HumanEval | test (164) | pass@1 | 78,66 % | 76,22 % | -2,44 % |
| Media 7 tareas | — | — | 71,68 % | 71,26 % | -0,42 % |

Perplejidad y NLL en slices held-out de 32 muestras, `use_cache=False`, `max_seq_len=512`, float16:

| Modelo / configuracion | GSM8K NLL | GSM8K PPL | WikiText-2 NLL | WikiText-2 PPL |
|---|---|---|---|---|
| Qwen/Qwen3-4B base | 1,5284 | 4,61 | 2,7874 | 16,24 |
| Dory-p50c K=1, alpha=0,15 | 1,5284 | 4,61 | 2,7874 | 16,24 |
| Dory-p50c K=2, alpha=0,15 | 1,5257 | 4,60 | 2,7820 | 16,15 |
| Dory-p50c K=4, alpha=0,15 | 1,5251 | 4,60 | 2,7817 | 16,15 |
| Dory-p50c K=2, alpha=0,25 | 1,5207 | 4,58 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: en float16 los 4.022 millones de parametros ocupan aproximadamente 8 GB de pesos; en bfloat16, lo mismo. La cache KV en modo `last_loop` mantiene un factor de 1,0x respecto al modelo sin recurrencia.
- GPU recomendadas: el autor evaluo en 2x Tesla T4 (16 GB cada una) en float16; una unica GPU de 16 GB o superior deberia bastar para inferencia. Para bfloat16 se recomienda Ampere o superior (A100, H100, RTX 3090/4090).
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y modelos con 16 GB o mas, usando float16 o bfloat16. La cuantizacion a 8 o 4 bits no esta documentada en la model card.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` (`AutoConfig`, `AutoModelForCausalLM`, `AutoTokenizer`) y `trust_remote_code=True`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI; al requerir codigo personalizado (`modeling_qwen3_dory.py`), la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput: no disponibles. Cabe esperar un coste computacional proporcional a K, ya que las capas 8-27 se ejecutan K veces, aunque la model card no publica mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Dory-4Loop-p50c | 4,02 B | no disponible | GSM8K 92,19 %, HumanEval 78,66 %, MBPP-S 71,98 % (K=1) | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible en la informacion | Identico a Dory en K=1 segun la model card | Apache 2.0 | Hugging Face, transformers estandar |
| Modelos looped entrenados nativamente | no disponible | no disponible | Ganancias de +3 % a +8 % citadas por el autor, sin modelos concretos identificados | no disponible | no disponible |

La comparativa con alternativas concretas de la misma categoria (por ejemplo, otros transformers recurrentes o variantes looped de 4.000 millones de parametros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La recurrencia no aporta mejoras reales de calidad: la media de siete benchmarks cae -0,42 % en K=2, con perdidas notables en HumanEval (-2,44 %) y GSM8K (-1,11 %). El autor lo atribuye a la ausencia de entrenamiento looped.
- Requiere `trust_remote_code=True` y ejecuta codigo personalizado del repositorio (`modeling_qwen3_dory.py`); conviene auditar ese fichero antes de desplegarlo en produccion.
- El parametro `dory_num_loops` debe fijarse en `AutoConfig` antes de llamar a `from_pretrained()`; si se omite, el driver de bucle se inicializa con el valor por defecto y el comportamiento puede no ser el esperado.
- La evaluacion se realizo en 2x Tesla T4 con float16 y decodificacion greedy; no hay datos de robustez en bfloat16, cuantizacion o decodificacion sampling.
- No hay informacion sobre sesgos, tasas de alucinacion o comportamiento multilingue especificos de esta variante; solo se puede asumir lo heredado de Qwen3-4B, no verificado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental del checkpoint y la falta de benchmarks en produccion desaconsejan su uso directo en sistemas criticos sin evaluacion propia.
- El repositorio tiene 168 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El autor recomienda explicitamente el fine-tuning LoRA sobre las capas 8-27 antes de esperar ganancias comparables a las de modelos looped entrenados nativamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shakey1910/Qwen3-4B-Dory-4Loop-p50c
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset WinoGrande: https://huggingface.co/datasets/allenai/winogrande
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
