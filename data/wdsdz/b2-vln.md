# WDSDZ/B2-vln

## Resumen

B2-vln es un modelo de verificacion visual-lenguaje de 507 millones de parametros desarrollado por WDSDZ, un fine-tune completo de HuggingFaceTB/SmolVLM2-500M-Video-Instruct. Su tarea no es generar texto ni describir imagenes, sino responder a una pregunta binaria muy concreta: dado un recorte de imagen con un objeto candidato marcado con un marco rojo y una descripcion en lenguaje natural (chino o ingles), decidir si ese objeto coincide con la descripcion. El modelo devuelve la probabilidad de la respuesta "Yes" en lugar de generar una secuencia, lo que permite una unica pasada forward por candidato.

El modelo esta pensado para robotica movil, concretamente para la navegacion a objetos en un perro robot: un detector de objetos propone candidatos por categoria (por ejemplo, varias mesas) y B2-vln puntua cada candidato contra la descripcion del usuario ("la mesa de color amarillo con bebidas encima") para seleccionar el objetivo correcto. Resuelve el problema de la ambiguedad en referring expression comprehension cuando hay multiples instancias de la misma clase en escena.

Es relevante por su tamano reducido (507M parametros, 973 MB en semiprecision, 406 MB en 4 bits), su licencia Apache 2.0 y su latencia de unos 190 ms para 8 candidatos en una RTX 4070, lo que lo hace desplegable en hardware de consumo o en el propio robot. La ficha se basa exclusivamente en la model card publicada por el autor; no hay paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (SmolVLM2, basada en SmolLM2 + vision encoder SigLIP), fine-tune completo |
| Parametros totales | 507.482.304 (507M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bitsandbytes, recomendada) y semiprecision (fp16/bf16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada visual | Recorte de 512 px en el lado largo, 64 tokens visuales, sin tiling |
| Salida | Probabilidad de "Yes" / "No" en la posicion de respuesta (sin generacion) |

## Arquitectura y entrenamiento

B2-vln hereda la arquitectura de SmolVLM2-500M-Video-Instruct: un encoder visual SigLIP acoplado a un decoder de lenguaje SmolLM2, con proyeccion de tokens visuales al espacio del lenguaje. El autor realiza un fine-tune completo (no LoRA) sobre el modelo base. La entrada visual se construye recortando la caja candidata y expandiendola un 60% por cada lado, dibujando el marco del candidato en rojo y redimensionando a 512 px de lado largo; esto produce 64 tokens visuales por imagen y evita el tiling. La entrada textual es una plantilla fija en ingles que pide responder Yes o No, y la salida se obtiene leyendo las probabilidades de los tokens "Yes" y "No" en la posicion de respuesta, sin decodificacion autoregresiva.

El entrenamiento usa el split umd de RefCOCOg: 42.000 objetos objetivo y unas 80.000 descripciones en ingles, a las que se anaden descripciones en chino obtenidas por traduccion automatica, resultando en una mezcla al 50% entre ambos idiomas. La configuracion reportada es de 5.000 pasos, batch size 8 con acumulacion cada 2 batches, learning rate 1e-5 con warmup del 3% y decaimiento coseno, precision mixta y aproximadamente 80 minutos en una GPU de 12 GB. El autor advierte que un learning rate de 3e-5 provoca divergencia. No se menciona RLHF ni DPO; es un fine-tune supervisado sobre la tarea de verificacion.

## Capacidades

- Verificacion de referring expressions: decide si un objeto recortado coincide con una descripcion en chino o en ingles.
- Puntuacion de multiples candidatos: dado un conjunto de cajas, devuelve una probabilidad por candidato para seleccionar el mejor.
- Comprension de atributos visuales: color, categoria de objeto y relaciones espaciales o contextuales descritas en el texto (por ejemplo, "mesa con bebidas encima").
- Salida probabilistica calibrable: expone P(Yes) directamente, sin generar texto, lo que simplifica el umbralizado y el ranking.
- Bilinguismo chino-ingles en la descripcion de entrada.
- Inferencia en una sola pasada forward por candidato, sin decodificacion autoregresiva.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto libre: es un modelo discriminativo de proposito especifico.

## Casos de uso

- Navegacion a objetos en robotica movil: un detector propone candidatos por clase y B2-vln selecciona el que coincide con la descripcion del usuario; es el caso de uso disenado y validado por el autor.
- Seleccion de objetivo en perros robot o robots de servicio: integrado en el bucle de percepcion, permite al robot desambiguar entre varias instancias de la misma categoria en escena.
- Reordenacion de detecciones en pipelines de vision: usar la puntuacion del modelo como re-ranker sobre las cajas de un detector para mejorar la precision en referring expression comprehension.
- Interaccion por voz en chino o ingles: el robot recibe una orden hablada transcrita a texto y la usa como descripcion para puntuar candidatos, con soporte de ambos idiomas.
- Verificacion de instrucciones en entornos de almacen o logistica: comprobar que el objeto recogido coincide con la descripcion textual antes de una accion.
- Prototipado rapido en hardware de consumo: con 406 MB en 4 bits y unos 190 ms para 8 candidatos en una RTX 4070, permite iterar en un portatil o en un Jetson sin infraestructura dedicada.
- Filtrado de falsos positivos en datasets de referring expressions: usar la probabilidad como criterio de calidad para depurar anotaciones o pares imagen-descripcion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test de RefCOCOg. "Seleccion" mide si, entre todos los objetos de la misma clase en una imagen (2 a 8), el descrito obtiene la puntuacion mas alta, sobre 800 grupos; el azar es 0,415. "Si/No" mide la precision binaria con umbral 0,5 sobre 1.600 pares balanceados.

| Modelo | Seleccion (en) | Seleccion (zh) | Si/No (en) | Si/No (zh) |
|---|---|---|---|---|
| B2-vln, 4 bits | 0,861 | 0,790 | 0,819 | 0,759 |
| B2-vln, semiprecision | 0,855 | 0,801 | 0,843 | 0,784 |
| Base sin fine-tune | 0,691 | 0,565 | 0,663 | 0,609 |
| SigLIP base zero-shot (solo recorte) | 0,738 | no soportado | 0,688 | no soportado |

Ademas, en una prueba manual con 20 descripciones naturales en chino (mesas, sillas, sofas, neveras, monitores en interiores), el modelo en 4 bits acerto 17 de 20.

Rendimiento en RTX 4070 con 8 candidatos (memoria asignada por PyTorch, sin contar los ~300 MB del runtime CUDA):

| Carga | VRAM de pesos | Pico de inferencia | Tiempo |
|---|---|---|---|
| 4 bits (recomendada) | 406 MB | 632 MB | ~190 ms |
| Semiprecision | 988 MB | 1214 MB | ~160 ms |

## Requisitos de hardware

- VRAM de pesos: 406 MB en 4 bits, 988 MB en semiprecision.
- Pico de inferencia: 632 MB en 4 bits, 1214 MB en semiprecision (medido en RTX 4070, mas ~300 MB de runtime CUDA).
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB libres; validado en RTX 4070. A100 y H100 no son necesarias para este tamano.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y tambien en placas integradas tipo Jetson con memoria suficiente.
- Despliegue: PyTorch + transformers (probado con 4.57) + pillow; 4 bits requiere bitsandbytes. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el flujo de puntuacion por probabilidades de token encaja mejor con un script propio.
- Latencia: ~190 ms para 8 candidatos en 4 bits y ~160 ms en semiprecision en RTX 4070. El throughput escala linealmente con el numero de candidatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| B2-vln | 507M | no disponible | Verificacion de referring expressions (si/no probabilistica) | Apache 2.0 | Fine-tune especifico, salida binaria, 4 bits |
| SmolVLM2-500M-Video-Instruct (base) | 507M | no disponible | VLM generativo generalista | Apache 2.0 | Base sin fine-tune; 0,691 en seleccion en frente a 0,861 |
| SigLIP base zero-shot | ~200M (vision) | no aplica | Similitud imagen-texto | Apache 2.0 | Solo recorte, sin instruccion; 0,738 en seleccion |
| VLMs generativos de mayor tamano (p. ej. familias de 2B-7B) | 2B-7B | variable | VLM generativo | variable | No comparados en la model card; mayor coste de inferencia |

La comparativa se limita a los modelos que el autor incluye en su tabla de resultados; no se dispone de datos frente a otros verificadores especializados.

## Limitaciones y advertencias

- El test en chino usa descripciones traducidas automaticamente con errores; la validacion con chino escrito a mano se limita a 20 casos.
- Entrenamiento y test usan fotos de COCO (vista frontal, escenas cotidianas); no se ha evaluado con la camara de baja altura de un perro robot.
- Las puntuaciones no estan calibradas: con un solo candidato y umbral 0,5 la precision ronda 0,76-0,82, por lo que conviene usarlo para comparar entre candidatos mas que como clasificador absoluto.
- Las descripciones basadas en posicion ("el de la izquierda", "el del medio") dependen del punto de vista y dejan de ser validas cuando el robot se mueve.
- Solo verifica, no detecta: necesita que otro detector proporcione las cajas candidatas.
- Soporte limitado a chino e ingles; no hay datos de otros idiomas.
- Riesgo de alucinacion inherente a los VLM, aunque la salida binaria acota el espacio de respuestas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones fuera de RefCOCOg.
- El modelo tiene muy poca traccion (27 descargas, 0 likes) y no hay paper ni evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WDSDZ/B2-vln
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de referencia: RefCOCOg (split umd), https://huggingface.co/datasets/lmms-lab/RefCOCOg
- Repositorio de transformers: https://github.com/huggingface/transformers
- Repositorio de bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
