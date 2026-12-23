# pb09204048/CRISP-Qwen3.8-27B-LoRA-s99

## Resumen

CRISP-Qwen3.8-27B-LoRA-s99 es un adaptador LoRA de PEFT publicado por el usuario pb09204048 sobre el modelo base Qwen/Qwen3.8-27B, una arquitectura Hybrid Gated-DeltaNet Dense de 27.000 millones de parametros. El adaptador se entrena con CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), un metodo de destilacion sobre politica propia que busca comprimir las cadenas de razonamiento matematico sin degradar la precision, segun el articulo arXiv:2603.05433.

La propuesta es relevante porque ataca un cuello de botella economico de los modelos de razonamiento: la longitud de las trazas generadas. Con un presupuesto de 64K tokens y sin prompt de concision en tiempo de inferencia, el adaptador reduce la longitud media un 50,1% en cuatro benchmarks de matematicas y ciencia, con una caida media de precision de 1,6 puntos porcentuales. El checkpoint publicado corresponde al paso 99, con configuracion LoRA r=16 y alpha=32, y pesa 0,2 GB en el repositorio.

El adaptador es de uso especifico: solo tiene sentido cargado sobre Qwen/Qwen3.8-27B, no es un modelo autonomo, y su licencia Apache 2.0 se hereda del ecosistema Qwen. Esta orientado exclusivamente a ingles y a tareas de razonamiento matematico y cientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Hybrid Gated-DeltaNet Dense; r=16, alpha=32 |
| Parametros totales | No disponible para el adaptador (el modelo base tiene 27B segun el identificador Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion se realiza con presupuesto de 64K tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) con configuracion PEFT en JSON |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer híbrido con capas Gated-DeltaNet y arquitectura densa. El metodo CRISP combina LoRA colocada con destilacion sobre politica propia mediante divergencia KL inversa, ejecutada con las herramientas miles y SGLang. Un detalle importante es que no se usan etiquetas de respuesta correcta: el conjunto de datos es DAPO-Math-17k, pero solo con los enunciados de los problemas.

La receta concreta es LoRA con r=16, lora_alpha=32 y tasa de aprendizaje 2e-6, con refresco periodico del profesor cada M=50 pasos mediante una instantanea del adaptador. El profesor utiliza la instruccion r3_pct70_keep, que pide resolver el problema con un 70% menos de tokens manteniendo la correccion y todas las calculaciones relevantes. La evaluacion se hizo con temperatura 0,6, top_p=0,95, top_k=20 y un evaluador matematico de doble ruta que acepta tanto la etiqueta Answer: como la salida en \boxed{}. El checkpoint publicado es el paso 99 y no requiere ningun prompt de concision en tiempo de inferencia.

## Capacidades

- Generacion de texto en ingles orientada a razonamiento matematico y cientifico.
- Compresion de cadenas de razonamiento: reduce la longitud de las trazas sin prompt adicional en inferencia.
- Resolucion de problemas de matematicas de competicion (AIME 2024 y 2025, MATH-500).
- Razonamiento cientifico de nivel avanzado (GPQA-Diamond).
- Destilacion sobre politica propia con divergencia KL inversa, sin etiquetas de respuesta correcta durante el entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito en la informacion disponible.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Evaluacion de matematicas de competicion en produccion: el adaptador permite resolver problemas de tipo AIME con trazas entre un 43,7% y un 53,5% mas cortas que el modelo base, lo que reduce el coste por consulta en servicios de tutoria o correccion automatica.
- Generacion de soluciones paso a paso con presupuesto de tokens controlado: en entornos donde el coste de salida domina, el adaptador mantiene precision cercana al base (caida media de 1,6 pp) con la mitad de tokens generados.
- Investigacion en compresion de razonamiento: sirve como referencia reproducible de CRISP, con configuracion LoRA y receta de entrenamiento documentadas, para comparar metodos de destilacion sobre politica propia.
- Fine-tuning posterior sobre dominios matematicos: al ser un adaptador PEFT de 0,2 GB, se puede cargar sobre el base y continuar el entrenamiento con recursos modestos en comparacion con un ajuste completo.
- Benchmarking de eficiencia en inferencia: util para medir el impacto de la compresion de trazas en latencia y throughput con vLLM o SGLang, dado que el adaptador no necesita prompt extra.
- Sistemas de razonamiento cientifico con restricciones de longitud: en GPQA-Diamond reduce la longitud un 38,8% con una caida de 0,25 pp, adecuado para pipelines con ventanas de salida acotadas.
- Analisis de trade-offs precision-longitud: permite estudiar la frontera de Pareto entre exactitud y tokens generados en tareas de razonamiento, con datos publicados de cuatro benchmarks.

