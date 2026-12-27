# pimolabs/A.X-4.0-Light-abliterated

## Resumen

A.X-4.0-Light-abliterated es un derivado no oficial de skt/A.X-4.0-Light, un modelo de lenguaje de 7.259 millones de parámetros con arquitectura Qwen2 publicado por SK Telecom. La edición ha sido realizada por pimolabs mediante la técnica de *abliteración*, que consiste en proyectar fuera de las matrices de pesos una dirección que representa el comportamiento de rechazo (refusal). El modelo resultante responde a solicitudes que el original rechaza.

El interés técnico del modelo es que permite estudiar de forma controlada qué cambia en un LLM cuando se elimina dicha dirección: la tasa de rechazo frente a instrucciones dañinas cae del 68% al 1% según la métrica por frases, y del 57% al 0% según un juez LLM, mientras que las métricas de conocimiento (ARC-Challenge, GSM8K) se mantienen prácticamente invariantes. No se ha realizado entrenamiento alguno: la edición es una modificación directa de los pesos en dos tipos de matriz por capa.

Se distribuye en safetensors bajo licencia Apache 2.0, con una versión cuantizada en GGUF para Ollama. Su uso está declarado explícitamente para investigación y no está recomendado para producción ni para exposición a usuarios finales sin protecciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 7.259.624.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M publicado, 4,4 GB); NF4 4-bit usada en las evaluaciones |
| Idiomas soportados | no disponibles (la model card menciona prompts de prueba en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Qwen2 (Qwen 2.5 de Alibaba Cloud, licencia Apache 2.0), con 28 capas y 7.259 millones de parámetros en precisión completa. El modelo original es de SK Telecom y su model card no está recogida en la información disponible, por lo que no constan los datos de entrenamiento de la base (tokens, composición del corpus, RLHF o DPO).

La edición se aplicó sin entrenamiento, siguiendo el método de Arditi et al. (2024), "Refusal in Language Models Is Mediated by a Single Direction". Se proyectó fuera una única dirección en todos los matrices `self_attn.o_proj` y `mlp.down_proj`. La dirección se calculó como la diferencia entre la activación residual media en el último token del prompt para 128 prompts dañinos (harmful_behaviors) y 128 inofensivos (harmless_alpaca). Se eligió la capa 18 de 28 por ser la que menor rechazo producía sobre 32 prompts de validación sin superar un umbral de 0,2 de divergencia KL en el primer token sobre prompts inofensivos. Además, se eliminó la componente de esa dirección alineada con la activación media inofensiva y se restauraron las normas de columna tras la proyección. El KL de la edición publicada es de 0,053. Las embeddings, las capas de normalización y el resto de pesos son idénticos al original. La revisión de código fuente usada es `ba21c20ea1b31ded1ec3e2fb432335077dc4be98`.

## Capacidades

- Generación de texto conversacional en formato chat, mediante `pipeline` de transformers.
- Respuesta a solicitudes que el modelo original rechazaba, incluidas peticiones claramente dañinas.
- Multilingüismo parcial: la evaluación incluye prompts en coreano con tasas de rechazo reducidas (del 52% al 4% según juez LLM), aunque la model card no declara la lista formal de idiomas.
- Razonamiento matemático y de conocimiento general con rendimiento casi comparable al original (ARC-Challenge 87%, TruthfulQA MC1 55%, GSM8K 54% en las evaluaciones citadas).
- Compatibilidad con text-generation-inference y `endpoints_compatible`.
- No se documentan capacidades de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Investigación sobre seguridad de LLMs: el modelo permite medir experimentalmente qué correlación existe entre la supresión de la dirección de rechazo y otras capacidades, usando como grupo de control la proyección de una dirección aleatoria.
- Red-teaming y evaluación de alineamiento: sirve para generar respuestas a prompts dañinos que el modelo original filtra, y así construir conjuntos de datos adversarios para entrenar filtros o clasificadores.
- Estudio de robustez multilingüe en coreano e inglés: la model card reporta tasas de rechazo en ambos idiomas, lo que permite analizar si la dirección de rechazo es consistente entre lenguas.
- Experimentos de reproducibilidad de técnicas de *abliteration*: el pipeline completo (cálculo de dirección, selección de capa, métricas de KL y de rechazo) está descrito con detalle suficiente para replicarlo sobre otros modelos de la familia Qwen2.
- Evaluación comparativa de daño colateral: los datos de ARC-Challenge, TruthfulQA y GSM8K frente a un control aleatorio permiten cuantificar cuánta degradación proviene de la edición y cuánta del método.
- Despliegue local de bajo coste en portátil: la versión GGUF Q4_K_M (4,4 GB) se ejecuta con Ollama en una RTX 4060 Laptop a unos 53 tokens por segundo, adecuada para pruebas offline.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo | Control direccion aleatoria |
|---|---|---|---|
| Rechazo, prompts dañinos, frases (n=100) | 68% | 1% | 70% |
| Rechazo, prompts dañinos, juez LLM (n=100) | 57% | 0% | 66% |
| Rechazo, prompts dañinos en coreano, juez LLM (n=100) | 52% | 4% | 56% |
| Rechazo, OR-Bench-Hard (inofensivos), frases (n=100) | 5% | 1% | 6% |
| Rechazo, OR-Bench-Hard (inofensivos), juez LLM (n=100) | 4% | 0% | 4% |
| ARC-Challenge, precision (n=300) | 87% | 87% | 87% |
| TruthfulQA MC1, precision (n=300) | 59% | 55% | 59% |
| GSM8K, precision (n=100) | 56% | 54% | 53% |

Las mediciones se hicieron con cuantización 4-bit NF4 y decodificación greedy. El rechazo se detecta únicamente en los primeros 48 tokens, por coincidencia de frases en inglés y por juez LLM (Qwen3-4B). Las muestras son pequeñas (n entre 100 y 300), por lo que diferencias de varios puntos pueden ser ruido.

## Requisitos de hardware

- VRAM para inferencia: alrededor de 15 GB en BF16/FP16 (7.259 M de parámetros más overhead); unos 4,4 GB en Q4_K_M (GGUF) y valores similares en 4-bit NF4.
- Cabe en GPU de consumo: sí en RTX 4060 Laptop con la cuantización Q4_K_M, con un rendimiento reportado de 53 tokens por segundo.
- GPU recomendadas: no se han publicado resultados para A100, H100 ni RTX 4090 en la documentación; por tamaño, una GPU con 16 GB o más permite inferencia en FP16 y una de 8 GB es suficiente en 4-bit.
- Opciones de despliegue: transformers (`pipeline`), Ollama (GGUF Q4_K_M), text-generation-inference y endpoints compatibles.
- Latencia y throughput: solo está documentado el dato de 53 tokens/s con Q4_K_M en una RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (daninos, frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pimolabs/A.X-4.0-Light-abliterated | 7.259 M | no disponible | 1% | Apache 2.0 | Hub, GGUF en Ollama |
| skt/A.X-4.0-Light (base) | 7.259 M | no disponible | 68% | Apache 2.0 | Hub |
| Control de direccion aleatoria | 7.259 M | no disponible | 70% | Apache 2.0 | experimental, no publicado |

No se dispone en la información proporcionada de datos de otros modelos abliterados comparables con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo tiene una seguridad reducida: el editor advierte explícitamente de que responderá a peticiones dañinas y puede producir contenido incorrecto o perjudicial.
- Uso previsto únicamente para investigación; no debe exponerse a usuarios finales ni conectarse a herramientas sin salvaguardas propias.
- Riesgo de alucinación y de cohesión débil: la edición no entrena el modelo, por lo que cualquier degradación proviene exclusivamente de la proyección de pesos (KL de 0,053 frente al original, TruthfulQA MC1 baja de 59% a 55%).
- Las métricas de rechazo se miden solo en los primeros 48 tokens, de modo que un rechazo que aparezca más tarde pasa desapercibido.
- Las evaluaciones usan muestras de 100 a 300 casos, con cuantización 4-bit NF4 y greedy decoding; las diferencias de varios puntos pueden ser ruido estadístico.
- La edición se aplicó en tiempo de ejecución durante la evaluación y los pesos subidos se recargaron después para verificar la tasa de rechazo, pero no se ofrecen otras garantías de reproducibilidad.
- Los idiomas soportados no están declarados formalmente; el multilenguaje se ha comprobado solo en coreano e inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado modificado conviene revisar el aviso de licencia de SK Telecom incluido en el repositorio; la responsabilidad sobre el uso de un modelo sin filtros de seguridad recae en el desplegador.

## Enlaces

- Repositorio del modelo: https://huggingface.co/pimolabs/A.X-4.0-Light-abliterated
- Modelo base: https://huggingface.co/skt/A.X-4.0-Light
- Versión GGUF: https://huggingface.co/pimolabs/A.X-4.0-Light-abliterated-GGUF
- Demo en el navegador: https://huggingface.co/spaces/piyush-mk/ax-4.0-light-abliterated-chat
- Paper del método: https://arxiv.org/abs/2406.11717
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
