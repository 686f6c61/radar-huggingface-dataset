# SargeDev/jev-distill-corpus

## Resumen

Jev-Gate Student B es un adaptador LoRA (r=16, alpha=32, aplicado sobre `q_proj` y `v_proj`) entrenado sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`. Lo desarrolla SargeDev y su proposito es actuar como juez local de relevancia de memoria para agentes: dado un par consulta-pasaje, devuelve P(relevante) leyendo la probabilidad calibrada del token `yes` frente a `no` en los logits del ultimo token. No es un modelo generativo de proposito general, sino un componente de decision binaria dentro de una cascada de recuperacion.

El problema que resuelve es el coste de latencia y economico de consultar un modelo juez remoto (la API Jev 1.13) para cada candidato de memoria recuperado por busqueda vectorial. El adaptador se ha destilado a partir de juicios tipados de un modelo profesor de mayor tamano, con el objetivo de replicar sus decisiones en local a una fraccion del coste. Segun la model card, reproduce al profesor con un 86,4% de acuerdo binario y un 43x menos de latencia.

Es relevante ahora porque los sistemas de agentes con memoria persistente necesitan filtrar candidatos recuperados de forma barata y con baja latencia. Un juez de 0,5B parametros con un adaptador de aproximadamente 1,1 millones de parametros puede ejecutarse en hardware de consumo (RTX 3060) y sustituir llamadas a API en la mayoria de los casos de la banda gris de decision. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano es de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre q_proj y v_proj |
| Parametros totales | 0,5B en el modelo base; adaptador LoRA de aproximadamente 1,1M parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt limita el pasaje a 600 caracteres) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; se menciona bf16 para el base y una direccion futura de merge a GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json + tokenizer) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones `q_proj` y `v_proj` de `Qwen2.5-0.5B-Instruct`. La tarea se formula como clasificacion binaria mediante lectura de logits: se compara la probabilidad del token `yes` frente a `no` en la ultima posicion y se interpreta como P(relevante). El prompt de entrenamiento e inferencia tiene un formato fijo con tres campos: `Memory` (pasaje de hasta 600 caracteres), `Query` y una pregunta de relevancia que pide respuesta yes o no con confianza.

El entrenamiento consistio en una epoca de LoRA con tasa de aprendizaje 1e-4 sobre filas muestreadas del corpus `SargeDev/jev-distill-corpus`, que contiene juicios de relevancia graduados de 0 a 7 (puntuaciones de valor esperado) y etiquetas binarias destiladas de llamadas de juicio tipadas de un modelo profesor mayor (Jev 1.13). La model card indica que el entrenamiento uso 60.000 filas del corpus pre-produccion, mientras que el corpus original tiene 148.160 filas y existe una extension v2 de aproximadamente 155.000 filas con 7.000 juicios reales de la cascada en produccion. No se menciona RLHF ni DPO.

La innovacion tecnica principal es el uso de destilacion de un juez de produccion hacia un adaptador pequeno con calibracion explicita de la banda gris: el modelo no decide todos los casos, sino solo aquellos en los que el cross-encoder previo devuelve puntuaciones dentro de un intervalo ambiguo. La card reporta que el modelo base sin adaptador apenas aporta senal (Pearson r = -0,005 en el test de 10k), lo que atribuye el rendimiento a la destilacion y no al tamano.

## Capacidades

- Clasificacion binaria de relevancia memoria-consulta con salida de probabilidad calibrada.
- Puntuacion de confianza continua derivada del softmax de los logits `yes`/`no`.
- Funcionamiento como juez local en cascadas de recuperacion (vector recall, cross-encoder y juez).
- Inferencia por lotes: la card reporta 23 ms con batch de 32 en una RTX 3060.
- Integracion en pipelines de agentes con memoria persistente y gating de inyeccion de contexto.
- Registro de decisiones para reentrenamiento: cada verdicto se registra con vector_score, local_score, student_score y veredicto en JSONL.
- No dispone de generacion de texto libre, razonamiento multi-paso, tool calling, vision ni audio; su uso esta restringido a la tarea de juicio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Filtrado de memoria en agentes conversacionales: tras la recuperacion vectorial de 25 candidatos, el adaptador puntua los casos ambiguos y decide que pasajes se inyectan en el contexto, reduciendo ruido y tokens consumidos.
- Reduccion de coste de API en produccion: sustituye llamadas al juez remoto para la mayoria de candidatos, reservando la API del profesor para empates cercanos (score entre 0,45 y 0,55), con un coste estimado del 2% del volumen de llamadas.
- Despliegue en hardware de consumo: al ejecutarse en una RTX 3060 con latencia de decenas de milisegundos, permite montar un juez local en estaciones de trabajo o entornos sin GPU de datacenter.
- Sistemas de memoria a largo plazo en asistentes: decide si un recuerdo recuperado es relevante para la consulta actual antes de incorporarlo al prompt, evitando contaminacion de contexto por recuperaciones espurias.
- Generacion de datos de entrenamiento: el registro JSONL de decisiones (vector_score, local_score, student_score, verdicto) alimenta la siguiente iteracion del corpus de reentrenamiento.
- Evaluacion de calidad de recuperacion: sirve como juez de referencia barato para medir la precision de un pipeline de RAG o de memoria antes de desplegar cambios.
- Referee hibrido en cascada: combinado con el cross-encoder y el profesor remoto, actua como segunda etapa de decision con senal de incertidumbre por desacuerdo entre jueces.

## Benchmarks y rendimiento

Resultados del conjunto de test retenido de 10.000 filas (20 de septiembre de 2026), con etiquetas oro del profesor de 32B reescaladas sobre 7 y prompt identico para los tres jueces:

| Juez | MAE | Pearson r | Acuerdo binario @0,5 | MAE banda gris (n=1.669) | Latencia |
|---|---|---|---|---|---|
| Jev 1.13 (API, OpenRouter) | 0,187 | 0,787 | 84,4% | 0,205 | ~1.007 ms |
| Student B (este adaptador, local) | 0,219 | 0,709 | 81,7% | 0,275 | 23 ms (batch-32, RTX 3060) |
| Qwen2.5-0.5B-Instruct sin adaptador | 0,498 | -0,005 | 44,4% | 0,329 | 22 ms |

Fidelidad de destilacion frente al propio profesor (Jev 1.13) en las 10.000 filas: 86,4% de acuerdo, Pearson r = 0,824, MAE 0,144. En los 1.364 casos de desacuerdo, el profesor acierta frente al oro el 60% de las veces.

Evaluaciones en cortes pequenos anteriores:

| Evaluacion | Student B | Qwen 0.5B sin adaptador | Student A |
|---|---|---|---|
| Test original (5.605) | 0,148 / 0,836 / 86,0% | 0,443 / -0,007 / 51,8% | 0,112 / 0,886 / 87,6% |
| Retenido (n=60) | 0,187 / 0,791 / 90,0% | 0,536 / -0,067 / 38,3% | 0,273 / 0,445 / 60,0% |

Formato de las celdas: MAE / Pearson r / acuerdo binario.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en bf16 para el modelo base de 0,5B; el adaptador anade unos pocos MB. La card menciona 3 GB en bf16 para un futuro estudiante sobre Qwen2.5-1.5B.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM; la card reporta medidas en una RTX 3060.
- Cabe en GPU consumer: si, incluida la RTX 3060 y modelos inferiores con VRAM suficiente.
- Opciones de despliegue: biblioteca PEFT sobre transformers para cargar el adaptador; la card menciona como direccion futura el merge del LoRA en los pesos base y la conversion a GGUF para servir con llama.cpp en CPU.
- Latencia: 23 ms con batch de 32 en RTX 3060; 22 ms para el modelo base sin adaptador. La card estima que un GGUF en CPU podria reducir el camino caliente a unos 50 ms.
- Throughput: no disponible de forma explicita; se deduce de la latencia por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (test 10k) | Acuerdo binario | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jev 1.13 (API, OpenRouter) | no disponible (profesor de 32B segun la card) | no disponible | 0,187 | 84,4% | no disponible | API remota |
| Student B (este adaptador) | 0,5B + LoRA ~1,1M | no disponible | 0,219 | 81,7% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct sin adaptador | 0,5B | no disponible | 0,498 | 44,4% | Apache-2.0 | Hugging Face |
| Student A | no disponible | no disponible | 0,148 (test original) | 86,0% (test original) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo realiza juicios binarios de relevancia; no genera texto ni razona de forma multi-paso. Usarlo fuera de esa tarea produce resultados sin sentido.
- La banda gris es el punto debil: el MAE del estudiante en esa banda (0,275) es notablemente peor que el del profesor (0,205), y es precisamente donde se usa en produccion.
- Existe una brecha de aproximadamente 3 puntos de acuerdo binario frente al profesor; en los desacuerdos, el profesor acierta frente al oro el 60% de las veces.
- El modelo base sin adaptador no aporta senal (Pearson r = -0,005), lo que indica que el rendimiento depende por completo del adaptador y del corpus de destilacion.
- El prompt esta limitado a pasajes de 600 caracteres; pasajes mas largos pueden degradar la calidad del juicio.
- Idiomas soportados: no disponible; el corpus y el prompt estan en ingles, por lo que el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion en la etiqueta: el modelo puede asignar alta probabilidad de relevancia a pasajes que no lo son, especialmente fuera de la distribucion del corpus de entrenamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0, compatible con uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- El repositorio tiene 0 descargas y 0 likes, y el entrenamiento se hizo con 60.000 filas de un corpus pre-produccion, no con la version v2 de aproximadamente 155.000 filas.
- El diseno de la cascada es fail-open: ante cualquier error en una etapa se conservan todos los candidatos, lo que puede degradar la calidad del contexto inyectado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/SargeDev/jev-gate-student-b
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base alternativo para futuras iteraciones: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Cross-encoder mencionado en la cascada: bge-reranker-base (no se proporciona enlace directo en la informacion disponible)
- API del profesor: Jev 1.13 en OpenRouter (no se proporciona enlace directo en la informacion disponible)
