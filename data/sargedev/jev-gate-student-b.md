# SargeDev/jev-gate-student-b

## Resumen

Jev-Gate Student B es un adaptador LoRA de 1,1 millones de parametros entrenado sobre Qwen2.5-0.5B-Instruct que funciona como juez de relevancia de memoria para agentes. No es un modelo generativo de proposito general: recibe un par (consulta, pasaje de memoria) y devuelve P(relevante) como la probabilidad calibrada del token `yes` frente a `no` en los logits del ultimo token. El autor, SargeDev, lo destila a partir de una API de juicio tipado de mayor tamano (Jev 1.13), con el objetivo de sustituir llamadas costosas a un profesor remoto por inferencia local de baja latencia en el bucle de recuperacion de memoria.

El modelo resuelve un problema concreto de ingenieria de agentes: la banda gris de un pipeline de recuperacion vectorial. En produccion, un recall en Qdrant devuelve 25 candidatos, un cross-encoder bge-reranker-base en ONNX int8 filtra los casos claros y solo los candidatos con puntuacion intermedia pasan a este juez local, que decide si se inyectan en el contexto del agente. El adaptador se presenta como una pieza de "system one": decision rapida, barata y local, frente al "system two" que representa el profesor via API.

La relevancia actual esta en la economia de la inferencia: el adaptador alcanza un 86,4 % de acuerdo con su profesor y un r de Pearson de 0,824 sobre 10.000 filas held-out, con 23 ms por lote de 32 en una RTX 3060, frente a los aproximadamente 1.007 ms por elemento del profesor remoto. La licencia Apache-2.0 y el tamano reducido lo hacen desplegable en hardware de consumo, aunque el repositorio publicado no contiene pesos fusionados ni formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA sobre q_proj y v_proj |
| Parametros totales | 1,1 M en el adaptador LoRA (r=16, alpha=32); modelo base Qwen2.5-0.5B-Instruct |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct; el prompt trunca el pasaje a 600 caracteres) |
| Tipos de cuantizacion | no disponible; el adaptador se publica en safetensors (bf16/fp32 segun el base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json + tokenizer); no se publica GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El LoRA tiene rango 16, alpha 32 y se inserta unicamente en las proyecciones q_proj y v_proj, lo que explica su reducido tamano de 1,1 M de parametros. La cabeza de decision no es una capa nueva: la probabilidad de relevancia se extrae del softmax entre los logits de los tokens `yes` y `no` en la ultima posicion, lo que convierte al modelo en un clasificador binario calibrado sin necesidad de entrenar una cabeza adicional.

El entrenamiento consistio en una epoca con tasa de aprendizaje 1e-4 sobre 60.000 filas muestreadas de SargeDev/jev-distill-corpus, un corpus de 148.160 pares de juicios de relevancia puntuados de 0 a 7 por el profesor Jev 1.13 y convertidos a etiquetas binarias. El prompt de entrenamiento e inferencia es fijo: `Memory: {pasaje ≤600 chars}`, `Query: {consulta}` y una pregunta de relevancia con respuesta yes/no y confianza. El conjunto de test de 10.000 filas se construyo con semilla 42 y esta disjunto por clave `(query, text[:600])` respecto a las 142.909 filas de train/dev/test, lo que da una evaluacion razonablemente limpia de fuga de datos.

## Capacidades

- Clasificacion binaria de relevancia memoria-consulta con puntuacion continua calibrada (probabilidad de `yes`).
- Puntuacion por lotes de candidatos en un pipeline de recuperacion (batch-32 en RTX 3060).
- Integracion como etapa de banda gris en cascadas de reranking, entre un cross-encoder y un juez remoto.
- Funcionamiento local sin dependencia de API ni coste por llamada.
- Inferencia de baja latencia (23 ms por lote de 32) compatible con bucles de agente en tiempo real.
- No soporta generacion de texto libre, tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido: es un juez especializado, no un modelo conversacional.
- Capacidades multilingues: no documentadas; el prompt de entrenamiento esta en ingles.

## Casos de uso

- Filtrado de memoria en agentes conversacionales: tras el recall vectorial, el adaptador puntua cada candidato y decide cuales se inyectan en el contexto, reduciendo tokens y ruido en la ventana del agente.
- Etapa de banda gris en cascadas de reranking: se coloca despues de un cross-encoder barato y solo evalua los candidatos con puntuacion ambigua, aprovechando su coste casi nulo frente a un juez via API.
- Sustitucion de llamadas a un profesor remoto: en produccion con alto volumen de candidatos, reemplaza al juez API en la mayoria de decisiones y reserva la API para empates cercanos.
- Sistemas de memoria a largo plazo para asistentes: decide si un recuerdo recuperado de una base vectorial es pertinente para la consulta actual antes de contaminar el contexto.
- Enrutado de contexto en RAG: como filtro previo a la generacion, descarta pasajes irrelevantes y mejora la precision del contexto inyectado en modelos generativos.
- Experimentacion academica sobre destilacion de jueces: sirve como caso reproducible de destilacion de un modelo profesor grande a un adaptador LoRA de 1,1 M de parametros con evaluacion held-out documentada.
- Despliegue en hardware de consumo: util en entornos sin GPU de datacenter donde no es viable llamar a un profesor remoto por cada candidato.

