# SLM-Records/MinimaLabs__min-spark-1.1

## Resumen

min-spark 1.1 es un modelo de lenguaje de 5.758.572 parametros (5,76M) desarrollado por MinimaLabs y distribuido en el Hub bajo el identificador SLM-Records/MinimaLabs__min-spark-1.1. Se trata de un modelo de la categoria sub-10M, con arquitectura propia denominada Meiosis: un decoder con embeddings atados y un nucleo compartido que se recorre en bucle. Incluye una interfaz de "niveles de esfuerzo" (low, medium, high) que no modula el prompt, sino el numero de pasadas por el nucleo compartido (2, 3 y 4 respectivamente).

La version 1.1 no cambia la arquitectura ni el vocabulario respecto a la 1.0, sino que amplia el entrenamiento con 6,8B tokens adicionales hasta un total de 16,81B tokens. El resultado es una mejora generalizada en evaluaciones zero-shot (BLiMP 71,78%, ARC-Easy 36,45%, PIQA 57,40%) y una ventana de contexto de 512 tokens. Es relevante como referencia de la frontera actual de los modelos por debajo de 10M de parametros y como caso de estudio de arquitecturas con computo recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Meiosis (decoder looped con embeddings atados) |
| Parametros totales | 5.758.572 |
| Parametros activos | no disponible (no es MoE; el coste varia segun el nivel de esfuerzo) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |
| Vocabulario | BPE byte-level de 4.096 tokens |
| Ancho de embedding | 288 |
| Cabezas | 6 query, 2 KV (GQA) |
| Tamano oculto de la FFN | 768 |
| Rango de LoRA | 16 |
| Bloque | 1 prelude, 3 bloques de cuerpo compartidos, 1 coda y RMSNorm final |
| Esfuerzo (numero de bucles) | low = 2, medium = 3, high = 4 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura denominada Meiosis, descrita por el autor como un decoder looped con embeddings atados. La red cuenta con un prelude, tres bloques de cuerpo que se comparten entre pasadas, una coda y una normalizacion RMSNorm final. El ancho de embedding es de 288, con 6 cabezas de query y 2 de key/value bajo atencion de grupo consultado (GQA), FFN de tamano oculto 768 y adaptadores LoRA de rango 16. El vocabulario es un BPE byte-level de 4.096 tokens.

El entrenamiento acumula 16,81B tokens: 10,01B en la fase base y 6,8B en un preentrenamiento continuado que constituye el cambio principal de la version 1.1. No se detalla la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO. La innovacion tecnica destacable es el control de esfuerzo por bucle: los niveles low, medium y high ejecutan el nucleo compartido 2, 3 y 4 veces, concentrando el incremento de computo dentro de la red. Segun el autor, el mayor entrenamiento hace que los niveles altos de esfuerzo dejen de saturarse: la version 1.0 obtenia 905 de Elo en low y se estancaba en 920, mientras que la 1.1 sube de 910 a 935.

## Capacidades

- Generacion de texto autoregresiva en ingles (tareas de evaluacion en lengua inglesa; el detalle de idiomas no esta declarado).
- Tareas de comprension de sentido comun y conocimiento basico: ARC-Easy, ARC-Challenge, HellaSwag y PIQA.
- Calidad gramatical evaluada con BLiMP, con mejora significativa al subir del nivel low a medium.
- Control de esfuerzo computacional mediante los niveles low, medium y high.
- Carga mediante `transformers` con codigo remoto (`trust_remote_code=True`), tanto con `AutoModelForCausalLM` como con la API `pipeline`.
- Script autonomo `generate.py` incluido en el repositorio para inferencia sin Transformers.
- Evaluacion con lotes alineados a la derecha (right-padded batches); la generacion procesa una secuencia cada vez.
- No hay soporte declarado de tool calling, agentes, vision, audio ni modo de razonamiento con tokens intermedios.

## Casos de uso

- Evaluacion academica de arquitecturas recurrente: sirve como linea base reproducible para medir el efecto del numero de pasadas por un nucleo compartido frente a un transformer de profundidad fija.
- Generacion de texto explicita y controlable en entornos de bajo presupuesto: con 5,76M parametros puede ejecutarse en CPU o en GPU integradas para completar prompts cortos en tareas de demostracion.
- Docencia y divulgacion: su implementacion en un unico archivo de codigo y un vocabulario de 4.096 tokens lo hacen adecuado para ilustrar BPE, GQA, embeddings atados y decodificacion autoregresiva.
- Prototipado de infraestructura de inferencia: al no disponer de KV cache y recomputar el prompt en cada token, es un banco de pruebas util para medir cuellos de botella de memoria y latencia en pipelines propios.
- Experimentos de cuantizacion extrema: su tamano reducido permite estudiar el impacto de cuantizaciones de baja precision (no declaradas en la model card) sobre perplejidad byte-level de WikiText-2.
- Filtrado de calidad lingüistica en corpus: las puntuaciones de BLiMP y perplexidad byte-level de WikiText-2 pueden servir como proxies rapidos en investigacion sobre seleccion de datos, siempre con las cautelas debidas.
- Aplicaciones artisticas o de juguete: generacion de continuaciones muy cortas con el nivel `high` funciona como demostracion de hasta donde llega el estado del arte por debajo de 10M de parametros.

## Benchmarks y rendimiento

