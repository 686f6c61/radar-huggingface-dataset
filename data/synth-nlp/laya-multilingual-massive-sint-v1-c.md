# Synth-NLP/laya-multilingual-massive-sint-v1-C

## Resumen

Laya multilingual massive sint v1 C es un modelo de clasificación de intenciones en portugués de Brasil, obtenido mediante fine-tuning del checkpoint multilingüe de Laya (Convai Innovations) sobre datos sintéticos. Forma parte de un experimento controlado que compara el rendimiento de datos generados por una pipeline agéntica frente a datos reales, con un brazo de comparación real publicado por el mismo autor. El modelo resuelve una tarea concreta: la selección de intención entre un conjunto de opciones candidatas en el dominio de asistentes conversacionales.

La relevancia del modelo es metodológica más que de producto: sirve para cuantificar cuánto se pierde o se gana al sustituir anotaciones humanas por datos sintéticos en una tarea de comprensión del lenguaje natural. El brazo C se entrenó con la mitad de las frases del brazo B más 30 intenciones nuevas sintéticas, manteniendo el mismo total de ejemplos. Con 321,9 millones de parámetros y pesos en safetensors, es un modelo pequeño que cabe holgadamente en hardware de consumo.

El estado declarado por el autor es explícito: modelo de investigación con resultados en curso y repositorio privado en el momento de la publicación. No debe tratarse como un componente listo para producción, sino como una pieza de un estudio comparativo reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base Laya, checkpoint multilingual); detalles internos no disponibles |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | portugués de Brasil (pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto (intent classification) |
| Libreria | laya |
| Tamano del repositorio | 0,7 GB |
| Modelo base | convaiinnovations/laya |
| Datasets de entrenamiento | Synth-NLP/massive-pt-br-sintetico-v1 (split train_laya_C.jsonl) |
| Dataset de evaluacion | Synth-NLP/massive-pt-br-avaliacao |

## Arquitectura y entrenamiento

El modelo parte del checkpoint multilingüe de Laya, un transformer de 321,9 millones de parámetros orientado a tareas de agente conversacional. El fine-tuning se realizó con la librería `laya.train.finetune` 0.4.14 usando los valores por defecto: 4 épocas, lote efectivo de 64, objetivo `rlcd` y semilla 0, más la opción `shuffle_options=("choice",)` que aleatoriza el orden de las opciones candidatas durante el entrenamiento. La tarea se formula como una elección entre opciones: el modelo recibe una instrucción, un conjunto de criterios con etiquetas de intención y una frase, y devuelve la intención seleccionada.

Los datos de entrenamiento son sintéticos: `train_laya_C.jsonl` contiene la mitad de las frases del brazo B más 30 intenciones nuevas generadas artificialmente, con el mismo total de ejemplos que B. Las frases sintéticas se generaron con Gemma 4 12B y Qwen3.5-9B según la model card. El autor advierte que los pesos del primer entrenamiento de este brazo no se conservaron, por lo que el modelo publicado es un retreino con los mismos datos y configuración; los resultados reportados corresponden a este retreino. El sha256 del fichero de entrenamiento está registrado en `results/treino.json`.

## Capacidades

- Clasificación de intenciones en portugués de Brasil mediante selección entre un conjunto de opciones candidatas.
- Formulación tipo elección múltiple: la instrucción y los criterios se pasan como un objeto estructurado con `type`, `instructions` y `criteria`.
- Manejo de conjuntos de intenciones no vistas en entrenamiento, siempre que se proporcionen como opciones en el prompt.
- Robustez parcial al orden de las opciones gracias al `shuffle_options` aplicado en entrenamiento.
- Evaluación con 20 opciones sorteadas entre las intenciones del conjunto (azar = 0,050).
- Sin soporte documentado de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al portugués; el checkpoint base es multilingüe pero el fine-tuning se restringe a pt-br.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat en portugués: el modelo recibe la transcripción del usuario y un conjunto acotado de intenciones del dominio (clima, agenda, luces) y devuelve la etiqueta seleccionada, tal como muestra el ejemplo de la model card.
- Evaluación de pipelines de datos sintéticos: sirve como brazo experimental para medir la brecha entre entrenamiento con datos generados y datos reales, comparando contra `Synth-NLP/laya-multilingual-massive-real`.
- Clasificación de consultas en centros de soporte con catálogos de motivos acotados: al formularse como elección entre opciones, el catálogo puede cambiarse en inferencia sin reentrenar, siempre que las etiquetas sean descriptivas.
- Prototipado rápido de clasificadores de dominio en portugués: con 321,9 millones de parámetros y pesos en safetensors, se puede desplegar en una GPU de consumo para validar una taxonomía de intenciones antes de invertir en anotación humana.
- Investigación en aprendizaje con datos sintéticos: permite reproducir el experimento completo a partir de los datasets publicados y la configuración documentada (4 épocas, lote 64, objetivo `rlcd`, semilla 0).
- Filtrado y preetiquetado de corpus conversacionales: el modelo puede asignar intenciones preliminares a grandes volúmenes de frases en portugués para revisión humana posterior, aceptando la tasa de error documentada.
- Docencia y experimentación con la librería `laya`: el ejemplo de carga y predicción de la model card sirve como plantilla mínima para tareas de clasificación por elección.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación `Synth-NLP/massive-pt-br-avaliacao`, con 20 opciones sorteadas entre las intenciones del conjunto y media de las semillas 0, 1 y 2. El azar se sitúa en 0,050. La columna de referencia real corresponde al modelo entrenado con datos reales.

| Conjunto | Acurácia | Macro-F1 | Acurácia (referencia real) |
|---|---:|---:|---:|
| `vistas` | 0,776 | 0,759 | 0,889 |
| `nao_vistas` | 0,708 | 0,667 | 0,728 |

La brecha frente al brazo real es de 11,3 puntos de accuracy en intenciones vistas y de 2,0 puntos en intenciones no vistas. El autor indica que la accuracy del retreino coincide con la del entrenamiento original en ambos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos, más memoria de activaciones y del tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 0,65 GB para pesos.
- Cabe en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también es viable en CPU para volúmenes moderados.
- GPU de datacenter (A100, H100, L40S) innecesarias para este tamaño; resultan útiles solo para procesar lotes muy grandes en paralelo.
- Despliegue mediante la librería `laya` (API `laya.load` y `agente.predict`), que es el mecanismo documentado por el autor.
- Al publicarse únicamente pesos en safetensors, no hay conversión oficial a GGUF ni soporte declarado en llama.cpp, Ollama, vLLM o TGI; sería necesaria una conversión manual y verificar la compatibilidad arquitectónica con el checkpoint base.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy `vistas` | Accuracy `nao_vistas` | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v1-C | 321,9 M | no disponible | 0,776 | 0,708 | Apache 2.0 | Pesos publicados en HF |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | 0,889 | 0,728 | no disponible | Pesos publicados en HF |
| convaiinnovations/laya (base multilingual) | no disponible | no disponible | no evaluado en esta tarea | no evaluado en esta tarea | no disponible | Pesos publicados en HF |

La comparación directa con clasificadores BERT pequeños para portugués (por ejemplo, variantes de BERTimbau) no está disponible en la información proporcionada, ya que no se han publicado resultados de esos modelos sobre este conjunto de evaluación con el mismo protocolo de 20 opciones.

## Limitaciones y advertencias

- Modelo de investigación con resultados en curso; el propio autor lo etiqueta como estado intermedio y el repositorio figura como privado en la información disponible.
- Brecha de 11,3 puntos de accuracy frente al entrenamiento con datos reales en intenciones vistas, lo que desaconseja su uso como sustituto directo de un clasificador entrenado con anotaciones humanas.
- Los pesos del primer entrenamiento se perdieron; el modelo publicado es un retreino, lo que introduce una fuente de variabilidad no cuantificada más allá de las semillas 0, 1 y 2.
- Entrenado exclusivamente con datos sintéticos generados por Gemma 4 12B y Qwen3.5-9B, por lo que puede heredar sesgos y artefactos de esos generadores.
- Cobertura limitada al portugués de Brasil; no se ha evaluado su comportamiento en portugués europeo ni en otros idiomas.
- La tarea es de elección cerrada entre opciones: no genera texto libre y su precisión depende de que la intención correcta esté presente en el conjunto de criterios proporcionado.
- Sin datos publicados sobre longitud de contexto, cuantización, latencia o throughput, lo que dificulta el dimensionamiento de un despliegue en producción.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; sin embargo, los datos sintéticos y las frases derivadas de MASSIVE (CC BY 4.0, © Amazon.com, Inc.) imponen obligaciones de atribución que deben revisarse antes de un uso comercial.
- Riesgo de alucinación no aplicable en sentido estricto al ser clasificación, pero sí riesgo de asignación errónea cuando las opciones son semánticamente próximas o el dominio se aleja del conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v1-C
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Brazo de comparación con datos reales: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento sintético: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v1
- Dataset de evaluación: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
- Referencia arXiv declarada en los tags del modelo: https://arxiv.org/abs/2204.08582