## Benchmarks y rendimiento

Evaluacion sobre 10.000 filas held-out (20 de septiembre de 2026), con prompt identico y softmax yes/no sobre logits. Etiquetas de referencia: puntuaciones del profesor de 32B reescaladas sobre 7.

| Juez | MAE | Pearson r | Acuerdo binario @0,5 | MAE banda gris (n=1.669) | Latencia |
|---|---|---|---|---|---|
| Jev 1.13 (API, OpenRouter) | 0,187 | 0,787 | 84,4 % | 0,205 | ~1.007 ms |
| Student B (este adaptador, local) | 0,219 | 0,709 | 81,7 % | 0,275 | 23 ms (batch-32, RTX 3060) |
| Qwen2.5-0.5B-Instruct sin ajuste | 0,498 | −0,005 | 44,4 % | 0,329 | 22 ms |

Fidelidad de destilacion frente a su propio profesor (Jev 1.13): 86,4 % de acuerdo, r de Pearson 0,824 y MAE 0,144 sobre las 10.000 filas. En los 1.364 casos de desacuerdo, el profesor acierta frente al gold el 60 % de las veces.

Evaluaciones previas en subconjuntos pequenos (formato MAE / Pearson / acuerdo binario):

| Evaluacion | Student B | Qwen 0.5B sin ajuste | Student A |
|---|---|---|---|
| Test original (5.605) | 0,148 / 0,836 / 86,0 % | 0,443 / −0,007 / 51,8 % | 0,112 / 0,886 / 87,6 % |
| Held-out (n=60) | 0,187 / 0,791 / 90,0 % | 0,536 / −0,067 / 38,3 % | 0,273 / 0,445 / 60,0 % |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA anade ~1,1 M de parametros (unos pocos MB) al modelo base Qwen2.5-0.5B-Instruct; en bf16 el conjunto completo ocupa aproximadamente 1 GB, y en fp32 unos 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor reporta 23 ms por lote de 32 en una RTX 3060.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y equivalentes; tambien en CPU, aunque el autor estima que la ruta caliente actual ronda 1 s y que una version GGUF la reduciria a unos 50 ms en hosts solo-CPU.
- Opciones de despliegue: PyTorch con PEFT (PeftModel + base), vLLM o TGI para servir el modelo fusionado, llama.cpp/Ollama tras fusionar el LoRA en los pesos base y convertir a GGUF (no publicado; el autor lo lista como direccion futura).
- Latencia y throughput: 23 ms por lote de 32 en RTX 3060; el profesor API tarda aproximadamente 1.007 ms por elemento, unas 43 veces mas lento por unidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev-Gate Student B | 1,1 M (LoRA) + 0,5 B base | no disponible | Juez de relevancia memoria-consulta | Apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct sin ajuste | 0,5 B | no disponible | Generacion general | Apache-2.0 | Hugging Face |
| Jev 1.13 (profesor via API) | no disponible (profesor de 32B segun la model card) | no disponible | Juez de relevancia tipado | no disponible | API en OpenRouter |
| bge-reranker-base (etapa previa de la cascada) | no disponible | no disponible | Cross-encoder de reranking | no disponible | Hugging Face / ONNX int8 |

La comparacion directa con el profesor y con el base sin ajuste esta cuantificada en la tabla de benchmarks; frente al cross-encoder solo se conoce su papel en la cascada (banda de corte 0,08/0,01), no sus metricas en este conjunto.

## Limitaciones y advertencias

- Es un juez binario especializado: no genera texto, no soporta tool calling ni razonamiento multi-paso, y usarlo fuera de la tarea de relevancia producira resultados sin sentido.
- El prompt esta fijado en ingles y el pasaje se trunca a 600 caracteres; pasajes mas largos o consultas en otros idiomas no estan evaluados.
- Riesgo de calibracion en la banda gris: su MAE alli es 0,275 frente a 0,205 del profesor, precisamente la zona donde se usa en produccion.
- Dependencia de la distribucion del corpus de destilacion: el conjunto de entrenamiento son 60.000 filas de un corpus puntuado por un profesor concreto; sesgos del profesor se transfieren al estudiante.
- El repositorio publicado tiene 0 descargas y 0 likes, y el proyecto se describe como cerrado; no hay garantias de mantenimiento ni de soporte.
- Los logs de produccion que el autor menciona como futuro corpus de reentrenamiento son privados y no se publican, lo que limita la reproducibilidad de esas mejoras.
- No se publican pesos fusionados ni GGUF, de modo que el despliegue requiere cargar el base y aplicar el adaptador con PEFT.
- No hay informacion sobre sesgos demograficos, linguisticos o de dominio; la licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de robustez aconseja validacion propia antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/jev-gate-student-b
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