Resultados zero-shot con `lm-eval 0.4.12`. BLiMP reporta precision; ARC-Easy, ARC-Challenge, HellaSwag y PIQA reportan precision normalizada por longitud; WikiText-2 es perplejidad byte-level (menor es mejor).

| Benchmark | min-spark 1.0 | min-spark 1.1 |
|---|---|---|
| BLiMP | 69,19% | 71,78% |
| ARC-Easy | 37,08% | 36,45% |
| ARC-Challenge | 23,21% | 23,04% |
| HellaSwag | 27,92% | 28,24% |
| PIQA | 54,35% | 57,40% |
| WikiText-2 byte-ppl | 2,7747 | 2,7248 |

Desglose por nivel de esfuerzo en la version 1.1:

| Esfuerzo | BLiMP | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | WikiText-2 byte-ppl |
|---|---|---|---|---|---|---|
| low | 69,40% | 34,76% | 23,04% | 28,24% | 57,40% | 2,8313 |
| medium | 71,78% | 36,45% | 22,70% | 27,79% | 56,69% | 2,7249 |
| high | 71,78% | 36,45% | 22,78% | 27,75% | 56,64% | 2,7248 |

Comparativa publicada por el autor frente a otros modelos sub-10M:

| Modelo | Parametros | BLiMP | ARC-Easy | ARC-Challenge | HellaSwag | PIQA |
|---|---|---|---|---|---|---|
| min-spark 1.1 | 5,76M | 71,78% | 36,45% | 23,04% | 28,24% | 57,40% |
| cma-8M | 7,8M | no disponible | 35,35% | 23,29% | 28,19% | 58,22% |
| BananaMind-2-Nano | 9,97M | no disponible | 36,20% | 23,38% | 27,50% | 55,98% |
| Qana-mini-5M | 4,94M | no disponible | 34,97% | 23,21% | 27,60% | 57,18% |
| michel-nano-v2 | 8M | 72,52% | 35,90% | 21,84% | 27,40% | 56,75% |

BananaMind Base Bench (Elo y precision):

| Modelo | Elo | Precision |
|---|---|---|
| min-spark 1.0 | 920 | 39,71% |
| min-spark 1.1 | 935 | 41,14% |

Por esfuerzo en 1.1: 910 en low, 932 en medium y 935 en high. En 1.0: 905 en low y saturacion en 920.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,76M parametros (unos 23 MB en fp32 y 11,5 MB en fp16/bf16), el modelo cabe holgadamente en cualquier GPU moderna e incluso en CPU. La ausencia de KV cache reduce la memoria persistente, pero obliga a recomputar el prompt en cada token.
- GPU recomendadas: cualquiera con soporte CUDA, incluida una RTX 3060 o inferior; no requiere A100 ni H100. Tambien funciona en Apple Silicon y en CPU.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales y en GPU integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por ser `custom_code`), API `pipeline`, y el script `generate.py` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita. El autor advierte que la generacion procesa una secuencia cada vez y que, al no haber KV cache, cada token generado recomputa todo el prompt, lo que penaliza las generaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | ARC-Easy | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| min-spark 1.1 | 5,76M | 512 | 71,78% | 36,45% | 28,24% | Apache 2.0 | Hugging Face |
| cma-8M | 7,8M | no disponible | no disponible | 35,35% | 28,19% | no disponible | Hugging Face |
| BananaMind-2-Nano | 9,97M | no disponible | no disponible | 36,20% | 27,50% | no disponible | Hugging Face |
| Qana-mini-5M | 4,94M | no disponible | no disponible | 34,97% | 27,60% | no disponible | Hugging Face |
| michel-nano-v2 | 8M | no disponible | 72,52% | 35,90% | 27,40% | no disponible | Hugging Face |

Los datos de contexto y licencia de los modelos comparables no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Tamano muy reducido: el autor reconoce una perdida de 0,63 puntos en ARC-Easy al pasar de 1.0 a 1.1; los valores absolutos (HellaSwag por debajo del 30%, ARC-Challenge en torno al 23%) indican capacidades de comprension limitadas.
- Riesgo de alucinacion elevado por la escala del modelo: no hay verificacion factual automatica y los resultados zero-shot no garantizan coherencia en generaciones largas.
- Contexto de 512 tokens, insuficiente para documentos extensos o conversaciones multi-turno largas.
- Sin KV cache: la generacion es lenta en secuencias largas y no procesa lotes de generacion, solo evaluacion con right-padding.
- Ventana de idiomas no declarada: las evaluaciones publicadas son en ingles; no hay evidencia de rendimiento multilingue.
- Requiere `trust_remote_code=True` al cargar con Transformers, lo que implica ejecutar codigo del repositorio; conviene revisar el codigo antes en entornos de produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no incluye garantias de calidad para aplicaciones productivas.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos ni composicion del dataset de entrenamiento.
- No soporta tool calling, agentes ni razonamiento multi-paso, por lo que no es apto para pipelines de automatizacion complejos.

## Enlaces

- [Hugging Face: SLM-Records/MinimaLabs__min-spark-1.1](https://huggingface.co/SLM-Records/MinimaLabs__min-spark-1.1)
- [cma-8M](https://huggingface.co/User01110/CMA-8M)
- [BananaMind-2-Nano](https://huggingface.co/BananaMind/BananaMind-2-Nano)
- [Qana-mini-5M](https://huggingface.co/fromzero/Qana-mini-5M)
- [michel-nano-v2](https://huggingface.co/finnianx/michel-nano-v2)