## Benchmarks y rendimiento

Datos publicados en la model card, con presupuesto de 64K tokens y sin prompt de concision en tiempo de inferencia:

| Benchmark | Base (Acc / Len) | Prompt conciso (r3_pct70_keep) | CRISP LoRA s99 | Delta acc vs base | Reduccion vs base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=4) | 99,05% / 2.157 | 98,65% / 981 (54,5% red.) | 98,15% / 772 | -0,90 pp | 64,2% |
| AIME 2024 (k=8) | 96,67% / 15.965 | 95,83% / 7.859 (50,8% red.) | 94,58% / 7.419 | -2,09 pp | 53,5% |
| AIME 2025 (k=8) | 97,92% / 16.954 | 94,17% / 10.617 (37,4% red.) | 94,58% / 9.552 | -3,34 pp | 43,7% |
| GPQA-Diamond (k=4) | 89,39% / 13.507 | 89,77% / 8.951 (33,7% red.) | 89,14% / 8.265 | -0,25 pp | 38,8% |
| Media de los 4 conjuntos | — | -1,2 pp / 44,1% red. | -1,6 pp / 50,1% red. | -1,6 pp | 50,1% |

El adaptador es estrictamente mas corto que el prompt conciso en los cuatro benchmarks (entre 210 y 1.065 tokens menos) y supera al prompt conciso en AIME 2025 con +0,41 pp. El punto de compresion declarado es 2,0x, con una reduccion media de tokens del 50,1% y una caida media de precision de 1,6 pp.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en safetensors; el requisito real lo marca el modelo base Qwen/Qwen3.8-27B.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; para un modelo denso de 27B en precision BF16 se situa en el orden de 54 GB de pesos mas memoria de activaciones y KV cache, aunque este dato no aparece en la ficha del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, el despliegue en BF16 requiere GPUs de centro de datos como A100 80GB o H100, mientras que las consumer de 24 GB solo son viables con cuantizacion agresiva del base.
- Opciones de despliegue: PEFT sobre el base; el entrenamiento se realizo con miles y SGLang. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La reduccion de longitud de trazas (50,1% de media) implica menos tokens generados por consulta, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores en la informacion disponible. La unica referencia interna es la comparacion del adaptador frente al modelo base y frente a un prompt conciso de inferencia (r3_pct70_keep), recogida en la tabla de benchmarks:

| Alternativa | Precision media | Reduccion de longitud | Notas |
|---|---:|---:|---|
| Qwen/Qwen3.8-27B (base) | Referencia | 0% | Sin compresion |
| Base + prompt conciso r3_pct70_keep | -1,2 pp vs base | 44,1% | Requiere prompt en inferencia |
| CRISP-Qwen3.8-27B-LoRA-s99 | -1,6 pp vs base | 50,1% | Sin prompt en inferencia |

Para comparar con otros modelos de 27B o con adaptadores de compresion de razonamiento seria necesario consultar benchmarks externos no incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la model card declara language: en, sin soporte multilingue documentado.
- Dominio restringido: el entrenamiento usa DAPO-Math-17k (solo enunciados) y la evaluacion se limita a matematicas y GPQA-Diamond; el comportamiento fuera de esos dominios no esta medido.
- Caida de precision no nula: hasta -3,34 pp en AIME 2025 y -2,09 pp en AIME 2024 respecto al base; en tareas de alta exactitud el trade-off puede no ser aceptable.
- Dependencia del modelo base: es un adaptador LoRA, no un modelo autonomo; requiere cargar Qwen/Qwen3.8-27B y la version exacta del base.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion en la informacion disponible; la compresion de trazas puede eliminar pasos intermedios que ayuden a detectar errores.
- Licencia Apache 2.0: permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen/Qwen3.8-27B, que deben verificarse por separado.
- Sin datos de cuantizacion ni de despliegue en motores de inferencia populares; el autor solo documenta la receta de entrenamiento con miles y SGLang.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/CRISP-Qwen3.8-27B-LoRA-s99
- Articulo CRISP: https://arxiv.org/abs/2603.05433
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
